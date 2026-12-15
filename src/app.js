import { Aluno, MateriaDesempenho } from './models/Aluno.js';
import { GlossarioTraducao } from './models/GlossarioTraducao.js';
import { CabecalhoInstitucional, PlanoAula } from './models/PlanoAula.js';
import { TradutorDadosService } from './services/TradutorDadosService.js';
import { ExportadorPlanoService } from './services/ExportadorPlanoService.js';

const AVATARES = [
  { id: 'fem-01', nome: 'Fem 01 — Azul', cor: '#2563eb', arquivo: 'assets/avatars/fem-01.jpg' },
  { id: 'fem-02', nome: 'Fem 02 — Coral', cor: '#e11d48', arquivo: 'assets/avatars/fem-02.webm' },
  { id: 'fem-03', nome: 'Fem 03 — Esmeralda', cor: '#059669', arquivo: 'assets/avatars/fem-03.webm' },
  { id: 'fem-04', nome: 'Fem 04 — Violeta', cor: '#7c3aed', arquivo: 'assets/avatars/fem-04.webm' },
  { id: 'fem-05', nome: 'Fem 05 — Âmbar', cor: '#d97706', arquivo: 'assets/avatars/fem-05.webm' },
  { id: 'masc-01', nome: 'Masc 01 — Cobalto', cor: '#1d4ed8', arquivo: 'assets/avatars/masc-01.jpg' },
  { id: 'masc-02', nome: 'Masc 02 — Laranja', cor: '#ea580c', arquivo: 'assets/avatars/masc-02.webm' },
  { id: 'masc-03', nome: 'Masc 03 — Turquesa', cor: '#0d9488', arquivo: 'assets/avatars/masc-03.webm' },
  { id: 'masc-04', nome: 'Masc 04 — Índigo', cor: '#4f46e5', arquivo: 'assets/avatars/masc-04.webm' },
  { id: 'masc-05', nome: 'Masc 05 — Oliva', cor: '#65a30d', arquivo: 'assets/avatars/masc-05.webm' }
];

let alunos = [];
const glossario = new GlossarioTraducao();
const tradutor = new TradutorDadosService(glossario);
let alunoAtual = null;
let materiaSel = null;
let planoAtual = new PlanoAula({
  cabecalho: new CabecalhoInstitucional(),
  tema: 'Geometria Plana: Área de Polígonos',
  conteudoLivre: 'Objetivo: Calcular área de figuras simples.\nAtividade: Medir e calcular com exemplos do dia a dia.\nAvaliação: Exercícios curtos em sala.'
});

let tempSubtopicos = [];
let tempMaterias = [];

function aplicarPrefs(prefs) {
  const atual = {
    tema: prefs.tema || 'claro',
    cor: prefs.cor || 'azul',
    fonte: prefs.fonte || 'normal'
  };
  document.body.setAttribute('data-theme', atual.tema);
  document.body.setAttribute('data-accent', atual.cor);
  document.body.setAttribute('data-font', atual.fonte);
  const elTema = document.getElementById('selectTema');
  const elCor = document.getElementById('selectCor');
  const elFonte = document.getElementById('selectFonte');
  if (elTema) elTema.value = atual.tema;
  if (elCor) elCor.value = atual.cor;
  if (elFonte) elFonte.value = atual.fonte;
  localStorage.setItem('tydados_prefs_v1', JSON.stringify(atual));
}

function initPrefs() {
  let salvas = {};
  try { salvas = JSON.parse(localStorage.getItem('tydados_prefs_v1')) || {}; } catch {}
  aplicarPrefs(salvas);
  ['selectTema', 'selectCor', 'selectFonte'].forEach((id) => {
    document.getElementById(id)?.addEventListener('change', () => {
      aplicarPrefs({
        tema: document.getElementById('selectTema').value,
        cor: document.getElementById('selectCor').value,
        fonte: document.getElementById('selectFonte').value
      });
    });
  });
}

