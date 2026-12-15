export class CabecalhoInstitucional {
    constructor({
        escola = 'Escola Estadual Modelo', rede = 'Secretaria de Educação / MEC',
        professor = 'Prof(a). Titular', disciplina = 'Matemática', turma = '8º Ano B',
        periodo = '1º Bimestre / 2026', cargaHoraria = '4h/aula', codigoBncc = 'EF08MA19'
    } = {}) {
        Object.assign(this, { escola, rede, professor, disciplina, turma, periodo, cargaHoraria, codigoBncc });
    }
}

export class PlanoAula {
    constructor({ cabecalho, tema = '', conteudoLivre = '', dataCriacao = new Date().toISOString() }) {
        this.cabecalho = cabecalho instanceof CabecalhoInstitucional ? cabecalho : new CabecalhoInstitucional(cabecalho);
        this.tema = tema;
        this.conteudoLivre = conteudoLivre;
        this.dataCriacao = dataCriacao;
    }
}
