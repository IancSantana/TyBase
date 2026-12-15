import os

os.makedirs("src/css", exist_ok=True)
os.makedirs("src/models", exist_ok=True)
os.makedirs("src/services", exist_ok=True)
os.makedirs("assets/avatars", exist_ok=True)

index_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TyDados — Inteligência Pedagógica</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="./src/css/styles.css" />
</head>
<body data-theme="claro" data-accent="azul" data-font="normal">
  <div class="app-shell">
    <aside class="sidebar">
      <div class="brand-box">
        <div class="brand-badge">Ty</div>
        <div>
          <div class="brand-name">TyDados</div>
          <div class="brand-sub">Dados &amp; Plano de Aula</div>
        </div>
      </div>

      <div class="sidebar-group">
        <div class="nav-label">NAVEGAÇÃO</div>
        <nav class="side-nav" aria-label="Menu principal">
          <button type="button" class="nav-item active" data-page="homepage">
            <span class="nav-icon">◈</span>
            <span>Painel do Aluno</span>
          </button>
          <button type="button" class="nav-item" data-page="cadastroPage">
            <span class="nav-icon">＋</span>
            <span>Cadastrar Aluno</span>
          </button>
          <button type="button" class="nav-item" data-page="secondpage">
            <span class="nav-icon">▤</span>
            <span>Plano de Aula</span>
          </button>
          <button type="button" class="nav-item" data-page="tradutorpage">
            <span class="nav-icon">⇄</span>
            <span>Dicionário Escolar</span>
          </button>
        </nav>
      </div>

      <div class="sidebar-group">
        <div class="nav-label">APARÊNCIA &amp; CONFORTO</div>
        <div class="field-group">
          <label class="field-label" for="selectTema">Ambiente visual</label>
          <select id="selectTema" class="control control-sm">
            <option value="claro">Caderno Claro</option>
            <option value="creme">Papel Leitura</option>
            <option value="lousa">Lousa Suave</option>
            <option value="escuro">Estúdio Escuro</option>
          </select>
        </div>

        <div class="grid-2 compact-gap">
          <div class="field-group">
            <label class="field-label" for="selectCor">Destaque</label>
            <select id="selectCor" class="control control-sm">
              <option value="azul">Azul</option>
              <option value="verde">Verde</option>
              <option value="indigo">Índigo</option>
              <option value="ambar">Âmbar</option>
            </select>
          </div>
          <div class="field-group">
            <label class="field-label" for="selectFonte">Texto</label>
            <select id="selectFonte" class="control control-sm">
              <option value="normal">Padrão</option>
              <option value="grande">Maior</option>
            </select>
          </div>
        </div>
      </div>

      <div class="sidebar-footer">
        <label class="field-label" for="selectAluno">Aluno selecionado</label>
        <select id="selectAluno" class="control"></select>
      </div>
    </aside>

    <main class="workspace">
      <!-- PÁGINA 1: PAINEL DO ALUNO -->
      <section id="homepage" class="page-view active">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <span class="eyebrow">VISÃO PEDAGÓGICA</span>
              <h2>Painel do Aluno</h2>
              <p class="subtitle">Indicadores por disciplina, pontos de atenção e conexão direta com o plano de aula.</p>
            </div>
            <div class="kpi-strip">
              <div class="kpi-pill">
                <span class="kpi-label">Turma</span>
                <strong id="alunoTurmaBadge">-</strong>
              </div>
              <div class="kpi-pill">
                <span class="kpi-label">Disciplinas</span>
                <strong id="alunoQtdMaterias">-</strong>
              </div>
              <div class="kpi-pill accent">
                <span class="kpi-label">Média Geral</span>
                <strong id="alunoMediaGeral">-</strong>
              </div>
            </div>
          </header>

          <div class="bento-main">
            <article class="panel avatar-card">
              <div class="avatar-frame">
                <div id="avatarVisual"></div>
              </div>
              <h3 id="alunoNomeTitulo" class="avatar-title">-</h3>
              <p class="muted-sm">Avatar padrão do estudante</p>

              <div class="field-group text-left">
                <label class="field-label" for="selectAvatar">Personagem (5F / 5M)</label>
                <select id="selectAvatar" class="control"></select>
              </div>

              <div id="obsPedagogicasBox" class="obs-box" style="display:none;">
                <div class="obs-title">Observações pedagógicas</div>
                <p id="obsPedagogicasTexto"></p>
              </div>
            </article>

            <div class="right-stack">
              <article class="panel">
                <div class="panel-head">
                  <div>
                    <h3>Desempenho por Disciplina</h3>
                    <span class="muted-sm">Clique em uma matéria para detalhar os tópicos abaixo</span>
                  </div>
                </div>
                <div id="materiasList" class="subjects-grid"></div>
              </article>

              <div class="split-panels">
                <article class="panel">
                  <div class="panel-head">
                    <h3 id="detalheMateriaTitulo">Tópicos e Habilidades</h3>
                  </div>
                  <div id="subtopicosBars" class="bars-list"></div>
                </article>

                <article class="panel">
                  <div class="panel-head">
                    <h3>Tradução para o Plano de Aula</h3>
                  </div>
                  <div id="traducaoInsights" class="insights-stack"></div>
                </article>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- PÁGINA 2: CADASTRAR ALUNO -->
      <section id="cadastroPage" class="page-view">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <span class="eyebrow">REGISTRO MANUAL</span>
              <h2>Cadastrar Aluno</h2>
              <p class="subtitle">Adicione estudantes manualmente com notas por tópico e observações sem precisar de planilhas.</p>
            </div>
          </header>

          <div class="split-panels">
            <article class="panel form-stack">
              <h3>1. Dados do Estudante</h3>
              <div class="grid-2">
                <div class="field-group span-2">
                  <label class="field-label" for="cadNome">Nome completo</label>
                  <input id="cadNome" class="control" placeholder="Ex.: Mariana de Souza Silva" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadTurma">Turma / Série</label>
                  <input id="cadTurma" class="control" placeholder="Ex.: 8º Ano B" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadMatricula">Matrícula / ID</label>
                  <input id="cadMatricula" class="control" placeholder="Ex.: 202603" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadGenero">Gênero</label>
                  <select id="cadGenero" class="control">
                    <option value="F">Feminino</option>
                    <option value="M">Masculino</option>
                  </select>
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadAvatarSelect">Personagem</label>
                  <select id="cadAvatarSelect" class="control"></select>
                </div>
                <div class="field-group span-2">
                  <label class="field-label" for="cadObs">Observações pedagógicas</label>
                  <textarea id="cadObs" rows="3" class="control" placeholder="Ex.: Dificuldade com geometria visual, participa bem oralmente..."></textarea>
                </div>
              </div>

              <div class="section-sep"></div>

              <h3>2. Disciplinas e Tópicos</h3>
              <div class="grid-2">
                <div class="field-group">
                  <label class="field-label" for="cadMateriaSel">Disciplina</label>
                  <select id="cadMateriaSel" class="control">
                    <option value="MAT">Matemática</option>
                    <option value="PORT">Língua Portuguesa</option>
                    <option value="CIEN">Ciências</option>
                    <option value="HIST">História</option>
                    <option value="GEO">Geografia</option>
                  </select>
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadFreq">Frequência (%)</label>
                  <input type="number" id="cadFreq" min="0" max="100" value="95" class="control" />
                </div>
              </div>

              <div class="sub-box">
                <div class="grid-2">
                  <input id="cadSubtopicoNome" class="control" placeholder="Tópico (ex.: Geometria)" />
                  <input type="number" step="0.1" min="0" max="10" id="cadSubtopicoNota" class="control" placeholder="Nota (0 a 10)" />
                </div>
                <button id="btnAdicionarSub" type="button" class="btn btn-ghost full">+ Adicionar tópico</button>
                <div id="listaSubtopicosAdicionados" class="temp-list"></div>
              </div>

              <button id="btnSalvarAlunoMateria" type="button" class="btn btn-ghost full">Vincular disciplina ao perfil</button>
              <div id="materiasVinculadasPreview" class="muted-sm">Nenhuma disciplina vinculada ainda.</div>

              <button id="btnSalvarAlunoCompleto" type="button" class="btn btn-primary full">Salvar perfil do aluno</button>
            </article>

            <article class="panel">
              <div class="panel-head">
                <h3>Turma Cadastrada</h3>
              </div>
              <div id="listaAlunosCadastrados" class="students-list"></div>
            </article>
          </div>
        </div>
      </section>

      <!-- PÁGINA 3: PLANO DE AULA -->
      <section id="secondpage" class="page-view">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <span class="eyebrow">DOCUMENTAÇÃO DOCENTE</span>
              <h2>Plano de Aula</h2>
              <p class="subtitle">Escreva livremente e gere o documento institucional formatado em Word ou PDF.</p>
            </div>
          </header>

          <div class="split-panels">
            <article class="panel form-stack">
              <h3>Cabeçalho Institucional</h3>
              <div class="grid-2">
                <input id="cabEscola" class="control" placeholder="Nome da Escola" />
                <input id="cabRede" class="control" placeholder="Rede / Secretaria / MEC" />
                <input id="cabProfessor" class="control" placeholder="Professor(a)" />
                <input id="cabDisciplina" class="control" placeholder="Disciplina" />
                <input id="cabTurma" class="control" placeholder="Turma" />
                <input id="cabPeriodo" class="control" placeholder="Período / Bimestre" />
                <input id="cabCarga" class="control" placeholder="Carga horária" />
                <input id="cabBncc" class="control" placeholder="Código BNCC" />
              </div>
              <button id="btnSalvarCabecalho" type="button" class="btn btn-ghost">Salvar cabeçalho padrão</button>

              <div class="section-sep"></div>

              <h3>Conteúdo da Aula</h3>
              <div class="field-group">
                <label class="field-label" for="planoTema">Tema da aula</label>
                <input id="planoTema" class="control" placeholder="Ex.: Geometria Plana — Área e Perímetro" />
              </div>
              <div class="field-group">
                <label class="field-label" for="planoConteudo">Roteiro livre</label>
                <textarea id="planoConteudo" rows="8" class="control" placeholder="Digite objetivos, metodologia, atividades e avaliação sem se preocupar com formatação..."></textarea>
              </div>

              <div class="btn-row">
                <button id="btnAtualizarPlano" type="button" class="btn btn-primary">Aplicar e traduzir</button>
                <button id="btnExportarWord" type="button" class="btn btn-ghost">Baixar Word (.doc)</button>
                <button id="btnExportarPdf" type="button" class="btn btn-ghost">Gerar PDF</button>
              </div>
            </article>

            <article class="panel">
              <div class="panel-head">
                <h3>Pré-visualização Oficial</h3>
              </div>
              <div id="planoPreview" class="doc-sheet"></div>
            </article>
          </div>
        </div>
      </section>

      <!-- PÁGINA 4: DICIONÁRIO -->
      <section id="tradutorpage" class="page-view">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <span class="eyebrow">TRADUÇÃO DE PLANILHAS</span>
              <h2>Dicionário Escolar</h2>
              <p class="subtitle">Ensine abreviações da sua escola para que futuras planilhas sejam traduzidas automaticamente.</p>
            </div>
          </header>

          <div class="split-panels">
            <article class="panel form-stack">
              <h3>Cadastrar Nova Sigla</h3>
              <div class="grid-2">
                <input id="novaSigla" class="control" placeholder="Sigla (ex.: AP_DIAG)" />
                <input id="novoSignificado" class="control" placeholder="Significado (ex.: Avaliação Diagnóstica)" />
              </div>
              <button id="btnAdicionarRegra" type="button" class="btn btn-primary">Salvar no dicionário</button>

              <div class="section-sep"></div>

              <h3>Testar Tradução</h3>
              <input id="testeSiglasInput" class="control" placeholder="Cole siglas separadas por vírgula (ex.: MAT, GEOM, AP_DIAG)" />
              <button id="btnTestarTraducao" type="button" class="btn btn-ghost">Traduzir agora</button>
              <div id="resultadoTesteTraducao" class="insights-stack"></div>
            </article>

            <article class="panel">
              <div class="panel-head">
                <h3>Siglas Reconhecidas</h3>
              </div>
              <div id="listaGlossario" class="glossary-grid"></div>
            </article>
          </div>
        </div>
      </section>
    </main>
  </div>

  <script type="module" src="./src/app.js"></script>
