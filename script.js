const revealElements = document.querySelectorAll(".section-reveal");
const ticker = document.querySelector(".ticker");
const tickerTrack = document.querySelector(".ticker-track");
const navToggle = document.querySelector(".nav-toggle");
const navLinks = document.querySelector(".nav-links");
const emailLink = document.querySelector("#email-link");
const emailText = document.querySelector("#email-text");
const languageButtons = document.querySelectorAll(".language-switcher button");
const categoryFilters = document.querySelectorAll(".category-filters button");
const copyLinkButtons = document.querySelectorAll(".copy-link");
const protectedShortcutKeys = ["c", "s", "p", "u"];
const protectedInspectorKeys = ["i", "j", "c"];

const insightArticles = Array.from(document.querySelectorAll("[data-article-slug]")).map((item) => ({
  slug: item.dataset.articleSlug,
  category: item.dataset.category,
  title: item.querySelector("h3")?.textContent?.trim() || "",
}));

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.18 }
  );

  revealElements.forEach((element) => observer.observe(element));
} else {
  revealElements.forEach((element) => element.classList.add("is-visible"));
}

if (ticker && tickerTrack) {
  ticker.addEventListener("mouseenter", () => tickerTrack.classList.add("is-paused"));
  ticker.addEventListener("mouseleave", () => tickerTrack.classList.remove("is-paused"));
  ticker.addEventListener("focusin", () => tickerTrack.classList.add("is-paused"));
  ticker.addEventListener("focusout", () => tickerTrack.classList.remove("is-paused"));
}

if (navToggle && navLinks) {
  navToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("is-open");
    document.body.classList.toggle("nav-open", isOpen);
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });

  navLinks.addEventListener("click", (event) => {
    if (event.target instanceof HTMLAnchorElement) {
      navLinks.classList.remove("is-open");
      document.body.classList.remove("nav-open");
      navToggle.setAttribute("aria-expanded", "false");
    }
  });
}

if (emailLink && emailText) {
  const address = `${emailLink.dataset.user}@${emailLink.dataset.domain}`;
  emailLink.href = `mailto:${address}`;
  emailText.textContent = address;
}

const isEditableTarget = (target) =>
  target instanceof HTMLElement &&
  Boolean(target.closest("input, textarea, select, [contenteditable='true']"));

document.addEventListener("contextmenu", (event) => {
  event.preventDefault();
});

document.addEventListener("copy", (event) => {
  if (!isEditableTarget(event.target)) {
    event.preventDefault();
  }
});

document.addEventListener("cut", (event) => {
  if (!isEditableTarget(event.target)) {
    event.preventDefault();
  }
});

document.addEventListener("dragstart", (event) => {
  if (event.target instanceof HTMLElement && event.target.closest("img")) {
    event.preventDefault();
  }
});

document.addEventListener("keydown", (event) => {
  const key = event.key.toLowerCase();
  const hasModifier = event.ctrlKey || event.metaKey;
  const blocksDocumentAction = hasModifier && protectedShortcutKeys.includes(key);
  const blocksInspectorAction =
    event.key === "F12" || (hasModifier && event.shiftKey && protectedInspectorKeys.includes(key));

  if (!isEditableTarget(event.target) && (blocksDocumentAction || blocksInspectorAction)) {
    event.preventDefault();
  }
});

languageButtons.forEach((button) => {
  button.addEventListener("click", () => {
    if (button.disabled) return;

    languageButtons.forEach((item) => {
      item.classList.toggle("is-active", item === button);
      item.setAttribute("aria-pressed", String(item === button));
    });
  });
});

categoryFilters.forEach((button) => {
  button.addEventListener("click", () => {
    const selected = button.dataset.filter;
    categoryFilters.forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
    document.querySelectorAll(".insight-grid [data-category]").forEach((article) => {
      article.hidden = selected !== "all" && article.dataset.category !== selected;
    });
  });
});

