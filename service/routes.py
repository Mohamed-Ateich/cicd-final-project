"""
Counter Service routes

A simple REST API that keeps named hit counters in memory.
"""
from flask import jsonify, abort
from service import app
from service.common import status

COUNTERS = {}


@app.route("/health")
def health():
    """Health check"""
    return jsonify(status="OK"), status.HTTP_200_OK


@app.route("/")
def index():
    """Root URL"""
    app.logger.info("Request for Base URL")
    return jsonify(
        name="Counter Service",
        version="1.0.0",
        url="/counters",
    ), status.HTTP_200_OK


@app.route("/counters", methods=["GET"])
def list_counters():
    """List all counters"""
    app.logger.info("Request to list all counters...")
    counters = [dict(name=name, counter=value) for name, value in COUNTERS.items()]
    return jsonify(counters), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["POST"])
def create_counter(name):
    """Create a counter"""
    app.logger.info("Request to create counter: %s...", name)
    if name in COUNTERS:
        abort(status.HTTP_409_CONFLICT, f"Counter {name} already exists")
    COUNTERS[name] = 0
    return jsonify(name=name, counter=0), status.HTTP_201_CREATED


@app.route("/counters/<name>", methods=["GET"])
def read_counter(name):
    """Read a counter"""
    app.logger.info("Request to read counter: %s...", name)
    if name not in COUNTERS:
        abort(status.HTTP_404_NOT_FOUND, f"Counter {name} does not exist")
    return jsonify(name=name, counter=COUNTERS[name]), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["PUT"])
def update_counter(name):
    """Increment a counter"""
    app.logger.info("Request to update counter: %s...", name)
    if name not in COUNTERS:
        abort(status.HTTP_404_NOT_FOUND, f"Counter {name} does not exist")
    COUNTERS[name] += 1
    return jsonify(name=name, counter=COUNTERS[name]), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["DELETE"])
def delete_counter(name):
    """Delete a counter"""
    app.logger.info("Request to delete counter: %s...", name)
    if name in COUNTERS:
        COUNTERS.pop(name)
    return "", status.HTTP_204_NO_CONTENT


def reset_counters():
    """Removes all counters (used by the tests)"""
    COUNTERS.clear()
