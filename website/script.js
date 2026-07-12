const menuButton = document.querySelector(".menu-button");
const navigation = document.querySelector(".site-nav");

if (menuButton && navigation) {
  menuButton.addEventListener("click", () => {
    const open = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!open));
    navigation.classList.toggle("open", !open);
  });

  navigation.addEventListener("click", (event) => {
    if (event.target instanceof HTMLAnchorElement) {
      menuButton.setAttribute("aria-expanded", "false");
      navigation.classList.remove("open");
    }
  });
}

const hypotheses = {
  h0: {
    status: "Control hypothesis",
    title: "No material gap",
    detail: "Existing standards and common implementations may already solve the scoped problem sufficiently.",
  },
  h1: {
    status: "Not established",
    title: "Structural gap",
    detail: "Material semantic or technical elements may be missing or incompatible in important scenarios.",
  },
  h2: {
    status: "Leading hypothesis",
    title: "Implementation gap",
    detail: "Semantics exist, but profiles, mappings, incentives or endpoint implementations may be incomplete.",
  },
  h3: {
    status: "Plausible",
    title: "Limited coverage gap",
    detail: "Coverage may be adequate for simple cases but incomplete for consumers, exceptions or complex allocations.",
  },
};

const tabs = [...document.querySelectorAll("[role='tab'][data-key]")];
const panel = document.querySelector("#panel-hypothesis");

function selectHypothesis(tab) {
  const key = tab.dataset.key;
  const hypothesis = hypotheses[key];
  if (!hypothesis || !panel) return;

  for (const item of tabs) {
    item.setAttribute("aria-selected", String(item === tab));
  }
  panel.setAttribute("aria-labelledby", tab.id);
  panel.innerHTML = `
    <div>
      <span class="hypothesis-status">${hypothesis.status}</span>
      <h3>${hypothesis.title}</h3>
    </div>
    <p>${hypothesis.detail}</p>
  `;
}

for (const tab of tabs) {
  tab.addEventListener("click", () => selectHypothesis(tab));
  tab.addEventListener("keydown", (event) => {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    const current = tabs.indexOf(tab);
    let next = current;
    if (event.key === 'ArrowLeft') next = (current - 1 + tabs.length) % tabs.length;
    if (event.key === 'ArrowRight') next = (current + 1) % tabs.length;
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = tabs.length - 1;
    tabs[next].focus();
    selectHypothesis(tabs[next]);
  });
}
