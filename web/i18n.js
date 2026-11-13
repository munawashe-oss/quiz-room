// This file loads the chosen language and fills the page with the right words.
// "i18n" is short for "internationalization".

let translations = {};

// Find the words for a key, for example t("submit").
// Values like {name} inside the text are replaced with real values.
function t(key, values = {}) {
  let text = translations[key] || key;
  for (const name in values) {
    text = text.replace("{" + name + "}", values[name]);
  }
  return text;
}

// The language the user chose last time (the browser remembers it), or English.
function currentLanguage() {
  return localStorage.getItem("lang") || "en";
}

// Download the language file and update every marked element on the page.
async function setLanguage(lang) {
  const response = await fetch("/locales/" + lang + ".json");
  translations = await response.json();
  localStorage.setItem("lang", lang);
  document.documentElement.lang = lang;
  document.title = t("title");

  // Elements with data-i18n="key" get their text replaced.
  for (const element of document.querySelectorAll("[data-i18n]")) {
    if (translations[element.dataset.i18n]) {
      element.textContent = t(element.dataset.i18n);
    }
  }
  // Same for input hints (placeholders).
  for (const element of document.querySelectorAll("[data-i18n-placeholder]")) {
    if (translations[element.dataset.i18nPlaceholder]) {
      element.placeholder = t(element.dataset.i18nPlaceholder);
    }
  }

  // Let the page redraw anything it builds itself (like the quiz buttons).
  if (typeof onLanguageChanged === "function") {
    onLanguageChanged();
  }
}