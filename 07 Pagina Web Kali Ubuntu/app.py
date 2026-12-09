import sqlite3
from datetime import datetime
from flask import Flask, request, render_template_string, jsonify, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "cambia-esta-clave"
DB = "servidor.db"


def db():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


def init():
    with db() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS usuarios(
            id INTEGER PRIMARY KEY, nombre TEXT UNIQUE, password TEXT)""")
        c.execute("""CREATE TABLE IF NOT EXISTS eventos(
            id INTEGER PRIMARY KEY, fecha TEXT, ip TEXT,
            metodo TEXT, ruta TEXT, codigo INTEGER, estado TEXT)""")
        c.execute("INSERT OR IGNORE INTO usuarios(nombre,password) VALUES(?,?)",
                  ("admin", generate_password_hash("admin123")))


@app.after_request
def registrar(resp):
    # Registra cada peticion (menos las del panel en tiempo real)
    if not request.path.startswith("/api"):
        estado = "CONNECTED" if resp.status_code < 400 else "FAILED"
        with db() as c:
            c.execute("INSERT INTO eventos(fecha,ip,metodo,ruta,codigo,estado) VALUES(?,?,?,?,?,?)",
                      (datetime.now().strftime("%H:%M:%S"), request.remote_addr,
                       request.method, request.path, resp.status_code, estado))
    return resp


BASE = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Servidor Ubuntu</title>
<style>
body{font-family:sans-serif;max-width:900px;margin:30px auto;padding:0 15px}
table{border-collapse:collapse;width:100%;margin:10px 0}
td,th{border:1px solid #ccc;padding:6px 10px;text-align:left}
th{background:#eee} .FAILED{color:#c00} .CONNECTED{color:#080}
nav a{margin-right:15px}
</style></head><body>
<nav><a href="/usuarios">Usuarios</a><a href="/panel">Panel</a><a href="/pistas">Pistas</a><a href="/logout">Salir</a></nav><hr>
{{ body|safe }}
</body></html>"""


def pagina(body):
    return render_template_string(BASE, body=body)


@app.route("/")
def inicio():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    form = """<h2>Iniciar sesion</h2>{msg}
    <form method="post">
    Usuario: <input name="u"><br><br>
    Contrasena: <input name="p" type="password"><br><br>
    <button>Entrar</button></form>"""
    if request.method == "POST":
        with db() as c:
            r = c.execute("SELECT * FROM usuarios WHERE nombre=?",
                          (request.form["u"],)).fetchone()
        if r and check_password_hash(r["password"], request.form["p"]):
            session["user"] = r["nombre"]
            return redirect("/usuarios")
        return pagina(form.replace("{msg}", "<p class='FAILED'>Credenciales incorrectas</p>")), 401
    return pagina(form.replace("{msg}", ""))


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/usuarios", methods=["GET", "POST"])
def usuarios():
    if "user" not in session:
        return redirect("/login")
    msg = ""
    if request.method == "POST":
        try:
            with db() as c:
                c.execute("INSERT INTO usuarios(nombre,password) VALUES(?,?)",
                          (request.form["nombre"], generate_password_hash(request.form["password"])))
            msg = "<p class='CONNECTED'>Usuario creado</p>"
        except sqlite3.IntegrityError:
            msg = "<p class='FAILED'>Ese usuario ya existe</p>"
    with db() as c:
        filas = c.execute("SELECT id,nombre FROM usuarios").fetchall()
    tabla = "".join(f"<tr><td>{f['id']}</td><td>{f['nombre']}</td></tr>" for f in filas)
    return pagina(f"""<h2>Usuarios</h2>{msg}
    <table><tr><th>ID</th><th>Nombre</th></tr>{tabla}</table>
    <h3>Crear usuario</h3>
    <form method="post">
    Nombre: <input name="nombre" required>
    Contrasena: <input name="password" type="password" required>
    <button>Crear</button></form>""")


@app.route("/pistas")
def pistas():
    return pagina("""
<h2>Pistas para el atacante</h2>
<ul>
  <li>El usuario administrador existe y se llama algo corto y comun (prueba con "admin").</li>
  <li>La contrasena empieza con la misma palabra que el usuario, seguida de numeros.</li>
  <li>Hay una ruta donde se pueden crear usuarios una vez dentro: <code>/usuarios</code>.</li>
  <li>El panel de actividad en vivo esta en <code>/panel</code>.</li>
  <li>El servidor corre Flask (Werkzeug) sobre Python. Revisa los headers con <code>curl -I</code>.</li>
  <li>No hay limite de intentos de login... cuantos puedes probar?</li>
</ul>
""")


@app.route("/panel")
def panel():
    if "user" not in session:
        return redirect("/login")
    return pagina("""
<h2>Resumen de IPs</h2>
<table id="resumen"></table>
<h2>Actividad en tiempo real</h2>
<table id="actividad"></table>
<script>
async function actualizar(){
  const r = await (await fetch('/api/resumen')).json();
  document.getElementById('resumen').innerHTML =
    '<tr><th>IP</th><th>Total de conexiones</th><th>Connected</th><th>Failed</th></tr>' +
    r.map(x=>`<tr><td>${x.ip}</td><td>${x.total}</td><td>${x.ok}</td><td>${x.fail}</td></tr>`).join('');
  const a = await (await fetch('/api/actividad')).json();
  document.getElementById('actividad').innerHTML =
    '<tr><th>Hora</th><th>IP</th><th>Metodo</th><th>Ruta</th><th>Codigo</th><th>Estado</th></tr>' +
    a.map(x=>`<tr><td>${x.fecha}</td><td>${x.ip}</td><td>${x.metodo}</td><td>${x.ruta}</td><td>${x.codigo}</td><td class="${x.estado}">${x.estado}</td></tr>`).join('');
}
actualizar(); setInterval(actualizar, 2000);
</script>""")


@app.route("/api/resumen")
def api_resumen():
    with db() as c:
        f = c.execute("""SELECT ip, COUNT(*) total,
            SUM(estado='CONNECTED') ok, SUM(estado='FAILED') fail
            FROM eventos GROUP BY ip ORDER BY total DESC""").fetchall()
    return jsonify([dict(x) for x in f])


@app.route("/api/actividad")
def api_actividad():
    with db() as c:
        f = c.execute("SELECT * FROM eventos ORDER BY id DESC LIMIT 20").fetchall()
    return jsonify([dict(x) for x in f])


if __name__ == "__main__":
    init()
    app.run(host="0.0.0.0", port=80)
