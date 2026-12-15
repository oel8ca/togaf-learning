"use strict";

(() => {
  // Keep the original key so saved version 1 checkboxes migrate in place.
  const storageKey = "togaf-study-desk-progress-v1";
  const documents = [...document.querySelectorAll(".document")];
  const tasks = [...document.querySelectorAll("[data-task]")];
  const taskIds = new Set(tasks.map((task) => task.dataset.task));
  const navigation = [...document.querySelectorAll(".nav-link")];
  const status = document.getElementById("storage-status");
  const sourceDefaults = Object.fromEntries(tasks.map((task) => [task.dataset.task, task.checked]));
  const dailySessions = tasks.filter((task) => task.hasAttribute("data-study-day")).map((task) => ({
    id: task.dataset.task,
    week: Number(task.closest("[data-week]").id.split("-")[1]),
    day: Number(task.dataset.studyDay),
    text: task.nextElementSibling.querySelector(".task-description").textContent,
    source: task,
  }));
  const dailyIds = new Set(dailySessions.map((session) => session.id));
  const startInput = document.getElementById("start-date");
  const filterInput = document.getElementById("task-filter");
  const weekInput = document.getElementById("week-filter");
  const dateFormatter = new Intl.DateTimeFormat(undefined, { weekday: "short", month: "short", day: "numeric" });
  let state = emptyState();

  function emptyState() {
    return { tasks: { ...sourceDefaults }, startDate: "", dueDates: {}, completedAt: {} };
  }

  function localDate(date = new Date()) {
    return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
  }

  function parseDate(value) {
    if (typeof value !== "string" || !/^20\d{2}-\d{2}-\d{2}$/.test(value)) return null;
    const [year, month, day] = value.split("-").map(Number);
    const date = new Date(year, month - 1, day, 12);
    return localDate(date) === value ? date : null;
  }

  function addDays(value, days) {
    const date = parseDate(value);
    if (!date) return "";
    date.setDate(date.getDate() + days);
    return localDate(date);
  }

  function formatDate(value) {
    const date = parseDate(value);
    return date ? dateFormatter.format(date) : "No date set";
  }

  function readProgress(value) {
    if (!value || ![1, 2].includes(value.version) || !isRecord(value.tasks)) {
      throw new Error("Unsupported progress file");
    }
    const next = emptyState();
    for (const [id, checked] of Object.entries(value.tasks)) {
      if (taskIds.has(id)) {
        if (typeof checked !== "boolean") throw new Error("Invalid checkbox value");
        next.tasks[id] = checked;
      }
    }
    if (value.version === 2) {
      if (value.startDate !== "" && (!parseDate(value.startDate) || value.startDate > "2099-11-06")) throw new Error("Invalid start date");
      if (!isRecord(value.dueDates) || !isRecord(value.completedAt)) throw new Error("Invalid task details");
      next.startDate = value.startDate;
      for (const [id, date] of Object.entries(value.dueDates)) {
        if (dailyIds.has(id)) {
          if (!parseDate(date)) throw new Error("Invalid task date");
          next.dueDates[id] = date;
        }
      }
      for (const [id, timestamp] of Object.entries(value.completedAt)) {
        if (taskIds.has(id)) {
          if (typeof timestamp !== "string" || !Number.isFinite(Date.parse(timestamp))) throw new Error("Invalid completion timestamp");
          if (next.tasks[id]) next.completedAt[id] = timestamp;
        }
      }
    }
    return next;
  }

  function isRecord(value) {
    return value !== null && typeof value === "object" && !Array.isArray(value);
  }

  function payload() {
    return { version: 2, exportedAt: new Date().toISOString(), ...state };
  }

  function save() {
    try {
      localStorage.setItem(storageKey, JSON.stringify(payload()));
      status.textContent = "Calendar and progress saved in this browser. Export a weekly backup; no automatic cloud sync.";
    } catch {
      status.textContent = "Browser storage is unavailable or full. Your calendar works for this session; export progress before closing.";
    }
  }

  function plannedDate(session) {
    return addDays(state.startDate, (session.week - 1) * 7 + session.day - 1);
  }

  function dueDate(session) {
    return state.dueDates[session.id] || plannedDate(session);
  }

  function sessionStatus(session, today) {
    if (state.tasks[session.id]) return "done";
    const due = dueDate(session);
    if (!due) return "undated";
    if (due < today) return "overdue";
    return due === today ? "today" : "upcoming";
  }

  function updateProgress() {
    const done = dailySessions.filter((session) => state.tasks[session.id]).length;
    const progress = document.getElementById("program-progress");
    progress.max = dailySessions.length || 1;
    progress.value = done;
    document.getElementById("progress-label").textContent = `${done} / ${dailySessions.length} completed`;
    navigation.forEach((link) => {
      const sessions = dailySessions.filter((session) => `week-${session.week}` === link.dataset.route);
      const count = sessions.filter((session) => state.tasks[session.id]).length;
      const indicator = link.querySelector(".nav-state");
      indicator.textContent = sessions.length ? `${count}/${sessions.length}${count === sessions.length ? " ✓" : ""}` : "";
      indicator.setAttribute("aria-hidden", "false");
      if (sessions.length) indicator.setAttribute("aria-label", `${count} of ${sessions.length} daily sessions completed`);
    });
    renderCalendar();
  }

  function applyProgress() {
    tasks.forEach((task) => { task.checked = state.tasks[task.dataset.task] === true; });
    startInput.value = state.startDate;
    updateProgress();
  }

  function setTask(id, checked) {
    state.tasks[id] = checked;
    if (checked) state.completedAt[id] = new Date().toISOString();
    else delete state.completedAt[id];
    const source = tasks.find((task) => task.dataset.task === id);
    if (source) source.checked = checked;
    save();
    updateProgress();
  }

  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function renderCalendar() {
    const today = localDate();
    const done = dailySessions.filter((session) => state.tasks[session.id]).length;
    document.getElementById("count-done").textContent = done;
    document.getElementById("count-todo").textContent = dailySessions.length - done;
    document.getElementById("count-overdue").textContent = dailySessions.filter((session) => sessionStatus(session, today) === "overdue").length;
    document.getElementById("count-today").textContent = dailySessions.filter((session) => sessionStatus(session, today) === "today").length;
    const scheduleStatus = document.getElementById("schedule-status");
    scheduleStatus.textContent = state.startDate
      ? `Planned route: ${formatDate(state.startDate)} ${state.startDate.slice(0, 4)} → ${formatDate(addDays(state.startDate, 55))} ${addDays(state.startDate, 55).slice(0, 4)}. Today: ${formatDate(today)}. Individually moved dates can extend the route.`
      : "Choose a start date to assign dates to all eight weeks. You can already check off completed work.";
    const sorted = [...dailySessions].sort((a, b) => (dueDate(a) || "9999").localeCompare(dueDate(b) || "9999") || a.week - b.week || a.day - b.day);
    const next = sorted.find((session) => !state.tasks[session.id]);
    const nextContainer = document.getElementById("next-session");
    nextContainer.replaceChildren();
    if (next) {
      nextContainer.append(element("strong", "", "Next unfinished session: "));
      const link = element("a", "", `Week ${next.week}, Day ${next.day} · ${formatDate(dueDate(next))}`);
      link.href = `#${next.id}`;
      nextContainer.append(link);
    } else nextContainer.textContent = "All 56 daily sessions are complete. Review your workbook and both exam-readiness gates.";

    const grid = document.getElementById("calendar-grid");
    grid.replaceChildren();
    for (let week = 1; week <= 8; week += 1) {
      const row = element("div", "calendar-week");
      const weekHeading = element("a", "calendar-week-heading", `W${week}`);
      weekHeading.href = `#week-${week}`;
      weekHeading.setAttribute("aria-label", `Open Week ${week} study guide`);
      row.append(weekHeading);
      dailySessions.filter((session) => session.week === week).forEach((session) => {
        const statusName = sessionStatus(session, today);
        const button = element("button", `calendar-day is-${statusName}`);
        button.type = "button";
        button.dataset.session = session.id;
        button.append(element("span", "calendar-day-label", `D${session.day}`));
        button.append(element("span", "calendar-day-date", dueDate(session) ? formatDate(dueDate(session)) : "Set date"));
        const stateLabel = { done: "Done", overdue: "Overdue", today: "Today", upcoming: session.day === 7 ? "Rest / review" : "To do", undated: "Undated" }[statusName];
        button.append(element("span", "calendar-day-status", stateLabel));
        if (state.dueDates[session.id]) button.append(element("span", "calendar-moved", "Moved"));
        button.setAttribute("aria-label", `Week ${week}, Day ${session.day}, ${formatDate(dueDate(session))}, ${stateLabel}${state.dueDates[session.id] ? ", moved" : ""}`);
        if (dueDate(session) === today) button.setAttribute("aria-current", "date");
        row.append(button);
      });
      grid.append(row);
    }
    renderTaskList(today);
  }

  function renderTaskList(today = localDate()) {
    const list = document.getElementById("daily-task-list");
    list.replaceChildren();
    const visible = dailySessions.filter((session) => {
      const statusName = sessionStatus(session, today);
      const matchesWeek = weekInput.value === "all" || Number(weekInput.value) === session.week;
      const matchesStatus = filterInput.value === "all" || (filterInput.value === "todo" ? !state.tasks[session.id] : statusName === filterInput.value);
      return matchesWeek && matchesStatus;
    }).sort((a, b) => (dueDate(a) || "9999").localeCompare(dueDate(b) || "9999") || a.week - b.week || a.day - b.day);
    document.getElementById("task-list-status").textContent = `${visible.length} session${visible.length === 1 ? "" : "s"} shown. ${filterInput.options[filterInput.selectedIndex].text}.`;
    if (!visible.length) {
      const message = filterInput.value === "overdue" ? "No overdue sessions in this selection. Check Due today or To do for your next activity."
        : filterInput.value === "today" ? "No unfinished sessions due today in this selection. Check To do, or use today for rest and review."
          : filterInput.value === "done" ? "No completed sessions in this selection yet. Check off a session after completing it."
            : "No sessions match these filters. Select Show all sessions to see the full route.";
      list.append(element("p", "calendar-empty", message));
    }
    visible.forEach((session) => {
      const card = element("section", `session-card is-${sessionStatus(session, today)}`);
      card.id = `session-${session.id}`;
      card.setAttribute("aria-label", `Week ${session.week}, Day ${session.day}`);
      const top = element("div", "session-heading");
      const label = element("label", "session-check");
      const checkbox = element("input");
      checkbox.type = "checkbox";
      checkbox.dataset.sessionTask = session.id;
      checkbox.checked = state.tasks[session.id];
      label.append(checkbox, element("span", "", `Week ${session.week} · Day ${session.day}${session.day === 7 ? " · Rest / catch-up" : ""}`));
      top.append(label, element("span", "session-due", formatDate(dueDate(session))));
      const content = element("p", "session-description", session.text.replace(/^Day [1-7](?: · [^:]+)?:\s*/, ""));
      card.append(top, content);
      const references = session.source.nextElementSibling.querySelector(".task-references");
      if (references) card.append(references.cloneNode(true));
      if (state.tasks[session.id]) {
        const timestamp = state.completedAt[session.id];
        card.append(element("p", "session-completed", timestamp ? `Completed ${new Date(timestamp).toLocaleString()}` : "Completed · date not recorded in the older backup"));
      }
      const actions = element("div", "session-actions");
      const open = element("a", "", "Open session in weekly guide →");
      open.href = `#${session.id}`;
      actions.append(open);
      const form = element("form", "session-date-form");
      form.dataset.reschedule = session.id;
      const dateLabel = element("label", "", "Due date ");
      const input = element("input");
      input.type = "date";
      input.min = "2000-01-01";
      input.max = "2099-12-31";
      input.required = true;
      input.value = dueDate(session);
      dateLabel.append(input);
      const saveDate = element("button", "", "Save date");
      saveDate.type = "submit";
      const reset = element("button", "", "Use planned date");
      reset.type = "button";
      reset.dataset.resetDate = session.id;
      reset.disabled = !state.dueDates[session.id];
      form.append(dateLabel, saveDate, reset);
      actions.append(form);
      card.append(actions);
      list.append(card);
    });
  }

  try {
    const stored = localStorage.getItem(storageKey);
    if (stored) state = readProgress(JSON.parse(stored));
  } catch {
    status.textContent = "Saved progress could not be loaded. Import a valid backup, or track this session and export before closing.";
  }
  applyProgress();

  tasks.forEach((task) => task.addEventListener("change", () => setTask(task.dataset.task, task.checked)));

  document.getElementById("schedule-form").addEventListener("submit", (event) => {
    event.preventDefault();
    if (!parseDate(startInput.value) || startInput.value > "2099-11-06") return;
    state.startDate = startInput.value;
    save();
    updateProgress();
  });
  document.getElementById("start-today").addEventListener("click", () => {
    state.startDate = localDate();
    startInput.value = state.startDate;
    save();
    updateProgress();
  });
  [filterInput, weekInput].forEach((input) => input.addEventListener("change", () => renderTaskList()));
  document.getElementById("clear-task-filters").addEventListener("click", () => {
    filterInput.value = "all";
    weekInput.value = "all";
    renderTaskList();
  });
  document.getElementById("calendar-grid").addEventListener("click", (event) => {
    const button = event.target.closest("[data-session]");
    if (!button) return;
    const session = dailySessions.find((item) => item.id === button.dataset.session);
    weekInput.value = String(session.week);
    filterInput.value = "all";
    renderTaskList();
    const target = document.getElementById(`session-${session.id}`);
    target.scrollIntoView({ block: "center" });
    target.querySelector("input").focus({ preventScroll: true });
  });
  const taskList = document.getElementById("daily-task-list");
  taskList.addEventListener("change", (event) => {
    const input = event.target;
    if (!input.dataset.sessionTask) return;
    const id = input.dataset.sessionTask;
    const previousPosition = [...taskList.querySelectorAll("[data-session-task]")].indexOf(input);
    setTask(id, input.checked);
    const remaining = [...taskList.querySelectorAll("[data-session-task]")];
    const same = remaining.find((item) => item.dataset.sessionTask === id);
    const next = same || remaining[Math.min(previousPosition, remaining.length - 1)] || filterInput;
    next.focus({ preventScroll: true });
  });
  taskList.addEventListener("submit", (event) => {
    const form = event.target;
    if (!form.dataset.reschedule) return;
    event.preventDefault();
    const date = form.querySelector("input[type=date]").value;
    if (!parseDate(date)) return;
    state.dueDates[form.dataset.reschedule] = date;
    save();
    updateProgress();
    const card = document.getElementById(`session-${form.dataset.reschedule}`);
    if (card) card.querySelector("input").focus({ preventScroll: true });
    else filterInput.focus({ preventScroll: true });
  });
  taskList.addEventListener("click", (event) => {
    const button = event.target.closest("[data-reset-date]");
    if (!button) return;
    const id = button.dataset.resetDate;
    delete state.dueDates[id];
    save();
    updateProgress();
    const card = document.getElementById(`session-${id}`);
    if (card) card.querySelector("input").focus({ preventScroll: true });
    else filterInput.focus({ preventScroll: true });
  });

  function showPage(focus = false) {
    const requested = location.hash.slice(1) || "calendar";
    const targetTask = tasks.find((task) => task.id === requested);
    const selected = (targetTask && targetTask.closest(".document")) || documents.find((item) => item.id === requested) || documents[0];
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
    if (targetTask) {
      targetTask.scrollIntoView({ block: "center" });
      targetTask.focus({ preventScroll: true });
    } else if (focus) {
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
    link.download = `togaf-progress-${localDate()}.json`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status.textContent = "Progress export requested. Keep the downloaded JSON backup to restore your calendar and checkboxes.";
  });

  document.getElementById("import-progress").addEventListener("change", async (event) => {
    const file = event.target.files && event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 1000000) throw new Error("File too large");
      const imported = readProgress(JSON.parse(await file.text()));
      if (!window.confirm("Replace the current calendar and checkbox progress with this backup? Export first if you need to keep it.")) return;
      state = imported;
      applyProgress();
      save();
    } catch {
      status.textContent = "Could not import progress. Choose a valid study-desk version 1 or 2 JSON export under 1 MB. Existing progress was kept.";
    } finally {
      event.target.value = "";
    }
  });

  window.addEventListener("storage", (event) => {
    if (event.key !== storageKey) return;
    try {
      state = event.newValue ? readProgress(JSON.parse(event.newValue)) : emptyState();
      applyProgress();
      status.textContent = "Progress refreshed from another tab on this site. No cross-device cloud sync.";
    } catch {
      status.textContent = "Another tab saved unreadable progress. This tab kept its current session; export a backup.";
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) updateProgress();
  });
  let displayedDay = localDate();
  window.setInterval(() => {
    if (localDate() !== displayedDay) {
      displayedDay = localDate();
      updateProgress();
    }
  }, 60000);
  document.getElementById("print-page").addEventListener("click", () => window.print());
})();
