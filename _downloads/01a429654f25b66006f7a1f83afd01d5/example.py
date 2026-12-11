from spaday import SetField, cond, element, field, lit
from spaday.backends.starlette import serve

from . import EvaButton, EvaProgress, EvaSwitch, package

page = element(
    "main",
    element("h1", "Auxiliary power"),
    EvaSwitch(label="Enable reserve").bind("checked", "reserve", mode="two-way", event="eva-change"),
    EvaProgress(label="Available capacity", showValue=True).compute("value", cond(field("reserve"), lit(80), lit(30))),
    EvaButton(label="Reset reserve", variant="primary").on("click", SetField("reserve", lit(False))),
)
initial_store = {"reserve": False}
url_fields = {}
styles = "body{background:#0b0a09;color:#f6eee2;font:16px system-ui}main{max-width:48rem;margin:2rem auto;padding:1rem}"
title = "Auxiliary power"
app = serve(page, packages=[package], store=initial_store, title=title, styles=[styles], url=url_fields)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8119)
