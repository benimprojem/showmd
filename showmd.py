import sys
import os
import threading
import time
import webbrowser
import requests
from flask import Flask, render_template_string, request, abort, jsonify
import markdown

# Konsol loglarını kapat
import logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__)
TARGET_DIR = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
EXPORT_DIR = os.path.join(TARGET_DIR, "html_exports")
GITHUB_CSS_URL = "https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.2.0/github-markdown.min.css"
PORT = 5000

# --- HTML TEMPLATES ---

LIST_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>MD Viewer</title>
    <link rel="stylesheet" href="{{ css_url }}">
    <style>
        body { background-color: #0d1117; color: #c9d1d9; font-family: -apple-system,sans-serif; padding: 50px; }
        .container { max-width: 800px; margin: 0 auto; }
        li { border-bottom: 1px solid #30363d; padding: 12px 0; display: flex; justify-content: space-between; }
        a { color: #58a6ff; text-decoration: none; font-size: 18px; }
        .mtime { color: #484f58; font-size: 0.85em; }
        .export-info { margin-top: 20px; padding: 10px; background: #161b22; border-radius: 6px; color: #8b949e; font-size: 0.9em; }
    </style>
</head>
<body>
    <div class="container">
        <h1>📑 Markdown Dosyaları</h1>
        <ul>
            {% for file in files %}
            <li>
                <a href="/view?file={{ file }}">📄 {{ file }}</a>
                <span class="mtime">{{ mtimes[file] }}</span>
            </li>
            {% endfor %}
        </ul>
        <div class="export-info">💡 Terminale <b>e</b> yazarak tümünü HTML'e çevirebilirsiniz.</div>
    </div>
</body>
</html>
"""

VIEW_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <link rel="stylesheet" href="{{ css_url }}">
    <style>
        .markdown-body { box-sizing: border-box; min-width: 200px; max-width: 1012px; margin: 0 auto; padding: 45px; }
        body { background-color: #0d1117; }
        .nav-bar { position: fixed; top: 20px; left: 20px; display: flex; gap: 10px; z-index: 100; }
        .btn { background: #21262d; color: #c9d1d9; padding: 8px 15px; border: 1px solid #30363d; border-radius: 6px; text-decoration: none; font-size: 13px; cursor: pointer; }
        .btn:hover { background: #30363d; }
    </style>
    <title>{{ filename }}</title>
</head>
<body class="markdown-body">
    <div class="nav-bar">
        <a href="/" class="btn">← Liste</a>
        <a href="/export_single?file={{ filename }}" class="btn" style="color: #3fb950;">💾 HTML Kaydet</a>
    </div>
    <div id="content">{{ content | safe }}</div>
    <script>
        let lastMtime = {{ mtime }};
        setInterval(async () => {
            try {
                const res = await fetch(`/mtime?file={{ filename }}`);
                const data = await res.json();
                if (data.mtime > lastMtime) window.location.reload();
            } catch (e) {}
        }, 1000);
    </script>
</body>
</html>
"""

# --- EXPORT LOGIC ---

def save_as_html(filename):
    """Verilen md dosyasını statik HTML olarak kaydeder."""
    if not os.path.exists(EXPORT_DIR):
        os.makedirs(EXPORT_DIR)
    
    path = os.path.join(TARGET_DIR, filename)
    with open(path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    html_body = markdown.markdown(md_content, extensions=['extra', 'codehilite', 'toc', 'nl2br'])
    
    # CSS'i çekip içine gömelim (offline çalışabilmesi için)
    try:
        css_content = requests.get(GITHUB_CSS_URL).text
    except:
        css_content = ""

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css_content}</style>
    <style>.markdown-body {{ box-sizing: border-box; max-width: 1012px; margin: 0 auto; padding: 45px; }}</style>
    </head><body class="markdown-body">{html_body}</body></html>"""
    
    output_path = os.path.join(EXPORT_DIR, filename.replace('.md', '.html'))
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    return output_path

# --- ROUTES ---

@app.route('/')
def list_files():
    all_files = sorted([f for f in os.listdir(TARGET_DIR) if f.endswith('.md')])
    mtimes = {f: time.strftime('%H:%M:%S', time.localtime(os.path.getmtime(os.path.join(TARGET_DIR, f)))) for f in all_files}
    return render_template_string(LIST_TEMPLATE, files=all_files, mtimes=mtimes, css_url=GITHUB_CSS_URL)

@app.route('/view')
def view_file():
    filename = request.args.get('file')
    path = os.path.join(TARGET_DIR, filename)
    mtime = os.path.getmtime(path)
    with open(path, 'r', encoding='utf-8') as f:
        html = markdown.markdown(f.read(), extensions=['extra', 'codehilite', 'toc', 'nl2br'])
    return render_template_string(VIEW_TEMPLATE, content=html, css_url=GITHUB_CSS_URL, filename=filename, mtime=mtime)

@app.route('/export_single')
def export_single():
    filename = request.args.get('file')
    out = save_as_html(filename)
    return f"<h3>Başarıyla dışa aktarıldı:</h3> <p>{out}</p> <a href='/view?file={filename}'>Geri Dön</a>"

@app.route('/mtime')
def get_mtime():
    filename = request.args.get('file')
    path = os.path.join(TARGET_DIR, filename)
    return jsonify(mtime=os.path.getmtime(path) if os.path.exists(path) else 0)

# --- MAIN ---

if __name__ == "__main__":
    threading.Thread(target=lambda: app.run(port=PORT, debug=False, use_reloader=False), daemon=True).start()
    threading.Thread(target=lambda: (time.sleep(1), webbrowser.open(f"http://127.0.0.1:{PORT}")), daemon=True).start()

    print("\n🚀 SHOWMD SİSTEMİ ÇALIŞIYOR")
    print("----------------------------------------")
    print(" n <ad> : Yeni Dosya")
    print(" e      : Tümünü HTML'e Aktar")
    print(" q      : Çıkış")
    print("----------------------------------------\n")

    while True:
        inp = input("Komut > ").strip().split(' ', 1)
        cmd = inp[0].lower()
        if cmd == 'q': os._exit(0)
        elif cmd == 'e':
            files = [f for f in os.listdir(TARGET_DIR) if f.endswith('.md')]
            for f in files: save_as_html(f)
            print(f"✅ {len(files)} dosya '{EXPORT_DIR}' klasörüne aktarıldı.")
        elif cmd == 'n' and len(inp) > 1:
            name = inp[1] if inp[1].endswith('.md') else inp[1] + ".md"
            with open(os.path.join(TARGET_DIR, name), 'w', encoding='utf-8') as f: f.write(f"# {inp[1]}")
            print(f"✅ Oluşturuldu: {name}")