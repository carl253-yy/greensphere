const menuToggle = document.querySelector(".menu-toggle");
const siteNav = document.querySelector(".site-nav");

if (menuToggle && siteNav) {
  menuToggle.addEventListener("click", () => {
    const expanded = menuToggle.getAttribute("aria-expanded") === "true";
    menuToggle.setAttribute("aria-expanded", String(!expanded));
    siteNav.classList.toggle("is-open", !expanded);
  });

  siteNav.addEventListener("click", (event) => {
    if (event.target instanceof Element && event.target.closest("a")) {
      menuToggle.setAttribute("aria-expanded", "false");
      siteNav.classList.remove("is-open");
    }
  });
}

document.querySelectorAll("[data-carousel]").forEach((carousel) => {
  const slides = Array.from(carousel.querySelectorAll("[data-carousel-slide]"));
  const indicators = Array.from(carousel.querySelectorAll("[data-carousel-go]"));
  const previous = carousel.querySelector("[data-carousel-prev]");
  const next = carousel.querySelector("[data-carousel-next]");
  const toggle = carousel.querySelector("[data-carousel-toggle]");

  if (slides.length < 2 || !previous || !next || !toggle) {
    return;
  }

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let currentIndex = 0;
  let userPaused = reducedMotion;
  let pointerInside = false;
  let focusInside = false;
  let timer;

  const showSlide = (index) => {
    currentIndex = (index + slides.length) % slides.length;
    slides.forEach((slide, slideIndex) => {
      slide.hidden = slideIndex !== currentIndex;
    });
    indicators.forEach((indicator, slideIndex) => {
      if (slideIndex === currentIndex) {
        indicator.classList.add("is-active");
        indicator.setAttribute("aria-current", "true");
      } else {
        indicator.classList.remove("is-active");
        indicator.removeAttribute("aria-current");
      }
    });
  };

  const updateTimer = () => {
    window.clearInterval(timer);
    if (!userPaused && !pointerInside && !focusInside && !document.hidden) {
      timer = window.setInterval(() => showSlide(currentIndex + 1), 6000);
    }
  };

  const setPaused = (paused) => {
    userPaused = paused;
    toggle.textContent = paused ? "▶" : "Ⅱ";
    toggle.setAttribute("aria-label", paused ? "Play slideshow" : "Pause slideshow");
    updateTimer();
  };

  previous.addEventListener("click", () => showSlide(currentIndex - 1));
  next.addEventListener("click", () => showSlide(currentIndex + 1));
  indicators.forEach((indicator) => {
    indicator.addEventListener("click", () => {
      showSlide(Number(indicator.dataset.carouselGo));
    });
  });
  toggle.addEventListener("click", () => setPaused(!userPaused));
  carousel.addEventListener("pointerenter", () => {
    pointerInside = true;
    updateTimer();
  });
  carousel.addEventListener("pointerleave", () => {
    pointerInside = false;
    updateTimer();
  });
  carousel.addEventListener("focusin", () => {
    focusInside = true;
    updateTimer();
  });
  carousel.addEventListener("focusout", () => {
    window.setTimeout(() => {
      focusInside = carousel.contains(document.activeElement);
      updateTimer();
    }, 0);
  });
  document.addEventListener("visibilitychange", updateTimer);
  setPaused(userPaused);
});

document.querySelectorAll("[data-email-form]").forEach((form) => {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const recipient = "greensphere001@gmail.com";
    const subject = form.dataset.subject || "Website enquiry";
    const body = Array.from(new FormData(form).entries())
      .map(([key, value]) => `${key}: ${value}`)
      .join("\n");
    const mailto = new URLSearchParams({ subject, body });
    window.location.href = `mailto:${recipient}?${mailto.toString()}`;
  });
});
