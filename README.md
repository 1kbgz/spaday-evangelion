# spaday-evangelion

[Evangelion UI](https://www.ff.bio/ui/evangelion) components for [spaday](https://github.com/1kbgz/spaday). Build a page in Python with controls, charts, and status displays in the Original, Modern, or Mono theme.

[![Build Status](https://github.com/1kbgz/spaday-evangelion/actions/workflows/build.yaml/badge.svg)](https://github.com/1kbgz/spaday-evangelion/actions/workflows/build.yaml)
[![License](https://img.shields.io/github/license/1kbgz/spaday-evangelion)](LICENSE)

[![Evangelion component gallery](https://raw.githubusercontent.com/1kbgz/spaday-evangelion/main/docs/img/preview.webp)](https://1kbgz.github.io/spaday-evangelion/lite/?example=gallery)

## Overview

The package wraps 47 components as Spaday elements. Select `packages=["evangelion"]` when serving a page. Bind a component to a store field to share its state with the rest of the page.

```python
from spaday_evangelion import EvaSwitch

reserve = EvaSwitch(label="Enable reserve").bind(
    "checked", "reserve", mode="two-way", event="eva-change"
)
```

See the [component guide](https://1kbgz.github.io/spaday-evangelion/docs/src/components.html) for slots, events, and themes. The upstream components are distributed under the [MIT License](https://www.ff.bio/ui/evangelion/docs/installation#license).

## Browser examples

- [Open the auxiliary power example](https://1kbgz.github.io/spaday-evangelion/lite/) ([Python source](spaday_evangelion/example.py)).
- [Open the complete component gallery](https://1kbgz.github.io/spaday-evangelion/lite/?example=gallery) ([Python source](spaday_evangelion/gallery.py)).

Both pages run the Python examples in your browser using Pyodide.

## Run examples locally

From a checkout, install the package and its browser assets with pnpm and Python:

```bash
make requirements-js
python -m pip install -e ".[examples]"
python -m spaday_evangelion.example
```

Open <http://127.0.0.1:8119>. Run `python -m spaday_evangelion.gallery` to serve the gallery at <http://127.0.0.1:8120>.

> [!NOTE]
> This library was generated using [copier](https://copier.readthedocs.io/en/stable/) from the [Base Python Project Template repository](https://github.com/python-project-templates/base).
