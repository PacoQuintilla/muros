"""Ensambla la app en un solo HTML e inyecta versión, commit y fecha (sello de trazabilidad)."""
import datetime, pathlib, subprocess

raiz = pathlib.Path(__file__).resolve().parent
version = (raiz.parent / "VERSION").read_text(encoding="utf-8").strip()
try:
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=raiz, capture_output=True, text=True, check=True).stdout.strip()
    if subprocess.run(["git", "status", "--porcelain"], cwd=raiz, capture_output=True, text=True).stdout.strip():
        commit += "-modificado"
except Exception:
    commit = "sin-git"
html = (raiz / "src" / "index.html").read_text(encoding="utf-8")
html = html.replace("/*APP*/", (raiz / "src" / "app.js").read_text(encoding="utf-8"))
html = html.replace("{{VERSION}}", version).replace("{{COMMIT}}", commit).replace("{{FECHA}}", datetime.date.today().isoformat())
(raiz / "dist").mkdir(exist_ok=True)
salida = raiz / "dist" / "NOMBRE-APP.html"
salida.write_text(html, encoding="utf-8")
print(f"{salida} · v{version} ({commit})")
