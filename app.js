const menuToggle = document.querySelector(".menu-toggle");
const navLinks = document.getElementById("nav-links");
const dropdowns = [...document.querySelectorAll("[data-dropdown]")];
const mobileView = window.matchMedia("(max-width: 860px)");

function closeDropdowns(except = null) {
  dropdowns.forEach((item) => {
    if (item === except) return;
    item.classList.remove("is-open");
    const button = item.querySelector(".nav-caret");
    button.setAttribute("aria-expanded", "false");
    button.setAttribute("aria-label", button.getAttribute("aria-label").replace("Cerrar", "Abrir"));
  });
}

function closeMenu() {
  navLinks.classList.remove("is-open");
  document.body.classList.remove("menu-open");
  menuToggle.setAttribute("aria-expanded", "false");
  menuToggle.setAttribute("aria-label", "Abrir menú");
  closeDropdowns();
}

menuToggle.addEventListener("click", () => {
  const open = navLinks.classList.toggle("is-open");
  document.body.classList.toggle("menu-open", open && mobileView.matches);
  menuToggle.setAttribute("aria-expanded", String(open));
  menuToggle.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
  if (!open) closeDropdowns();
});

dropdowns.forEach((item) => {
  const button = item.querySelector(".nav-caret");
  button.addEventListener("click", () => {
    const open = !item.classList.contains("is-open");
    closeDropdowns(item);
    item.classList.toggle("is-open", open);
    button.setAttribute("aria-expanded", String(open));
    button.setAttribute("aria-label", `${open ? "Cerrar" : "Abrir"} submenú de ${item.querySelector(".nav-link").textContent.trim()}`);
  });
});

navLinks.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    if (mobileView.matches) closeMenu();
    else closeDropdowns();
  });
});
mobileView.addEventListener("change", () => closeMenu());

const searchForm = document.getElementById("site-search");
const searchInput = document.getElementById("search-input");
const searchResults = document.getElementById("search-results");
const searchEntries = [
  { title: "El despacho", detail: "Lic. Alfonso Villarreal", href: "index.html", terms: "inicio abogado oficina perfil" },
  { title: "Áreas de práctica", detail: "Servicios de naturalización", href: "servicios.html", terms: "evaluacion expediente representacion seguimiento" },
  { title: "Evaluación de viabilidad", detail: "Revisión inicial del caso", href: "servicios.html#evaluacion", terms: "cedula e residencia elegibilidad" },
  { title: "Vías de naturalización", detail: "Residencia, reciprocidad y vínculos", href: "vias.html", terms: "pais origen arraigo familiar" },
  { title: "Auditoría Jurídica de Caso", detail: "US$49 · evaluación profesional", href: "index.html#auditoria", terms: "precio costo 49 auditoria abogado llamada" },
  { title: "Evaluar mi caso", detail: "Formulario breve · parte superior de la portada", href: "index.html#calificacion", terms: "formulario preguntas whatsapp calificacion evaluar" },
  { title: "Cómo funciona", detail: "4 pasos hasta la Auditoría Jurídica", href: "index.html#como-trabajamos", terms: "pasos proceso whatsapp auditoria como trabajamos" },
  { title: "Honorarios", detail: "Alcance y propuesta por escrito", href: "honorarios.html", terms: "precios tarifas costos" },
  { title: "Guía de requisitos", detail: "Guía completa del despacho", href: "guia.html", terms: "cedula e documentos requisitos" },
  { title: "Solvencia económica", detail: "Pruebas documentales", href: "informacion-legal.html#solvencia", terms: "ingresos carta bancaria trabajo" },
  { title: "Etapas del proceso", detail: "Presentación y juramentación", href: "informacion-legal.html#proceso", terms: "tribunal electoral migracion examen" },
  { title: "Enlaces oficiales", detail: "Tribunal Electoral y Migración", href: "informacion-legal.html#enlaces-oficiales", terms: "gobierno instituciones" },
  { title: "Lista de verificación", detail: "Prepárese para una consulta", href: "verificacion.html", terms: "herramienta checklist revisar" },
  { title: "Contáctenos", detail: "Formulario, WhatsApp y ubicación", href: "contacto.html", terms: "correo telefono direccion scotia plaza" },
  { title: "Aviso legal", detail: "Información y enlaces externos", href: "aviso-legal.html", terms: "descargo privacidad" },
];

