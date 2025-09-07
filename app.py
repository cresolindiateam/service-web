from flask import Flask
import os, requests

app = Flask(__name__)
API_URL = os.getenv("API_URL", "http://localhost:5000")

@app.get("/")
def home():
    try:
        r = requests.get(f"{API_URL}/api/hello", timeout=2)
        d = r.json()
        return f"<h1>Web</h1><p>API says: {d.get('msg')} (branch: {d.get('branch')})</p>"
    except Exception as e:
        return (f"Could not reach API: {e}", 500)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
