// This file makes the teacher page work.
// Visible text uses t("key"), and dates and percentages are formatted for the chosen language.

// The "locale" tells the browser how to write dates and numbers.
function currentLocale() {
  return currentLanguage() === "ru" ? "ru-RU" : "en-GB";
}

// Turn the stored ISO date (2026-11-13T14:05:00) into a readable date for this language.
function formatDate(isoText) {
  if (!isoText) {
    return "-";   // older results have no date
  }
  return new Date(isoText).toLocaleString(currentLocale(), {
    dateStyle: "medium",
    timeStyle: "short",
  });
}

// Turn 0.5 into "50%" (English) or "50 %" (Russian).
function formatPercent(score, total) {
  if (!total) {
    return "-";
  }
  return new Intl.NumberFormat(currentLocale(), { style: "percent" }).format(score / total);
}

// Send the pasted text to the server. The server uses the regex importer to build the questions.
async function createQuiz() {
  const title = document.getElementById("quiz-title").value.trim();
  const text = document.getElementById("quiz-text").value;
  const message = document.getElementById("create-message");

  if (!title || !text.trim()) {
    message.className = "error";
    message.textContent = t("fill_in");
    return;
  }

  const response = await fetch("/api/quizzes/import", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: title, text: text }),
  });
  const data = await response.json();

  if (response.ok) {
    message.className = "ok";
    message.textContent = t("quiz_created", { count: data.count });
    document.getElementById("quiz-title").value = "";
    document.getElementById("quiz-text").value = "";
    loadQuizzes();
  } else {
    // If a line has the wrong format, the server explains which one (in English).
    message.className = "error";
    message.textContent = t("create_failed", { detail: data.detail });
  }
}

// Show the list of existing quizzes.
async function loadQuizzes() {
  const response = await fetch("/api/quizzes");
  const quizzes = await response.json();
  const list = document.getElementById("quiz-list");
  list.innerHTML = "";

  for (const quiz of quizzes) {
    const item = document.createElement("li");
    item.textContent = quiz.title + " (" + t("questions_count", { count: quiz.count }) + ")";
    list.appendChild(item);
  }
}

// Show the table of student results.
async function loadResults() {
  const response = await fetch("/api/results");
  const results = await response.json();
  const body = document.getElementById("results-body");
  body.innerHTML = "";

  document.getElementById("results-message").textContent =
    results.length === 0 ? t("no_results") : "";

  for (const result of results) {
    const row = document.createElement("tr");
    const values = [
      result.name,
      result.quiz,
      result.score + " / " + result.total,
      formatPercent(result.score, result.total),
      formatDate(result.date),
    ];
    for (const value of values) {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.appendChild(cell);
    }
    body.appendChild(row);
  }
}

// Called by i18n.js after the language changes: redraw the lists and the table.
function onLanguageChanged() {
  loadQuizzes();
  loadResults();
}

document.getElementById("create-btn").onclick = createQuiz;
document.getElementById("refresh-btn").onclick = loadResults;

// Set up the language chooser and start the page in the saved language.
const languageSelect = document.getElementById("lang-select");
languageSelect.value = currentLanguage();
languageSelect.onchange = () => setLanguage(languageSelect.value);
setLanguage(currentLanguage());