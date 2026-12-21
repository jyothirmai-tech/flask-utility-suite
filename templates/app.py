
from flask import Flask,render_templates
app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<Center><big> Welcome to Flaskapp </big></center>"

if __name__ == '__main__':
    app.run(debug=True)
