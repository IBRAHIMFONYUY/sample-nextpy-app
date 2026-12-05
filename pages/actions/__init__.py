
"""Server actions for this NextPy app.

Server actions let client-side components call Python functions without
writing API routes.  Every function decorated with ``@server_action`` is
registered automatically when ``main.py`` runs
``from pages.actions import *``.  Call them from PSX components with::

    callServerAction("greet", {"name": "World"})

The result lands in the ``_server_result`` state variable (loading in
``_server_loading``, errors in ``_server_error``).
"""

import time

import nextpy as nx
from nextpy.server_actions import server_action, ServerActionError, ValidationError
from nextpy.websocket import manager as ws_manager

# In-memory demo stores — swap for nextpy.db models in a real app.
_notes = []
_task_log = []


@server_action()
def greet(name: str = "world"):
    """Simple action: returns a greeting."""
    name = (name or "").strip() or "world"
    return {"op": "greet", "message": f"Hello, {name}!"}


@server_action()
def add_note(content: str = ""):
    """Add a note to the in-memory store."""
    content = (content or "").strip()
    if not content:
        raise ValidationError("content", "Note cannot be empty")
    note = {"id": len(_notes) + 1, "content": content, "created_at": time.time()}
    _notes.append(note)
    return {"op": "add_note", "note": note}


@server_action()
def list_notes():
    """Return all stored notes."""
    return {"op": "list_notes", "notes": list(_notes)}


@server_action()
def clear_notes():
    """Delete all notes."""
    _notes.clear()
    return {"op": "clear_notes"}


@server_action()
async def broadcast_demo(message: str = "Hello from NextPy!"):
    """Publish an event to every client subscribed to the 'demo' channel.

    Pairs with ``pages/live.py`` — open two browser tabs to see
    real-time fan-out through the framework WebSocket endpoint.
    """
    await ws_manager.publish("demo", {
        "type": "DEMO_EVENT",
        "payload": {"message": message, "timestamp": time.time()},
    })
    return {"op": "broadcast", "published": True, "channel": "demo"}


def _background_work(item: str) -> str:
    """Runs on the background queue — never blocks the HTTP request."""
    time.sleep(1)
    result = f"processed:{item}"
    _task_log.append({"item": item, "result": result, "at": time.time()})
    return result


@server_action()
def run_background_demo(item: str = "demo"):
    """Enqueue work on the background task queue and return immediately."""
    from nextpy import enqueue
    enqueue(_background_work, item)
    return {"op": "bg", "queued": True, "item": item}


@server_action()
def get_task_log():
    """Return completed background-task results."""
    tasks = [f"{t['item']} -> {t['result']}" for t in _task_log]
    return {"op": "task_log", "tasks": tasks}


# Auth actions (register / login / logout / get_me) — cookie sessions.
try:
    from . import auth_actions  # noqa: F401,E402
except ImportError:
    pass  # Auth actions not available
