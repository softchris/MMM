import os
import json

rooms_path = os.path.join(os.path.dirname(__file__), '../../assets/rooms.json')

current_room = 0


def get_rooms():
    """Get all rooms."""
    try:
        with open(rooms_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        return {"error": f"Error getting rooms: {e}"}


ROOMS = get_rooms()


def move_room(delta: int):
    """Move the current room pointer by delta."""
    global current_room
    current_room += delta
    current_room = max(0, min(current_room, len(ROOMS) - 1))


def get_room(name: str):
    """Get a room by name."""
    try:
        with open(rooms_path, 'r') as f:
            rooms = json.load(f)
        for r in rooms:
            if r["name"].lower() == name.lower():
                return r
    except Exception as e:
        return {"error": f"Error getting room: {e}"}
    return {"error": "Room not found."}