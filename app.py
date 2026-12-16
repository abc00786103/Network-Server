from datetime import datetime, timezone
from flask import Flask, request, render_template

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 4096

@app.get('/')
def home():
    return render_template('index.html')

@app.get('/api/status')
def status():
    return {'status': 'online', 'method': request.method, 'utc': datetime.now(timezone.utc).isoformat()}

@app.post('/api/echo')
def echo():
    data = request.get_json(silent=True)
    message = data.get('message') if isinstance(data, dict) else None
    if not isinstance(message, str) or not 1 <= len(message.strip()) <= 200:
        return {'error': '請輸入 1 到 200 字'}, 400
    return {'method': request.method, 'message': message}

@app.errorhandler(404)
def missing(error):
    return {'error': '找不到此路徑', 'path': request.path}, 404

if __name__ == '__main__':
    app.run()
