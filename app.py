from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/creations')
def creations():
    return render_template('creations.html')

@app.route('/captures')
def captures():
    return render_template('captures.html')
