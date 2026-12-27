const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { test } = require("node:test");

const source = fs.readFileSync(path.join(__dirname, "../script.js"), "utf8");

function runPromotion({ seen = false, blocked = false, landing = false, catalog = false, collection = false, observe = false, otherDialog = false, analytics = true, hostname = "www.luizterra.com.br", productId = "cx-na-operacao", productTitle = "CX na Operação" } = {}) {
  class Element {
    constructor(dataset = {}) { this.dataset = dataset; this.events = {}; }
    addEventListener(name, fn) { (this.events[name] ||= []).push(fn); }
    dispatch(name, data) { this.events[name]?.forEach(fn => fn(data)); }
    closest(selector) {
      if (selector === "[data-mini-expert-id]" && this.dataset.miniExpertId) return this;
      if (selector === "[data-ebook-id]" && this.dataset.ebookId) return this;
      if (selector === "[data-ebook-collection-id]" && this.dataset.ebookCollectionId) return this;
      return null;
    }
  }
  const closeButton = new Element({ offerClose: "close_icon" });
  const continueButton = new Element({ offerClose: "continue_button" });
  class Dialog extends Element {
    open = false;
    showModal() { this.open = true; }
    close() { if (this.open) { this.open = false; this.dispatch("close"); } }
    querySelectorAll(selector) { return selector === "a" ? [introduction, club] : [closeButton, continueButton]; }
    getBoundingClientRect() { return { left: 100, top: 100, right: 500, bottom: 500 }; }
  }
  const identity = collection ? { ebookCollectionId: "cx-na-pratica" } : { ebookId: productId, ebookTitle: productTitle };
  const product = { miniExpertId: "mini-expert-indicadores-de-atendimento", miniExpertTitle: "Mini Expert", hotmartProductId: "8822826" };
  const dialog = new Dialog(product);
  const landingBody = new Element(identity);
  const catalogBody = new Element({ ebookCollectionId: "cx-na-pratica" });
  const products = [new Element({ ebookId: "cx-na-operacao", ebookTitle: "CX na Operação" }), new Element({ ebookId: "indicadores", ebookTitle: "Indicadores" })];
  const observers = [];
  class Observer {
    constructor(callback) { this.callback = callback; observers.push(this); }
    observe() {}
    unobserve() {}
  }
  const checkout = new Element({ ...identity, ebookCheckout: "hero" });
  const announcement = new Element({ ...product, miniExpertLink: "announcement" });
  const introduction = new Element({ ...product, miniExpertLink: "introduction" });
  const club = new Element();
  const related = new Element({ ...identity, ebookPlacement: "related" });
  const key = "luiz-terra-mini-expert-introduced-v1";
  const storage = new Map([["luiz-terra-ebook-collection-v1-introduced", "1"]]);
  if (seen) storage.set(key, "1");
  const timers = [];
  const events = [];
  const flushTimers = () => { while (timers.length) timers.shift()(); };
  const document = {
    activeElement: new Element(), visibilityState: "visible",
    body: { classList: { contains: () => false } },
    querySelector(selector) {
      if (selector === "#mini-expert-introduction") return landing || catalog ? null : dialog;
      if (selector === "body.ebook-landing[data-ebook-id]") return landing ? landingBody : null;
      if (selector === "body.ebook-catalog[data-ebook-collection-id]") return catalog ? catalogBody : null;
      if (selector === "dialog[open]") return otherDialog ? {} : null;
      return null;
    },
    querySelectorAll(selector) {
      if (selector === "[data-ebook-checkout]") return [checkout];
      if (selector === "[data-ebook-placement]") return [related];
      if (selector === "[data-mini-expert-link]") return [announcement, introduction];
      if (selector === "[data-ebook-product]") return catalog ? products : [];
      return [];
    },
    addEventListener() {},
  };
  const context = {
    document, HTMLElement: Element, HTMLDialogElement: Dialog,
    ...(observe ? { IntersectionObserver: Observer } : {}),
    window: {
      ...(observe ? { IntersectionObserver: Observer } : {}),
      setTimeout: (fn) => timers.push(fn),
      location: { hostname },
      ...(analytics ? { gtag: (...args) => events.push(args) } : {}),
    },
    sessionStorage: {
      getItem(key) { if (blocked) throw new Error("Storage blocked"); return storage.get(key); },
      setItem(key, value) { if (blocked) throw new Error("Storage blocked"); storage.set(key, value); },
    },
  };
  vm.runInNewContext(source, context);
  flushTimers();
  return { dialog, closeButton, continueButton, checkout, announcement, introduction, club, related, storage, events, key, products, observers };
}

