from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__, template_folder='.', static_folder='../static')

@app.context_processor
def atualizar_data():
    return { 'data_atual': datetime.now().year }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

if __name__ == '__main__':
    app.run(debug=True)