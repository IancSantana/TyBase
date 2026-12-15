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
  <title>TyDados — Dados e Aula</title>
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
          <div class="brand-sub">Apoio ao professor</div>
        </div>
      </div>

      <nav class="side-nav" aria-label="Páginas">
        <button type="button" class="nav-item active" data-page="homepage">
          <span class="nav-dot"></span>
          <span>Aluno e Gráficos</span>
        </button>
        <button type="button" class="nav-item" data-page="cadastroPage">
          <span class="nav-dot"></span>
          <span>Novo Aluno</span>
        </button>
        <button type="button" class="nav-item" data-page="secondpage">
          <span class="nav-dot"></span>
          <span>Plano de Aula</span>
        </button>
        <button type="button" class="nav-item" data-page="tradutorpage">
          <span class="nav-dot"></span>
          <span>Siglas e Planilhas</span>
        </button>
      </nav>

      <div class="sidebar-focus">
        <label class="field-label" for="selectAluno">Aluno atual</label>
        <select id="selectAluno" class="control"></select>
      </div>

      <div class="gadget-box">
        <div class="gadget-title">Visual da tela</div>
        <div class="field-group">
          <label class="field-label" for="selectTema">Fundo</label>
          <select id="selectTema" class="control control-sm">
            <option value="claro">Claro (padrão)</option>
            <option value="creme">Papel suave</option>
            <option value="lousa">Lousa verde</option>
            <option value="escuro">Escuro</option>
          </select>
        </div>
        <div class="grid-2 compact-gap">
          <div class="field-group">
            <label class="field-label" for="selectCor">Cor</label>
            <select id="selectCor" class="control control-sm">
              <option value="azul">Azul</option>
              <option value="verde">Verde</option>
              <option value="indigo">Índigo</option>
              <option value="ambar">Âmbar</option>
            </select>
          </div>
          <div class="field-group">
            <label class="field-label" for="selectFonte">Letra</label>
            <select id="selectFonte" class="control control-sm">
              <option value="normal">Normal</option>
              <option value="grande">Maior</option>
            </select>
          </div>
        </div>
      </div>
    </aside>

    <main class="workspace">
      <!-- PÁGINA 1: ALUNO E GRÁFICOS -->
      <section id="homepage" class="page-view active">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <h2>Painel do Aluno</h2>
              <p class="subtitle">Veja onde o aluno vai bem, onde precisa de ajuda e o que muda na sua aula.</p>
            </div>
            <div class="kpi-strip">
              <div class="kpi-pill">
                <span class="kpi-label">Turma</span>
                <strong id="alunoTurmaBadge">-</strong>
              </div>
              <div class="kpi-pill">
                <span class="kpi-label">Matérias</span>
                <strong id="alunoQtdMaterias">-</strong>
              </div>
              <div class="kpi-pill accent">
                <span class="kpi-label">Média</span>
                <strong id="alunoMediaGeral">-</strong>
              </div>
            </div>
          </header>

          <div class="main-layout">
            <article class="panel avatar-card">
              <div class="avatar-frame">
                <div id="avatarVisual"></div>
              </div>
              <h3 id="alunoNomeTitulo" class="avatar-title">-</h3>
              <p class="muted-sm">Avatar padrão do aluno</p>

              <div class="field-group text-left">
                <label class="field-label" for="selectAvatar">Trocar personagem</label>
                <select id="selectAvatar" class="control"></select>
              </div>

              <div id="obsPedagogicasBox" class="obs-box" style="display:none;">
                <div class="obs-title">Recado do professor</div>
                <p id="obsPedagogicasTexto"></p>
              </div>
            </article>

            <div class="content-stack">
              <article class="panel">
                <div class="panel-head">
                  <h3>Matérias do aluno</h3>
                  <span class="muted-sm">Toque em uma matéria para ver detalhes</span>
                </div>
                <div id="materiasList" class="subjects-grid"></div>
              </article>

              <div class="charts-grid">
                <article class="panel">
                  <div class="panel-head">
                    <h3 id="detalheMateriaTitulo">Notas por assunto</h3>
                  </div>
                  <div id="subtopicosBars" class="bars-list"></div>
                </article>

                <article class="panel">
                  <div class="panel-head">
                    <h3>Situação por assunto (Pizza)</h3>
                  </div>
                  <div id="graficoPizzaBox" class="pie-wrap"></div>
                </article>
              </div>

              <article class="panel">
                <div class="panel-head">
                  <h3>O que fazer na aula</h3>
                  <span class="muted-sm">Baseado nas notas e no plano atual</span>
                </div>
                <div id="traducaoInsights" class="insights-stack"></div>
              </article>
            </div>
          </div>
        </div>
      </section>

      <!-- PÁGINA 2: NOVO ALUNO -->
      <section id="cadastroPage" class="page-view">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <h2>Cadastrar Aluno</h2>
              <p class="subtitle">Preencha os dados do aluno sem precisar subir planilha.</p>
            </div>
          </header>

          <div class="two-cols">
            <article class="panel form-stack">
              <h3>Dados básicos</h3>
              <div class="grid-2">
                <div class="field-group span-2">
                  <label class="field-label" for="cadNome">Nome do aluno</label>
                  <input id="cadNome" class="control" placeholder="Ex.: Mariana Souza" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadTurma">Turma</label>
                  <input id="cadTurma" class="control" placeholder="Ex.: 8º Ano B" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadMatricula">Código / Matrícula</label>
                  <input id="cadMatricula" class="control" placeholder="Opcional" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadGenero">Sexo / Gênero</label>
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
                  <label class="field-label" for="cadObs">Observações importantes</label>
                  <textarea id="cadObs" rows="2" class="control" placeholder="Ex.: Tem dificuldade em geometria, gosta de contas visuais..."></textarea>
                </div>
              </div>

              <div class="section-sep"></div>

              <h3>Notas por assunto</h3>
              <div class="grid-2">
                <div class="field-group">
                  <label class="field-label" for="cadMateriaSel">Matéria</label>
                  <select id="cadMateriaSel" class="control">
                    <option value="MAT">Matemática</option>
                    <option value="PORT">Língua Portuguesa</option>
                    <option value="CIEN">Ciências</option>
                    <option value="HIST">História</option>
                    <option value="GEO">Geografia</option>
                  </select>
                </div>
                <div class="field-group">
                  <label class="field-label" for="cadFreq">Presença (%)</label>
                  <input type="number" id="cadFreq" min="0" max="100" value="95" class="control" />
                </div>
              </div>

              <div class="sub-box">
                <div class="grid-2">
                  <input id="cadSubtopicoNome" class="control" placeholder="Assunto (ex.: Geometria)" />
                  <input type="number" step="0.1" min="0" max="10" id="cadSubtopicoNota" class="control" placeholder="Nota 0 a 10" />
                </div>
                <button id="btnAdicionarSub" type="button" class="btn btn-ghost full">+ Incluir assunto</button>
                <div id="listaSubtopicosAdicionados" class="temp-list"></div>
              </div>

              <button id="btnSalvarAlunoMateria" type="button" class="btn btn-ghost full">Guardar matéria no aluno</button>
              <div id="materiasVinculadasPreview" class="muted-sm">Nenhuma matéria adicionada ainda.</div>

              <button id="btnSalvarAlunoCompleto" type="button" class="btn btn-primary full">Salvar aluno</button>
            </article>

            <article class="panel">
              <div class="panel-head">
                <h3>Alunos salvos</h3>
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
              <h2>Plano de Aula</h2>
              <p class="subtitle">Escreva do seu jeito e baixe pronto em Word ou PDF com o cabeçalho da escola.</p>
            </div>
          </header>

          <div class="two-cols">
            <article class="panel form-stack">
              <h3>Cabeçalho da escola</h3>
              <div class="grid-2">
                <input id="cabEscola" class="control" placeholder="Escola" />
                <input id="cabRede" class="control" placeholder="Rede / Secretaria / MEC" />
                <input id="cabProfessor" class="control" placeholder="Professor(a)" />
                <input id="cabDisciplina" class="control" placeholder="Matéria" />
                <input id="cabTurma" class="control" placeholder="Turma" />
                <input id="cabPeriodo" class="control" placeholder="Período / Bimestre" />
                <input id="cabCarga" class="control" placeholder="Carga horária" />
                <input id="cabBncc" class="control" placeholder="Código BNCC" />
              </div>
              <button id="btnSalvarCabecalho" type="button" class="btn btn-ghost">Salvar cabeçalho</button>

              <div class="section-sep"></div>

              <h3>Escreva seu plano</h3>
              <div class="field-group">
                <label class="field-label" for="planoTema">Tema da aula</label>
                <input id="planoTema" class="control" placeholder="Ex.: Geometria — Área e Perímetro" />
              </div>
              <div class="field-group">
                <label class="field-label" for="planoConteudo">O que vai acontecer na aula</label>
                <textarea id="planoConteudo" rows="8" class="control" placeholder="Escreva livremente o objetivo, as atividades e como vai avaliar..."></textarea>
              </div>

              <div class="btn-row">
                <button id="btnAtualizarPlano" type="button" class="btn btn-primary">Atualizar painel</button>
                <button id="btnExportarWord" type="button" class="btn btn-ghost">Baixar Word (.doc)</button>
                <button id="btnExportarPdf" type="button" class="btn btn-ghost">Salvar PDF</button>
              </div>
            </article>

            <article class="panel">
              <div class="panel-head">
                <h3>Como vai ficar o documento</h3>
              </div>
              <div id="planoPreview" class="doc-sheet"></div>
            </article>
          </div>
        </div>
      </section>

      <!-- PÁGINA 4: SIGLAS E PLANILHAS (SIMPLES) -->
      <section id="tradutorpage" class="page-view">
        <div class="page-stack">
          <header class="page-header">
            <div>
              <h2>Siglas e Planilhas</h2>
              <p class="subtitle">Ensine o que significa cada sigla curta da sua planilha para não precisar adivinhar depois.</p>
            </div>
          </header>

          <div class="two-cols">
            <article class="panel form-stack">
              <h3>Cadastrar uma sigla nova</h3>
              <div class="grid-2">
                <div class="field-group">
                  <label class="field-label" for="novaSigla">Sigla na planilha</label>
                  <input id="novaSigla" class="control" placeholder="Ex.: DIAG_1" />
                </div>
                <div class="field-group">
                  <label class="field-label" for="novoSignificado">Significado real</label>
                  <input id="novoSignificado" class="control" placeholder="Ex.: Prova Diagnóstica 1" />
                </div>
              </div>
              <button id="btnAdicionarRegra" type="button" class="btn btn-primary">Adicionar sigla</button>

              <div class="section-sep"></div>

              <h3>Testar várias siglas de uma vez</h3>
              <label class="field-label" for="testeSiglasInput">Digite separadas por vírgula</label>
              <input id="testeSiglasInput" class="control" placeholder="Ex.: MAT, GEOM, DIAG_1, AV1" />
              <button id="btnTestarTraducao" type="button" class="btn btn-ghost">Ver o que significa</button>
              <div id="resultadoTesteTraducao" class="insights-stack"></div>
            </article>

            <article class="panel">
              <div class="panel-head">
                <h3>Siglas já conhecidas</h3>
                <span class="muted-sm">Base + suas regras</span>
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
  --bg-hover: #e2ebf6;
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
  --radius-lg: 16px;
  --radius-md: 12px;
  --radius-sm: 9px;
  --shadow-card: 0 4px 18px rgba(15, 23, 42, 0.04);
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
  --shadow-card: 0 6px 22px rgba(0, 0, 0, 0.24);
}

