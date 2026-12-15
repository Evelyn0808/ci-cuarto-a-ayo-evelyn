from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Proyecto CI/CD - Landing Page</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        body { background-color: #0f172a; color: #f8fafc; line-height: 1.6; }
        header { display: flex; justify-content: space-between; align-items: center; padding: 1.5rem 8%; background: #1e293b; border-bottom: 1px solid #334155; }
        .logo { font-size: 1.4rem; font-weight: bold; color: #38bdf8; }
        nav a { color: #cbd5e1; text-decoration: none; margin-left: 1.5rem; transition: color 0.3s; }
        nav a:hover { color: #38bdf8; }
        .hero { text-align: center; padding: 6rem 10% 4rem; max-width: 900px; margin: 0 auto; }
        .hero h1 { font-size: 2.8rem; margin-bottom: 1rem; color: #ffffff; }
        .hero p { font-size: 1.15rem; color: #94a3b8; margin-bottom: 2rem; }
        .btn { display: inline-block; background: #38bdf8; color: #0f172a; padding: 0.85rem 2rem; border-radius: 8px; text-decoration: none; font-weight: bold; transition: background 0.3s; }
        .btn:hover { background: #0284c7; color: #ffffff; }
        .features { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; padding: 3rem 8%; max-width: 1100px; margin: 0 auto; }
        .card { background: #1e293b; padding: 1.8rem; border-radius: 10px; border: 1px solid #334155; }
        .card h3 { color: #38bdf8; margin-bottom: 0.5rem; }
        .card p { color: #cbd5e1; font-size: 0.95rem; }
        footer { text-align: center; padding: 2rem; color: #64748b; font-size: 0.9rem; border-top: 1px solid #1e293b; margin-top: 3rem; }
    </style>
</head>
<body>
    <header>
        <div class="logo">DevDeploy 🚀</div>
        <nav>
            <a href="#caracteristicas">Características</a>
            <a href="#estado">Estado</a>
        </nav>
    </header>

    <section class="hero">
        <h1>Despliegue Continuo Simplificado</h1>
        <p>Ejemplo de aplicación web en Flask lista para pruebas de integración y entrega continua en el puerto 5000.</p>
        <a href="#caracteristicas" class="btn">Explorar Proyecto</a>
    </section>

    <section id="caracteristicas" class="features">
        <div class="card">
            <h3>⚡ Rápido y Ligero</h3>
            <p>Construido con Python y Flask en un solo archivo para pruebas rápidas de servidor y contenedores.</p>
        </div>
        <div class="card">
            <h3>🔄 Listo para CI/CD</h3>
            <p>Ideal para validar pipelines automatizados, pruebas unitarias y despliegues en la nube.</p>
        </div>
        <div class="card">
            <h3>🌐 Puerto 5000</h3>
            <p>Escuchando en todas las interfaces (0.0.0.0:5000) para facilitar el acceso local o desde Docker.</p>
        </div>
    </section>

    <footer id="estado">
        Servidor activo ejecutándose con Flask • Puerto 5000
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)