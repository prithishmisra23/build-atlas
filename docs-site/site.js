const search = document.querySelector("#search");
const cards = [...document.querySelectorAll("#catalogue article")];
const empty = document.querySelector("#empty");
search.addEventListener("input", () => {
  const query = search.value.trim().toLowerCase();
  let visible = 0;
  for (const card of cards) {
    const match = (card.dataset.search + " " + card.textContent).toLowerCase().includes(query);
    card.hidden = !match;
    if (match) visible++;
  }
  empty.hidden = visible !== 0;
});
