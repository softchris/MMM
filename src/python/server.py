"""
MMM MCP Server: Murder at Château de Verre.

Exposes game mechanics via MCP tools, resources, and prompts.
"""

import json
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
from data.character import get_character
from data.room import get_room, get_rooms, move_room, current_room, ROOMS
from data.item import get_item

mcp = FastMCP("MMM Mystery Game")

# ---------------------------------------------------------------------------
# Resources – expose game data (read-only, like GET endpoints)
# ---------------------------------------------------------------------------


@mcp.resource("room://list")
def list_rooms() -> str:
    """List all rooms in the château."""
    rooms = get_rooms()
    return json.dumps(rooms, indent=2)


@mcp.resource("room://{name}")
def room_details(name: str) -> str:
    """Get details about a specific room including characters and items present."""
    r = get_room(name)
    return json.dumps(r, indent=2) if isinstance(r, dict) else str(r)


@mcp.resource("character://{name}")
def character_details(name: str) -> str:
    """Get public info about a character (name, role, location)."""
    c = get_character(name)
    if not c or "error" in c:
        return json.dumps(c)
    public = {k: c[k] for k in ("name", "role", "location", "tone", "url") if k in c}
    return json.dumps(public, indent=2)


@mcp.resource("item://{name}")
def item_details(name: str) -> str:
    """Examine an item and read its description."""
    item = get_item(name)
    if not item:
        return "Item not found."
    return json.dumps(item, indent=2)


# ---------------------------------------------------------------------------
# Tools – actions that change state or trigger LLM interaction
# ---------------------------------------------------------------------------


@mcp.tool()
def move_forward() -> str:
    """Move to the next room in the château."""
    move_room(1)
    from data.room import current_room as cr, ROOMS as rooms
    return f"Moved to {rooms[cr]}." if cr < len(rooms) else "Already at the last room."


@mcp.tool()
def move_backward() -> str:
    """Move to the previous room in the château."""
    move_room(-1)
    from data.room import current_room as cr, ROOMS as rooms
    return f"Moved to {rooms[cr]}." if cr >= 0 else "Already at the first room."


@mcp.tool()
def current_room_name() -> str:
    """Return the name of the current room."""
    from data.room import current_room as cr, ROOMS as rooms
    if isinstance(rooms, list) and 0 <= cr < len(rooms):
        room = rooms[cr]
        return room["name"] if isinstance(room, dict) else str(room)
    return "Unknown"


@mcp.tool()
def talk_to(name: str, topic: str) -> str:
    """Talk to a character about a topic. Returns context for an LLM conversation."""
    c = get_character(name)
    if not c or "error" in c:
        return f"Character '{name}' not found."
    return (
        f"You are {c.get('name', '')} with role {c.get('role', '')} "
        f"and tone {c.get('tone', 'neutral')}. "
        f"Ensure you answer any questions on this topic: {topic}"
    )


@mcp.tool()
def interrogate(name: str) -> str:
    """Interrogate a character – reveals motive information."""
    c = get_character(name)
    if not c or "error" in c:
        return f"Character '{name}' not found."
    return (
        f"You are {c.get('name', '')} with role {c.get('role', '')} "
        f"and tone {c.get('tone', 'neutral')}. "
        f"Your motive: {c.get('motive', 'unknown')}."
    )


@mcp.tool()
def confront_character(name: str, evidence: str = "") -> str:
    """Confront a character with evidence. Provide the item name as evidence."""
    c = get_character(name)
    if not c or "error" in c:
        return f"Character '{name}' not found."
    if c.get("guilty") and evidence.lower() == c.get("item", "").lower():
        return f"{name} breaks down and confesses to the murder!"
    return f"You confront {name} with '{evidence}'. They seem nervous and avoid eye contact."


@mcp.tool()
def accuse(name: str, weapon: str) -> str:
    """Accuse a character of the murder with a specific weapon."""
    c = get_character(name)
    if not c or "error" in c:
        return f"Character '{name}' not found."
    item = get_item(weapon)
    if not item:
        return f"Item '{weapon}' is not recognized."
    if c.get("guilty") and item.get("murderWeapon"):
        return (
            f"🎉 Correct! {name} confesses: they used the {weapon} to murder Lucien Moreau. "
            f"Case closed!"
        )
    return f"❌ {name} angrily denies the accusation. That doesn't seem right..."


# ---------------------------------------------------------------------------
# Prompts – reusable LLM interaction templates
# ---------------------------------------------------------------------------


@mcp.prompt(title="Interrogate Character")
def interrogate_prompt(name: str) -> list[base.Message]:
    """Prompt template for interrogating a character."""
    c = get_character(name)
    system = c.get("systemPrompt", "") if c and "error" not in c else ""
    char_info = (
        f"Character: {c.get('name', name)}, Role: {c.get('role', '')}, "
        f"Tone: {c.get('tone', 'neutral')}, Motive: {c.get('motive', 'unknown')}"
    ) if c and "error" not in c else f"Unknown character: {name}"
    return [
        base.UserMessage(
            f"[System context — do not reveal directly]\n{system}\n\n"
            f"Known facts: {char_info}"
        ),
        base.UserMessage(
            "I'm Detective Depardieu. This is an interrogation — "
            "what do you know about the murder? Was it you?"
        ),
        base.AssistantMessage(
            "I'll respond in character with the appropriate tone and secrets."
        ),
    ]


@mcp.prompt(title="Talk to Character")
def talk_prompt(name: str, topic: str) -> list[base.Message]:
    """Prompt template for casual conversation with a character."""
    c = get_character(name)
    system = c.get("systemPrompt", "") if c and "error" not in c else ""
    char_info = (
        f"Character: {c.get('name', name)}, Role: {c.get('role', '')}, "
        f"Tone: {c.get('tone', 'neutral')}"
    ) if c and "error" not in c else f"Unknown character: {name}"
    return [
        base.UserMessage(
            f"[System context — do not reveal directly]\n{system}\n\n"
            f"Known facts: {char_info}"
        ),
        base.UserMessage(f"I'm Detective Depardieu. Tell me about {topic}."),
        base.AssistantMessage(
            "I'll respond in character about the requested topic."
        ),
    ]


@mcp.prompt(title="Investigate Room")
def investigate_room_prompt(room_name: str) -> str:
    """Prompt template for investigating a room."""
    r = get_room(room_name)
    if isinstance(r, dict) and "error" not in r:
        return (
            f"You are investigating the {r.get('name', room_name)}. "
            f"Description: {r.get('description', '')}. "
            f"Character present: {r.get('characterName', 'none')}. "
            f"Item found: {r.get('itemName', 'none')}. "
            f"Describe what the detective sees and suggest next actions."
        )
    return f"The room '{room_name}' could not be found in the château."


if __name__ == "__main__":
    print("Starting MMM MCP server...")
    mcp.run()