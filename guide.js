"use strict";

(() => {
  const storageKey = "togaf-study-desk-progress-v1";
  const documents = [...document.querySelectorAll(".document")];
  const tasks = [...document.querySelectorAll("[data-task]")];
  const taskIds = new Set(tasks.map((task) => task.dataset.task));
  const navigation = [...document.querySelectorAll(".nav-link")];
  const status = document.getElementById("storage-status");
  const weeklyTasks = tasks.filter((task) => task.closest("[data-week]"));
  const sourceDefaults = Object.fromEntries(tasks.map((task) => [task.dataset.task, task.checked]));
  let state = { ...sourceDefaults };

  function readProgress(value) {
    if (!value || value.version !== 1 || !value.tasks || typeof value.tasks !== "object" || Array.isArray(value.tasks)) {
      throw new Error("Unsupported progress file");
    }
    const next = { ...sourceDefaults };
    for (const [id, checked] of Object.entries(value.tasks)) {
      if (taskIds.has(id)) {
        if (typeof checked !== "boolean") throw new Error("Invalid checkbox value");
        next[id] = checked;
      }
    }
    return next;
  }

  function payload() {
    return { version: 1, exportedAt: new Date().toISOString(), tasks: state };
  }

  function save() {
    try {
      localStorage.setItem(storageKey, JSON.stringify(payload()));
      status.textContent = "Progress saved in this browser. Export a backup; completion is not an exam score.";
    } catch {
      status.textContent = "Browser storage is unavailable or full. Your checks work for this session; export progress before closing.";
    }
  }

  function updateProgress() {
    const done = weeklyTasks.filter((task) => task.checked).length;
    const progress = document.getElementById("program-progress");
    progress.max = weeklyTasks.length || 1;
    progress.value = done;
    document.getElementById("progress-label").textContent = `${done} / ${weeklyTasks.length} checked`;
    navigation.forEach((link) => {
      const article = documents.find((item) => item.id === link.dataset.route);
      const weekTasks = article && article.hasAttribute("data-week") ? [...article.querySelectorAll("[data-task]")] : [];
      link.querySelector(".nav-state").textContent = weekTasks.length && weekTasks.every((task) => task.checked) ? "✓" : "";
    });
  }

  function applyProgress() {
    tasks.forEach((task) => { task.checked = state[task.dataset.task] === true; });
    updateProgress();
  }

  try {
    const stored = localStorage.getItem(storageKey);
    if (stored) state = readProgress(JSON.parse(stored));
  } catch {
    status.textContent = "Saved progress could not be loaded. Use a valid exported backup to restore it, or track this session and export before closing.";
  }
  applyProgress();

  tasks.forEach((task) => task.addEventListener("change", () => {
    state[task.dataset.task] = task.checked;
    save();
    updateProgress();
  }));

  function showPage(focus = false) {
    const requested = location.hash.slice(1) || "start";
    const selected = documents.find((item) => item.id === requested) || documents[0];
    documents.forEach((item) => { item.hidden = item !== selected; });
    navigation.forEach((link) => {
      if (link.dataset.route === selected.id) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    });
    document.querySelectorAll(".phase-track a").forEach((link) => {
      if (link.hash === `#${selected.id}`) link.setAttribute("aria-current", "step");
      else link.removeAttribute("aria-current");
    });
    document.title = `${selected.getAttribute("aria-label")} · TOGAF study desk`;
    if (focus) {
      document.getElementById("content").focus({ preventScroll: true });
      document.getElementById("content").scrollIntoView({ block: "start" });
    }
  }
  window.addEventListener("hashchange", () => showPage(true));
  showPage();

  document.getElementById("nav-search").addEventListener("input", (event) => {
    const query = event.target.value.trim().toLocaleLowerCase();
    navigation.forEach((link) => { link.hidden = !link.textContent.toLocaleLowerCase().includes(query); });
    document.getElementById("no-results").hidden = navigation.some((link) => !link.hidden);
  });

  document.getElementById("export-progress").addEventListener("click", () => {
    const url = URL.createObjectURL(new Blob([JSON.stringify(payload(), null, 2)], { type: "application/json" }));
    const link = document.createElement("a");
    link.href = url;
    link.download = `togaf-progress-${new Date().toISOString().slice(0, 10)}.json`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status.textContent = "Progress export requested. Keep the downloaded JSON file to restore these checkboxes later.";
  });

  document.getElementById("import-progress").addEventListener("change", async (event) => {
    const file = event.target.files && event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 1000000) throw new Error("File too large");
      const imported = readProgress(JSON.parse(await file.text()));
      if (!window.confirm("Replace the current checkbox progress with this backup?")) return;
      state = imported;
      applyProgress();
      save();
    } catch {
      status.textContent = "Could not import progress. Choose a valid study-desk version 1 JSON export under 1 MB. Existing progress was kept.";
    } finally {
      event.target.value = "";
    }
  });

  document.getElementById("print-page").addEventListener("click", () => window.print());
})();
