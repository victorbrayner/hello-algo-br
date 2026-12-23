// Point SVG figures at their ".dark.svg" variant while the dark palette is active.
(() => {
  const apply = () => {
    const dark = document.body.getAttribute("data-md-color-scheme") === "slate";
    document.querySelectorAll("img.animation-figure").forEach((img) => {
      const src = img.getAttribute("src");
      if (!src || !src.endsWith(".svg")) return;
      const light = src.replace(/\.dark\.svg$/, ".svg");
      const wanted = dark ? light.replace(/\.svg$/, ".dark.svg") : light;
      if (wanted !== src) img.setAttribute("src", wanted);
    });
  };
  new MutationObserver(apply).observe(document.body, {
    attributes: true,
    attributeFilter: ["data-md-color-scheme"],
  });
  apply();
})();
