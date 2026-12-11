import { createElement, useState } from "react";
import { defineReactElement } from "@1kbgz/spaday-shadcn";
import { controls } from "./controls.jsx";
import catalog from "../../spaday_evangelion/catalog.json";
import events from "../../spaday_evangelion/events.json";
import { EvaThemeProvider } from "../vendor/theme";
import { EvaAlertFlash } from "../vendor/alert-flash";
import { EvaAreaChart } from "../vendor/area-chart";
import { EvaBarChart } from "../vendor/bar-chart";
import { EvaConnectors } from "../vendor/connectors";
import { EvaEmergencyHex } from "../vendor/emergency-hex";
import { EvaEmergency } from "../vendor/emergency";
import { EvaEmergencyTrigger } from "../vendor/emergency";
import { EvaFlow } from "../vendor/flow";
import { EvaHexField } from "../vendor/hex-field";
import { EvaAtFieldMonitor } from "../vendor/hex-field";
import { EvaLevelBars } from "../vendor/level-bars";
import { EvaLineChart } from "../vendor/line-chart";
import { EvaMeter } from "../vendor/meter";
import { EvaProgress } from "../vendor/progress";
import { EvaCountdownDigits } from "../vendor/seven-seg";
import { EvaOffsetStrips } from "../vendor/sync/offset-strips";
import { EvaPhasePlot } from "../vendor/sync/phase-plot";
import { EvaScope } from "../vendor/sync/scope";
import { EvaStatTile } from "../vendor/sync/stat-tile";
import { EvaStatusPlate } from "../vendor/sync/status-plate";
import { EvaSyncBlock } from "../vendor/sync/sync-block";
import { EvaSystemMap } from "../vendor/system-map";
import { EvaTopoMap } from "../vendor/topo-map";
import topoMapCss from "../vendor/styles/evangelion-topo-map.css" with { type: "text" };
import { EvaWaveform } from "../vendor/waveform";
import flowBaseCss from "@xyflow/react/dist/base.css" with { type: "text" };
import connectorsCss from "../vendor/styles/evangelion-connectors.css" with { type: "text" };
import baseCss from "../vendor/styles/evangelion.css" with { type: "text" };
import themesCss from "../vendor/styles/evangelion-themes.css" with { type: "text" };
import emergencyCss from "../vendor/styles/evangelion-emergency.css" with { type: "text" };
import flowCss from "../vendor/styles/evangelion-flow.css" with { type: "text" };
import systemMapCss from "../vendor/styles/evangelion-system-map.css" with { type: "text" };
import syncCss from "../vendor/styles/evangelion-sync.css" with { type: "text" };
import alertFlashCss from "../vendor/styles/evangelion-alert-flash.css" with { type: "text" };
import areaChartCss from "../vendor/styles/evangelion-area-chart.css" with { type: "text" };
import chartsCss from "../vendor/styles/evangelion-charts.css" with { type: "text" };
import hexFieldCss from "../vendor/styles/evangelion-hex-field.css" with { type: "text" };
import waveformCss from "../vendor/styles/evangelion-waveform.css" with { type: "text" };
import meterCss from "../vendor/styles/evangelion-meter.css" with { type: "text" };
const stylesheet = new CSSStyleSheet();
stylesheet.replaceSync(
  [
    flowBaseCss,
    baseCss,
    themesCss,
    emergencyCss,
    flowCss,
    systemMapCss,
    topoMapCss,
    syncCss,
    alertFlashCss,
    areaChartCss,
    chartsCss,
    hexFieldCss,
    connectorsCss,
    waveformCss,
    meterCss,
    `:host {
      display: block;
      --eva-telop: "Barlow Condensed";
      --eva-mincho: "Shippori Mincho B1";
      --eva-display: "League Gothic Variable";
      --eva-serif: "Newsreader";
      --eva-mono: "Share Tech Mono";
      --eva-wide: "Archivo Variable";
      --eva-type: "Courier Prime";
      --eva-geist: "Geist Variable";
      --eva-geist-mono: "Geist Mono Variable";
      font-family: var(--eva-telop), sans-serif;
    }
    .eu-shell { min-height:0; position:relative; padding:1rem; }`,
  ].join("\n"),
);
const components = {
  ...controls,
  "alert-flash": EvaAlertFlash,
  "area-chart": EvaAreaChart,
  "bar-chart": EvaBarChart,
  connectors: EvaConnectors,
  "emergency-hex": EvaEmergencyHex,
  emergency: EvaEmergency,
  "emergency-trigger": EvaEmergencyTrigger,
  flow: EvaFlow,
  "hex-field": EvaHexField,
  "at-field-monitor": EvaAtFieldMonitor,
  "level-bars": EvaLevelBars,
  "line-chart": EvaLineChart,
  meter: EvaMeter,
  progress: EvaProgress,
  countdown: EvaCountdownDigits,
  "offset-strips": EvaOffsetStrips,
  "phase-plot": EvaPhasePlot,
  scope: EvaScope,
  "stat-tile": EvaStatTile,
  "status-plate": EvaStatusPlate,
  "sync-block": EvaSyncBlock,
  "system-map": EvaSystemMap,
  waveform: EvaWaveform,
  "topo-map": EvaTopoMap,
};

