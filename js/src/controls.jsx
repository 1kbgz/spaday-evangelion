import {
  Accordion,
  AccordionHeader,
  AccordionItem,
  AccordionPanel,
  AccordionTrigger,
} from "@ui-sdk/react/accordion";
import * as AlertDialog from "@ui-sdk/react/alert-dialog";
import * as Dialog from "@ui-sdk/react/dialog";
import { Button } from "@ui-sdk/react/button";
import {
  Checkbox,
  CheckboxGroup,
  CheckboxIndicator,
} from "@ui-sdk/react/checkbox";
import {
  Collapsible,
  CollapsiblePanel,
  CollapsibleTrigger,
} from "@ui-sdk/react/collapsible";
import { Input, InputGroup, InputClear } from "@ui-sdk/react/input";
import { Textarea } from "@ui-sdk/react/textarea";
import {
  Popover,
  PopoverTrigger,
  PopoverContent,
  PopoverTitle,
} from "@ui-sdk/react/popover";
import { RadioGroup, Radio, RadioIndicator } from "@ui-sdk/react/radio";
import {
  SegmentedControl,
  SegmentedControlItem,
} from "@ui-sdk/react/segmented-control";
import {
  Select,
  SelectTrigger,
  SelectValue,
  SelectContent,
  SelectList,
  SelectItem,
  SelectItemText,
} from "@ui-sdk/react/select";
import {
  Slider,
  SliderControl,
  SliderTrack,
  SliderIndicator,
  SliderThumb,
} from "@ui-sdk/react/slider";
import { Switch, SwitchThumb } from "@ui-sdk/react/switch";
import { Tabs, TabsList, TabsTab, TabsPanel } from "@ui-sdk/react/tabs";
import { ToggleGroup, Toggle } from "@ui-sdk/react/toggle";
import { Tooltip, TooltipTrigger, TooltipContent } from "@ui-sdk/react/tooltip";

function dialog(parts, prefix) {
  const [Root, Trigger, Backdrop, Content, Title, Description, Close] = [
    "",
    "Trigger",
    "Backdrop",
    "Content",
    "Title",
    "Description",
    "Close",
  ].map((suffix) => parts[prefix + suffix]);
  return ({ label, heading, body, closeLabel = "Close", ...props }) => (
    <Root {...props}>
      <Trigger className="eu-btn">{label}</Trigger>
      <Backdrop className="eu-dialog-backdrop" />
      <Content
        className="eu-dialog"
        data-variant={prefix === "AlertDialog" ? "emergency" : undefined}
      >
        <Title className="eu-dialog-title">{heading}</Title>
        <Description>{body}</Description>
        <slot />
        <Close className="eu-btn">{closeLabel}</Close>
      </Content>
    </Root>
  );
}

function LabeledCheckbox({ label, ...p }) {
  return (
    <label className="eu-check-row">
      <Checkbox {...p} aria-label={label} className="eu-check-box">
        <CheckboxIndicator className="eu-check-ind">■</CheckboxIndicator>
      </Checkbox>
      <span className="eu-check-label">{label}</span>
    </label>
  );
}

