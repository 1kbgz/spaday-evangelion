import { createRoot } from "react-dom/client";

export function defineReactElement(tag, properties, render, stylesheet) {
  class ReactElement extends HTMLElement {
    props = {};
    root = null;

    constructor() {
      super();
      this.attachShadow({ mode: "open" });
      this.shadowRoot.adoptedStyleSheets = [stylesheet];
      // Replay properties that Spaday or another caller set before upgrade.
      for (const name of properties) {
        if (Object.hasOwn(this, name)) {
          const value = this[name];
          delete this[name];
          this[name] = value;
        }
      }
    }

    connectedCallback() {
      this.root ??= createRoot(this.shadowRoot);
      this.update();
    }

    disconnectedCallback() {
      queueMicrotask(() => {
        if (!this.isConnected) {
          this.root?.unmount();
          this.root = null;
        }
      });
    }

    update() {
      if (this.root) this.root.render(render(this.props, this));
    }
  }

  for (const name of properties) {
    Object.defineProperty(ReactElement.prototype, name, {
      get() {
        return this.props[name];
      },
      set(value) {
        this.props = { ...this.props, [name]: value };
        this.update();
      },
    });
  }
  customElements.define(tag, ReactElement);
}