function init() {
  initPrefs();
  carregarAlunos();

  document.querySelectorAll('.nav-item').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.nav-item').forEach((b) => b.classList.remove('active'));
      document.querySelectorAll('.page-view').forEach((p) => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById(btn.dataset.page)?.classList.add('active');
    });
  });

  const optsAvatar = AVATARES.map((v) => `<option value="${v.id}">${v.nome}</option>`).join('');
  document.getElementById('selectAvatar').innerHTML = optsAvatar;
  document.getElementById('cadAvatarSelect').innerHTML = optsAvatar;

  preencherForm();
  renderAlunosSelect();
  renderHome();
  renderPreview();
  renderGlossario();
  renderListaAlunosCadastro();
  bindEvents();
}

function carregarAlunos() {
  const salvos = localStorage.getItem('tydados_alunos_v2');
  if (salvos) {
    const parsed = JSON.parse(salvos);
    alunos = parsed.map((a) => new Aluno({
      ...a,
      materias: a.materias.map((m) => new MateriaDesempenho(m.codigo, m.nome, m.media, m.frequencia, m.subtopicos))
    }));
  } else {
    alunos = [
      new Aluno({
        id: '1',
        nome: 'Ana Beatriz Silva',
        turma: '8º Ano B',
        avatarId: 'fem-01',
        obs: 'Vai bem em contas rápidas; precisa de revisão em geometria.',
        materias: [
          { codigo: 'MAT', nome: 'Matemática', media: 8.0, frequencia: 96, subtopicos: [{ nome: 'Álgebra', nota: 9.2 }, { nome: 'Estatística', nota: 8.5 }, { nome: 'Geometria', nota: 5.9 }] },
          { codigo: 'PORT', nome: 'Língua Portuguesa', media: 8.6, frequencia: 98, subtopicos: [{ nome: 'Interpretação', nota: 9.0 }, { nome: 'Gramática', nota: 8.2 }] }
        ]
      }),
      new Aluno({
        id: '2',
        nome: 'Lucas Gabriel Santos',
        turma: '8º Ano B',
        avatarId: 'masc-01',
        materias: [
          { codigo: 'MAT', nome: 'Matemática', media: 6.8, frequencia: 90, subtopicos: [{ nome: 'Álgebra', nota: 6.0 }, { nome: 'Geometria', nota: 7.6 }] }
        ]
      })
    ];
    salvarAlunosStorage();
  }
  alunoAtual = alunos[0] || null;
  materiaSel = alunoAtual?.materias[0] || null;
}

function salvarAlunosStorage() {
  localStorage.setItem('tydados_alunos_v2', JSON.stringify(alunos));
}

function renderAlunosSelect() {
  const sel = document.getElementById('selectAluno');
  sel.innerHTML = alunos.map((a) => `<option value="${a.id}">${a.nome}</option>`).join('');
  if (alunoAtual) sel.value = alunoAtual.id;
}

function renderAvatar(av) {
  const stage = document.getElementById('avatarVisual');
  const svgFallback = `<svg width="145" height="190" viewBox="0 0 160 220"><polygon points="80,18 112,42 104,82 56,82 48,42" fill="${av.cor}"/><polygon points="56,82 104,82 118,148 42,148" fill="#cbd5e1"/><polygon points="48,148 76,148 72,205 44,205" fill="${av.cor}"/><polygon points="84,148 112,148 116,205 88,205" fill="${av.cor}"/></svg>`;

  if (av.arquivo.endsWith('.webm') || av.arquivo.endsWith('.mp4')) {
    const vid = document.createElement('video');
    vid.src = av.arquivo;
    vid.autoplay = true;
    vid.loop = true;
    vid.muted = true;
    vid.playsInline = true;
    vid.onerror = () => { stage.innerHTML = svgFallback; };
    stage.innerHTML = '';
    stage.appendChild(vid);
  } else {
    const img = document.createElement('img');
    img.src = av.arquivo;
    img.alt = av.nome;
    img.onerror = () => { stage.innerHTML = svgFallback; };
    stage.innerHTML = '';
    stage.appendChild(img);
  }
}