</body>
</html>
"""

styles_css = """
:root {
  --bg-canvas: #f4f7fb;
  --bg-rail: #ffffff;
  --bg-panel: #ffffff;
  --bg-elevated: #eef3f9;
  --bg-hover: #e3ecf7;
  --avatar-bg: linear-gradient(180deg, #e7f0ff 0%, #f8fafd 100%);
  --line: rgba(15, 23, 42, 0.09);
  --text-main: #0f172a;
  --text-soft: #475569;
  --accent: #2563eb;
  --accent-hover: #1d4ed8;
  --accent-ink: #ffffff;
  --accent-soft: rgba(37, 99, 235, 0.10);
  --line-strong: rgba(37, 99, 235, 0.34);
  --ok: #059669;
  --warn: #d97706;
  --err: #dc2626;
  --radius-lg: 18px;
  --radius-md: 12px;
  --radius-sm: 9px;
  --shadow-card: 0 6px 24px rgba(15, 23, 42, 0.045);
}

body[data-theme="creme"] {
  --bg-canvas: #f8f5ee;
  --bg-rail: #fdfbf7;
  --bg-panel: #fffdf9;
  --bg-elevated: #f2ede2;
  --bg-hover: #e8e0cf;
  --avatar-bg: linear-gradient(180deg, #f3ecde 0%, #fcfaf5 100%);
  --line: rgba(68, 54, 34, 0.11);
  --text-main: #292218;
  --text-soft: #635746;
}

body[data-theme="lousa"] {
  --bg-canvas: #ebf2ed;
  --bg-rail: #f7fbf8;
  --bg-panel: #ffffff;
  --bg-elevated: #e2ece5;
  --bg-hover: #d4e3d8;
  --avatar-bg: linear-gradient(180deg, #deece2 0%, #f6faf7 100%);
  --line: rgba(20, 40, 29, 0.11);
  --text-main: #13261c;
  --text-soft: #466052;
}

body[data-theme="escuro"] {
  --bg-canvas: #0b0e14;
  --bg-rail: #10141d;
  --bg-panel: #151b26;
  --bg-elevated: #1c2433;
  --bg-hover: #242f42;
  --avatar-bg: radial-gradient(circle at 50% 25%, rgba(96, 165, 250, 0.18), rgba(15, 23, 42, 0.95) 75%);
  --line: rgba(148, 163, 184, 0.14);
  --text-main: #f1f5f9;
  --text-soft: #94a3b8;
  --shadow-card: 0 8px 26px rgba(0, 0, 0, 0.25);
}

body[data-accent="verde"] { --accent: #0d9488; --accent-hover: #0f766e; --accent-ink: #ffffff; --accent-soft: rgba(13, 148, 136, 0.12); --line-strong: rgba(13, 148, 136, 0.35); }
body[data-accent="indigo"] { --accent: #4f46e5; --accent-hover: #4338ca; --accent-ink: #ffffff; --accent-soft: rgba(79, 70, 229, 0.12); --line-strong: rgba(79, 70, 229, 0.35); }
body[data-accent="ambar"] { --accent: #d97706; --accent-hover: #b45309; --accent-ink: #ffffff; --accent-soft: rgba(217, 119, 6, 0.13); --line-strong: rgba(217, 119, 6, 0.35); }
body[data-font="grande"] { font-size: 17px; }

* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--bg-canvas);
  color: var(--text-main);
  font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
  -webkit-font-smoothing: antialiased;
  transition: background-color 200ms ease, color 200ms ease;
}

.app-shell {
  display: grid;
  grid-template-columns: 268px minmax(0, 1fr);
  min-height: 100vh;
}

.sidebar {
  background: var(--bg-rail);
  border-right: 1px solid var(--line);
  padding: 24px 18px;
  display: flex;
  flex-direction: column;
  gap: 22px;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
}

.brand-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 2px 6px;
}

.brand-badge {
  width: 36px;
  height: 36px;
  border-radius: 11px;
  background: var(--accent);
  color: var(--accent-ink);
  font-weight: 700;
  font-size: 0.95rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.brand-name { font-size: 1.08rem; font-weight: 700; letter-spacing: -0.02em; }
.brand-sub { font-size: 0.76rem; color: var(--text-soft); }

.sidebar-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.nav-label {
  font-size: 0.68rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--text-soft);
  padding: 0 8px;
}

.side-nav {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.nav-item {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 11px 13px;
  border-radius: var(--radius-sm);
  border: 1px solid transparent;
  background: transparent;
  color: var(--text-soft);
  font-size: 0.9rem;
  font-weight: 500;
  font-family: inherit;
  text-align: left;
  cursor: pointer;
  transition: background-color 170ms ease, color 170ms ease, border-color 170ms ease, transform 170ms ease;
}

.nav-item:hover {
  background: var(--bg-elevated);
  color: var(--text-main);
}

.nav-item.active {
  background: var(--accent-soft);
  border-color: var(--line-strong);
  color: var(--text-main);
  font-weight: 600;
}

.nav-icon {
  font-size: 0.92rem;
  width: 18px;
  text-align: center;
  color: var(--accent);
}

.compact-gap { gap: 8px; }

.sidebar-footer {
  margin-top: auto;
  padding-top: 16px;
  border-top: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.workspace {
  padding: 32px 38px;
  max-width: 1380px;
  width: 100%;
}

.page-view { display: none; }
.page-view.active {
  display: block;
  animation: pageSlide 250ms cubic-bezier(0.22, 1, 0.36, 1);
}

@keyframes pageSlide {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.page-stack { display: flex; flex-direction: column; gap: 26px; }

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 18px;
  flex-wrap: wrap;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--line);
}

.eyebrow {
  display: inline-block;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--accent);
  margin-bottom: 4px;
}

.page-header h2 { margin: 0; font-size: 1.5rem; font-weight: 700; letter-spacing: -0.02em; }
.subtitle { margin: 4px 0 0 0; color: var(--text-soft); font-size: 0.92rem; }

.kpi-strip { display: flex; gap: 12px; flex-wrap: wrap; }
.kpi-pill {
  background: var(--bg-panel);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  border-radius: var(--radius-md);
  padding: 10px 16px;
  display: flex;
  flex-direction: column;
  min-width: 116px;
}
.kpi-pill.accent { border-color: var(--line-strong); background: var(--accent-soft); }
.kpi-label { font-size: 0.68rem; font-weight: 700; color: var(--text-soft); text-transform: uppercase; letter-spacing: 0.05em; }
.kpi-pill strong { font-size: 1.05rem; margin-top: 3px; }

.bento-main {
  display: grid;
  grid-template-columns: 310px minmax(0, 1fr);
  gap: 22px;
  align-items: start;
}

.right-stack, .form-stack, .bars-list, .insights-stack, .students-list {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.split-panels {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 22px;
}

.panel {
  background: var(--bg-panel);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  border-radius: var(--radius-lg);
  padding: 22px;
}

.panel h3 { margin: 0; font-size: 1.02rem; font-weight: 650; letter-spacing: -0.01em; }
.panel-head { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 16px; }

.avatar-card { text-align: center; }
.text-left { text-align: left; }
.avatar-frame {
  height: 245px;
  border-radius: var(--radius-md);
  background: var(--avatar-bg);
  border: 1px solid var(--line);
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  margin-bottom: 14px;
}
.avatar-frame img, .avatar-frame video { width: 100%; height: 100%; object-fit: contain; }
.avatar-title { margin: 0 0 2px 0; font-size: 1.14rem; }

.obs-box { margin-top: 16px; padding-top: 14px; border-top: 1px solid var(--line); text-align: left; }
.obs-title { font-size: 0.7rem; font-weight: 700; color: var(--text-soft); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 5px; }
.obs-box p { margin: 0; font-size: 0.88rem; line-height: 1.5; }

.subjects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 12px;
}

.materia-card {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  padding: 15px;
  cursor: pointer;
  transition: background-color 160ms ease, border-color 160ms ease, transform 160ms ease;
}
.materia-card:hover { background: var(--bg-hover); transform: translateY(-1px); }
.materia-card.selected { border-color: var(--accent); background: var(--accent-soft); }
.materia-top { display: flex; justify-content: space-between; align-items: center; font-weight: 650; font-size: 0.95rem; margin-bottom: 4px; }
.tag-weak { margin-top: 8px; font-size: 0.8rem; font-weight: 600; color: var(--warn); }

.bar-label { display: flex; justify-content: space-between; font-size: 0.88rem; margin-bottom: 6px; }
.bar-track { height: 9px; border-radius: 999px; background: var(--bg-elevated); border: 1px solid var(--line); overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; transition: width 260ms ease; }

.insight-item {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-left: 4px solid var(--accent);
  border-radius: var(--radius-sm);
  padding: 13px 15px;
  font-size: 0.89rem;
  line-height: 1.5;
}
.insight-item.critico { border-left-color: var(--err); }
.insight-item.atencao { border-left-color: var(--warn); }
.insight-item.bom { border-left-color: var(--ok); }

.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.span-2 { grid-column: span 2; }
.field-group { display: flex; flex-direction: column; gap: 5px; }
.field-label { font-size: 0.78rem; font-weight: 600; color: var(--text-soft); }

.control {
  width: 100%;
  background: var(--bg-elevated);
  color: var(--text-main);
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  font-size: 0.9rem;
  font-family: inherit;
  transition: border-color 160ms ease, background-color 160ms ease;
}
.control-sm { padding: 7px 10px; font-size: 0.83rem; }
.control:focus { outline: none; border-color: var(--accent); background: var(--bg-panel); }
textarea.control { resize: vertical; min-height: 88px; }

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  height: 40px;
  padding: 0 18px;
  border-radius: var(--radius-sm);
  font-size: 0.88rem;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  border: 1px solid transparent;
  transition: background-color 160ms ease, border-color 160ms ease, transform 140ms ease;
}
.btn:active { transform: scale(0.99); }
.btn.full { width: 100%; }
.btn-primary { background: var(--accent); color: var(--accent-ink); }
.btn-primary:hover { background: var(--accent-hover); }
.btn-ghost { background: var(--bg-elevated); color: var(--text-main); border-color: var(--line); }
.btn-ghost:hover { background: var(--bg-hover); }
.btn-danger-soft { height: 32px; padding: 0 12px; font-size: 0.8rem; background: rgba(220, 38, 38, 0.10); color: var(--err); border-color: rgba(220, 38, 38, 0.25); }
.btn-danger-soft:hover { background: rgba(220, 38, 38, 0.18); }
.btn-row { display: flex; gap: 10px; flex-wrap: wrap; }

.sub-box {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.temp-list { display: flex; flex-direction: column; gap: 4px; font-size: 0.84rem; color: var(--text-soft); }
.student-row-card {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  padding: 14px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}

.doc-sheet {
  background: #ffffff;
  color: #0f172a;
  border: 1px solid rgba(15, 23, 42, 0.12);
  border-radius: var(--radius-md);
  padding: 24px;
  min-height: 420px;
}

.glossary-grid { display: flex; flex-wrap: wrap; gap: 8px; }
.glossary-chip {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 7px 11px;
  font-size: 0.84rem;
}

.section-sep { height: 1px; background: var(--line); margin: 4px 0; }
.muted-sm { color: var(--text-soft); font-size: 0.82rem; }

@media (max-width: 1024px) {
  .app-shell { grid-template-columns: 1fr; }
  .sidebar { position: static; height: auto; border-right: none; border-bottom: 1px solid var(--line); }
  .workspace { padding: 22px 18px; }
  .bento-main, .split-panels { grid-template-columns: 1fr; }
}
"""

app_js = """import { Aluno, MateriaDesempenho } from './models/Aluno.js';
import { GlossarioTraducao } from './models/GlossarioTraducao.js';
import { CabecalhoInstitucional, PlanoAula } from './models/PlanoAula.js';
import { TradutorDadosService } from './services/TradutorDadosService.js';
import { ExportadorPlanoService } from './services/ExportadorPlanoService.js';

const AVATARES = [
  { id: 'fem-01', nome: 'Fem 01 — Azul (Padrão)', cor: '#2563eb', arquivo: 'assets/avatars/fem-01.jpg' },
  { id: 'fem-02', nome: 'Fem 02 — Coral', cor: '#e11d48', arquivo: 'assets/avatars/fem-02.webm' },
  { id: 'fem-03', nome: 'Fem 03 — Esmeralda', cor: '#059669', arquivo: 'assets/avatars/fem-03.webm' },
  { id: 'fem-04', nome: 'Fem 04 — Violeta', cor: '#7c3aed', arquivo: 'assets/avatars/fem-04.webm' },
  { id: 'fem-05', nome: 'Fem 05 — Âmbar', cor: '#d97706', arquivo: 'assets/avatars/fem-05.webm' },
  { id: 'masc-01', nome: 'Masc 01 — Cobalto (Padrão)', cor: '#1d4ed8', arquivo: 'assets/avatars/masc-01.jpg' },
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
  conteudoLivre: 'Objetivo: Calcular área de triângulos e quadriláteros.\\nMetodologia: Resolução guiada com malha quadriculada.\\nAvaliação: Atividade prática em dupla.'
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
        obs: 'Ótima participação oral; precisa de apoio visual em Geometria.',
        materias: [
          { codigo: 'MAT', nome: 'Matemática', media: 8.0, frequencia: 96, subtopicos: [{ nome: 'Álgebra', nota: 9.2 }, { nome: 'Geometria', nota: 5.9 }] },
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
  const svgFallback = `<svg width="150" height="200" viewBox="0 0 160 220"><polygon points="80,18 112,42 104,82 56,82 48,42" fill="${av.cor}"/><polygon points="56,82 104,82 118,148 42,148" fill="#cbd5e1"/><polygon points="48,148 76,148 72,205 44,205" fill="${av.cor}"/><polygon points="84,148 112,148 116,205 88,205" fill="${av.cor}"/></svg>`;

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

function renderHome() {
  if (!alunoAtual) {
    document.getElementById('alunoNomeTitulo').textContent = 'Nenhum aluno cadastrado';
    return;
  }
  document.getElementById('alunoNomeTitulo').textContent = alunoAtual.nome;
  document.getElementById('alunoTurmaBadge').textContent = alunoAtual.turma;
  document.getElementById('alunoQtdMaterias').textContent = `${alunoAtual.materias.length} mat.`;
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
      <div class="muted-sm">Frequência: ${m.frequencia}%</div>
      <div class="tag-weak">${m.pontosFracos[0] ? 'Atenção: ' + m.pontosFracos[0].nome : 'Bom aproveitamento'}</div>
    </div>
  `).join('');

  mEl.querySelectorAll('.materia-card').forEach((c) => c.addEventListener('click', () => {
    materiaSel = alunoAtual.materias.find((x) => x.codigo === c.dataset.c);
    renderHome();
  }));

  if (materiaSel) {
    document.getElementById('detalheMateriaTitulo').textContent = `Tópicos — ${materiaSel.nome}`;
    document.getElementById('subtopicosBars').innerHTML = materiaSel.subtopicos.map((s) => {
      const cor = s.status === 'bom' ? 'var(--ok)' : s.status === 'atencao' ? 'var(--warn)' : 'var(--err)';
      return `<div><div class="bar-label"><span>${s.nome}</span><strong>${s.nota}/10</strong></div><div class="bar-track"><div class="bar-fill" style="width:${s.nota * 10}%;background:${cor};"></div></div></div>`;
    }).join('');
  } else {
    document.getElementById('detalheMateriaTitulo').textContent = 'Nenhuma disciplina vinculada';
    document.getElementById('subtopicosBars').innerHTML = '';
  }

  document.getElementById('traducaoInsights').innerHTML = tradutor.gerarTraducaoPedagogica(alunoAtual, planoAtual)
    .map((i) => `<div class="insight-item ${i.nivel}"><strong>${i.titulo}</strong><p style="margin:6px 0 0 0;">${i.mensagem}</p></div>`)
    .join('');
}

function renderListaAlunosCadastro() {
  const container = document.getElementById('listaAlunosCadastrados');
  container.innerHTML = alunos.map((a) => `
    <div class="student-row-card">
      <div>
        <strong>${a.nome}</strong> · <span class="muted-sm">${a.turma}</span><br/>
        <span class="muted-sm">Média: ${a.mediaGeral}/10 · ${a.materias.length} disciplina(s)</span>
      </div>
      <button type="button" class="btn btn-ghost btn-danger-soft btn-remover-aluno" data-id="${a.id}">Remover</button>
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
    .map(([k, v]) => `<span class="glossary-chip"><strong>${k}</strong> → ${v}</span>`)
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
      alert('Adicione pelo menos um tópico antes de vincular a disciplina.');
      return;
    }
    const media = parseFloat((tempSubtopicos.reduce((acc, s) => acc + s.nota, 0) / tempSubtopicos.length).toFixed(1));
    tempMaterias.push(new MateriaDesempenho(cod, nomeMat, media, freq, [...tempSubtopicos]));
    tempSubtopicos = [];
    document.getElementById('listaSubtopicosAdicionados').innerHTML = '';
    document.getElementById('materiasVinculadasPreview').textContent = `${tempMaterias.length} disciplina(s) vinculada(s).`;
  });

  document.getElementById('btnSalvarAlunoCompleto').addEventListener('click', () => {
    const nome = document.getElementById('cadNome').value.trim();
    const turma = document.getElementById('cadTurma').value.trim();
    const matricula = document.getElementById('cadMatricula').value.trim() || String(Date.now());
    const genero = document.getElementById('cadGenero').value;
    const avatarId = document.getElementById('cadAvatarSelect').value;
    const obs = document.getElementById('cadObs').value.trim();

    if (!nome || !turma) {
      alert('Preencha Nome e Turma.');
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
    document.getElementById('materiasVinculadasPreview').textContent = 'Nenhuma disciplina vinculada ainda.';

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
        return `<div class="insight-item ${r.reconhecido ? 'bom' : 'atencao'}"><strong>${r.original.trim()}</strong> → ${r.reconhecido ? r.traduzido : 'Termo novo'}</div>`;
      }).join('');
  });
}

init();
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html.strip() + "\n")

with open("src/css/styles.css", "w", encoding="utf-8") as f:
    f.write(styles_css.strip() + "\n")

with open("src/app.js", "w", encoding="utf-8") as f:
    f.write(app_js.strip() + "\n")

print("OK: TyDados atualizado com sucesso em:", os.getcwd())
