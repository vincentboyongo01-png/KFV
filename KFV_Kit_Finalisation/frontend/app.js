// Pour une démo locale, l'API tourne sur http://127.0.0.1:8000
const API = "http://127.0.0.1:8000";
const reportForm = document.querySelector("#reportForm");
reportForm.addEventListener("submit", async e => {
  e.preventDefault();
  const data = Object.fromEntries(new FormData(reportForm).entries());
  const box = document.querySelector("#reportResult");
  box.textContent = "Envoi en cours…";
  try {
    const res = await fetch(`${API}/api/reports`, {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
    const out = await res.json();
    if (!res.ok) throw new Error(out.detail || "Erreur lors de l'envoi.");
    box.innerHTML = `<div class="result"><b>Signalement enregistré dans le prototype.</b><pre>Référence : ${out.reference}\nCode privé : ${out.code_prive}\n\nConservez ces deux éléments. Le code privé ne sera plus affiché.</pre></div>`;
    reportForm.reset();
  } catch(err) { box.textContent = `${err.message} — vérifiez que le serveur KFV est démarré.`; }
});
document.querySelector("#trackForm").addEventListener("submit", async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(e.currentTarget).entries());
  const box = document.querySelector("#trackResult"); box.textContent = "Recherche…";
  try {
    const res = await fetch(`${API}/api/reports/${encodeURIComponent(d.ref)}?code=${encodeURIComponent(d.code)}`);
    const out = await res.json(); if (!res.ok) throw new Error(out.detail || "Dossier introuvable.");
    box.innerHTML = `<pre>Référence : ${out.ref}\nCatégorie : ${out.category}\nCommune : ${out.commune}\nService : ${out.service}\nStatut : ${out.status}\nDernière mise à jour : ${out.updated_at}\nRéponse : ${out.admin_note || "Aucune réponse enregistrée."}</pre>`;
  } catch(err) { box.textContent = err.message; }
});
