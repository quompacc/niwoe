// NIWOE homepage: mode switch, the two layouts at the top and fade-in on
// scroll. Nothing else.
// The page works without this file: it then follows the system mode,
// keeps the first picture and shows everything at once.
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

	var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

	// ---- Two layouts at the top ----------------------------------------

	// Changes every five seconds until the reader picks one or stops it.
	// With reduced motion it only changes on request.
	var slides = document.querySelector(".slides");
	var bar = document.querySelector(".slide-bar");
	if (slides && bar) {
		var HOLD = 5000;
		var choices = bar.querySelectorAll(".slide-choice");
		var stop = bar.querySelector(".slide-stop");
		var pictures = slides.querySelectorAll("img");
		var shown = 0;
		var timer = 0;
		var running = !still;

		var show = function (n) {
			shown = n;
			slides.classList.toggle("is-second", n === 1);
			for (var k = 0; k < 2; k++) {
				choices[k].setAttribute("aria-pressed", String(k === n));
				pictures[k].setAttribute("aria-hidden", String(k !== n));
			}
		};
		var plan = function () {
			clearTimeout(timer);
			if (running && !document.hidden) timer = setTimeout(function () {
				if (pictures[1 - shown].complete) show(1 - shown);
				plan();
			}, HOLD);
		};
		var run = function (on) {
			running = on;
			stop.classList.toggle("is-still", !on);
			stop.setAttribute("aria-label", on ? stop.dataset.stop : stop.dataset.go);
			stop.title = on ? stop.dataset.stop : stop.dataset.go;
			plan();
		};
		choices[0].addEventListener("click", function () { show(0); run(false); });
		choices[1].addEventListener("click", function () { show(1); run(false); });
		stop.addEventListener("click", function () { run(!running); });
		document.addEventListener("visibilitychange", plan);
		pictures[1].loading = "eager";
		show(0);
		run(running);
		bar.hidden = false;
	}

	// ---- Fade in on scroll ---------------------------------------------

	var items = document.querySelectorAll(".reveal");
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