body[data-accent="verde"] { --accent: #0d9488; --accent-hover: #0f766e; --accent-ink: #ffffff; --accent-soft: rgba(13, 148, 136, 0.12); --line-strong: rgba(13, 148, 136, 0.35); }
body[data-accent="indigo"] { --accent: #4f46e5; --accent-hover: #4338ca; --accent-ink: #ffffff; --accent-soft: rgba(79, 70, 229, 0.12); --line-strong: rgba(79, 70, 229, 0.35); }
body[data-accent="ambar"] { --accent: #d97706; --accent-hover: #b45309; --accent-ink: #ffffff; --accent-soft: rgba(217, 119, 6, 0.13); --line-strong: rgba(217, 119, 6, 0.35); }
body[data-font="grande"] { font-size: 16.5px; }

* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--bg-canvas);
  color: var(--text-main);
  font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
  -webkit-font-smoothing: antialiased;
  transition: background-color 180ms ease, color 180ms ease;
}

.app-shell {
  display: grid;
  grid-template-columns: 244px minmax(0, 1fr);
  min-height: 100vh;
}

.sidebar {
  background: var(--bg-rail);
  border-right: 1px solid var(--line);
  padding: 20px 15px;
  display: flex;
  flex-direction: column;
  gap: 18px;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
}

.brand-box {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 2px 6px;
}

.brand-badge {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  background: var(--accent);
  color: var(--accent-ink);
  font-weight: 700;
  font-size: 0.9rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.brand-name { font-size: 1.04rem; font-weight: 700; }
.brand-sub { font-size: 0.74rem; color: var(--text-soft); }

.side-nav { display: flex; flex-direction: column; gap: 4px; }
.nav-item {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 9px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid transparent;
  background: transparent;
  color: var(--text-soft);
  font-size: 0.88rem;
  font-weight: 500;
  font-family: inherit;
  text-align: left;
  cursor: pointer;
  transition: all 150ms ease;
}
.nav-item:hover { background: var(--bg-elevated); color: var(--text-main); }
.nav-item.active { background: var(--accent-soft); border-color: var(--line-strong); color: var(--text-main); font-weight: 600; }
.nav-dot { width: 7px; height: 7px; border-radius: 50%; background: currentColor; opacity: 0.4; }
.nav-item.active .nav-dot { opacity: 1; background: var(--accent); }

.sidebar-focus {
  padding-top: 12px;
  border-top: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.gadget-box {
  margin-top: auto;
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 9px;
}
.gadget-title { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-soft); }
.compact-gap { gap: 8px; }

.workspace { padding: 26px 32px; max-width: 1320px; width: 100%; }
.page-view { display: none; }
.page-view.active { display: block; animation: pageFade 220ms ease; }
@keyframes pageFade { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }

.page-stack { display: flex; flex-direction: column; gap: 20px; }
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  flex-wrap: wrap;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--line);
}
.page-header h2 { margin: 0; font-size: 1.38rem; font-weight: 700; }
.subtitle { margin: 4px 0 0 0; color: var(--text-soft); font-size: 0.88rem; }

