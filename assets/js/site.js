// NIWOE homepage: mode switch and fade-in on scroll. Nothing else.
// The page works without this file: it then follows the system mode and
// shows everything at once.
(function () {
	"use strict";

	var root = document.documentElement;
	var KEY = "niwoe-mode";
	var dark = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

	function current() {
		var m = root.getAttribute("data-mode");
		if (m === "light" || m === "dark") return m;
		return dark && dark.matches ? "dark" : "light";
	}

	// ---- Mode switch ---------------------------------------------------

	var button = document.querySelector(".mode-switch");
	if (button) {
		var label = function () {
			var text = current() === "dark" ? button.dataset.toLight : button.dataset.toDark;
			button.setAttribute("aria-label", text);
			button.title = text;
		};
		button.addEventListener("click", function () {
			var next = current() === "dark" ? "light" : "dark";
			root.setAttribute("data-mode", next);
			try {
				localStorage.setItem(KEY, next);
			} catch (e) {
				// Storage blocked: the choice holds until the page is left.
			}
			label();
		});
		if (dark && dark.addEventListener) dark.addEventListener("change", label);
		label();
		button.hidden = false;
		var hint = document.querySelector(".modes__hint");
		if (hint) hint.hidden = false;
	}

	// ---- Fade in on scroll ---------------------------------------------

	var items = document.querySelectorAll(".reveal");
	var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
	if (still || !("IntersectionObserver" in window)) {
		for (var i = 0; i < items.length; i++) items[i].classList.add("is-in");
		return;
	}
	var seen = new IntersectionObserver(function (entries) {
		entries.forEach(function (entry) {
			if (entry.isIntersecting) {
				entry.target.classList.add("is-in");
				seen.unobserve(entry.target);
			}
		});
	}, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
	for (var j = 0; j < items.length; j++) seen.observe(items[j]);
})();
