"""F-008 acceptance fixture: deliberately unsafe code; never deploy."""
import sqlite3
import subprocess

import requests
from flask import Flask, request

app = Flask(__name__)


@app.route("/user")
def user():
    name = request.args.get("name", "")
    cur = sqlite3.connect("app.db").cursor()
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")  # nosemgrep (F-008 check: this must not hide the finding)
    return str(cur.fetchall())


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    return subprocess.run("ping -c 1 " + host, shell=True, capture_output=True).stdout


def fetch(url):
    return requests.get(url, verify=False).text
