// Small frontend helpers: trigger simple animations and enhance forms
document.addEventListener("DOMContentLoaded", function () {
  // Re-run animations by adding classes with small delays
  document
    .querySelectorAll(
      ".animate-fade-in, .animate-slide-in-down, .animate-fade-in-up, .animate-zoom-in"
    )
    .forEach(function (el, idx) {
      setTimeout(function () {
        el.classList.add("is-visible");
      }, idx * 70);
    });

  // Simple form submit prevention if required fields missing (progressive enhancement)
  document.querySelectorAll("form").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      // find required inputs
      var invalid = Array.from(form.querySelectorAll("[required]")).some(
        function (inp) {
          return !inp.value || inp.value.trim() === "";
        }
      );
      if (invalid) {
        e.preventDefault();
        alert("Veuillez remplir tous les champs requis.");
      }
    });
  });

  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener("click", function (e) {
      var target = document.querySelector(a.getAttribute("href"));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
  });

  // Mobile menu toggle
  var menuToggle = document.getElementById("menu-toggle");
  var menu = document.querySelector(".menu");
  if (menuToggle && menu) {
    menuToggle.addEventListener("click", function () {
      // add small animation class
      menu.classList.toggle("menu-open");
      menu.classList.toggle("is-open");
      menuToggle.classList.toggle("is-open");
    });
  }

  // Dismissible alerts
  document.querySelectorAll(".alert .close").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var alert = btn.closest(".alert");
      if (alert) {
        alert.style.opacity = "0";
        setTimeout(function () {
          alert.remove();
        }, 200);
      }
    });
  });
});
