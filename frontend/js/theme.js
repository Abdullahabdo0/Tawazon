/* Tawazon shared colour-theme controller.
   This file is intentionally loaded in <head> so the selected theme is set
   before the stylesheet is painted. It never changes language or direction. */
(function () {
  "use strict";

  const STORAGE_KEY = "tawazon_theme";
  const root = document.documentElement;
  const darkQuery = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  function storedTheme() {
    try {
      const value = localStorage.getItem(STORAGE_KEY);
      return value === "light" || value === "dark" ? value : null;
    } catch (_) {
      return null;
    }
  }

  function preferredTheme() {
    return storedTheme() || (darkQuery && darkQuery.matches ? "dark" : "light");
  }

  function isArabic() {
    return root.lang === "ar";
  }

  function icon(theme) {
    return theme === "dark"
      ? '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.2 14.3A8.5 8.5 0 0 1 9.7 3.8 8.5 8.5 0 1 0 20.2 14.3Z"/></svg>'
      : '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3v2.1m0 13.8V21m9-9h-2.1M5.1 12H3m15.36-6.36-1.49 1.49M7.13 16.87l-1.49 1.49m12.73 0-1.49-1.49M7.13 7.13 5.64 5.64M15.5 12a3.5 3.5 0 1 1-7 0 3.5 3.5 0 0 1 7 0Z"/></svg>';
  }

  function updateControls(theme) {
    const ar = isArabic();
    const activeLabel = ar ? (theme === "dark" ? "داكن" : "فاتح") : (theme === "dark" ? "Dark" : "Light");
    const actionLabel = ar
      ? (theme === "dark" ? "التبديل إلى الوضع الفاتح" : "التبديل إلى الوضع الداكن")
      : (theme === "dark" ? "Switch to light mode" : "Switch to dark mode");

    document.querySelectorAll(".theme-toggle").forEach(button => {
      button.dataset.theme = theme;
      button.setAttribute("aria-label", actionLabel);
      button.setAttribute("title", actionLabel);
      button.innerHTML = `<span class="theme-toggle-icon">${icon(theme)}</span><span class="theme-toggle-label">${activeLabel}</span>`;
    });
  }

  function apply(theme, persist) {
    const nextTheme = theme === "dark" ? "dark" : "light";
    root.dataset.theme = nextTheme;
    root.style.colorScheme = nextTheme;

    if (persist) {
      try { localStorage.setItem(STORAGE_KEY, nextTheme); } catch (_) { /* private browsing fallback */ }
    }

    if (document.readyState !== "loading") {
      updateControls(nextTheme);
      document.dispatchEvent(new CustomEvent("themechange", { detail: nextTheme }));
    }
  }

  // Set the attribute synchronously while the document head is parsed.
  apply(preferredTheme(), false);

  window.THEME = {
    toggle() {
      apply(root.dataset.theme === "dark" ? "light" : "dark", true);
    },
    set(theme) {
      apply(theme, true);
    },
    current() {
      return root.dataset.theme === "dark" ? "dark" : "light";
    },
    refresh() {
      updateControls(this.current());
    }
  };

  document.addEventListener("DOMContentLoaded", () => updateControls(window.THEME.current()));
  document.addEventListener("langchange", () => updateControls(window.THEME.current()));

  if (darkQuery) {
    darkQuery.addEventListener("change", event => {
      if (!storedTheme()) apply(event.matches ? "dark" : "light", false);
    });
  }

  window.addEventListener("storage", event => {
    if (event.key === STORAGE_KEY) apply(preferredTheme(), false);
  });
}());