function normalize(text) {
  return text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
}

function hideSearch() {
  searchResults.hidden = true;
  searchResults.replaceChildren();
}

function renderSearch() {
  const query = searchInput.value.trim();
  if (query.length < 2) return hideSearch();
  const words = normalize(query).split(/\s+/).filter(Boolean);
  const matches = searchEntries.filter((entry) => {
    const text = normalize(`${entry.title} ${entry.detail} ${entry.terms}`);
    return words.every((word) => text.includes(word));
  });
  searchResults.replaceChildren();
  if (!matches.length) {
    const empty = document.createElement("p");
    empty.textContent = "Sin resultados. Pruebe con “requisitos”, “servicios” o “contacto”.";
    searchResults.append(empty);
  } else {
    matches.forEach((entry) => {
      const link = document.createElement("a");
      link.href = entry.href;
      const label = document.createElement("span");
      const title = document.createElement("strong");
      const detail = document.createElement("small");
      title.textContent = entry.title;
      detail.textContent = entry.detail;
      label.append(title, detail);
      const arrow = document.createElement("span");
      arrow.textContent = "↗";
      arrow.setAttribute("aria-hidden", "true");
      link.append(label, arrow);
      link.addEventListener("click", hideSearch);
      searchResults.append(link);
    });
  }
  searchResults.hidden = false;
}

searchInput.addEventListener("input", renderSearch);
searchInput.addEventListener("focus", renderSearch);
searchInput.addEventListener("keydown", (event) => {
  if (event.key === "ArrowDown" && !searchResults.hidden) {
    const first = searchResults.querySelector("a");
    if (first) {
      event.preventDefault();
      first.focus();
    }
  }
  if (event.key === "Escape") hideSearch();
});
searchForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const first = searchResults.querySelector("a");
  if (first) first.click();
  else renderSearch();
});

document.addEventListener("click", (event) => {
  if (!searchForm.contains(event.target) && !searchResults.contains(event.target)) hideSearch();
  if (!event.target.closest("[data-dropdown]")) closeDropdowns();
  if (mobileView.matches && !event.target.closest(".site-nav")) closeMenu();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    hideSearch();
    closeMenu();
  }
  if (event.key === "/" && !/^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName)) {
    event.preventDefault();
    searchInput.focus();
  }
});

const WA_NUMBER = "50762557583";

/* Funnel measurement: events land in window.dataLayer (no external requests).
   Paste a GA4 container later and it will read them; UTM parameters are attached. */
window.dataLayer = window.dataLayer || [];
const utmParams = new URLSearchParams(window.location.search);
const UTM_KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"];

function track(event, details = {}) {
  const payload = { event, page: window.location.pathname, referrer: document.referrer || "", ...details };
  UTM_KEYS.forEach((key) => {
    const value = utmParams.get(key);
    if (value) payload[key] = value;
  });
  window.dataLayer.push(payload);
}

function openWhatsApp(message) {
  const anchor = document.createElement("a");
  anchor.href = `https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(message)}`;
  anchor.target = "_blank";
  anchor.rel = "noopener noreferrer";
  anchor.hidden = true;
  document.body.append(anchor);
  anchor.click();
  anchor.remove();
}

function whatsappUrl(message) {
  return `https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(message)}`;
}

const formLabels = {
  nombre: "Nombre",
  correo: "Correo electrónico",
  telefono: "Teléfono o WhatsApp",
  pais: "País de origen",
  mensaje: "Mensaje",
};

