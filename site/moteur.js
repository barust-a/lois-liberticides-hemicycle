// Affiche la maquette sans l'outil de design : MODELE est l'arbre que build.py tire de maquette/Main.dc.html.
// Un nœud est un texte, ou { b: balise, a: attributs, c: enfants }. Les « {{chemin}} » sont lus dans renderVals().
const SVG = 'http://www.w3.org/2000/svg';
const lire = (chemin, vals) => chemin.split('.').reduce((o, k) => o == null ? o : o[k], vals);
const valeur = (texte, vals) => {
  const seul = texte.match(/^\{\{([^}]*)\}\}$/);
  return seul ? lire(seul[1], vals) : texte.replace(/\{\{([^}]*)\}\}/g, (_, c) => lire(c, vals) ?? '');
};

// Déplie les sc-for et les sc-if en une liste plate de [nœud, valeurs].
const deplier = (enfants, vals, out = []) => {
  for (const n of enfants) {
    if (n.b === 'sc-if') { if (valeur(n.a.value, vals)) deplier(n.c, vals, out); }
    else if (n.b === 'sc-for') for (const x of valeur(n.a.list, vals) || []) deplier(n.c, Object.assign(Object.create(vals), { [n.a.as]: x }), out);
    else out.push([n, vals]);
  }
  return out;
};

const poser = (el, nom, v) => {
  if (nom === 'ref') { if (el.ref !== v) { el.ref = v; v(el); } }
  else if (nom.startsWith('on')) el[nom === 'onchange' ? 'oninput' : nom] = v;
  else if (nom === 'value') { if (el.value !== v) el.value = v; }
  else if (nom === 'disabled') el.disabled = !!v;
  else if (el.getAttribute(nom) !== String(v ?? '')) el.setAttribute(nom, v ?? '');
};

// Met à jour les enfants de `parent` en gardant les éléments déjà là : le focus et le défilement sont conservés.
const afficher = (parent, enfants, vals) => {
  let el = parent.firstChild;
  for (const [n, v] of deplier(enfants, vals)) {
    // Un élément qui n'est plus affiché est retiré ; s'il l'est encore plus loin, on insère avant lui.
    let garde = el;
    while (garde && garde.modele !== n) garde = garde.nextSibling;
    if (garde) while (el !== garde) { const suivant = el.nextSibling; el.remove(); el = suivant; }
    else {
      garde = typeof n === 'string' ? document.createTextNode('') : n.b === 'svg' || parent.namespaceURI === SVG ? document.createElementNS(SVG, n.b) : document.createElement(n.b);
      garde.modele = n;
      parent.insertBefore(garde, el);
    }
    if (typeof n === 'string') { const t = String(valeur(n, v) ?? ''); if (garde.data !== t) garde.data = t; }
    else {
      for (const nom in n.a) if (!garde.pret || n.a[nom].includes('{{')) poser(garde, nom, valeur(n.a[nom], v));
      garde.pret = true;
      afficher(garde, n.c, v);
    }
    el = garde.nextSibling;
  }
  while (el) { const suivant = el.nextSibling; el.remove(); el = suivant; }
};

class DCLogic {
  constructor(props) { this.props = props; }
  setState(x) {
    Object.assign(this.state, x);
    if (this.attente) return;
    this.attente = true;
    queueMicrotask(() => { this.attente = false; this.dessiner(); });
  }
  dessiner() { afficher(this.racine, MODELE, this.renderVals()); }
  monter(racine) { this.racine = racine; this.dessiner(); this.componentDidMount(); }
}
