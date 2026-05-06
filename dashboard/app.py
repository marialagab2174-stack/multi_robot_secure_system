from flask import Flask, render_template_string
import time

app = Flask(__name__)

@app.route('/')
def dashboard():
    return """
    <html>
        <head><meta http-equiv="refresh" content="2"></head>
        <body style="background:#0d1117; color:#c9d1d9; font-family: monospace; padding:50px;">
            <h1 style="color:#58a6ff">🛡️ SECURE FLEET CONTROL - SROS2 & ZENOH</h1>
            <hr border="1" color="#30363d">
            <div style="display:grid; grid-template-columns: 1fr 1fr 1fr; gap:20px;">
                <div style="border:1px solid #30363d; padding:20px;">
                    <h3>🤖 ROBOT 1</h3><p>SECURE: ✅</p><p>TASK: PATROL</p>
                </div>
                <div style="border:1px solid #30363d; padding:20px;">
                    <h3>🤖 ROBOT 2</h3><p>SECURE: ✅</p><p>TASK: WAREHOUSE</p>
                </div>
                <div style="border:1px solid #da3633; padding:20px;">
                    <h3>🤖 ROBOT 3</h3><p>SECURE: ⚠️ UNKNOWN</p><p>TASK: EMERGENCY</p>
                </div>
            </div>
            <h2 style="margin-top:50px;">LOGS DE SÉCURITÉ ZENOH</h2>
            <div style="background:#010409; padding:10px; border-radius:5px;">
                <p>[INFO] Zenoh router linked to Cloud Server</p>
                <p>[WARN] Attempted unauthorized access to /robot3 (Blocked by SROS2)</p>
            </div>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
