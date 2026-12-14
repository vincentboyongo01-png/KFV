import os, sqlite3, secrets, hashlib
from datetime import datetime, timezone
from typing import Optional
from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DB = os.getenv("KFV_DB_PATH", "kfv.db")
ADMIN_KEY = os.getenv("KFV_ADMIN_KEY", "CHANGE-ME-TO-AN-UNIQUE-SECRET")
ORIGINS = os.getenv("KFV_ALLOWED_ORIGINS", "http://127.0.0.1:5500").split(",")

app = FastAPI(title="KFV API", version="0.1.0",
              description="Prototype de démonstration — ne pas exposer en production.")
app.add_middleware(CORSMiddleware, allow_origins=ORIGINS,
                   allow_credentials=False, allow_methods=["GET","POST","PATCH"],
                   allow_headers=["Content-Type","X-Admin-Key"])

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS reports(
          id INTEGER PRIMARY KEY AUTOINCREMENT, ref TEXT UNIQUE NOT NULL,
          token_hash TEXT NOT NULL, category TEXT NOT NULL, commune TEXT NOT NULL,
          quartier TEXT NOT NULL, description TEXT NOT NULL, service TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'RECU', created_at TEXT NOT NULL,
          updated_at TEXT NOT NULL, admin_note TEXT DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS teams(
          id INTEGER PRIMARY KEY AUTOINCREMENT, commune TEXT NOT NULL,
          zone TEXT NOT NULL, team_name TEXT NOT NULL, leader TEXT NOT NULL,
          task TEXT NOT NULL, planned_date TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'PLANIFIEE'
        );
        CREATE TABLE IF NOT EXISTS ratings(
          id INTEGER PRIMARY KEY AUTOINCREMENT, commune TEXT NOT NULL,
          project TEXT NOT NULL, score INTEGER NOT NULL CHECK(score BETWEEN 1 AND 5),
          comment TEXT DEFAULT '', created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS abuse_reports(
          id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT NOT NULL,
          description TEXT NOT NULL, commune TEXT NOT NULL, created_at TEXT NOT NULL
        );
        """)
init_db()

def now():
    return datetime.now(timezone.utc).isoformat()

def admin(x_admin_key: Optional[str] = Header(default=None)):
    if not x_admin_key or not secrets.compare_digest(x_admin_key, ADMIN_KEY) or ADMIN_KEY.startswith("CHANGE-ME"):
        raise HTTPException(401, "Accès administrateur non configuré ou refusé.")
    return True

class ReportIn(BaseModel):
    category: str = Field(min_length=2, max_length=80)
    commune: str = Field(min_length=2, max_length=80)
    quartier: str = Field(min_length=2, max_length=100)
    description: str = Field(min_length=10, max_length=3000)
    service: str = Field(min_length=2, max_length=80)

class StatusIn(BaseModel):
    status: str
    admin_note: str = Field(default="", max_length=1000)

class TeamIn(BaseModel):
    commune: str
    zone: str
    team_name: str
    leader: str
    task: str
    planned_date: str

class RatingIn(BaseModel):
    commune: str
    project: str
    score: int = Field(ge=1, le=5)
    comment: str = Field(default="", max_length=1000)

class AbuseIn(BaseModel):
    category: str
    description: str = Field(min_length=10, max_length=2000)
    commune: str

@app.get("/health")
def health():
    return {"status":"ok", "service":"KFV API", "mode":"prototype"}

@app.post("/api/reports")
def create_report(payload: ReportIn):
    ref = "KFV-" + secrets.token_hex(4).upper()
    token = secrets.token_urlsafe(24)
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    stamp = now()
    with db() as c:
        c.execute("""INSERT INTO reports(ref,token_hash,category,commune,quartier,description,service,status,created_at,updated_at)
                     VALUES(?,?,?,?,?,?,?,?,?,?)""",
                  (ref,token_hash,payload.category,payload.commune,payload.quartier,
                   payload.description,payload.service,"RECU",stamp,stamp))
    # Le code privé n'est affiché qu'une fois au déclarant.
    return {"reference":ref, "code_prive":token,
            "message":"Conservez ces deux éléments. Ils permettent le suivi privé du dossier."}

@app.get("/api/reports/{ref}")
def track_report(ref: str, code: str):
    token_hash = hashlib.sha256(code.encode()).hexdigest()
    with db() as c:
        row = c.execute("SELECT ref,category,commune,quartier,service,status,created_at,updated_at,admin_note FROM reports WHERE ref=? AND token_hash=?",
                        (ref,token_hash)).fetchone()
    if not row:
        raise HTTPException(404, "Dossier introuvable ou code privé incorrect.")
    return dict(row)

@app.get("/api/admin/reports", dependencies=[Depends(admin)])
def list_reports():
    with db() as c:
        rows = c.execute("SELECT ref,category,commune,quartier,service,status,created_at,updated_at FROM reports ORDER BY id DESC").fetchall()
    return [dict(r) for r in rows]

@app.patch("/api/admin/reports/{ref}", dependencies=[Depends(admin)])
def update_report(ref: str, payload: StatusIn):
    allowed = {"EN_VERIFICATION","CONFIRME","TRANSMIS","EN_COURS","RESOLU_A_VERIFIER","RESOLU_VERIFIE","CONTESTE","REJETE"}
    if payload.status not in allowed:
        raise HTTPException(400, "Statut non autorisé.")
    with db() as c:
        cur = c.execute("UPDATE reports SET status=?,admin_note=?,updated_at=? WHERE ref=?",
                        (payload.status,payload.admin_note,now(),ref))
        if cur.rowcount == 0: raise HTTPException(404, "Dossier introuvable.")
    return {"ok":True,"reference":ref,"status":payload.status}

@app.post("/api/admin/teams", dependencies=[Depends(admin)])
def create_team(payload: TeamIn):
    with db() as c:
        cur = c.execute("""INSERT INTO teams(commune,zone,team_name,leader,task,planned_date)
                           VALUES(?,?,?,?,?,?)""",
                        (payload.commune,payload.zone,payload.team_name,payload.leader,payload.task,payload.planned_date))
        return {"ok":True,"team_id":cur.lastrowid}

@app.get("/api/admin/teams", dependencies=[Depends(admin)])
def list_teams():
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM teams ORDER BY planned_date DESC").fetchall()]

@app.post("/api/ratings")
def rate_work(payload: RatingIn):
    with db() as c:
        c.execute("INSERT INTO ratings(commune,project,score,comment,created_at) VALUES(?,?,?,?,?)",
                  (payload.commune,payload.project,payload.score,payload.comment,now()))
    return {"ok":True,"message":"Évaluation enregistrée."}

@app.post("/api/abuse")
def report_abuse(payload: AbuseIn):
    with db() as c:
        c.execute("INSERT INTO abuse_reports(category,description,commune,created_at) VALUES(?,?,?,?)",
                  (payload.category,payload.description,payload.commune,now()))
    return {"ok":True,"message":"Signalement reçu pour examen confidentiel."}

@app.get("/api/public/stats")
def public_stats():
    with db() as c:
        counts = c.execute("SELECT status,COUNT(*) AS total FROM reports GROUP BY status").fetchall()
        total = c.execute("SELECT COUNT(*) FROM reports").fetchone()[0]
    return {"total_signalements":total,"par_statut":[dict(x) for x in counts]}
