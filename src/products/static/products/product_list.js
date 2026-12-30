const form = document.getElementById("filters");
const count = document.getElementById("count");
const results = document.getElementById("results");
const template = document.getElementById("product");
const previous = document.getElementById("previous");
const next = document.getElementById("next");
const pageLabel = document.getElementById("page");
const sortButtons = document.querySelectorAll("[data-sort]");

let page = 1;
let ordering = ""; // "price", "-price", or empty for most recently updated
let request = null;
let typing = null;

function readUrl() {
  const params = new URLSearchParams(location.search);
  form.search.value = params.get("search") ?? "";
  for (const box of form.querySelectorAll("[name=tag]")) {
    box.checked = params.getAll("tag").includes(box.value);
  }
  // With no match, "All" stays selected.
  for (const option of form.querySelectorAll("[name=category]")) {
    if (option.value === params.get("category")) option.checked = true;
  }
  const sort = params.get("ordering") ?? "";
  ordering = [...sortButtons].some((b) => b.dataset.sort === sort.replace("-", "")) ? sort : "";
  page = Math.max(1, Number.parseInt(params.get("page"), 10) || 1);
}

function currentParams() {
  const params = new URLSearchParams(new FormData(form));
  if (!form.search.value.trim()) params.delete("search");
  if (!params.get("category")) params.delete("category");
  if (ordering) params.set("ordering", ordering);
  if (page > 1) params.set("page", page);
  return params;
}

// textContent, not innerHTML, so a product name can't inject HTML.
function productRow(product) {
  const row = template.content.cloneNode(true);
  const set = (part, text) => {
    row.querySelector(`.${part}`).textContent = text;
  };
  const names = (labels) => labels.map((label) => label.name).join(", ");
  set("name", product.name);
  row.querySelector(".name").title = product.name;
  row.querySelector(".name").href = `${product.slug}/`;
  set("price", Number(product.price).toLocaleString("en", { minimumFractionDigits: 2 }));
  set("description", product.description);
  set("stock", product.stock ? product.stock.toLocaleString("en") : "Out of stock");
  set("categories", names(product.categories));
  set("tags", names(product.tags));
  return row;
}

function show(message, products = [], hasPrevious = false, hasNext = false) {
  count.textContent = message;
  results.replaceChildren(...products.map(productRow));
  previous.disabled = !hasPrevious;
  next.disabled = !hasNext;
  pageLabel.textContent = hasPrevious || hasNext ? `Page ${page}` : "";
}

// Until new results arrive, the page buttons and any older response are out of date.
function dropCurrentResults() {
  clearTimeout(typing);
  request?.abort();
  previous.disabled = true;
  next.disabled = true;
}

function showSortArrow() {
  for (const button of sortButtons) {
    const field = button.dataset.sort;
    const direction = { [field]: "ascending", [`-${field}`]: "descending" }[ordering];
    button.closest("th").setAttribute("aria-sort", direction ?? "none");
  }
}

async function load() {
  dropCurrentResults();
  showSortArrow();
  const current = (request = new AbortController());

  const query = currentParams().toString();
  history.replaceState(null, "", query ? `?${query}` : location.pathname);

  try {
    const response = await fetch(`${form.dataset.api}?${query}`, { signal: current.signal });
    if (response.status === 404 && page > 1) {
      page = 1;
      return load();
    }
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    show(
      data.count === 1 ? "1 product" : `${data.count} products`,
      data.results,
      Boolean(data.previous),
      Boolean(data.next),
    );
  } catch (error) {
    if (error.name !== "AbortError") show("Couldn't load products. Try again.");
  }
}

function loadFirstPage() {
  page = 1;
  load();
}

function turnPage(step) {
  page += step;
  load();
  scrollTo(0, 0);
}

form.search.addEventListener("input", () => {
  dropCurrentResults();
  typing = setTimeout(loadFirstPage, 300);
});
form.addEventListener("change", (event) => {
  if (event.target !== form.search) loadFirstPage();
});
form.addEventListener("submit", (event) => {
  event.preventDefault();
  loadFirstPage();
});
document.getElementById("clear").addEventListener("click", () => {
  form.reset();
  ordering = "";
  loadFirstPage();
});
for (const button of sortButtons) {
  button.addEventListener("click", () => {
    const field = button.dataset.sort;
    // Low to high, then high to low, then back to most recently updated.
    ordering = { [field]: `-${field}`, [`-${field}`]: "" }[ordering] ?? field;
    loadFirstPage();
  });
}
previous.addEventListener("click", () => turnPage(-1));
next.addEventListener("click", () => turnPage(1));

readUrl();
load();