.kpi-strip { display: flex; gap: 10px; flex-wrap: wrap; }
.kpi-pill {
  background: var(--bg-panel);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  border-radius: var(--radius-md);
  padding: 8px 14px;
  display: flex;
  flex-direction: column;
  min-width: 102px;
}
.kpi-pill.accent { border-color: var(--line-strong); background: var(--accent-soft); }
.kpi-label { font-size: 0.68rem; font-weight: 700; color: var(--text-soft); text-transform: uppercase; }
.kpi-pill strong { font-size: 1rem; margin-top: 2px; }

.main-layout {
  display: grid;
  grid-template-columns: 280px minmax(0, 1fr);
  gap: 18px;
  align-items: start;
}
.content-stack, .form-stack, .bars-list, .insights-stack, .students-list { display: flex; flex-direction: column; gap: 16px; }
.charts-grid, .two-cols { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }

.panel {
  background: var(--bg-panel);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  border-radius: var(--radius-lg);
  padding: 18px;
}
.panel h3 { margin: 0; font-size: 0.98rem; font-weight: 650; }
.panel-head { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 12px; }

.avatar-card { text-align: center; }
.text-left { text-align: left; }
.avatar-frame {
  height: 215px;
  border-radius: var(--radius-md);
  background: var(--avatar-bg);
  border: 1px solid var(--line);
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  margin-bottom: 12px;
}
.avatar-frame img, .avatar-frame video { width: 100%; height: 100%; object-fit: contain; }
.avatar-title { margin: 0; font-size: 1.06rem; }

