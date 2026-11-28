const guide = document.querySelector(".mood-guide");

if (guide) {
  const choices = [...guide.querySelectorAll("[data-book]")];
  const art = guide.querySelector(".recommendation-art");
  const compass = art.getAttribute("src");
  const prompt = guide.querySelector(".mood-prompt");
  const result = guide.querySelector(".mood-result");
  const title = guide.querySelector(".recommendation-title");
  const copy = guide.querySelector(".recommendation-copy");
  const link = guide.querySelector(".recommendation-link");
  let selected;

  guide.hidden = false;

  function highlight(choice) {
    for (const button of choices) {
      button.setAttribute("aria-pressed", String(button === choice));
    }
    document.querySelector(".book[data-selected]")?.removeAttribute("data-selected");
    selected = choice;
  }

  for (const button of choices) {
    button.addEventListener("click", () => {
      const book = document.getElementById(button.dataset.book);
      highlight(button);
      book.setAttribute("data-selected", "");
      title.textContent = book.querySelector("h3").textContent;
      copy.textContent = book.dataset.reason;
      link.href = "#" + book.id;
      link.textContent = "Explore " + title.textContent;
      art.src = button.querySelector("img").src;
      prompt.hidden = true;
      result.hidden = false;
      title.focus();
    });
  }

  guide.querySelector(".mood-reset").addEventListener("click", () => {
    selected.focus();
    highlight(null);
    result.hidden = true;
    prompt.hidden = false;
    art.src = compass;
  });

  for (const anchor of guide.querySelectorAll("a")) {
    anchor.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      const target = document.getElementById(anchor.hash.slice(1));
      requestAnimationFrame(() => target.querySelector("h2, h3").focus({preventScroll: true}));
    });
  }
}
