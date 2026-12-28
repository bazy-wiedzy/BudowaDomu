// Dotknięcie rysunku lub zdjęcia otwiera je na całym ekranie, w większej skali.
document.addEventListener("click", function (e) {
  var img = e.target;
  if (!img.matches || !img.matches(".md-content img") || img.closest("a")) return;
  var svg = /\.svg(\?|$)/.test(img.src), duzy = false;
  var tlo = document.createElement("div");
  tlo.className = "powieksz";
  tlo.setAttribute("role", "dialog");
  tlo.setAttribute("aria-label", img.alt || "Powiększony obraz");
  var zam = document.createElement("button");
  zam.type = "button"; zam.textContent = "Zamknij ✕";
  var ram = document.createElement("div");
  var k = document.createElement("img");
  k.src = img.src; k.alt = img.alt;
  function skala() {
    var w = window.innerWidth;
    k.style.width = duzy ? (svg ? Math.max(1100, w * 1.6) : w * 2.2) + "px" : (svg ? Math.min(Math.max(w, 720), 1100) : Math.min(w, 1100)) + "px";
  }
  function koniec() { tlo.remove(); document.documentElement.style.overflow = ""; document.removeEventListener("keydown", klawisz); img.focus && img.focus(); }
  function klawisz(ev) { if (ev.key === "Escape") koniec(); }
  k.addEventListener("click", function () { duzy = !duzy; skala(); });
  zam.addEventListener("click", koniec);
  ram.addEventListener("click", function (ev) { if (ev.target === ram) koniec(); });
  document.addEventListener("keydown", klawisz);
  skala(); ram.appendChild(k); tlo.appendChild(ram); tlo.appendChild(zam);
  document.body.appendChild(tlo); document.documentElement.style.overflow = "hidden"; zam.focus();
});
