import os, sqlite3
from contextlib import closing
from pathlib import Path

DB = Path(os.environ.get("NEXUS_DB_PATH", Path(__file__).resolve().parents[1] / "data" / "local.db"))

def _run(sql, args=()):
    with closing(sqlite3.connect(DB)) as con, con:
        return con.execute(sql, args).fetchall()

def init_db():
    DB.parent.mkdir(parents=True, exist_ok=True)
    _run("CREATE TABLE IF NOT EXISTS saved (id TEXT PRIMARY KEY)")
    _run("CREATE TABLE IF NOT EXISTS recent (id TEXT PRIMARY KEY, seq INTEGER)")

def save_course(cid): _run("INSERT OR IGNORE INTO saved VALUES (?)", (cid,))
def remove_saved(cid): _run("DELETE FROM saved WHERE id=?", (cid,))
def list_saved(): return [r[0] for r in _run("SELECT id FROM saved ORDER BY rowid")]
def mark_recent(cid):
    _run("INSERT OR REPLACE INTO recent VALUES (?, (SELECT COALESCE(MAX(seq),0)+1 FROM recent))", (cid,))
def list_recent(limit=5): return [r[0] for r in _run("SELECT id FROM recent ORDER BY seq DESC LIMIT ?", (limit,))]
def clear_all():
    _run("DELETE FROM saved"); _run("DELETE FROM recent")
