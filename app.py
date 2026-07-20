from flask import Flask, send_from_directory
app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/test.html')
def test():
    return send_from_directory('.', 'test.html')

@app.route('/test-images/<path:name>')
def test_images(name):
    return send_from_directory('test-images', name)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