for (const form of document.querySelectorAll("[data-wa-form]")) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const values = new FormData(form);
    const lines = ["Hola, les escribo desde el sitio de Naturalízate.pa."];
    for (const [key, value] of values.entries()) {
      if (key === "novedades") continue;
      const text = String(value).trim();
      if (text) lines.push(`${formLabels[key] || key}: ${text}`);
    }
    lines.push(`Novedades legales: ${values.has("novedades") ? "Sí" : "No"}`);
    openWhatsApp(lines.join("\n"));
    form.querySelector("[data-form-status]").textContent = "Se abrió WhatsApp con sus datos. Revise el mensaje y envíelo desde su aplicación; si no se abre, escriba al +507 6255-7583.";
  });
}

const checkboxes = [...document.querySelectorAll("[data-check-item]")];
if (checkboxes.length) {
  const count = document.getElementById("checklist-count");
  const bar = document.querySelector(".progress-track");
  const fill = document.getElementById("checklist-progress");
  const contact = document.getElementById("checklist-whatsapp");
  const update = () => {
    const checked = checkboxes.filter((item) => item.checked).length;
    count.textContent = `${checked} de ${checkboxes.length} elementos marcados`;
    bar.setAttribute("aria-valuenow", String(checked));
    fill.style.width = `${checked / checkboxes.length * 100}%`;
    const message = `Hola, estoy organizando mi consulta sobre naturalización en Panamá. Revisé ${checked} de ${checkboxes.length} puntos de su lista orientativa y quisiera hablar de mi caso.`;
    contact.href = `https://wa.me/50762557583?text=${encodeURIComponent(message)}`;
  };
  checkboxes.forEach((checkbox) => checkbox.addEventListener("change", update));
  update();
}

const mapButton = document.querySelector("[data-load-map]");
if (mapButton) {
  mapButton.addEventListener("click", () => {
    const iframe = document.createElement("iframe");
    iframe.title = "Mapa de Scotia Plaza, Avenida Federico Boyd, Ciudad de Panamá";
    iframe.loading = "lazy";
    iframe.referrerPolicy = "no-referrer-when-downgrade";
    iframe.src = "https://www.google.com/maps?q=Scotia+Plaza+Av+Federico+Boyd+Panama&output=embed";
    mapButton.closest("[data-map-container]").replaceChildren(iframe);
  });
}

for (const button of document.querySelectorAll("[data-share]")) {
  button.addEventListener("click", async () => {
    const status = button.parentElement.querySelector("[data-share-status]");
    if (navigator.share) {
      try {
        await navigator.share({ title: document.title, url: location.href });
        status.textContent = "Página compartida desde su dispositivo.";
        return;
      } catch (error) {
        if (error.name === "AbortError") return;
      }
    }
    try {
      await navigator.clipboard.writeText(location.href);
      status.textContent = "Enlace copiado al portapapeles.";
    } catch {
      status.textContent = "Copie el enlace desde la barra de direcciones.";
    }
  });
}

for (const item of document.querySelectorAll(".faq-item")) {
  const button = item.querySelector(".faq-q");
  const panel = item.querySelector(".faq-a");
  button.addEventListener("click", () => {
    const open = button.getAttribute("aria-expanded") !== "true";
    button.setAttribute("aria-expanded", String(open));
    panel.hidden = !open;
    if (open) track("faq_abierta", { pregunta: button.textContent.replace(/\s+/g, " ").trim().slice(0, 90) });
  });
}

/* Lead form(s): progress → WhatsApp message with the answers → "next step" panel
   (the 4-step flow continues on WhatsApp). The page may hold more than one form
   (top of the page and final section); each one is wired independently. */
