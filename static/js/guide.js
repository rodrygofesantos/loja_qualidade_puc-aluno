document.addEventListener("DOMContentLoaded", () => {
  const root = document.querySelector("[data-guide]");
  if (!root) return;
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem("guia:" + k)) || {}; } catch (e) { return {}; } },
    set(k, v) { try { localStorage.setItem("guia:" + k, JSON.stringify(v)); } catch (e) { /* armazenamento indisponivel */ } },
  };

  const steps = root.querySelectorAll("[data-step-check]");
  const fill = root.querySelector("[data-progress-fill]");
  const text = root.querySelector("[data-progress-text]");
  const savedSteps = store.get("etapas");
  const updateProgress = () => {
    const done = [...steps].filter((c) => c.checked).length;
    if (fill) fill.style.width = (steps.length ? (done / steps.length) * 100 : 0) + "%";
    if (text) text.textContent = done + " de " + steps.length + " etapas concluídas";
  };
  steps.forEach((box) => {
    box.checked = !!savedSteps[box.dataset.stepCheck];
    box.closest(".step").classList.toggle("is-done", box.checked);
    box.addEventListener("change", () => {
      savedSteps[box.dataset.stepCheck] = box.checked;
      store.set("etapas", savedSteps);
      box.closest(".step").classList.toggle("is-done", box.checked);
      updateProgress();
    });
  });
  updateProgress();

  const savedDeliv = store.get("entrega");
  root.querySelectorAll("[data-deliv]").forEach((box) => {
    box.checked = !!savedDeliv[box.dataset.deliv];
    box.addEventListener("change", () => { savedDeliv[box.dataset.deliv] = box.checked; store.set("entrega", savedDeliv); });
  });

  root.querySelectorAll("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const original = button.textContent;
      try { await navigator.clipboard.writeText(button.dataset.copy); button.textContent = "Copiado!"; }
      catch (e) { button.textContent = "Selecione e copie"; }
      setTimeout(() => { button.textContent = original; }, 1500);
    });
  });
});