const names = state => state.events.map(event => event[1]);

test("first session opens Mini Expert even if the old eBook offer was seen", () => {
  const state = runPromotion();
  assert.equal(state.dialog.open, true);
  assert.equal(state.storage.get(state.key), "1");
  assert.deepEqual(names(state), ["mini_expert_introduction_view"]);
  assert.equal(state.events[0][2].hotmart_product_id, "8822826");
});

test("returning visits, blocked storage and other dialogs leave the announcement accessible", () => {
  for (const options of [{ seen: true }, { blocked: true }, { otherDialog: true }]) {
    const state = runPromotion(options);
    assert.equal(state.dialog.open, false);
    state.announcement.dispatch("click");
    assert.deepEqual(names(state), ["mini_expert_landing_click"]);
    assert.equal(state.events[0][2].placement, "announcement");
  }
});

test("offer CTA preserves native navigation without logging a site choice", () => {
  for (const options of [{}, { analytics: false }, { hostname: "127.0.0.1" }]) {
    const state = runPromotion(options);
    state.introduction.dispatch("click", { preventDefault() { assert.fail("Native link was blocked"); } });
    assert.equal(state.dialog.open, false);
    assert.deepEqual(names(state), options.analytics === false || options.hostname ? [] : ["mini_expert_introduction_view", "mini_expert_landing_click"]);
    if (!options.hostname && options.analytics !== false) assert.equal(state.events[1][2].placement, "introduction");
  }
});

test("choosing the separate club does not count as Mini Expert interest or dismissal", () => {
  const state = runPromotion();
  state.club.dispatch("click");
  assert.equal(state.dialog.open, false);
  assert.deepEqual(names(state), ["mini_expert_introduction_view"]);
});

test("continue, close, Escape and backdrop each record one site choice", () => {
  for (const [method, dismiss] of [
    ["continue_button", s => s.continueButton.dispatch("click")],
    ["close_icon", s => s.closeButton.dispatch("click")],
    ["escape", s => { s.dialog.dispatch("cancel"); s.dialog.close(); }],
    ["backdrop", s => {
      s.dialog.dispatch("click", { target: s.dialog, clientX: 200, clientY: 200 });
      assert.equal(s.dialog.open, true);
      s.dialog.dispatch("click", { target: s.dialog, clientX: 0, clientY: 0 });
    }],
  ]) {
    const state = runPromotion();
    dismiss(state);
    assert.equal(state.dialog.open, false);
    assert.deepEqual(names(state), ["mini_expert_introduction_view", "mini_expert_site_continue"]);
    assert.equal(state.events[1][2].interaction_method, method);
  }
});

test("checkout and related links keep the eBook identity and measure intent only", () => {
  const state = runPromotion({ landing: true, productId: "qa-future-book", productTitle: "QA future book" });
  state.checkout.dispatch("click");
  state.related.dispatch("click");
  assert.deepEqual(names(state), ["ebook_landing_view", "ebook_checkout_click", "ebook_landing_click"]);
  for (const [, , params] of state.events) {
    assert.equal(params.ebook_id, "qa-future-book");
    assert.equal(params.ebook_title, "QA future book");
    assert.equal(params.send_to, "G-68E95X4DZT");
    assert.equal("value" in params || "transaction_id" in params, false);
  }
});

test("catalogue records one product exposure only after it is half visible", () => {
  const state = runPromotion({ catalog: true, observe: true });
  assert.equal(state.events[0][1], "ebook_catalog_view");
  assert.equal(state.events[0][2].ebook_collection_id, "cx-na-pratica");
  assert.equal("ebook_id" in state.events[0][2], false);
  const observer = state.observers.at(-1);
  observer.callback([{ target: state.products[1], isIntersecting: true, intersectionRatio: 0.3 }]);
  assert.equal(state.events.filter(event => event[1] === "ebook_product_view").length, 0);
  observer.callback([{ target: state.products[1], isIntersecting: true, intersectionRatio: 0.6 }]);
  observer.callback([{ target: state.products[1], isIntersecting: true, intersectionRatio: 1 }]);
  const views = state.events.filter(event => event[1] === "ebook_product_view");
  assert.equal(views.length, 1);
  assert.equal(views[0][2].ebook_id, "indicadores");
});
