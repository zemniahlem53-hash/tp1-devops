import os

import redis
from flask import Flask, jsonify

from app import addition

api = Flask(__name__)
cache = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379)


@api.get("/health")
def health():
    return jsonify(status="ok")


@api.get("/add/<int:a>/<int:b>")
def add(a, b):
    count = cache.incr("calculs")
    return jsonify(result=addition(a, b), calculs=count)
