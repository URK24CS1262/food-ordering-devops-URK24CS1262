import json, sqlite3
from pathlib import Path
from flask import Flask, jsonify, request
ROOT = Path(__file__).resolve().parent

def create_service_app(service_key, display_name, port, required_fields=(), seed_records=None):
    app = Flask(__name__)
    db_path = ROOT / f"{service_key}.db"
    def connect():
        c=sqlite3.connect(db_path); c.row_factory=sqlite3.Row; return c
    def init_db():
        with connect() as c:
            c.execute("CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY AUTOINCREMENT, payload TEXT NOT NULL)")
            if c.execute("SELECT COUNT(*) FROM records").fetchone()[0] == 0 and seed_records:
                c.executemany("INSERT INTO records(payload) VALUES (?)", [(json.dumps(x),) for x in seed_records])
    init_db()
    @app.get("/health")
    def health(): return jsonify({"service":display_name,"status":"healthy"})
    @app.route("/", methods=["GET","POST"])
    def collection():
        if request.method=="GET":
            with connect() as c: rows=c.execute("SELECT id,payload FROM records ORDER BY id").fetchall()
            return jsonify([{"id":r["id"],**json.loads(r["payload"])} for r in rows])
        data=request.get_json(silent=True)
        if not isinstance(data,dict): return jsonify({"error":"Send a JSON object"}),400
        missing=[f for f in required_fields if data.get(f) in (None,"")]
        if missing: return jsonify({"error":"Missing required fields","fields":missing}),400
        with connect() as c: rid=c.execute("INSERT INTO records(payload) VALUES (?)",(json.dumps(data),)).lastrowid
        return jsonify({"id":rid,"message":f"{display_name} created"}),201
    @app.route("/<int:rid>",methods=["GET","PUT","PATCH","DELETE"])
    def record(rid):
        with connect() as c:
            row=c.execute("SELECT id,payload FROM records WHERE id=?",(rid,)).fetchone()
            if row is None: return jsonify({"error":"Record not found"}),404
            if request.method=="GET": return jsonify({"id":row["id"],**json.loads(row["payload"])})
            if request.method in ("PUT","PATCH"):
                data=request.get_json(silent=True)
                if not isinstance(data,dict): return jsonify({"error":"Send a JSON object"}),400
                merged={**json.loads(row["payload"]),**data}
                c.execute("UPDATE records SET payload=? WHERE id=?",(json.dumps(merged),rid))
                return jsonify({"id":rid,**merged})
            c.execute("DELETE FROM records WHERE id=?",(rid,))
            return jsonify({"id":rid,"message":f"{display_name} deleted"})
    @app.get("/info")
    def info(): return jsonify({"service":display_name,"port":port,"database":db_path.name})
    return app