for (const qualForm of document.querySelectorAll("[data-qual-form]")) {
  const fields = [...qualForm.querySelectorAll("[data-qual-field]")];
  const required = fields.filter((field) => field.required);
  const countLabel = qualForm.querySelector("[data-qual-count]");
  const bar = qualForm.querySelector(".progress-track");
  const fill = qualForm.querySelector("[data-qual-fill]");
  const status = qualForm.querySelector("[data-qual-status]");
  const success = qualForm.querySelector("[data-qual-success]");
  const reopen = qualForm.querySelector("[data-qual-reopen]");
  const where = qualForm.closest("#evaluar") ? "final" : "portada";
  let started = false;

  const update = () => {
    const filled = required.filter((field) => field.value.trim()).length;
    countLabel.textContent = `${filled} de ${required.length} respondidas`;
    bar.setAttribute("aria-valuemax", String(required.length));
    bar.setAttribute("aria-valuenow", String(filled));
    fill.style.width = `${(filled / required.length) * 100}%`;
  };

  fields.forEach((field) => {
    const onChange = () => {
      if (!started && field.value.trim()) {
        started = true;
        track("evaluacion_iniciada", { formulario: where });
      }
      update();
    };
    field.addEventListener("change", onChange);
    field.addEventListener("input", onChange);
  });
  update();

  qualForm.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!qualForm.reportValidity()) return;
    const lines = ["Hola, les escribo desde el sitio de Naturalízate.pa. Completé el formulario para evaluar mi caso de naturalización.", ""];
    for (const field of fields) {
      const value = String(field.value).trim();
      if (value) lines.push(`${field.name}: ${value}`);
    }
    const utmLine = UTM_KEYS.map((key) => utmParams.get(key) && `${key}=${utmParams.get(key)}`).filter(Boolean).join(" · ");
    if (utmLine) lines.push("", `Origen: ${utmLine}`);
    const message = lines.join("\n");
    openWhatsApp(message);
    if (reopen) reopen.href = whatsappUrl(message);
    if (success) {
      success.hidden = false;
      success.focus();
    }
    if (status) status.textContent = "";
    track("evaluacion_completada", { formulario: where, campos: required.length });
    track("whatsapp_click", { origen: where === "final" ? "formulario_final" : "formulario_portada" });
  });
}

/* Sticky action bar: shown on every viewport once the first form has scrolled out
   of view, hidden again while any lead form is visible. Without JavaScript the bar
   stays visible on mobile only (CSS fallback). */
const ctaBar = document.querySelector(".mobile-cta-bar");
if (ctaBar && "IntersectionObserver" in window) {
  const watched = [...document.querySelectorAll("#calificacion, #evaluar")].filter(Boolean);
  // Assume the top form is on screen at load so the bar never flashes before the observer reports.
  const visibility = new Map(watched.map((el) => [el, el.id === "calificacion"]));
  let visible = false;
  const render = () => {
    const anyFormVisible = [...visibility.values()].some(Boolean);
    const show = !anyFormVisible;
    if (show === visible) return;
    visible = show;
    document.body.classList.add("bar-ready");
    ctaBar.classList.toggle("is-visible", show);
    document.body.classList.toggle("cta-bar-visible", show);
  };
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => visibility.set(entry.target, entry.isIntersecting));
    render();
  }, { threshold: 0 });
  watched.forEach((el) => observer.observe(el));
  document.body.classList.add("bar-ready");
  render();
}

/* Click instrumentation for CTAs, WhatsApp links and the FAQ accordion. */
document.addEventListener("click", (event) => {
  const link = event.target.closest("a");
  if (!link) return;
  const href = link.getAttribute("href") || "";
  const label = link.textContent.replace(/\s+/g, " ").trim().slice(0, 70);
  if (href.includes("wa.me")) {
    const origen = link.closest("[data-qual-success]") ? "formulario_portada"
      : link.closest(".mobile-cta-bar") ? "barra_fija"
      : link.closest(".floating-contact") ? "boton_flotante"
      : link.closest("#auditoria") ? "seccion_auditoria" : "enlace";
    track("whatsapp_click", { origen, texto: label });
    if (/auditor/i.test(label)) track("auditoria_solicitada", { texto: label, medio: "whatsapp" });
    return;
  }
  if (link.matches(".button-primary, .form-submit, .door-cta, .lead-submit, .mcb-form")) {
    track("cta_click", { texto: label, destino: href });
    if (href.endsWith("#auditoria")) track("auditoria_solicitada", { texto: label, medio: "ancla" });
  }
});

if (document.body.dataset.page === "inicio") track("visita_embudo");

document.getElementById("year").textContent = new Date().getFullYear();
