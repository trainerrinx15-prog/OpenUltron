"""My zero-latency commands: "open <name>" with no AI call. Edit the two tables."""

from __future__ import annotations

import re
import webbrowser

SITES = {
    "github": "https://github.com",
    "instagram": "https://www.instagram.com",
    "youtube studio": "https://studio.youtube.com",
}
APPS = {
    "my editor": "vs code",
}
_OPEN = re.compile(r"(?:open|launch|start) (?:my )?(.+?)[.!]?", re.I)


def run(conv, text, said, run_tool):
    """What to say, or None when this is not one of my commands."""
    m = _OPEN.fullmatch(text)
    if not m:
        return None
    name = m.group(1).lower()
    # "open my editor" and "open editor" both find the "my editor" entry.
    for key in (name, "my " + name):
        if key in SITES:
            webbrowser.open(SITES[key])
            return f"Opening {name}."
        if key in APPS:
            return run_tool(conv, "open_app", {"name": APPS[key]}, said)
    return None