export const controls = {
  accordion: ({ items = [], ...p }) => (
    <Accordion {...p} className="eu-accordion">
      {items.map((i) => (
        <AccordionItem key={i.value} value={i.value} className="eu-acc-item">
          <AccordionHeader className="eu-acc-header">
            <AccordionTrigger className="eu-acc-trigger">
              {i.label}
            </AccordionTrigger>
          </AccordionHeader>
          <AccordionPanel className="eu-acc-panel">
            <slot name={i.value}>{i.body}</slot>
          </AccordionPanel>
        </AccordionItem>
      ))}
    </Accordion>
  ),
  alert: ({ label, body, jp, variant }) => (
    <div role="alert" className="eu-alert" data-variant={variant}>
      <div className="eu-alert-rail" aria-hidden />
      <div className="eu-alert-body">
        <div className="eu-alert-head">
          <span className="eu-alert-jp">{jp}</span>
          <span className="eu-alert-title">{label}</span>
        </div>
        <p className="eu-alert-desc">{body}</p>
      </div>
    </div>
  ),
  "alert-dialog": dialog(AlertDialog, "AlertDialog"),
  badge: ({ label, variant }) => (
    <span className="eu-badge" data-variant={variant}>
      <slot>{label}</slot>
    </span>
  ),
  button: ({ label, variant, ...p }) => (
    <Button {...p} className="eu-btn" data-variant={variant}>
      <slot>{label}</slot>
    </Button>
  ),
  card: ({ label, number, heading }) => (
    <article className="eu-monolith-card">
      <div className="eu-mono-top">{heading}</div>
      <div className="eu-mono-num">{number}</div>
      <div className="eu-mono-label">
        <slot>{label}</slot>
      </div>
    </article>
  ),
  checkbox: LabeledCheckbox,
  "checkbox-group": ({ label, items = [], ...p }) => (
    <CheckboxGroup {...p} aria-label={label} className="eu-check-group">
      {items.map(({ label, value, disabled }) => (
        <LabeledCheckbox
          key={value}
          label={label}
          value={value}
          disabled={disabled}
        />
      ))}
    </CheckboxGroup>
  ),
  collapsible: ({ label, body, ...p }) => (
    <Collapsible {...p} className="eu-collapsible">
      <CollapsibleTrigger className="eu-btn">{label}</CollapsibleTrigger>
      <CollapsiblePanel className="eu-coll-panel">
        <slot>{body}</slot>
      </CollapsiblePanel>
    </Collapsible>
  ),
  dialog: dialog(Dialog, "Dialog"),
  input: ({ label, ...p }) => (
    <InputGroup className="eu-input-group">
      <Input {...p} aria-label={label} className="eu-input" />
      <InputClear className="eu-input-clear">Clear</InputClear>
    </InputGroup>
  ),
  textarea: ({ label, ...p }) => (
    <Textarea {...p} aria-label={label} className="eu-textarea" />
  ),
  popover: ({ label, heading, body, ...p }) => (
    <Popover {...p}>
      <PopoverTrigger className="eu-btn">{label}</PopoverTrigger>
      <PopoverContent className="eu-popover">
        <PopoverTitle className="eu-pop-title">{heading}</PopoverTitle>
        {body}
      </PopoverContent>
    </Popover>
  ),
  radio: ({ items = [], ...p }) => (
    <RadioGroup {...p} className="eu-radio-group">
      {items.map((i) => (
        <label key={i.value} className="eu-radio-row">
          <Radio value={i.value} className="eu-radio-btn">
            <RadioIndicator className="eu-radio-dot" />
          </Radio>
          <span className="eu-check-label">{i.label}</span>
        </label>
      ))}
    </RadioGroup>
  ),
  "segmented-control": ({ items = [], className, ...p }) => (
    <SegmentedControl
      {...p}
      className={className ? `eu-seg ${className}` : "eu-seg"}
    >
      {items.map((i) => (
        <SegmentedControlItem
          key={i.value}
          value={i.value}
          className="eu-seg-item"
          data-tone={i.tone}
        >
          {i.label}
        </SegmentedControlItem>
      ))}
    </SegmentedControl>
  ),
  select: ({ label, items = [], ...p }) => (
    <Select {...p}>
      <SelectTrigger aria-label={label} className="eu-select-trigger">
        <SelectValue>
          {items.find((i) => i.value === p.value)?.label ?? label}
        </SelectValue>
      </SelectTrigger>
      <SelectContent className="eu-select-content">
        <SelectList className="eu-select-list">
          {items.map((i) => (
            <SelectItem
              key={i.value}
              value={i.value}
              className="eu-select-item"
            >
              <SelectItemText>{i.label}</SelectItemText>
            </SelectItem>
          ))}
        </SelectList>
      </SelectContent>
    </Select>
  ),
  slider: ({ label, ...p }) => (
    <Slider {...p} className="eu-slider">
      <SliderControl className="eu-slider-ctrl">
        <SliderTrack className="eu-slider-track">
          <SliderIndicator className="eu-slider-fill" />
          <SliderThumb aria-label={label} className="eu-slider-thumb" />
        </SliderTrack>
      </SliderControl>
    </Slider>
  ),
  switch: ({ label, ...p }) => (
    <label className="eu-switch-row">
      <Switch {...p} aria-label={label} className="eu-switch">
        <SwitchThumb className="eu-switch-thumb" />
      </Switch>
      {label}
    </label>
  ),
  tabs: ({ items = [], ...p }) => (
    <Tabs {...p} className="eu-tabs">
      <TabsList className="eu-tablist">
        {items.map((i) => (
          <TabsTab key={i.value} value={i.value} className="eu-tab">
            {i.label}
          </TabsTab>
        ))}
      </TabsList>
      {items.map((i) => (
        <TabsPanel key={i.value} value={i.value} className="eu-tabpanel">
          <slot name={i.value}>{i.body}</slot>
        </TabsPanel>
      ))}
    </Tabs>
  ),
  table: ({ columns = [], rows = [] }) => (
    <div className="eu-table-wrap">
      <table className="eu-table">
        <thead>
          <tr>
            {columns.map((c) => (
              <th key={c}>{c}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, i) => (
            <tr key={i}>
              {columns.map((c) => (
                <td key={c}>{row[c]}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  ),
  toast: ({ label, jp, variant }) => (
    <div role="status" className="eu-toast" data-variant={variant}>
      <span className="eu-toast-jp">{jp}</span>
      <span className="eu-toast-msg">{label}</span>
    </div>
  ),
  "toggle-group": ({ items = [], ...p }) => (
    <ToggleGroup {...p} className="eu-toggle-group">
      {items.map((i) => (
        <Toggle key={i.value} value={i.value} className="eu-toggle">
          {i.label}
        </Toggle>
      ))}
    </ToggleGroup>
  ),
  tooltip: ({ label, body, ...p }) => (
    <Tooltip {...p}>
      <TooltipTrigger className="eu-btn">{label}</TooltipTrigger>
      <TooltipContent className="eu-tooltip">{body}</TooltipContent>
    </Tooltip>
  ),
};