copyLinkButtons.forEach((button) => {
  button.addEventListener("click", async () => {
    const original = button.textContent;
    try {
      await navigator.clipboard.writeText(button.dataset.copyUrl || window.location.href);
      button.textContent = button.dataset.copyLabel || original;
      window.setTimeout(() => {
        button.textContent = original;
      }, 1800);
    } catch {
      button.textContent = button.dataset.copyUrl || window.location.href;
    }
  });
});

window.luizTerraInsights = insightArticles;

const ebookIdentity = (element) => {
  const product = element?.closest("[data-ebook-id]");
  if (!product?.dataset.ebookId) {
    const collection = element?.closest("[data-ebook-collection-id]");
    return collection ? { ebook_collection_id: collection.dataset.ebookCollectionId } : {};
  }
  return {
    ebook_id: product.dataset.ebookId,
    ebook_title: product.dataset.ebookTitle || product.dataset.ebookId,
    item_id: product.dataset.ebookId,
    item_name: product.dataset.ebookTitle || product.dataset.ebookId,
    ...(product.dataset.hotmartProductId ? { hotmart_product_id: product.dataset.hotmartProductId } : {}),
  };
};

const recordEbookEvent = (eventName, placement, element) => {
  if (typeof window.location.hostname === "string" && !["www.luizterra.com.br", "luizterra.com.br"].includes(window.location.hostname)) return;
  if (typeof window.gtag === "function") {
    window.gtag("event", eventName, {
      send_to: "G-68E95X4DZT",
      ...ebookIdentity(element),
      placement,
    });
  }
};

document.querySelectorAll("[data-ebook-placement]").forEach((link) => {
  link.addEventListener("click", () => recordEbookEvent("ebook_landing_click", link.dataset.ebookPlacement, link));
});

document.querySelectorAll("[data-ebook-checkout]").forEach((link) => {
  link.addEventListener("click", () => recordEbookEvent("ebook_checkout_click", link.dataset.ebookCheckout, link));
});

const ebookLanding = document.querySelector("body.ebook-landing[data-ebook-id]");
if (ebookLanding) recordEbookEvent("ebook_landing_view", "landing", ebookLanding);
const ebookCatalog = document.querySelector("body.ebook-catalog[data-ebook-collection-id]");
if (ebookCatalog) recordEbookEvent("ebook_catalog_view", "catalog", ebookCatalog);

const recordMiniExpertEvent = (name, placement, element, parameters = {}) => {
  if (!["www.luizterra.com.br", "luizterra.com.br"].includes(window.location.hostname)) return;
  const product = element?.closest("[data-mini-expert-id]");
  if (!product?.dataset.miniExpertId || typeof window.gtag !== "function") return;
  window.gtag("event", name, {
    send_to: "G-68E95X4DZT",
    product_id: product.dataset.miniExpertId,
    item_id: product.dataset.miniExpertId,
    item_name: product.dataset.miniExpertTitle,
    hotmart_product_id: product.dataset.hotmartProductId,
    item_category: "AI assistant",
    billing_period: "monthly",
    placement,
    ...parameters,
  });
};

document.querySelectorAll("[data-mini-expert-link]").forEach((link) => {
  link.addEventListener("click", () => recordMiniExpertEvent("mini_expert_landing_click", link.dataset.miniExpertLink, link));
});
document.querySelectorAll("[data-mini-expert-checkout]").forEach((link) => {
  link.addEventListener("click", () => recordMiniExpertEvent("mini_expert_checkout_click", link.dataset.miniExpertCheckout, link));
});
const miniExpertLanding = document.querySelector("body.mini-expert-landing");
if (miniExpertLanding) recordMiniExpertEvent("mini_expert_landing_view", "landing", miniExpertLanding);

const callMix = document.querySelector("#call-mix");
if (callMix) {
  const countA = document.querySelector("#calls-a");
  const countB = document.querySelector("#calls-b");
  const handleTime = document.querySelector("#handle-time");
  const updateExample = () => {
    const callsA = Number(callMix.value);
    const callsB = Number(callMix.max) - callsA;
    const seconds = Math.round((callsA * 4 + callsB * 10) * 60 / Number(callMix.max));
    countA.textContent = callsA;
    countB.textContent = callsB;
    handleTime.textContent = Math.floor(seconds / 60) + " min " + (seconds % 60) + " s";
  };
  updateExample();
  callMix.addEventListener("input", updateExample);
  callMix.hidden = false;
}

