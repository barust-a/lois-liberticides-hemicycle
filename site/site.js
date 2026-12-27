// Ce que le site ajoute à la maquette : une adresse par loi (#id-de-la-loi), #controversees, et le bouton retour du téléphone.
const adresseLoi = id => '#' + id.replace(/_/g, '-');
const adresseListe = set => set === 'c' ? '#controversees' : location.pathname + location.search;
const cible = () => {
  let h = location.hash.slice(1); try { h = decodeURIComponent(h); } catch {}
  const loi = D.lois.find(l => l.id === h.replace(/-/g, '_'));
  return loi ? { loi: loi.id, set: loi.set === 'c' ? 'c' : 'l' } : h === 'controversees' ? { set: 'c' } : h ? null : { set: 'l' };
};

class Site extends Component {
  constructor(props) {
    super(props);
    const { open, liste, pickSet } = this, c = cible();
    if (c) this.state.set = c.set;
    if (c && c.loi) Object.assign(this.state, { cur: c.loi, view: 'fiche' });

    this.open = (id, jump) => {
      const entre = this.state.mob && this.vue() === 'liste';
      open(id, jump);
      if (entre) { history.scrollRestoration = 'manual'; history.pushState({ fiche: true }, '', adresseLoi(id)); }
      else history.replaceState(history.state, '', adresseLoi(id));
    };
    this.pickSet = v => {
      if (v === this.state.set) return;
      pickSet(v);
      history.replaceState(history.state, '', adresseListe(v));
    };
    this.liste = () => {
      if (history.state && history.state.fiche) return history.back();
      history.replaceState(null, '', adresseListe(this.state.set));
      liste();
    };
    addEventListener('popstate', () => {
      const c = cible(); if (!c) return;
      pickSet(c.set);
      if (c.loi) open(c.loi, true);
      else if (this.state.mob && this.vue() === 'fiche') { liste(); history.scrollRestoration = 'auto'; }
    });
  }
  componentDidMount() {
    super.componentDidMount();
    if (this.state.cur && !this.state.mob) this.fiche.scrollIntoView({ block: 'start' });
  }
}
new Site({}).monter(document.getElementById('page'));
