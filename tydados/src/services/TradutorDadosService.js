export class TradutorDadosService {
    constructor(glossario) { this.glossario = glossario; }
    normalizarNota(valor) {
        const num = Number(String(valor).replace(',', '.'));
        if (Number.isNaN(num)) return 0;
        return num > 10 ? Number((num / 10).toFixed(1)) : Number(num.toFixed(1));
    }
    gerarTraducaoPedagogica(aluno, planoAula) {
        const insights = [];
        const textoPlano = ${planoAula.tema} .toLowerCase();
        aluno.materias.forEach((materia) => {
            materia.pontosFracos.forEach((sub) => {
                const ligado = textoPlano.includes(sub.nome.toLowerCase());
                insights.push({
                    nivel: ligado ? 'critico' : 'atencao',
                    materia: materia.nome,
                    titulo: ligado ? Atencao imediata em  (/10) : Gargalo registrado:  (/10),
                    mensagem: ligado
                        ? O plano atual trata de "" e exige base em . Faca revisao rapida ou atividade guiada para .
                        : ${aluno.nome} tem media /10 em , mas ponto fraco em .
                });
            });
        });
        if (!insights.length) {
            insights.push({
                nivel: 'bom',
                materia: planoAula.cabecalho.disciplina,
                titulo: 'Aderencia positiva ao plano de aula',
                mensagem: ${aluno.nome} esta bem alinhado ao tema "".
            });
        }
        return insights;
    }
}
