"""Materialize hash-pinned upstream registry files for the browser build."""

import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).resolve().parents[1]


def fetch(item):
    name, digest = item
    with urlopen(f"https://www.ff.bio/r/eva-{name}.json", timeout=30) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Review upstream eva-{name} before updating its hash")
    return json.loads(data)["files"]


if __name__ == "__main__":
    pins = json.loads((root / "tools/registry-lock.json").read_text())
    with urlopen("https://www.ff.bio/r/registry.json", timeout=30) as response:
        items = {item["name"].removeprefix("eva-") for item in json.load(response)["items"]}
    # eva-all is a collection and eva-post is the optional WebGPU renderer.
    changed = (items - {"all", "post"}) ^ pins.keys()
    if changed:
        raise ValueError(f"Review Evangelion registry coverage: {sorted(changed)}")
    with ThreadPoolExecutor(8) as pool:
        for files in pool.map(fetch, pins.items()):
            for entry in files:
                name = entry["target"].removeprefix("@components/evangelion/")
                path = root / "vendor" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                source = entry["content"]
                if name == "alert-flash.tsx":
                    # The upstream fullscreen portal searches document, which cannot see a shadow root.
                    for before, after in (
                        (
                            "contained?: boolean;",
                            "contained?: boolean; portalTarget?: () => Element | null;",
                        ),
                        ("contained = false,", "contained = false, portalTarget,"),
                        (
                            'document.querySelector(".eu-shell")',
                            'portalTarget?.() ?? document.querySelector(".eu-shell")',
                        ),
                    ):
                        if source.count(before) != 1:
                            raise ValueError("Review the alert-flash portal adapter")
                        source = source.replace(before, after)
                path.write_text(source)
