# Using Evangelion components

The package exports 47 Python classes covering Evangelion UI's 42 component pages, its Sync Block, and separate controls for Textarea, Checkbox Group, AT Field Monitor, and Emergency Trigger. The gallery renders each class and includes working controls, charts, and alarms.

## Logic Flow

Use `EvaFlow(graph=...)` to render a Logic Flow diagram. The `graph` contains nodes and links between their ports. The component gallery includes a two-node example under **Logic Flow**.

## Topographic map

Use `EvaTopoMap(surface=...)` for a WebGL2 terrain view. The gallery uses seeded procedural terrain so it can render without elevation tile requests. Pass a grid of elevation values for measured data. Bind `view` with the `eva-view-change` event to track camera changes, or `selectedMarkerId` with `eva-select` to track the selected marker.

## Bind a property

Select the package with `packages=["evangelion"]`. Each component publishes its properties and events through its Spaday schema. This switch writes its checked state to the store when the user changes it.

```python
from spaday_evangelion import EvaSwitch

switch = EvaSwitch(label="Enable reserve").bind(
    "checked", "reserve", mode="two-way", event="eva-change"
)
```

## Compose components

Use the item value as a slot name in Tabs and Accordion. Button, Badge, Card, Collapsible, and Dialog accept children in the default slot.

```python
from spaday_evangelion import EvaTabs

tabs = EvaTabs(
    value="status",
    items=[
        {"value": "status", "label": "Status", "body": "Online"},
        {"value": "settings", "label": "Settings"},
    ],
).child_in("settings", switch)
```

## Select a theme

Set `theme="original"`, `theme="modern"`, or `theme="mono"` on a component. Bind several components to the same store field to switch them together. Fonts are served with the package. The optional upstream WebGPU post-processing layer is separate from the catalog.

Use `options` for additional JSON-compatible React properties. Direct component properties take precedence. Function props such as chart formatters require a browser-side adapter.