const miniExpertProducts = document.querySelectorAll("[data-mini-expert-product]");
if (miniExpertProducts.length && "IntersectionObserver" in window) {
  const seen = new WeakSet();
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting || entry.intersectionRatio < 0.5 || seen.has(entry.target)) return;
      seen.add(entry.target);
      recordMiniExpertEvent("mini_expert_product_view", entry.target.dataset.productPlacement, entry.target);
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.5 });
  miniExpertProducts.forEach((product) => observer.observe(product));
}

const recordCommerceIntent = (name, parameters = {}) => {
  if (!["www.luizterra.com.br", "luizterra.com.br"].includes(window.location.hostname)) return;
  if (typeof window.gtag !== "function") return;
  window.gtag("event", name, { send_to: "G-68E95X4DZT", ...parameters });
};
const fiverrIdentity = { item_id: "fiverr-customer-service-kpi-review", item_category: "Consulting" };
document.querySelectorAll("[data-fiverr-link]").forEach((link) => {
  link.addEventListener("click", () => recordCommerceIntent("fiverr_landing_click", { ...fiverrIdentity, placement: link.dataset.fiverrLink }));
});
document.querySelectorAll("[data-fiverr-checkout]").forEach((link) => {
  link.addEventListener("click", () => recordCommerceIntent("fiverr_offer_click", { ...fiverrIdentity, placement: link.dataset.fiverrCheckout }));
});
if (document.querySelector("body.consulting-landing")) {
  recordCommerceIntent("fiverr_landing_view", fiverrIdentity);
}
if ("IntersectionObserver" in window) {
  const seenConsulting = new WeakSet();
  const consultingObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting || entry.intersectionRatio < 0.5 || seenConsulting.has(entry.target)) return;
      seenConsulting.add(entry.target);
      recordCommerceIntent("fiverr_product_view", { ...fiverrIdentity, placement: entry.target.dataset.productPlacement });
      consultingObserver.unobserve(entry.target);
    });
  }, { threshold: 0.5 });
  document.querySelectorAll("[data-fiverr-product]").forEach((product) => consultingObserver.observe(product));
}
document.querySelectorAll("[data-bonus-link]").forEach((link) => {
  link.addEventListener("click", () => recordCommerceIntent("bonus_landing_click", { placement: link.dataset.bonusLink }));
});

const bonusForm = document.querySelector("#bonus-request");
if (bonusForm) {
  const labels = JSON.parse(document.querySelector("#bonus-copy-data").textContent);
  const choices = Array.from(bonusForm.querySelectorAll('input[name="title"]'));
  const origin = document.querySelector("#bonus-origin");
  const result = document.querySelector("#bonus-result");
  const message = document.querySelector("#bonus-message");
  const email = document.querySelector("#bonus-email");
  const status = document.querySelector("#bonus-status");
  const error = document.querySelector("#bonus-error");
  let prepared = false;
  const updateBonusSelection = () => {
    const count = choices.filter((choice) => choice.checked).length;
    choices.forEach((choice) => { choice.disabled = count === 2 && !choice.checked; });
    document.querySelector("#bonus-count").textContent = String(count);
    document.querySelector("#bonus-fiverr-note").hidden = origin.value !== "fiverr";
    document.querySelector("#bonus-email-note").hidden = origin.value === "fiverr";
    result.hidden = true;
    error.hidden = true;
    prepared = false;
  };
  bonusForm.addEventListener("change", updateBonusSelection);
  bonusForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const selected = choices.filter((choice) => choice.checked);
    if (selected.length !== 2 || new Set(selected.map((choice) => choice.value)).size !== 2) {
      error.textContent = labels.error;
      error.hidden = false;
      choices.find((choice) => !choice.checked)?.focus();
      return;
    }
    const titles = selected.map((choice) => choice.dataset.titleName);
    message.value = `${labels.message}\n\n${titles.map((title) => `- ${title}`).join("\n")}\n\nPDF: PT / EN / ES`;
    email.hidden = origin.value === "fiverr";
    email.href = origin.value === "fiverr" ? "" : `mailto:contact@luizterra.com.br?subject=${encodeURIComponent(labels.subject)}&body=${encodeURIComponent(message.value)}`;
    result.hidden = false;
    error.hidden = true;
    status.textContent = labels.pending;
    if (!prepared) recordCommerceIntent("bonus_request_prepare", { benefit_source: origin.value, selected_count: 2 });
    prepared = true;
  });
  document.querySelector("#bonus-copy").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(message.value);
      status.textContent = labels.copied;
    } catch {
      message.focus();
      message.select();
      status.textContent = labels.copy_error;
    }
  });
  email.addEventListener("click", () => {
    if (prepared && origin.value !== "fiverr") recordCommerceIntent("bonus_contact_click", { benefit_source: origin.value });
  });
  updateBonusSelection();
  recordCommerceIntent("bonus_landing_view");
}