.obs-box { margin-top: 14px; padding-top: 12px; border-top: 1px solid var(--line); text-align: left; }
.obs-title { font-size: 0.7rem; font-weight: 700; color: var(--text-soft); text-transform: uppercase; margin-bottom: 4px; }
.obs-box p { margin: 0; font-size: 0.85rem; line-height: 1.45; }

.subjects-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 10px; }
.materia-card {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  padding: 12px;
  cursor: pointer;
  transition: all 150ms ease;
}
.materia-card:hover { background: var(--bg-hover); }
.materia-card.selected { border-color: var(--accent); background: var(--accent-soft); }
.materia-top { display: flex; justify-content: space-between; font-weight: 650; font-size: 0.92rem; }
.tag-weak { margin-top: 6px; font-size: 0.78rem; font-weight: 600; color: var(--warn); }

.bar-label { display: flex; justify-content: space-between; font-size: 0.86rem; margin-bottom: 5px; }
.bar-track { height: 10px; border-radius: 999px; background: var(--bg-elevated); border: 1px solid var(--line); overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; transition: width 240ms ease; }

.pie-wrap { display: flex; align-items: center; gap: 18px; flex-wrap: wrap; min-height: 150px; }
.pie-legend { display: flex; flex-direction: column; gap: 8px; font-size: 0.85rem; }
.legend-row { display: flex; align-items: center; gap: 8px; }
.legend-swatch { width: 11px; height: 11px; border-radius: 3px; flex-shrink: 0; }

