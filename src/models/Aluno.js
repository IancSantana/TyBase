export class Subtopico {
    constructor(nome, nota, status = null) {
        this.nome = nome;
        this.nota = Number(nota);
        this.status = status || this.calcularStatus();
    }
    calcularStatus() {
        if (this.nota >= 7.5) return 'bom';
        if (this.nota >= 6.0) return 'atencao';
        return 'critico';
    }
}

export class MateriaDesempenho {
    constructor(codigo, nome, media, frequencia = 100, subtopicos = []) {
        this.codigo = codigo;
        this.nome = nome;
        this.media = Number(media);
        this.frequencia = Number(frequencia);
        this.subtopicos = subtopicos.map((s) => (s instanceof Subtopico ? s : new Subtopico(s.nome, s.nota, s.status)));
    }
    get pontosFracos() { return this.subtopicos.filter((s) => s.nota < 6.5); }
    get pontosFortes() { return this.subtopicos.filter((s) => s.nota >= 8.0); }
}

export class Aluno {
    constructor({ id, nome, turma, genero = 'F', avatarId = 'fem-01', obs = '', materias = [] }) {
        this.id = id;
        this.nome = nome;
        this.turma = turma;
        this.genero = genero;
        this.avatarId = avatarId;
        this.obs = obs;
        this.materias = materias.map((m) => (m instanceof MateriaDesempenho ? m : new MateriaDesempenho(m.codigo, m.nome, m.media, m.frequencia, m.subtopicos)));
    }
    get mediaGeral() {
        if (!this.materias.length) return 0;
        return Number((this.materias.reduce((acc, m) => acc + m.media, 0) / this.materias.length).toFixed(1));
    }
}
