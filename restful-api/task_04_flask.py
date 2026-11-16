#!/usr/bin/python3
"""
This module implements a simple RESTful API using Flask with endpoints
for serving status, user lists, individual user details, and adding users.
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

users = {}


@app.route("/")
def home():
    """
    Root endpoint returning a welcome message.
    """
    return "Welcome to the Flask API!"


@app.route("/data")
def get_data():
    """
    Returns a JSON list of all usernames stored in memory.
    """
    return jsonify(list(users.keys()))


@app.route("/status")
def status():
    """
    Returns the operational status of the API.
    """
    return "OK"


@app.route("/users/<username>")
def get_user(username):
    """
    Returns the full user object for a given username, or 404 if not found.
    """
    user = users.get(username)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)


@app.route("/add_user", methods=["POST"])
def add_user():
    """
    Adds a new user from a JSON payload to the in-memory dictionary.
    """
    data = request.get_json(force=True, silent=True)
    if data is None or not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    username = data.get("username")
    if not username:
        return jsonify({"error": "Username is required"}), 400

    if username in users:
        return jsonify({"error": "Username already exists"}), 409

    users[username] = data
    return jsonify({
        "message": "User added",
        "user": data
    }), 201


if __name__ == "__main__":
    app.run()
