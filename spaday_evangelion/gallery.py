"""A runnable Python gallery for the Evangelion registry."""

from spaday import SetField, element, lit
from spaday.backends.starlette import serve

from . import EvaSegmentedControl, package

items = [
    {"value": "primary", "label": "Primary", "body": "Primary circuit online."},
    {"value": "reserve", "label": "Reserve", "body": "Reserve circuit available."},
]
channels = [
    {"id": "a", "label": "Link A", "phase": 0},
    {"id": "b", "label": "Link B", "phase": 10},
]
chart = {
    "data": [{"t": str(i), "power": v} for i, v in enumerate([23, 32, 25, 46, 51])],
    "xKey": "t",
    "series": [{"key": "power", "label": "Power", "tone": "mint"}],
    "legend": True,
}
graph = {
    "nodes": [
        {
            "id": k,
            "type": "stack",
            "position": {"x": x, "y": 0},
            "name": k,
            "cells": [{"id": "port", "label": "Port"}],
        }
        for k, x in [("input", 0), ("output", 200)]
    ],
    "links": [{"id": "cable", "from": "input.port", "to": "output.port"}],
}
samples = {
    "accordion": {"items": items, "value": ["primary"]},
    "alert": {
        "label": "Reserve circuit",
        "body": "Inspection scheduled.",
        "variant": "warning",
    },
    "alert-dialog": {
        "label": "Disconnect",
        "heading": "Disconnect reserve?",
        "body": "This opens the reserve circuit.",
        "closeLabel": "Cancel",
    },
    "alert-flash": {
        "word": "Standby",
        "variant": "alert",
        "options": {"align": "center", "contained": True},
    },
    "area-chart": chart,
    "bar-chart": chart,
    "line-chart": chart,
    "hex-field": {"intensity": 65},
    "at-field-monitor": {"unitLabel": "Unit 04"},
    "badge": {"label": "Online", "variant": "blue"},
    "button": {"label": "Run check", "variant": "primary"},
    "card": {"label": "Signal", "number": "04", "heading": "Station"},
    "checkbox-group": {
        "label": "Active circuits",
        "items": items,
        "value": ["primary"],
    },
    "checkbox": {"label": "Reserve ready", "checked": True},
    "collapsible": {"label": "Inspection details", "body": "Continuity check passed."},
    "connectors": {"interactive": True},
    "countdown": {"mins": "04", "secs": "32", "centis": "18"},
    "dialog": {
        "label": "View settings",
        "heading": "Station settings",
        "body": "Reserve enabled",
    },
    "emergency-hex": {"word": "Alert", "size": 140},
    "emergency": {"label": "Emergency", "message": "Reserve offline", "sound": False},
    "emergency-trigger": {
        "label": "Test alarm",
        "emergency": {"message": "Alarm test", "sound": False},
    },
    "flow": {"graph": graph, "height": 300},
    "topo-map": {
        "surface": {"type": "custom", "seed": 4, "range": [0, 1200]},
        "header": {"title": "Terrain survey"},
        "height": 300,
        "resolution": 64,
        "elevationRuler": True,
    },
    "waveform": {"phase": 17, "paused": True, "height": 200},
    "input": {"label": "Operator", "value": "Maya"},
    "textarea": {"label": "Notes", "value": "Ready for next shift"},
    "progress": {"label": "Charge", "value": 67, "showValue": True},
    "meter": {"label": "Load", "value": 38, "showValue": True},
    "level-bars": {
        "columns": [
            {"key": "a", "label": "A", "value": 64},
            {"key": "b", "label": "B", "value": 42},
        ]
    },
    "popover": {
        "label": "Inspect",
        "heading": "Reserve",
        "body": "Available capacity 80%",
    },
    "radio": {"items": items, "value": "primary"},
    "segmented-control": {"items": items, "value": "primary"},
    "select": {"items": items, "label": "Circuit", "value": "primary"},
    "slider": {"label": "Gain", "value": 55, "min": 0, "max": 100},
    "switch": {"label": "Enable reserve", "checked": False},
    "stat-tile": {"label": "Latency", "value": "42", "unit": "ms"},
    "status-plate": {"label": "Ready", "tone": "neutral"},
    **{k: {"channels": channels, "paused": True} for k in ("phase-plot", "scope", "offset-strips", "sync-block")},
    "system-map": {
        "nodes": [{"id": "a", "label": "Input"}, {"id": "b", "label": "Output"}],
        "links": [{"from": "a", "to": "b"}],
    },
    "tabs": {"items": items, "value": "primary"},
    "table": {
        "columns": ["Circuit", "Status"],
        "rows": [{"Circuit": "Reserve", "Status": "Online"}],
    },
    "toast": {"label": "Saved", "variant": "mint"},
    "toggle-group": {"items": items, "multiple": True, "value": ["primary"]},
    "tooltip": {"label": "Gain", "body": "Input amplification"},
}


def preview(cls):
    slug = cls.tag.removeprefix("eva-")
    component = cls(**samples[slug]).bind("theme", "theme")
    children = []
    if slug == "emergency":
        children.append(element("button", "Raise emergency").on("click", SetField("alarm", lit(True))))
        component.bind("open", "alarm", mode="two-way", event="eva-change")
    elif slug == "tabs":
        component.child_in("reserve", element("p", "Reserve circuit available."))
    elif slug == "button":
        component.on("click", SetField("status", lit("Check complete")))
        children.append(element("output").bind("textContent", "status"))
    return element(
        "section",
        element("h2", "Logic Flow" if slug == "flow" else slug.replace("-", " ").title()),
        *children,
        component,
        id=slug,
    )


page = element(
    "main",
    element("h1", "Evangelion UI"),
    EvaSegmentedControl(
        items=[{"value": theme, "label": theme.upper()} for theme in ("original", "modern", "mono")],
        options={"aria-label": "Theme", "className": "eu-theme-seg"},
    )
    .bind("value", "theme", mode="two-way", event="eva-change")
    .bind("theme", "theme"),
    *(preview(cls) for cls in package.components),
)
initial_store = {"theme": "original", "alarm": False, "status": ""}
url_fields = {"theme": "theme"}
styles = """body{background:#0b0a09;color:#f6eee2;font:16px system-ui}main{max-width:60rem;margin:auto;padding:1rem}
section{margin:2rem 0}h2{font-size:1.15rem}eva-alert-flash{display:block;height:10rem}eva-alert-flash::part(shell){height:100%}"""
title = "Evangelion UI"
app = serve(page, packages=[package], store=initial_store, title=title, styles=[styles], url=url_fields)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8120)
