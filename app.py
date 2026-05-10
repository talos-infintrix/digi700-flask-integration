from flask import Flask, render_template, jsonify
from digi700_client import get_weight

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_weight')
def get_current_weight():
    current_weight = get_weight()
    return jsonify(weight=current_weight, unit="kg")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
