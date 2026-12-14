from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return 'Welcome to T-Manager!'


@app.route('/tasks')
def tasks():
    return 'diddy tasks'


@app.route('/projects')
def projects():
    return 'projtest'


@app.route('/login')
def login():
    return 'logintest'