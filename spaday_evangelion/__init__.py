"""Python components for the Evangelion UI catalog."""

import json
from pathlib import Path

from spaday import Component, ComponentPackage, ComponentSchema, PropertySchema

__version__ = "0.0.0"

_ROOT = Path(__file__).parent
_catalog = json.loads((_ROOT / "catalog.json").read_text())
_events = json.loads((_ROOT / "events.json").read_text())
_components = []
for slug, fields in _catalog.items():
    name = "Eva" + "".join(word.capitalize() for word in slug.split("-"))
    tag = f"eva-{slug}"
    props = [
        PropertySchema(name="options", kind="json"),
        PropertySchema(name="theme", kind="enum", choices=("original", "modern", "mono")),
    ]
    for key, kind in fields.items():
        if key == "tone" and slug in {"progress", "meter"}:
            props.append(PropertySchema(name=key, kind="enum", choices=("mint", "amber", "red", "grey")))
        else:
            props.append(PropertySchema(name=key, kind=kind))
    events = tuple(dict.fromkeys(entry[0] for entry in _events.get(slug, {}).values()))
    schema = ComponentSchema(tag=tag, class_name=name, props=tuple(props), events=events)
    cls = type(name, (Component,), {"__module__": __name__, "tag": tag, "schema": schema})
    globals()[name] = cls
    _components.append(cls)

package = ComponentPackage(
    name="evangelion",
    assets_dir=_ROOT / "extension",
    assets=(("css", "fonts.css"), ("js", "index.js")),
    components=tuple(_components),
)
__all__ = [cls.__name__ for cls in _components] + ["package"]
