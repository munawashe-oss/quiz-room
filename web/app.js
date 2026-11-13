// This file makes the student page work. It talks to our server using fetch().
// Every visible message uses t("key") so it can appear in English or Russian.

let currentQuizId = null;   // which quiz the student is taking
let questionCount = 0;      // how many questions it has

// Show one screen and hide the other two.
function show(screenId) {
  for (const id of ["screen-list", "screen-quiz", "screen-result"]) {
    document.getElementById(id).hidden = (id !== screenId);
  }
}

// Ask the server for the list of quizzes and show one button for each.
async function loadQuizzes() {
  const response = await fetch("/api/quizzes");
  const quizzes = await response.json();
  const box = document.getElementById("quiz-list");
  box.innerHTML = "";

  if (quizzes.length === 0) {
    document.getElementById("list-message").textContent = t("no_quizzes");
    return;
  }
  document.getElementById("list-message").textContent = "";

  for (const quiz of quizzes) {
    const button = document.createElement("button");
    button.textContent = quiz.title + " (" + t("questions_count", { count: quiz.count }) + ")";
    button.onclick = () => startQuiz(quiz.id);
    box.appendChild(button);
  }
}

// Download one quiz and draw its questions with radio buttons.
async function startQuiz(quizId) {
  const name = document.getElementById("student-name").value.trim();
  if (!name) {
    document.getElementById("list-message").textContent = t("type_name_first");
    return;
  }

  const response = await fetch("/api/quizzes/" + quizId);
  const quiz = await response.json();
  currentQuizId = quizId;
  questionCount = quiz.questions.length;

  document.getElementById("quiz-title").textContent = quiz.title;
  const box = document.getElementById("questions");
  box.innerHTML = "";

  quiz.questions.forEach((question, i) => {
    const wrapper = document.createElement("div");
    wrapper.className = "question";

    const title = document.createElement("strong");
    title.textContent = (i + 1) + ". " + question.text;
    wrapper.appendChild(title);

    question.options.forEach((option, j) => {
      const label = document.createElement("label");
      label.className = "option";

      const radio = document.createElement("input");
      radio.type = "radio";
      radio.name = "q" + i;   // radios with the same name: only one can be chosen
      radio.value = j;        // the position of this option

      label.appendChild(radio);
      label.appendChild(document.createTextNode(" " + option));
      wrapper.appendChild(label);
    });

    box.appendChild(wrapper);
  });

  document.getElementById("quiz-message").textContent = "";
  show("screen-quiz");
}

// Collect the chosen answers, send them to the server, show the score.
async function submitAnswers() {
  const answers = [];
  for (let i = 0; i < questionCount; i++) {
    const chosen = document.querySelector('input[name="q' + i + '"]:checked');
    if (!chosen) {
      document.getElementById("quiz-message").textContent = t("answer_question", { number: i + 1 });
      return;
    }
    answers.push(Number(chosen.value));
  }

  const name = document.getElementById("student-name").value.trim();
  const response = await fetch("/api/quizzes/" + currentQuizId + "/attempts", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: name, answers: answers }),
  });
  const result = await response.json();

  document.getElementById("result-text").textContent =
    t("result_text", { name: name, score: result.score, total: result.total });
  show("screen-result");
}

// Called by i18n.js after the language changes: redraw the quiz buttons.
function onLanguageChanged() {
  loadQuizzes();
}

document.getElementById("submit-btn").onclick = submitAnswers;
document.getElementById("back-btn").onclick = () => { show("screen-list"); loadQuizzes(); };

// Set up the language chooser and start the page in the saved language.
const languageSelect = document.getElementById("lang-select");
languageSelect.value = currentLanguage();
languageSelect.onchange = () => setLanguage(languageSelect.value);
setLanguage(currentLanguage());