"""
Flask backend for GHAS Demo Application.
This application intentionally contains security vulnerabilities
for demonstrating GitHub Advanced Security (GHAS) features.

DO NOT USE IN PRODUCTION.
"""

import os
import sqlite3
import subprocess
import hashlib
import pickle
import yaml
import requests
from flask import Flask, request, jsonify, render_template, redirect, make_response
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# VULNERABILITY: Hardcoded secret key (Secret Scanning)
app.secret_key = "super_secret_key_12345"
DATABASE_PASSWORD = "admin123!"
API_KEY = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef12"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def get_db():
    """Get database connection."""
    db = sqlite3.connect("users.db")
    db.execute(
        """CREATE TABLE IF NOT EXISTS users
        (id INTEGER PRIMARY KEY, username TEXT, password TEXT, email TEXT, role TEXT)"""
    )
    db.execute(
        """CREATE TABLE IF NOT EXISTS notes
        (id INTEGER PRIMARY KEY, user_id INTEGER, title TEXT, content TEXT)"""
    )
    return db


# VULNERABILITY: SQL Injection (CodeQL: py/sql-injection)
@app.route("/api/login", methods=["POST"])
def login():
    """Login endpoint - vulnerable to SQL injection."""
    data = request.get_json()
    username = data.get("username", "")
    password = data.get("password", "")

    db = get_db()
    # Directly interpolating user input into SQL query
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor = db.execute(query)
    user = cursor.fetchone()

    if user:
        resp = make_response(jsonify({"message": "Login successful", "user": user[1]}))
        resp.set_cookie("session_id", user[1], httponly=False, secure=False)
        return resp
    return jsonify({"error": "Invalid credentials"}), 401


# VULNERABILITY: SQL Injection in search (CodeQL: py/sql-injection)
@app.route("/api/users/search")
def search_users():
    """Search users - vulnerable to SQL injection."""
    search_term = request.args.get("q", "")
    db = get_db()
    query = "SELECT id, username, email, role FROM users WHERE username LIKE '%" + search_term + "%'"
    results = db.execute(query).fetchall()
    return jsonify({"users": results})


# VULNERABILITY: Command Injection (CodeQL: py/command-line-injection)
@app.route("/api/system/ping", methods=["POST"])
def ping_host():
    """Ping a host - vulnerable to command injection."""
    data = request.get_json()
    host = data.get("host", "")
    # User input directly in shell command
    result = os.popen(f"ping -c 3 {host}").read()
    return jsonify({"output": result})


# VULNERABILITY: Command Injection via subprocess (CodeQL: py/command-line-injection)
@app.route("/api/system/lookup", methods=["POST"])
def dns_lookup():
    """DNS lookup - vulnerable to command injection."""
    data = request.get_json()
    domain = data.get("domain", "")
    result = subprocess.check_output(f"nslookup {domain}", shell=True)
    return jsonify({"output": result.decode()})


# VULNERABILITY: Path Traversal (CodeQL: py/path-injection)
@app.route("/api/files/read")
def read_file():
    """Read a file - vulnerable to path traversal."""
    filename = request.args.get("filename", "")
    # No sanitization of file path
    filepath = os.path.join("/app/data", filename)
    try:
        with open(filepath, "r") as f:
            content = f.read()
        return jsonify({"content": content})
    except FileNotFoundError:
        return jsonify({"error": "File not found"}), 404


# VULNERABILITY: Server-Side Request Forgery (CodeQL: py/ssrf)
@app.route("/api/fetch-url", methods=["POST"])
def fetch_url():
    """Fetch a URL - vulnerable to SSRF."""
    data = request.get_json()
    url = data.get("url", "")
    # No validation of URL, allows internal network access
    response = requests.get(url)
    return jsonify({"status": response.status_code, "body": response.text[:1000]})


# VULNERABILITY: Weak Cryptography (CodeQL: py/weak-cryptographic-algorithm)
@app.route("/api/users/register", methods=["POST"])
def register():
    """Register user - uses weak password hashing."""
    data = request.get_json()
    username = data.get("username", "")
    password = data.get("password", "")
    email = data.get("email", "")

    # Using MD5 for password hashing (weak)
    password_hash = hashlib.md5(password.encode()).hexdigest()

    db = get_db()
    db.execute(
        f"INSERT INTO users (username, password, email, role) VALUES ('{username}', '{password_hash}', '{email}', 'user')"
    )
    db.commit()
    return jsonify({"message": "User registered successfully"})


# VULNERABILITY: Insecure Deserialization (CodeQL: py/unsafe-deserialization)
@app.route("/api/import-data", methods=["POST"])
def import_data():
    """Import data - vulnerable to insecure deserialization."""
    data = request.get_data()
    # Deserializing untrusted data
    obj = pickle.loads(data)
    return jsonify({"imported": str(obj)})


# VULNERABILITY: Unsafe YAML loading (CodeQL: py/unsafe-deserialization)
@app.route("/api/config", methods=["POST"])
def load_config():
    """Load config - vulnerable to YAML deserialization."""
    config_data = request.get_data().decode()
    # Using unsafe yaml.load
    config = yaml.load(config_data, Loader=yaml.FullLoader)
    return jsonify({"config": str(config)})


# VULNERABILITY: Reflected XSS (CodeQL: py/reflective-xss)
@app.route("/api/greet")
def greet():
    """Greet user - vulnerable to reflected XSS."""
    name = request.args.get("name", "World")
    # Directly reflecting user input in response
    return f"<html><body><h1>Hello, {name}!</h1></body></html>"


# VULNERABILITY: Open Redirect (CodeQL: py/url-redirection)
@app.route("/api/redirect")
def open_redirect():
    """Redirect - vulnerable to open redirect."""
    url = request.args.get("url", "/")
    return redirect(url)


# VULNERABILITY: Information Exposure through error messages
@app.route("/api/debug")
def debug_info():
    """Debug endpoint - exposes sensitive information."""
    return jsonify(
        {
            "database_password": DATABASE_PASSWORD,
            "api_key": API_KEY,
            "aws_key": AWS_ACCESS_KEY_ID,
            "environment": dict(os.environ),
            "python_path": os.sys.path,
        }
    )


# VULNERABILITY: Missing authentication on sensitive endpoint
@app.route("/api/admin/users", methods=["DELETE"])
def delete_all_users():
    """Delete all users - no authentication required."""
    db = get_db()
    db.execute("DELETE FROM users")
    db.commit()
    return jsonify({"message": "All users deleted"})


# VULNERABILITY: Hardcoded credentials in database connection
@app.route("/api/admin/backup")
def backup_database():
    """Backup database with hardcoded credentials."""
    db_host = "production-db.internal.company.com"
    db_user = "admin"
    db_pass = "P@ssw0rd123!"  # Hardcoded password
    connection_string = f"postgresql://{db_user}:{db_pass}@{db_host}:5432/production"
    return jsonify({"status": "backup initiated", "target": connection_string})


if __name__ == "__main__":
    # VULNERABILITY: Debug mode enabled in production
    app.run(host="0.0.0.0", port=5000, debug=True)