.insight-item {
  background: var(--bg-elevated);
  border: 1px solid var(--line);
  border-left: 4px solid var(--accent);
  border-radius: var(--radius-sm);
  padding: 12px 14px;
  font-size: 0.88rem;
  line-height: 1.45;
}
.insight-item.critico { border-left-color: var(--err); }
.insight-item.atencao { border-left-color: var(--warn); }
.insight-item.bom { border-left-color: var(--ok); }

.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
.span-2 { grid-column: span 2; }
.field-group { display: flex; flex-direction: column; gap: 4px; }
.field-label { font-size: 0.76rem; font-weight: 600; color: var(--text-soft); }

.control {
  width: 100%;
  background: var(--bg-elevated);
  color: var(--text-main);
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 8px 11px;
  font-size: 0.88rem;
  font-family: inherit;
}
.control-sm { padding: 6px 9px; font-size: 0.82rem; }
.control:focus { outline: none; border-color: var(--accent); background: var(--bg-panel); }
textarea.control { resize: vertical; min-height: 82px; }

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 36px;
  padding: 0 15px;
  border-radius: var(--radius-sm);
  font-size: 0.86rem;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  border: 1px solid transparent;
  transition: all 150ms ease;
}
.btn.full { width: 100%; }
.btn-primary { background: var(--accent); color: var(--accent-ink); }
.btn-primary:hover { background: var(--accent-hover); }
.btn-ghost { background: var(--bg-elevated); color: var(--text-main); border-color: var(--line); }
.btn-ghost:hover { background: var(--bg-hover); }
.btn-danger-soft { height: 30px; padding: 0 10px; font-size: 0.78rem; background: rgba(220, 38, 38, 0.10); color: var(--err); border-color: rgba(220, 38, 38, 0.25); }
.btn-row { display: flex; gap: 10px; flex-wrap: wrap; }

.sub-box { background: var(--bg-elevated); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 12px; display: flex; flex-direction: column; gap: 9px; }
.temp-list { display: flex; flex-direction: column; gap: 4px; font-size: 0.82rem; color: var(--text-soft); }
.student-row-card { background: var(--bg-elevated); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 12px 14px; display: flex; justify-content: space-between; align-items: center; gap: 12px; }
.doc-sheet { background: #ffffff; color: #0f172a; border: 1px solid rgba(15, 23, 42, 0.12); border-radius: var(--radius-md); padding: 20px; min-height: 380px; }
.glossary-grid { display: flex; flex-wrap: wrap; gap: 8px; }
.glossary-chip { background: var(--bg-elevated); border: 1px solid var(--line); border-radius: var(--radius-sm); padding: 6px 10px; font-size: 0.82rem; }
.section-sep { height: 1px; background: var(--line); margin: 2px 0; }
.muted-sm { color: var(--text-soft); font-size: 0.8rem; }

@media (max-width: 1024px) {
  .app-shell { grid-template-columns: 1fr; }
  .sidebar { position: static; height: auto; border-right: none; border-bottom: 1px solid var(--line); }
  .workspace { padding: 20px 16px; }
  .main-layout, .charts-grid, .two-cols { grid-template-columns: 1fr; }
}
"""

app_js = """import { Aluno, MateriaDesempenho } from './models/Aluno.js';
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
  conteudoLivre: 'Objetivo: Calcular área de figuras simples.\\nAtividade: Medir e calcular com exemplos do dia a dia.\\nAvaliação: Exercícios curtos em sala.'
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
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html.strip() + "\n")

with open("src/css/styles.css", "w", encoding="utf-8") as f:
    f.write(styles_css.strip() + "\n")

with open("src/app.js", "w", encoding="utf-8") as f:
    f.write(app_js.strip() + "\n")

print("OK: TyDados atualizado com gráficos de pizza e horizontais.")
