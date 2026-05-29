(function () {
  "use strict";

  const state = {
    search: "",
    habitat: "all",
    size: "all"
  };

  const els = {
    grid: document.getElementById("catalog-grid"),
    search: document.getElementById("search"),
    habitatFilters: document.getElementById("habitat-filters"),
    sizeFilters: document.getElementById("size-filters"),
    resultsCount: document.getElementById("results-count"),
    emptyState: document.getElementById("empty-state"),
    heroStats: document.getElementById("hero-stats"),
    modal: document.getElementById("fox-modal"),
    modalContent: document.getElementById("modal-content"),
    modalClose: document.getElementById("modal-close")
  };

  function init() {
    renderHeroStats();
    renderFilters();
    renderCatalog();
    bindEvents();
  }

  function renderHeroStats() {
    const habitats = new Set(FOXES.flatMap((f) => f.habitat));
    els.heroStats.innerHTML = `
      <div class="stat">
        <span class="stat-value">${FOXES.length}</span>
        <span class="stat-label">видов в каталоге</span>
      </div>
      <div class="stat">
        <span class="stat-value">${habitats.size}</span>
        <span class="stat-label">типов среды обитания</span>
      </div>
      <div class="stat">
        <span class="stat-value">3</span>
        <span class="stat-label">континента + острова</span>
      </div>
    `;
  }

  function renderFilters() {
    els.habitatFilters.innerHTML = HABITATS.map(
      (h) => `<button type="button" class="chip${h.id === "all" ? " active" : ""}" data-filter="habitat" data-value="${h.id}">${h.label}</button>`
    ).join("");

    els.sizeFilters.innerHTML = SIZES.map(
      (s) => `<button type="button" class="chip${s.id === "all" ? " active" : ""}" data-filter="size" data-value="${s.id}">${s.label}</button>`
    ).join("");
  }

  function filterFoxes() {
    const q = state.search.toLowerCase().trim();

    return FOXES.filter((fox) => {
      const matchSearch =
        !q ||
        fox.name.toLowerCase().includes(q) ||
        fox.latin.toLowerCase().includes(q) ||
        fox.description.toLowerCase().includes(q);

      const matchHabitat =
        state.habitat === "all" ||
        fox.habitat.includes(state.habitat) ||
        (state.habitat === "тундра" && fox.habitat.includes("арктика"));

      const matchSize = state.size === "all" || fox.size === state.size;

      return matchSearch && matchHabitat && matchSize;
    });
  }

  function renderCatalog() {
    const filtered = filterFoxes();

    els.resultsCount.textContent = `Показано ${filtered.length} из ${FOXES.length} видов`;

    if (filtered.length === 0) {
      els.grid.innerHTML = "";
      els.emptyState.hidden = false;
      return;
    }

    els.emptyState.hidden = true;
    els.grid.innerHTML = filtered
      .map(
        (fox, i) => `
      <article class="fox-card" data-id="${fox.id}" style="animation-delay: ${i * 0.05}s">
        <div class="fox-card__image-wrap">
          <img class="fox-card__image" src="${fox.image}" alt="${fox.name}" loading="lazy" width="640" height="480">
        </div>
        <div class="fox-card__body">
          <h2 class="fox-card__name">${fox.name}</h2>
          <p class="fox-card__latin">${fox.latin}</p>
          <p class="fox-card__desc">${fox.description}</p>
          <div class="fox-card__meta">
            <span class="tag">${capitalize(fox.size)}</span>
            ${fox.habitat.slice(0, 2).map((h) => `<span class="tag">${capitalize(h)}</span>`).join("")}
          </div>
        </div>
      </article>
    `
      )
      .join("");

    els.grid.querySelectorAll(".fox-card").forEach((card) => {
      card.addEventListener("click", () => openModal(card.dataset.id));
    });
  }

  function openModal(id) {
    const fox = FOXES.find((f) => f.id === id);
    if (!fox) return;

    els.modalContent.innerHTML = `
      <div class="modal-hero">
        <img src="${fox.image}" alt="${fox.name}">
        <div class="modal-hero-overlay"></div>
        <div class="modal-hero-text">
          <h2>${fox.name}</h2>
          <p class="latin">${fox.latin}</p>
        </div>
      </div>
      <div class="modal-body">
        <p class="modal-intro">${fox.description}</p>

        <div class="modal-grid">
          <div class="info-block">
            <h3>Длина тела</h3>
            <p>${fox.length}</p>
          </div>
          <div class="info-block">
            <h3>Хвост</h3>
            <p>${fox.tail}</p>
          </div>
          <div class="info-block">
            <h3>Вес</h3>
            <p>${fox.weight}</p>
          </div>
          <div class="info-block">
            <h3>Продолжительность жизни</h3>
            <p>${fox.lifespan}</p>
          </div>
          <div class="info-block">
            <h3>МСОП</h3>
            <p>${fox.iucnLabel}</p>
          </div>
          <div class="info-block">
            <h3>Размер</h3>
            <p>${capitalize(fox.size)}</p>
          </div>
        </div>

        <div class="modal-section">
          <h3>Ареал распространения</h3>
          <p>${fox.range}</p>
        </div>

        <div class="modal-section">
          <h3>Рацион</h3>
          <p>${fox.diet}</p>
        </div>

        <div class="modal-section">
          <h3>Внешний вид</h3>
          <p>${fox.appearance}</p>
        </div>

        <div class="modal-section">
          <h3>Поведение</h3>
          <p>${fox.behavior}</p>
        </div>

        <div class="modal-section">
          <h3>Интересные факты</h3>
          <ul class="modal-facts">
            ${fox.facts.map((f) => `<li>${f}</li>`).join("")}
          </ul>
        </div>

        <p class="modal-attribution">Фото: ${fox.imageCredit}</p>
      </div>
    `;

    els.modal.showModal();
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    els.modal.close();
    document.body.style.overflow = "";
  }

  function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
  }

  function bindEvents() {
    els.search.addEventListener("input", (e) => {
      state.search = e.target.value;
      renderCatalog();
    });

    document.querySelectorAll(".filter-chips").forEach((container) => {
      container.addEventListener("click", (e) => {
        const chip = e.target.closest(".chip");
        if (!chip) return;

        const filter = chip.dataset.filter;
        const value = chip.dataset.value;

        state[filter] = value;

        container.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
        chip.classList.add("active");

        renderCatalog();
      });
    });

    els.modalClose.addEventListener("click", closeModal);

    els.modal.addEventListener("click", (e) => {
      if (e.target === els.modal) closeModal();
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && els.modal.open) closeModal();
    });
  }

  init();
})();
