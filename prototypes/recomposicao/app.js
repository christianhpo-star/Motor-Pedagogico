'use strict';
// Invented examples only. No storage, network request, student data or live API.
const items = [
  {id:'SYN-L1',component:'Língua Portuguesa',stage:'6º ano (demo)',title:'Localizar informações em um texto',duration:'20 min',action:'Apresente um aviso fictício. Peça que a turma encontre duas informações e explique onde as localizou.',materials:'Aviso curto criado para a atividade.',adaptation:'Ofereça leitura acompanhada e ampliação do texto, conforme a necessidade.',transfer:'Use um novo aviso e solicite a localização de uma informação diferente.',criterion:'Localiza a informação e indica o trecho que a sustenta.'},
  {id:'SYN-L2',component:'Língua Portuguesa',stage:'6º ano (demo)',title:'Inferir sentidos a partir de pistas',duration:'25 min',action:'Compare duas interpretações de uma narrativa curta e discuta as pistas que sustentam cada uma.',materials:'Duas narrativas autorais breves.',adaptation:'Permita resposta oral ou escrita e explicitação das pistas.',transfer:'Apresente outra narrativa, sem antecipar a inferência solicitada.',criterion:'Justifica a interpretação com pistas pertinentes.'},
  {id:'SYN-L3',component:'Língua Portuguesa',stage:'8º ano (demo)',title:'Distinguir afirmação e opinião',duration:'20 min',action:'Leia frases autorais e discuta quais podem ser verificadas e quais apresentam avaliações.',materials:'Cartões com frases fictícias.',adaptation:'Use leitura em voz alta e exemplos contextualizados.',transfer:'Classifique e justifique novas frases de um texto autoral.',criterion:'Distingue os tipos de afirmação e explicita o motivo.'},
  {id:'SYN-M1',component:'Matemática',stage:'6º ano (demo)',title:'Comparar frações em representações',duration:'25 min',action:'Compare partes de inteiros de mesmo tamanho usando tiras de papel.',materials:'Tiras de papel de mesmo comprimento.',adaptation:'Use materiais táteis e diferentes formas de explicar a comparação.',transfer:'Compare duas novas frações com representação própria.',criterion:'Considera o mesmo inteiro e explica a comparação.'},
  {id:'SYN-M2',component:'Matemática',stage:'8º ano (demo)',title:'Investigar relações de proporcionalidade',duration:'30 min',action:'Explore uma tabela fictícia de quantidades e compare razões, incluindo um caso não proporcional.',materials:'Tabela autoral e material de registro.',adaptation:'Permita cálculo, representação gráfica ou explicação verbal.',transfer:'Compare duas novas situações sem indicar previamente a estratégia.',criterion:'Identifica e justifica a relação na situação proposta.'},
  {id:'SYN-C1',component:'Ciências',stage:'8º ano (demo)',title:'Investigar mudanças de estado',duration:'25 min',action:'Discuta uma situação fictícia de aquecimento e resfriamento com observações registradas.',materials:'Descrição autoral de um experimento seguro.',adaptation:'Disponibilize descrição oral, escrita e representação visual.',transfer:'Explique uma nova situação cotidiana de mudança de estado.',criterion:'Relaciona as observações à explicação proposta.'}
];
const $ = id => document.getElementById(id);
const state = {selected: null, notes: new Map(), plans: new Map(), listScroll: 0};
const workspace = document.querySelector('.workspace');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const narrow = matchMedia('(max-width: 800px)');
const animations = new WeakMap();

