"""Include each bundled font's license alongside the font files."""

import json
from pathlib import Path
from shutil import copyfile

root = Path(__file__).resolve().parents[1]
for name in json.loads((root / "package.json").read_text())["devDependencies"]:
    if name.startswith(("@fontsource/", "@fontsource-variable/")):
        copyfile(
            root / "node_modules" / name / "LICENSE",
            root / "dist/fonts" / (name.split("/")[-1] + "-LICENSE.txt"),
        )
