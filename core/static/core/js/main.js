document.addEventListener("DOMContentLoaded", function () {
  /* ---------- Syntax highlighting for sample-code blocks ---------- */
  if (typeof hljs !== "undefined") {
    hljs.highlightAll();
  }

  /* ---------- Navbar: blur-on-scroll + active link ---------- */
  const navbar = document.getElementById("navbar");
  const navLinks = document.querySelectorAll(".nav-link");
  const sections = document.querySelectorAll("section[id]");

  function onScroll() {
    navbar.classList.toggle("scrolled", window.scrollY > 24);

    let current = sections[0] && sections[0].id;
    sections.forEach((sec) => {
      const top = sec.getBoundingClientRect().top;
      if (top <= window.innerHeight * 0.4) current = sec.id;
    });
    navLinks.forEach((link) => {
      link.classList.toggle("active", link.dataset.section === current);
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile nav toggle ---------- */
  const navToggle = document.getElementById("navToggle");
  const navLinksList = document.getElementById("navLinks");
  if (navToggle) {
    navToggle.addEventListener("click", () => {
      const open = navLinksList.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    navLinksList.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        navLinksList.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      })
    );
  }

  /* ---------- Scroll reveals + skill bar fill ---------- */
  document.querySelectorAll(".skill-card, .project-card, .timeline-item, .cert-card").forEach((el) => {
    el.classList.add("reveal");
  });

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("in");

        // animate any skill bars inside this element
        entry.target.querySelectorAll(".skill-bar-fill").forEach((bar) => {
          const width = bar.getAttribute("data-width") || 0;
          requestAnimationFrame(() => (bar.style.width = width + "%"));
        });
        observer.unobserve(entry.target);
      });
    },
    { threshold: 0.15 }
  );
  document.querySelectorAll(".skill-card, .project-card, .timeline-item, .cert-card").forEach((el) => observer.observe(el));

  /* ---------- Certificate preview modal ---------- */
  const certModal = document.getElementById("certModal");
  if (certModal) {
    const backdrop = document.getElementById("certModalBackdrop");
    const closeBtn = document.getElementById("certModalClose");
    const titleEl = document.getElementById("certModalTitle");
    const bodyEl = document.getElementById("certModalBody");
    const downloadEl = document.getElementById("certModalDownload");

    function openCertModal(fileUrl, title, isPdf) {
      titleEl.textContent = title || "Certificate";
      downloadEl.href = fileUrl;
      bodyEl.innerHTML = isPdf
        ? `<iframe src="${fileUrl}" title="${title}"></iframe>`
        : `<img src="${fileUrl}" alt="${title}">`;
      certModal.classList.add("open");
      certModal.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
    }
    function closeCertModal() {
      certModal.classList.remove("open");
      certModal.setAttribute("aria-hidden", "true");
      bodyEl.innerHTML = "";
      document.body.style.overflow = "";
    }

    document.querySelectorAll(".cert-view-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        openCertModal(btn.dataset.file, btn.dataset.title, btn.dataset.pdf === "1");
      });
    });
    backdrop.addEventListener("click", closeCertModal);
    closeBtn.addEventListener("click", closeCertModal);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && certModal.classList.contains("open")) closeCertModal();
    });
  }

  /* ---------- Contact form: AJAX submit ---------- */
  const form = document.getElementById("contactForm");
  const status = document.getElementById("formStatus");

  if (form) {
    form.addEventListener("submit", async function (e) {
      e.preventDefault();
      const submitBtn = form.querySelector(".form-submit");
      const label = submitBtn.querySelector(".btn-label");
      const originalLabel = label.textContent;

      submitBtn.disabled = true;
      label.textContent = "Sending...";
      status.textContent = "";
      status.className = "form-status";

      try {
        const res = await fetch(form.action, {
          method: "POST",
          headers: { "X-Requested-With": "XMLHttpRequest" },
          body: new FormData(form),
        });
        const data = await res.json();

        if (data.ok) {
          status.textContent = data.message;
          status.classList.add("ok");
          form.reset();
        } else {
          const firstError = Object.values(data.errors || {})[0];
          status.textContent = (firstError && firstError[0] && firstError[0].message) || "Please check the form and try again.";
          status.classList.add("err");
        }
      } catch (err) {
        status.textContent = "Network error — please try again in a moment.";
        status.classList.add("err");
      } finally {
        submitBtn.disabled = false;
        label.textContent = originalLabel;
      }
    });
  }
});