// Animate only the affected region. Cancel old feedback on rapid changes.
function reveal(node, frames, duration = 180) {
  animations.get(node)?.cancel();
  if (!reduced.matches && typeof node.animate === 'function') {
    animations.set(node, node.animate(frames, {duration, easing:'ease-out'}));
  }
}
function el(tag, text, cls) {
  const n = document.createElement(tag);
  if (text !== undefined) n.textContent = text;
  if (cls) n.className = cls;
  return n;
}
function optionList(node, values, first) {
  const old = node.value;
  node.replaceChildren(new Option(first,''), ...values.map(v => new Option(v,v)));
  if (values.includes(old)) node.value = old;
}
function stages() {
  optionList($('stage'), [...new Set(items.filter(x => !$('component').value || x.component === $('component').value).map(x => x.stage))].sort(), 'Todas');
}
function matches() {
  const q = $('search').value.trim().toLocaleLowerCase('pt-BR');
  return items.filter(x => (!$('component').value || x.component === $('component').value) && (!$('stage').value || x.stage === $('stage').value) && (!q || (x.id+' '+x.title).toLocaleLowerCase('pt-BR').includes(q)));
}
function step(id) {
  for (const s of ['stepSearch','stepReview','stepPlan']) {
    if (s === id) $(s).setAttribute('aria-current','step');
    else $(s).removeAttribute('aria-current');
  }
}
function announce(message) { $('feedback').textContent = message; }
function paintList(motion = false) {
  const list = matches(), root = $('results');
  $('count').textContent = list.length+' proposta(s)';
  const previous = new Map([...root.querySelectorAll('.result')].map(n => [n.dataset.id, n.getBoundingClientRect().top]));
  root.replaceChildren();
  for (const x of list) {
    const b = el('button',undefined,'result');
    b.type = 'button'; b.dataset.id = x.id;
    b.setAttribute('aria-pressed',String(state.selected === x.id));
    b.append(el('strong',x.title),el('small',x.id+' · '+x.stage));
    b.onclick = () => select(x.id);
    root.append(b);
    if (motion && !reduced.matches) {
      const offset = previous.has(x.id) ? previous.get(x.id)-b.getBoundingClientRect().top : 4;
      if (Math.abs(offset) > 1) reveal(b,[{transform:`translateY(${Math.max(-36,Math.min(36,offset))}px)`,opacity:.7},{transform:'none',opacity:1}]);
    }
  }
  if (!list.length) root.append(el('p','Nenhuma proposta para estes filtros.','muted'));
}
function syncSelection() {
  for (const b of $('results').querySelectorAll('.result')) b.setAttribute('aria-pressed',String(b.dataset.id === state.selected));
}
function syncPlanStatus() {
  const id = state.selected;
  const has = state.plans.has(id), note = state.notes.get(id)||'';
  const changed = has ? note !== state.plans.get(id) : Boolean(note);
  $('add').textContent = has ? 'Atualizar plano desta sessão' : 'Adicionar ao plano desta sessão';
  $('add').disabled = has && !changed;
  $('viewPlan').hidden = !has;
  $('localStatus').textContent = changed ? 'Ajuste em edição; ainda não incluído no plano.' : has ? 'Incluído no plano temporário. Não aplicado.' : 'Nenhuma ação incluída nesta sessão.';
  $('localStatus').dataset.state = changed ? 'editing' : has ? 'included' : 'empty';
}
function clearDetail() {
  state.selected = null;
  workspace.classList.remove('has-detail');
  $('proposal').hidden = true; $('empty').hidden = false;
  syncSelection(); step('stepSearch');
}
function select(id, focus = true) {
  const x = items.find(i => i.id === id);
  if (!x) return;
  if (!state.selected && narrow.matches) state.listScroll = window.scrollY;
  state.selected = id; workspace.classList.add('has-detail');
  $('empty').hidden = true; $('proposal').hidden = false;
  $('context').textContent = x.component+' / '+x.stage;
  $('title').textContent = x.title; $('code').textContent = x.id;
  $('duration').textContent = x.duration+' · estimativa fictícia';
  for (const k of ['action','materials','adaptation','transfer','criterion']) $(k).textContent = x[k];
  $('note').value = state.notes.get(id)||'';
  document.querySelector('.journey details').open = false;
  syncPlanStatus(); syncSelection(); step('stepReview');
  reveal($('proposal'),[{opacity:.72,transform:'translateY(5px)'},{opacity:1,transform:'none'}]);
  if (focus) $('title').focus();
}
function filter() {
  if (state.selected && !matches().some(x => x.id === state.selected)) clearDetail();
  paintList(true);
}
function paintPlans(changedId = null) {
  $('planCount').textContent = state.plans.size;
  $('plans').replaceChildren();
  if (!state.plans.size) {
    $('plans').append(el('p','Nenhuma ação no plano. Consulte uma proposta para começar.','muted'));
    return;
  }
  for (const [id,savedNote] of state.plans) {
    const x = items.find(i => i.id === id), row = el('div',undefined,'planrow'), info = el('div'), actions = el('div',undefined,'actions');
    row.dataset.id = id;
    info.append(el('strong',x.title),el('p',savedNote||'Sem ajuste adicional.'),el('small',x.stage+' · proposta não aplicada'));
    const edit = el('button','Editar','textbtn'), remove = el('button','Remover','textbtn');
    edit.setAttribute('aria-label','Editar '+x.title); remove.setAttribute('aria-label','Remover '+x.title);
    edit.onclick = () => {
      // A plan item may be outside the current catalog filter.
      if (!matches().some(x => x.id === id)) {
        $('component').value = ''; stages(); $('stage').value = ''; $('search').value = ''; paintList();
      }
      select(id); $('note').focus(); step('stepPlan');
    };
    remove.onclick = () => {
      state.plans.delete(id); paintPlans();
      if (state.selected === id) syncPlanStatus();
      announce('Proposta retirada do plano temporário. Ajuste de edição preservado.');
      $('planTitle').focus();
    };
    actions.append(edit,remove); row.append(info,actions); $('plans').append(row);
    if (id === changedId) reveal(row,[{backgroundColor:'#dcebe3',transform:'translateY(4px)'},{backgroundColor:'transparent',transform:'none'}],240);
  }
}
optionList($('component'),[...new Set(items.map(x => x.component))].sort(),'Todos');
stages();
$('component').onchange = () => { stages(); filter(); };
$('stage').onchange = filter; $('search').oninput = filter;
$('clear').onclick = () => { $('component').value=''; stages(); $('stage').value=''; $('search').value=''; filter(); $('search').focus(); };
$('note').oninput = () => {
  if (state.selected) state.notes.set(state.selected,$('note').value);
  syncPlanStatus(); step('stepPlan');
};
$('add').onclick = () => {
  if (!state.selected) return;
  const id = state.selected;
  state.plans.set(id,state.notes.get(id)||'');
  paintPlans(id); syncPlanStatus(); step('stepPlan');
  // Local mutation completed; feedback does not imply server persistence.
  reveal($('localStatus'),[{backgroundColor:'#dcebe3',transform:'translateY(3px)'},{backgroundColor:'transparent',transform:'none'}],240);
  $('viewPlan').focus({preventScroll:true});
};
$('viewPlan').onclick = event => { event.preventDefault(); $('planTitle').focus(); step('stepPlan'); };
$('back').onclick = () => {
  const id = state.selected;
  clearDetail(); window.scrollTo(0,state.listScroll);
  const b = [...$('results').children].find(n => n.dataset.id === id);
  (b||$('search')).focus({preventScroll:true});
};
const details = document.querySelector('.journey details');
details.addEventListener('toggle',() => {
  if (details.open) for (const p of details.querySelectorAll('p')) reveal(p,[{opacity:.65,transform:'translateY(-3px)'},{opacity:1,transform:'none'}]);
});
reduced.addEventListener('change',() => {
  if (reduced.matches) for (const animation of document.getAnimations()) animation.cancel();
});
paintList(); paintPlans();
if (!narrow.matches) select(items[0].id,false);