function renderPizza(subtopicos = []) {
  const box = document.getElementById('graficoPizzaBox');
  if (!subtopicos.length) {
    box.innerHTML = '<span class="muted-sm">Sem assuntos para mostrar.</span>';
    return;
  }

  let bom = 0, atencao = 0, apoio = 0;
  subtopicos.forEach((s) => {
    if (s.nota >= 7.5) bom++;
    else if (s.nota >= 6.0) atencao++;
    else apoio++;
  });

  const total = subtopicos.length;
  const fatias = [
    { label: 'Vai bem (7,5+)', qtd: bom, cor: '#059669' },
    { label: 'Médio (6,0–7,4)', qtd: atencao, cor: '#d97706' },
    { label: 'Precisa de apoio (<6)', qtd: apoio, cor: '#dc2626' }
  ];

  const r = 46, cx = 56, cy = 56, circ = 2 * Math.PI * r;
  let offset = 0;

  const circles = fatias.map((f) => {
    const frac = f.qtd / total;
    const len = frac * circ;
    const el = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="transparent" stroke="${f.cor}" stroke-width="18" stroke-dasharray="${len} ${circ}" stroke-dashoffset="${-offset}" transform="rotate(-90 ${cx} ${cy})" />`;
    offset += len;
    return el;
  }).join('');

  const legenda = fatias.map((f) => `
    <div class="legend-row">
      <span class="legend-swatch" style="background:${f.cor};"></span>
      <span>${f.label}: <strong>${f.qtd}</strong></span>
    </div>
  `).join('');

  box.innerHTML = `
    <svg width="112" height="112" viewBox="0 0 112 112">
      <circle cx="${cx}" cy="${cy}" r="${r}" fill="transparent" stroke="var(--bg-elevated)" stroke-width="18" />
      ${circles}
    </svg>
    <div class="pie-legend">${legenda}</div>
  `;
}

function renderHome() {
  if (!alunoAtual) {
    document.getElementById('alunoNomeTitulo').textContent = 'Nenhum aluno ainda';
    return;
  }
  document.getElementById('alunoNomeTitulo').textContent = alunoAtual.nome;
  document.getElementById('alunoTurmaBadge').textContent = alunoAtual.turma;
  document.getElementById('alunoQtdMaterias').textContent = `${alunoAtual.materias.length}`;
  document.getElementById('alunoMediaGeral').textContent = `${alunoAtual.mediaGeral}/10`;
  document.getElementById('selectAvatar').value = alunoAtual.avatarId;

  const obsBox = document.getElementById('obsPedagogicasBox');
  const obsTexto = document.getElementById('obsPedagogicasTexto');
  if (alunoAtual.obs && alunoAtual.obs.trim()) {
    obsBox.style.display = 'block';
    obsTexto.textContent = alunoAtual.obs;
  } else {
    obsBox.style.display = 'none';
  }

  const av = AVATARES.find((x) => x.id === alunoAtual.avatarId) || AVATARES[0];
  renderAvatar(av);

  const mEl = document.getElementById('materiasList');
  mEl.innerHTML = alunoAtual.materias.map((m) => `
    <div class="materia-card ${materiaSel?.codigo === m.codigo ? 'selected' : ''}" data-c="${m.codigo}">
      <div class="materia-top"><span>${m.nome}</span><span>${m.media}/10</span></div>
      <div class="muted-sm">Presença: ${m.frequencia}%</div>
      <div class="tag-weak">${m.pontosFracos[0] ? 'Reforçar: ' + m.pontosFracos[0].nome : 'Tudo certo por aqui'}</div>
    </div>
  `).join('');

  mEl.querySelectorAll('.materia-card').forEach((c) => c.addEventListener('click', () => {
    materiaSel = alunoAtual.materias.find((x) => x.codigo === c.dataset.c);
    renderHome();
  }));

  if (materiaSel) {
    document.getElementById('detalheMateriaTitulo').textContent = `Notas — ${materiaSel.nome}`;
    document.getElementById('subtopicosBars').innerHTML = materiaSel.subtopicos.map((s) => {
      const cor = s.nota >= 7.5 ? 'var(--ok)' : s.nota >= 6.0 ? 'var(--warn)' : 'var(--err)';
      return `<div><div class="bar-label"><span>${s.nome}</span><strong>${s.nota}/10</strong></div><div class="bar-track"><div class="bar-fill" style="width:${s.nota * 10}%;background:${cor};"></div></div></div>`;
    }).join('');
    renderPizza(materiaSel.subtopicos);
  } else {
    document.getElementById('detalheMateriaTitulo').textContent = 'Sem matéria';
    document.getElementById('subtopicosBars').innerHTML = '';
    renderPizza([]);
  }

  document.getElementById('traducaoInsights').innerHTML = tradutor.gerarTraducaoPedagogica(alunoAtual, planoAtual)
    .map((i) => `<div class="insight-item ${i.nivel}"><strong>${i.titulo}</strong><p style="margin:5px 0 0 0;">${i.mensagem}</p></div>`)
    .join('');
}

function renderListaAlunosCadastro() {
  const container = document.getElementById('listaAlunosCadastrados');
  container.innerHTML = alunos.map((a) => `
    <div class="student-row-card">
      <div>
        <strong>${a.nome}</strong> · <span class="muted-sm">${a.turma}</span><br/>
        <span class="muted-sm">Média ${a.mediaGeral}/10 · ${a.materias.length} matéria(s)</span>
      </div>
      <button type="button" class="btn btn-ghost btn-danger-soft btn-remover-aluno" data-id="${a.id}">Excluir</button>
    </div>
  `).join('');

  container.querySelectorAll('.btn-remover-aluno').forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.dataset.id;
      alunos = alunos.filter((a) => a.id !== id);
      salvarAlunosStorage();
      if (alunoAtual && alunoAtual.id === id) {
        alunoAtual = alunos[0] || null;
        materiaSel = alunoAtual?.materias[0] || null;
      }
      renderAlunosSelect();
      renderHome();
      renderListaAlunosCadastro();
    });
  });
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
      escola: document.getElementById('cabEscola').value,
      rede: document.getElementById('cabRede').value,
      professor: document.getElementById('cabProfessor').value,
      disciplina: document.getElementById('cabDisciplina').value,
      turma: document.getElementById('cabTurma').value,
      periodo: document.getElementById('cabPeriodo').value,
      cargaHoraria: document.getElementById('cabCarga').value,
      codigoBncc: document.getElementById('cabBncc').value
    }),
    tema: document.getElementById('planoTema').value,
    conteudoLivre: document.getElementById('planoConteudo').value
  });
}

function renderPreview() {
  document.getElementById('planoPreview').innerHTML = ExportadorPlanoService.gerarHtmlFormatado(planoAtual);
}

function renderGlossario() {
  document.getElementById('listaGlossario').innerHTML = Object.entries(glossario.obterTodosTermos())
    .map(([k, v]) => `<span class="glossary-chip"><strong>${k}</strong> = ${v}</span>`)
    .join('');
}

function bindEvents() {
  document.getElementById('selectAluno').addEventListener('change', (e) => {
    alunoAtual = alunos.find((a) => a.id === e.target.value) || alunos[0];
    materiaSel = alunoAtual?.materias[0] || null;
    renderHome();
  });

  document.getElementById('selectAvatar').addEventListener('change', (e) => {
    if (alunoAtual) {
      alunoAtual.avatarId = e.target.value;
      salvarAlunosStorage();
      renderHome();
    }
  });

  document.getElementById('btnAtualizarPlano').addEventListener('click', () => { lerForm(); renderPreview(); renderHome(); });
  document.getElementById('btnSalvarCabecalho').addEventListener('click', () => { lerForm(); localStorage.setItem('tydados_cab', JSON.stringify(planoAtual.cabecalho)); renderPreview(); });
  document.getElementById('btnExportarWord').addEventListener('click', () => { lerForm(); ExportadorPlanoService.exportarWord(planoAtual); });
  document.getElementById('btnExportarPdf').addEventListener('click', () => { lerForm(); ExportadorPlanoService.exportarPdf(planoAtual); });

  document.getElementById('btnAdicionarSub').addEventListener('click', () => {
    const nome = document.getElementById('cadSubtopicoNome').value.trim();
    const nota = parseFloat(document.getElementById('cadSubtopicoNota').value);
    if (!nome || isNaN(nota)) return;
    tempSubtopicos.push({ nome, nota });
    document.getElementById('cadSubtopicoNome').value = '';
    document.getElementById('cadSubtopicoNota').value = '';
    document.getElementById('listaSubtopicosAdicionados').innerHTML = tempSubtopicos
      .map((s) => `<span>• ${s.nome}: <strong>${s.nota}/10</strong></span>`).join('');
  });

  document.getElementById('btnSalvarAlunoMateria').addEventListener('click', () => {
    const sel = document.getElementById('cadMateriaSel');
    const cod = sel.value;
    const nomeMat = sel.options[sel.selectedIndex].text;
    const freq = parseInt(document.getElementById('cadFreq').value) || 100;
    if (tempSubtopicos.length === 0) {
      alert('Adicione pelo menos um assunto antes de guardar a matéria.');
      return;
    }
    const media = parseFloat((tempSubtopicos.reduce((acc, s) => acc + s.nota, 0) / tempSubtopicos.length).toFixed(1));
    tempMaterias.push(new MateriaDesempenho(cod, nomeMat, media, freq, [...tempSubtopicos]));
    tempSubtopicos = [];
    document.getElementById('listaSubtopicosAdicionados').innerHTML = '';
    document.getElementById('materiasVinculadasPreview').textContent = `${tempMaterias.length} matéria(s) pronta(s).`;
  });

  document.getElementById('btnSalvarAlunoCompleto').addEventListener('click', () => {
    const nome = document.getElementById('cadNome').value.trim();
    const turma = document.getElementById('cadTurma').value.trim();
    const matricula = document.getElementById('cadMatricula').value.trim() || String(Date.now());
    const genero = document.getElementById('cadGenero').value;
    const avatarId = document.getElementById('cadAvatarSelect').value;
    const obs = document.getElementById('cadObs').value.trim();

    if (!nome || !turma) {
      alert('Informe o nome e a turma.');
      return;
    }

    const novoAluno = new Aluno({ id: matricula, nome, turma, genero, avatarId, obs, materias: tempMaterias });
    alunos.push(novoAluno);
    salvarAlunosStorage();

    tempMaterias = [];
    tempSubtopicos = [];
    document.getElementById('cadNome').value = '';
    document.getElementById('cadTurma').value = '';
    document.getElementById('cadMatricula').value = '';
    document.getElementById('cadObs').value = '';
    document.getElementById('materiasVinculadasPreview').textContent = 'Nenhuma matéria adicionada ainda.';

    alunoAtual = novoAluno;
    materiaSel = alunoAtual.materias[0] || null;
    renderAlunosSelect();
    renderHome();
    renderListaAlunosCadastro();
  });

  document.getElementById('btnAdicionarRegra').addEventListener('click', () => {
    glossario.adicionarRegra(document.getElementById('novaSigla').value, document.getElementById('novoSignificado').value);
    document.getElementById('novaSigla').value = '';
    document.getElementById('novoSignificado').value = '';
    renderGlossario();
  });

  document.getElementById('btnTestarTraducao').addEventListener('click', () => {
    document.getElementById('resultadoTesteTraducao').innerHTML = document.getElementById('testeSiglasInput').value
      .split(',')
      .filter((x) => x.trim())
      .map((t) => {
        const r = glossario.traduzirTermo(t);
        return `<div class="insight-item ${r.reconhecido ? 'bom' : 'atencao'}"><strong>${r.original.trim()}</strong> → ${r.reconhecido ? r.traduzido : 'Ainda não cadastrada'}</div>`;
      }).join('');
  });
}

init();
