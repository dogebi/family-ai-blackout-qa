#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Family Action Q&A — results backend (FastAPI + SQLite).

Public API (CORS allowlist):
  GET  /api/health
  GET  /api/stats                  -> count, per-question correct rates, buckets, avg
  GET  /api/leaderboard            -> best attempt per phone (masked), sorted by score
  GET  /api/percentile?score=N     -> how many % of respondents this score beats
  POST /api/result                 -> store one submission {lang,name,phone,answers[]}

Admin API (header X-Admin-Token):
  GET    /api/admin/results
  DELETE /api/admin/results/{id}
  POST   /api/admin/reset
"""
import hashlib, hmac, json, os, re, secrets, sqlite3, pathlib, time
from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, HTTPException, Request, Header, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

HERE = pathlib.Path(__file__).resolve().parent
DB_PATH = os.environ.get("FAMILY_QA_DB", str(pathlib.Path.home() / ".local/share/family-qa/results.db"))
ADMIN_TOKEN = os.environ.get("FAMILY_QA_ADMIN_TOKEN", "").strip()
ADMIN_ID = os.environ.get("FAMILY_QA_ADMIN_ID", "admin").strip()
ADMIN_PASSWORD = os.environ.get("FAMILY_QA_ADMIN_PASSWORD", "")
SESSIONS = {}  # token -> expiry epoch
SESSION_TTL = 12 * 3600
LOGIN_FAILS = {}  # ip -> [count, locked_until_epoch]
LOGIN_MAX_FAILS = 5
LOGIN_LOCK_SECONDS = 60
LOGIN_WINDOW_SECONDS = 600
ANSWER_KEY = json.loads((HERE / "answer_key.json").read_text(encoding="utf-8"))
QIDS = list(ANSWER_KEY.keys())
TOTAL = len(QIDS)
LANGS = ("ko", "en", "zh", "ja")
KST = timezone(timedelta(hours=9))

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
app = FastAPI(title="family-qa")
_CORS_DEFAULT = "https://dogebi.github.io,http://127.0.0.1:8471,http://localhost:8471,http://127.0.0.1:8470,http://localhost:8470"
CORS_ORIGINS = [o.strip() for o in os.environ.get("FAMILY_QA_CORS", _CORS_DEFAULT).split(",") if o.strip()]
app.add_middleware(CORSMiddleware, allow_origins=CORS_ORIGINS, allow_credentials=False,
                   allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
                   allow_headers=["*"])


def db():
    con = sqlite3.connect(DB_PATH, timeout=15)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA busy_timeout=15000")
    return con


def init_db():
    con = db()
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=NORMAL")
    con.execute("""CREATE TABLE IF NOT EXISTS results(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        lang TEXT NOT NULL,
        answers TEXT NOT NULL,
        score INTEGER NOT NULL,
        total INTEGER NOT NULL,
        created_at TEXT NOT NULL
    )""")
    con.execute("CREATE INDEX IF NOT EXISTS ix_results_phone ON results(phone)")
    con.execute("DELETE FROM results WHERE id NOT IN (SELECT MAX(id) FROM results GROUP BY phone)")
    con.execute("CREATE UNIQUE INDEX IF NOT EXISTS ux_results_phone ON results(phone)")
    cols = [r["name"] for r in con.execute("PRAGMA table_info(results)")]
    if "group_code" not in cols:
        con.execute("ALTER TABLE results ADD COLUMN group_code TEXT NOT NULL DEFAULT ''")
    if "first_score" not in cols:
        con.execute("ALTER TABLE results ADD COLUMN first_score INTEGER NOT NULL DEFAULT 0")
        con.execute("UPDATE results SET first_score=score WHERE first_score=0")
    con.commit()
    con.close()


init_db()


def clean_group(g: str) -> str:
    g = re.sub(r"[^A-Za-z0-9_-]", "", (g or "")).upper()
    return g[:16]


def mask_phone(p: str) -> str:
    if len(p) <= 4:
        return "****"
    return p[:3] + "-****-" + p[-4:]


def norm_phone(raw: str) -> str:
    return re.sub(r"\D", "", raw or "")


def now_kst() -> str:
    return datetime.now(KST).isoformat(timespec="seconds")


def best_rows(con):
    """One row per phone (submissions are upserted by phone)."""
    return con.execute("SELECT * FROM results ORDER BY score DESC, id ASC").fetchall()


def beat_stats(con, score: int):
    rows = best_rows(con)
    n = len(rows)
    greater = sum(1 for r in rows if r["score"] > score)
    below = sum(1 for r in rows if r["score"] < score)
    rank = greater + 1
    beat = round(100 * below / (n - 1)) if n > 1 else 0
    return {"count": n, "rank": rank, "beat": beat}


class ResultIn(BaseModel):
    lang: str
    name: str
    phone: str
    answers: list[int]
    group: str = ""


@app.get("/api/health")
def health():
    con = db()
    n = con.execute("SELECT COUNT(*) c FROM results").fetchone()["c"]
    con.close()
    return {"ok": True, "submissions": n, "questions": TOTAL}


@app.post("/api/result")
def post_result(body: ResultIn, request: Request):
    lang = body.lang if body.lang in LANGS else "ko"
    name = re.sub(r"\s+", " ", body.name or "").strip()[:30]
    phone = norm_phone(body.phone)
    if not name:
        raise HTTPException(400, "name required")
    if not (7 <= len(phone) <= 15):
        raise HTTPException(400, "phone must be 7-15 digits")
    if len(body.answers) != TOTAL:
        raise HTTPException(400, f"answers must have {TOTAL} items")
    answers = []
    for a in body.answers:
        try:
            ai = int(a)
        except Exception:
            ai = -1
        if ai < 0 or ai > 3:
            ai = -1
        answers.append(ai)
    score = sum(1 for qid, ai in zip(QIDS, answers) if ai == ANSWER_KEY[qid])
    con = db()
    now = now_kst()
    grp = clean_group(getattr(body, "group", "") or "")
    con.execute("""INSERT INTO results(name,phone,lang,answers,score,total,created_at,group_code,first_score) VALUES(?,?,?,?,?,?,?,?,?)
                   ON CONFLICT(phone) DO UPDATE SET name=excluded.name, lang=excluded.lang, answers=excluded.answers,
                     score=excluded.score, total=excluded.total, created_at=excluded.created_at,
                     group_code=CASE WHEN excluded.group_code<>'' THEN excluded.group_code ELSE results.group_code END""",
                (name, phone, lang, json.dumps(answers), score, TOTAL, now, grp, score))
    rid = con.execute("SELECT id FROM results WHERE phone=?", (phone,)).fetchone()["id"]
    con.commit()
    st = beat_stats(con, score)
    con.close()
    fs = con_first = None
    con2 = db()
    row = con2.execute("SELECT first_score FROM results WHERE id=?", (rid,)).fetchone()
    fs = row["first_score"] if row else score
    con2.close()
    return {"id": rid, "score": score, "total": TOTAL, "pct": round(100 * score / TOTAL),
            "rank": st["rank"], "count": st["count"], "beat": st["beat"], "first_score": fs}


@app.get("/api/stats")
def stats():
    con = db()
    rows = con.execute("SELECT answers, score FROM results").fetchall()
    per = []
    for i, qid in enumerate(QIDS):
        n = 0
        ok = 0
        for r in rows:
            try:
                ans = json.loads(r["answers"])
            except Exception:
                continue
            if i < len(ans) and ans[i] != -1:
                n += 1
                if ans[i] == ANSWER_KEY[qid]:
                    ok += 1
        per.append({"id": qid, "n": n, "rate": round(100 * ok / n) if n else 0})
    rows_b = best_rows(con)
    buckets = [0, 0, 0, 0]  # [24], [20-23], [12-19], [0-11]
    for r in rows_b:
        s = r["score"]
        if s >= 24:
            buckets[0] += 1
        elif s >= 20:
            buckets[1] += 1
        elif s >= 12:
            buckets[2] += 1
        else:
            buckets[3] += 1
    avg = round(sum(r["score"] for r in rows_b) / len(rows_b), 1) if rows_b else 0
    con.close()
    return {"count": len(rows_b), "submissions": len(rows), "perQuestion": per,
            "buckets": buckets, "avg": avg, "total": TOTAL}


@app.get("/api/percentile")
def percentile(score: int = Query(0, ge=0, le=999)):
    con = db()
    st = beat_stats(con, score)
    con.close()
    return st


@app.get("/api/leaderboard")
def leaderboard(group: str = ""):
    con = db()
    g = clean_group(group)
    if g:
        rows = con.execute("SELECT * FROM results WHERE group_code=? ORDER BY score DESC, id ASC", (g,)).fetchall()
    else:
        rows = best_rows(con)
    out = []
    for i, r in enumerate(rows):
        greater = sum(1 for x in rows if x["score"] > r["score"])
        out.append({
            "rank": greater + 1,
            "name": r["name"],
            "phone": mask_phone(r["phone"]),
            "lang": r["lang"],
            "score": r["score"],
            "total": r["total"],
            "pct": round(100 * r["score"] / max(1, r["total"])),
            "at": r["created_at"],
        })
    con.close()
    return {"count": len(out), "group": g, "rows": out}


def check_admin(token: str, x_admin_token):
    tok = (x_admin_token or token or "").strip()
    if not tok:
        raise HTTPException(401, "login required")
    if ADMIN_TOKEN and hmac.compare_digest(tok, ADMIN_TOKEN):
        return
    exp = SESSIONS.get(tok)
    if exp and exp > time.time():
        return
    if exp:
        SESSIONS.pop(tok, None)
    raise HTTPException(401, "session expired or invalid — log in again")


class LoginIn(BaseModel):
    id: str
    password: str


@app.post("/api/admin/login")
def admin_login(body: LoginIn, request: Request):
    if not ADMIN_PASSWORD:
        raise HTTPException(503, "admin password not configured")
    ip = request.client.host if request.client else "unknown"
    now = time.time()
    rec = LOGIN_FAILS.get(ip)
    if rec:
        count, locked_until, first_at = rec
        if locked_until > now:
            wait = int(locked_until - now) + 1
            raise HTTPException(429, f"too many attempts — try again in {wait}s", headers={"Retry-After": str(wait)})
        if now - first_at > LOGIN_WINDOW_SECONDS:
            LOGIN_FAILS.pop(ip, None)
    ok_id = hmac.compare_digest(body.id.strip(), ADMIN_ID)
    ok_pw = hmac.compare_digest(body.password, ADMIN_PASSWORD)
    if not (ok_id and ok_pw):
        rec = LOGIN_FAILS.get(ip)
        if rec:
            count, locked_until, first_at = rec
            count += 1
            LOGIN_FAILS[ip] = [count, now + LOGIN_LOCK_SECONDS if count >= LOGIN_MAX_FAILS else 0, first_at]
        else:
            LOGIN_FAILS[ip] = [1, 0, now]
        raise HTTPException(401, "wrong id or password")
    LOGIN_FAILS.pop(ip, None)
    tok = secrets.token_urlsafe(32)
    SESSIONS[tok] = time.time() + SESSION_TTL
    return {"ok": True, "token": tok, "id": ADMIN_ID, "expires_in": SESSION_TTL}


@app.post("/api/admin/logout")
def admin_logout(x_admin_token: str = Header(default="")):
    SESSIONS.pop((x_admin_token or "").strip(), None)
    return {"ok": True}


@app.get("/api/admin/results")
def admin_results(token: str = "", x_admin_token: str = Header(default="")):
    check_admin(token, x_admin_token)
    con = db()
    rows = con.execute("SELECT * FROM results ORDER BY score DESC, id ASC").fetchall()
    con.close()
    return {"count": len(rows), "rows": [{
        "id": r["id"], "name": r["name"], "phone": r["phone"], "lang": r["lang"],
        "score": r["score"], "total": r["total"], "created_at": r["created_at"],
        "group": r["group_code"] if "group_code" in r.keys() else "",
        "first_score": r["first_score"] if "first_score" in r.keys() else None,
        "answers": json.loads(r["answers"]),
    } for r in rows]}


@app.delete("/api/admin/results/{rid}")
def admin_delete(rid: int, token: str = "", x_admin_token: str = Header(default="")):
    check_admin(token, x_admin_token)
    con = db()
    cur = con.execute("DELETE FROM results WHERE id=?", (rid,))
    con.commit()
    con.close()
    if cur.rowcount == 0:
        raise HTTPException(404, "not found")
    return {"ok": True, "deleted": rid}


@app.post("/api/admin/reset")
def admin_reset(token: str = "", x_admin_token: str = Header(default="")):
    check_admin(token, x_admin_token)
    con = db()
    n = con.execute("DELETE FROM results").rowcount
    con.commit()
    con.close()
    return {"ok": True, "deleted": n}
