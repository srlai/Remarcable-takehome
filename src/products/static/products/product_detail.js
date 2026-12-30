const set = (id, text) => {
  document.getElementById(id).textContent = text;
};
const names = (labels) => labels.map((label) => label.name).join(", ") || "None";

async function load() {
  const response = await fetch(document.getElementById("product").dataset.api);
  if (response.status === 404) return set("name", "This product isn't available");
  if (!response.ok) throw new Error(`HTTP ${response.status}`);

  const product = await response.json();
  document.title = product.name;
  set("name", product.name);
  set("description", product.description);
  set("price", Number(product.price).toLocaleString("en", { minimumFractionDigits: 2 }));
  set("stock", product.stock ? product.stock.toLocaleString("en") : "Out of stock");
  set("categories", names(product.categories));
  set("tags", names(product.tags));
  document.getElementById("details").hidden = false;
}

load().catch(() => set("name", "Couldn't load this product. Try again."));
