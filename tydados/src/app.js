import { Aluno } from './models/Aluno.js';
import { GlossarioTraducao } from './models/GlossarioTraducao.js';
import { CabecalhoInstitucional, PlanoAula } from './models/PlanoAula.js';
import { TradutorDadosService } from './services/TradutorDadosService.js';
import { ExportadorPlanoService } from './services/ExportadorPlanoService.js';

const AVATARES = [
  { id: 'fem-01', nome: 'Fem 01 - Azul', cor: '#38bdf8' }, { id: 'fem-02', nome: 'Fem 02 - Coral', cor: '#fb7185' },
  { id: 'fem-03', nome: 'Fem 03 - Esmeralda', cor: '#34d399' }, { id: 'fem-04', nome: 'Fem 04 - Violeta', cor: '#a78bfa' },
  { id: 'fem-05', nome: 'Fem 05 - Ambar', cor: '#fbbf24' }, { id: 'masc-01', nome: 'Masc 01 - Cobalto', cor: '#60a5fa' },
  { id: 'masc-02', nome: 'Masc 02 - Laranja', cor: '#f97316' }, { id: 'masc-03', nome: 'Masc 03 - Turquesa', cor: '#2dd4bf' },
  { id: 'masc-04', nome: 'Masc 04 - Indigo', cor: '#818cf8' }, { id: 'masc-05', nome: 'Masc 05 - Oliva', cor: '#a3e635' }
];

const alunos = [
  new Aluno({ id: '1', nome: 'Ana Beatriz Silva', turma: '8o Ano B', avatarId: 'fem-01', materias: [
    { codigo: 'MAT', nome: 'Matematica', media: 8.0, frequencia: 96, subtopicos: [{ nome: 'Algebra', nota: 9.2 }, { nome: 'Geometria', nota: 5.9 }] },
    { codigo: 'PORT', nome: 'Lingua Portuguesa', media: 8.6, frequencia: 98, subtopicos: [{ nome: 'Interpretacao', nota: 9.0 }, { nome: 'Gramatica', nota: 8.2 }] }
  ]}),
  new Aluno({ id: '2', nome: 'Lucas Gabriel Santos', turma: '8o Ano B', avatarId: 'masc-01', materias: [
    { codigo: 'MAT', nome: 'Matematica', media: 6.8, frequencia: 90, subtopicos: [{ nome: 'Algebra', nota: 6.0 }, { nome: 'Geometria', nota: 7.6 }] }
  ]})
];

const glossario = new GlossarioTraducao();
const tradutor = new TradutorDadosService(glossario);
let alunoAtual = alunos[0];
let materiaSel = alunoAtual.materias[0];
let planoAtual = new PlanoAula({ cabecalho: new CabecalhoInstitucional(), tema: 'Geometria Plana', conteudoLivre: 'Estudo de area e perimetro.' });

function init() {
  document.querySelectorAll('.tab-btn').forEach((b) => b.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn, .page').forEach((el) => el.classList.remove('active'));
    b.classList.add('active');
    document.getElementById(b.dataset.page).classList.add('active');
  }));
  document.getElementById('selectAluno').innerHTML = alunos.map((a) => <option value=""></option>).join('');
  document.getElementById('selectAvatar').innerHTML = AVATARES.map((v) => <option value=""></option>).join('');
  preencherForm(); renderHome(); renderPreview(); renderGlossario(); bindEvents();
}

