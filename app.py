
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data', methods=['GET'])
def get_data():
    # Exemplo de comunicação: retorna dados JSON
    data = {
        'message': 'Olá do Backend Python!',
        'items': ['Item 1', 'Item 2', 'Item 3']
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