if ("IntersectionObserver" in window) {
  const viewedProducts = new WeakSet();
  const productObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting || entry.intersectionRatio < 0.5 || viewedProducts.has(entry.target)) return;
      viewedProducts.add(entry.target);
      recordEbookEvent("ebook_product_view", entry.target.dataset.productPlacement || (ebookCatalog ? "catalog" : "related"), entry.target);
      productObserver.unobserve(entry.target);
    });
  }, { threshold: 0.5 });
  document.querySelectorAll("[data-ebook-product]").forEach((product) => productObserver.observe(product));
}

const miniExpertIntroduction = document.querySelector("#mini-expert-introduction");
if (typeof HTMLDialogElement !== "undefined" && miniExpertIntroduction instanceof HTMLDialogElement) {
  const sessionKey = "luiz-terra-mini-expert-introduced-v1";
  let shown = false;
  let decided = false;

  const rememberIntroduction = () => {
    try {
      sessionStorage.setItem(sessionKey, "1");
    } catch {
      // The announcement remains available when session storage is blocked.
    }
  };

  const continueToSite = (method) => {
    if (!shown || decided) return;
    decided = true;
    recordMiniExpertEvent("mini_expert_site_continue", "introduction", miniExpertIntroduction, {
      interaction_method: method,
    });
  };

  miniExpertIntroduction.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      decided = true;
      miniExpertIntroduction.close();
    });
  });

  miniExpertIntroduction.querySelectorAll("[data-offer-close]").forEach((button) => {
    button.addEventListener("click", () => {
      continueToSite(button.dataset.offerClose);
      miniExpertIntroduction.close();
    });
  });

  miniExpertIntroduction.addEventListener("cancel", () => continueToSite("escape"));
  miniExpertIntroduction.addEventListener("click", (event) => {
    const bounds = miniExpertIntroduction.getBoundingClientRect();
    if (event.target === miniExpertIntroduction &&
        (event.clientX < bounds.left || event.clientX > bounds.right ||
         event.clientY < bounds.top || event.clientY > bounds.bottom)) {
      continueToSite("backdrop");
      miniExpertIntroduction.close();
    }
  });
  miniExpertIntroduction.addEventListener("close", () => continueToSite("other_close"));

  let alreadyIntroduced = false;
  try {
    alreadyIntroduced = sessionStorage.getItem(sessionKey) === "1";
  } catch {
    alreadyIntroduced = true;
  }

  if (!alreadyIntroduced && typeof miniExpertIntroduction.showModal === "function") {
    window.setTimeout(() => {
      if (document.visibilityState === "visible" && !document.querySelector("dialog[open]") &&
          !document.body.classList.contains("nav-open") && !isEditableTarget(document.activeElement)) {
        miniExpertIntroduction.showModal();
        shown = true;
        rememberIntroduction();
        recordMiniExpertEvent("mini_expert_introduction_view", "introduction", miniExpertIntroduction);
      }
    }, 1800);
  }
}