function renderHome() {
  document.getElementById('alunoNomeTitulo').textContent = alunoAtual.nome;
  document.getElementById('alunoTurmaBadge').textContent = alunoAtual.turma;
  document.getElementById('alunoMediaGeral').textContent = Media /10;
  document.getElementById('selectAvatar').value = alunoAtual.avatarId;
  const av = AVATARES.find((x) => x.id === alunoAtual.avatarId) || AVATARES[0];
  document.getElementById('avatarVisual').innerHTML = <svg width="150" height="200" viewBox="0 0 160 220"><polygon points="80,18 112,42 104,82 56,82 48,42" fill=""/><polygon points="56,82 104,82 118,148 42,148" fill="#e2e8f0"/><polygon points="48,148 76,148 72,205 44,205" fill=""/><polygon points="84,148 112,148 116,205 88,205" fill=""/></svg>;
  const mEl = document.getElementById('materiasList');
  mEl.innerHTML = alunoAtual.materias.map((m) => <div class="materia-card " data-c=""><div class="materia-top"><span></span><span>/10</span></div><div class="muted">Freq: %</div><div class="tag-weak"></div></div>).join('');
  mEl.querySelectorAll('.materia-card').forEach((c) => c.addEventListener('click', () => { materiaSel = alunoAtual.materias.find((x) => x.codigo === c.dataset.c); renderHome(); }));
  document.getElementById('detalheMateriaTitulo').textContent = Subtopicos - ;
  document.getElementById('subtopicosBars').innerHTML = materiaSel.subtopicos.map((s) => {
    const cor = s.status === 'bom' ? 'var(--good)' : s.status === 'atencao' ? 'var(--warn)' : 'var(--bad)';
    return <div><div class="bar-label"><span></span><strong>/10</strong></div><div class="bar-track"><div class="bar-fill" style="width:%;background:;"></div></div></div>;
  }).join('');
  document.getElementById('traducaoInsights').innerHTML = tradutor.gerarTraducaoPedagogica(alunoAtual, planoAtual).map((i) => <div class="insight-item "><strong></strong><p style="margin:6px 0 0 0;"></p></div>).join('');
}

function preencherForm() {
  const c = planoAtual.cabecalho;
  ['cabEscola','cabRede','cabProfessor','cabDisciplina','cabTurma','cabPeriodo','cabCarga','cabBncc'].forEach((id, idx) => {
    document.getElementById(id).value = Object.values(c)[idx];
  });
  document.getElementById('planoTema').value = planoAtual.tema;
  document.getElementById('planoConteudo').value = planoAtual.conteudoLivre;
}

function lerForm() {
  planoAtual = new PlanoAula({
    cabecalho: new CabecalhoInstitucional({
      escola: cabEscola.value, rede: cabRede.value, professor: cabProfessor.value, disciplina: cabDisciplina.value,
      turma: cabTurma.value, periodo: cabPeriodo.value, cargaHoraria: cabCarga.value, codigoBncc: cabBncc.value
    }),
    tema: planoTema.value, conteudoLivre: planoConteudo.value
  });
}

function renderPreview() { planoPreview.innerHTML = ExportadorPlanoService.gerarHtmlFormatado(planoAtual); }
function renderGlossario() { listaGlossario.innerHTML = Object.entries(glossario.obterTodosTermos()).map(([k, v]) => <span class="glossary-chip"><strong></strong> -> </span>).join(''); }

function bindEvents() {
  selectAluno.addEventListener('change', (e) => { alunoAtual = alunos.find((a) => a.id === e.target.value) || alunos[0]; materiaSel = alunoAtual.materias[0]; renderHome(); });
  selectAvatar.addEventListener('change', (e) => { alunoAtual.avatarId = e.target.value; renderHome(); });
  btnAtualizarPlano.addEventListener('click', () => { lerForm(); renderPreview(); renderHome(); });
  btnSalvarCabecalho.addEventListener('click', () => { lerForm(); localStorage.setItem('tydados_cab', JSON.stringify(planoAtual.cabecalho)); renderPreview(); });
  btnExportarWord.addEventListener('click', () => { lerForm(); ExportadorPlanoService.exportarWord(planoAtual); });
  btnExportarPdf.addEventListener('click', () => { lerForm(); ExportadorPlanoService.exportarPdf(planoAtual); });
  btnAdicionarRegra.addEventListener('click', () => { glossario.adicionarRegra(novaSigla.value, novoSignificado.value); novaSigla.value = ''; novoSignificado.value = ''; renderGlossario(); });
  btnTestarTraducao.addEventListener('click', () => {
    resultadoTesteTraducao.innerHTML = testeSiglasInput.value.split(',').filter((x) => x.trim()).map((t) => {
      const r = glossario.traduzirTermo(t);
      return <div class="insight-item "><strong></strong> -> </div>;
    }).join('');
  });
}
init();
