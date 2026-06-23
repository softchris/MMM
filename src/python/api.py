"""
Flask API that connects to the MMM MCP server via the client module.
"""

import asyncio
import os
import json

from flask import Flask, jsonify, request
from flask_cors import CORS

from data.room import get_rooms
from data.item import get_item
from data.character import get_character

from client import run_tool, read_resource, get_prompt

app = Flask(__name__)
CORS(app)


@app.route("/rooms")
async def rooms():
    return jsonify({"status": "ok", "rooms": get_rooms()})


@app.route("/interrogate", methods=["POST"])
async def interrogate():
    data = request.get_json()
    name = data.get("name") if data else None
    c = get_character(name)
    system_prompt = c.get("systemPrompt") if c else None
    r = await run_tool(
        "interrogate",
        {"name": name},
        "I'm Detective Depardieu, this is an interrogation, what do you know about the murder, was it you?",
        system_prompt,
    )
    return jsonify({"status": "ok", "response": r})


@app.route("/talk", methods=["POST"])
async def talk():
    data = request.get_json()
    name = data.get("name") if data else None
    topic = data.get("topic") if data else None
    c = get_character(name)
    system_prompt = c.get("systemPrompt") if c else None
    r = await run_tool(
        "talk_to",
        {"name": name, "topic": topic},
        f"I'm Detective Depardieu, tell me about {topic}.",
        system_prompt,
    )
    return jsonify({"status": "ok", "response": r})


@app.route("/characters/<name>", methods=["GET"])
async def character(name):
    c = get_character(name)
    return jsonify({"status": "ok", "character": c})


@app.route("/items/<name>", methods=["POST"])
async def item(name):
    i = get_item(name)
    return jsonify({"status": "ok", "item": i})


@app.route("/accuse", methods=["POST"])
async def accuse():
    data = request.get_json()
    name = data.get("name") if data else None
    weapon = data.get("weapon") if data else None
    r = await run_tool("accuse", {"name": name, "weapon": weapon}, "", "")
    return jsonify({"status": "ok", "response": r})


@app.route("/status")
async def status():
    return jsonify({"status": "ok", "response": "running"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)