// This file makes the teacher page work.

// Send the pasted text to the server. The server uses the regex importer to build the questions.
async function createQuiz() {
  const title = document.getElementById("quiz-title").value.trim();
  const text = document.getElementById("quiz-text").value;
  const message = document.getElementById("create-message");

  if (!title || !text.trim()) {
    message.className = "error";
    message.textContent = "Please type a title and at least one question.";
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
    message.textContent = "Quiz created with " + data.count + " questions.";
    document.getElementById("quiz-title").value = "";
    document.getElementById("quiz-text").value = "";
    loadQuizzes();
  } else {
    // If a line has the wrong format, the server explains which one.
    message.className = "error";
    message.textContent = "Could not create the quiz: " + data.detail;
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
    item.textContent = quiz.title + " (" + quiz.count + " questions)";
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
    results.length === 0 ? "No results yet." : "";

  for (const result of results) {
    const row = document.createElement("tr");
    const values = [result.name, result.quiz, result.score + " / " + result.total];
    for (const value of values) {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.appendChild(cell);
    }
    body.appendChild(row);
  }
}

document.getElementById("create-btn").onclick = createQuiz;
document.getElementById("refresh-btn").onclick = loadResults;

loadQuizzes();
loadResults();