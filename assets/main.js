(() => {
  document.body.classList.add("js");

  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Nav: blur + garis saat halaman digulir
  const nav = document.getElementById("site-nav");
  if (nav) {
    const onScroll = () => nav.classList.toggle("is-scrolled", scrollY > 24);
    addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Hero: muncul baris per baris dengan stagger halus
  const heroLines = document.querySelectorAll(".hero-line");
  heroLines.forEach((el, i) => {
    if (reduced) el.classList.add("is-visible");
    else setTimeout(() => el.classList.add("is-visible"), 150 + i * 120);
  });

  // Scroll reveal: sekali per elemen
  const targets = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    targets.forEach((el) => el.classList.add("is-visible"));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting) {
        e.target.classList.add("is-visible");
        io.unobserve(e.target);
      }
    }
  }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
  targets.forEach((el) => io.observe(el));
})();