// WebKit can extend a selection outside the shadow root while React Flow pans.
function preventFlowTextSelection(event) {
  const target = event.target;
  if (
    event.button !== 0 ||
    target.closest(
      "button, input, textarea, select, a[href], [contenteditable]",
    )
  )
    return;
  const focusTarget = target.closest("[tabindex]");
  if (focusTarget instanceof HTMLElement)
    focusTarget.focus({ preventScroll: true });
  event.preventDefault();
}

// The fullscreen alarm needs the themed portal container before its first render.
function Flash({ componentProps }) {
  const [target, setTarget] = useState(null);
  return (
    <>
      <div ref={setTarget} />
      {target && (
        <EvaAlertFlash {...componentProps} portalTarget={() => target} />
      )}
    </>
  );
}

// A bound prop can arrive after mount, e.g. when the first store snapshot arrives.
const required = {
  "area-chart": ["data", "series", "xKey"],
  "bar-chart": ["data", "series", "xKey"],
  "line-chart": ["data", "series", "xKey"],
  countdown: ["mins", "secs", "centis"],
  flow: ["graph"],
  "level-bars": ["columns"],
  "system-map": ["nodes"],
  "topo-map": ["surface"],
};

for (const [slug, fields] of Object.entries(catalog)) {
  const Component = components[slug];
  if (!Component) throw new Error(`Missing Evangelion component: ${slug}`);
  defineReactElement("eva-" + slug, {
    properties: ["options", "theme", ...Object.keys(fields)],
    render: ({ options, theme = "original", ...fields }, host) => {
      const props = { ...options, ...fields };
      if (required[slug]?.some((key) => props[key] == null)) return null;
      for (const [callback, [event, field]] of Object.entries(
        events[slug] ?? {},
      )) {
        props[callback] = (value) => {
          if (field)
            host[field] = callback === "onSelect" ? (value?.id ?? null) : value;
          host.dispatchEvent(
            new CustomEvent(event, {
              detail: field
                ? { [field]: host[field] }
                : value instanceof Error
                  ? value.message
                  : (value ?? null),
              bubbles: true,
              composed: true,
            }),
          );
        };
      }
      if (slug === "emergency-trigger") {
        props.children = props.label;
        delete props.label;
        props.className ??= "eu-btn";
      }
      return (
        <EvaThemeProvider value={theme}>
          <div
            onMouseDownCapture={
              slug === "flow" && props.interactive !== false
                ? preventFlowTextSelection
                : undefined
            }
            part="shell"
            className="eu-shell"
            data-theme={theme === "original" ? "amber" : theme}
            data-fui={theme === "original" ? undefined : ""}
            data-halation={theme === "mono" ? "off" : "on"}
          >
            {slug === "alert-flash" ? (
              <Flash componentProps={props} />
            ) : (
              createElement(Component, props)
            )}
          </div>
        </EvaThemeProvider>
      );
    },
    stylesheet,
  });
}
