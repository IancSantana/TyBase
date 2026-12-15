export class TradutorDadosService {
    constructor(glossario) { this.glossario = glossario; }
    gerarTraducaoPedagogica(aluno, planoAula) {
        const insights = [];
        const textoPlano = `${planoAula.tema} ${planoAula.conteudoLivre}`.toLowerCase();
        aluno.materias.forEach((materia) => {
            materia.pontosFracos.forEach((sub) => {
                const ligado = textoPlano.includes(sub.nome.toLowerCase());
                insights.push({
                    nivel: ligado ? 'critico' : 'atencao',
                    materia: materia.nome,
                    titulo: ligado ? `Atenção imediata em ${sub.nome} (${sub.nota}/10)` : `Gargalo registrado: ${sub.nome} (${sub.nota}/10)`,
                    mensagem: ligado
                        ? `O plano atual trata de "${planoAula.tema}" e exige base em ${sub.nome}. Faça revisão rápida ou atividade guiada para ${aluno.nome}.`
                        : `${aluno.nome} tem média ${materia.media}/10 em ${materia.nome}, mas ponto fraco em ${sub.nome}.`
                });
            });
        });
        if (!insights.length) {
            insights.push({
                nivel: 'bom',
                materia: planoAula.cabecalho.disciplina,
                titulo: 'Aderência positiva ao plano de aula',
                mensagem: `${aluno.nome} está bem alinhado ao tema "${planoAula.tema}".`
            });
        }
        return insights;
    }
}
