export class GlossarioTraducao {
    constructor(storageKey = 'tydados_glossario_v1') {
        this.storageKey = storageKey;
        this.dicionarioBase = {
            MAT: 'Matemática', PORT: 'Língua Portuguesa', HIST: 'História', GEO: 'Geografia',
            CIEN: 'Ciências', BIO: 'Biologia', FIS: 'Física', QUI: 'Química',
            GEOM: 'Geometria', ALG: 'Álgebra', INTERP: 'Interpretação de Texto', GRAM: 'Gramática',
            AV1: 'Avaliação 1', AV2: 'Avaliação 2', REC: 'Recuperação', F: 'Falta', FJ: 'Falta Justificada'
        };
        this.regrasPersonalizadas = this.carregarRegras();
    }
    carregarRegras() {
        try { return JSON.parse(localStorage.getItem(this.storageKey)) || {}; } catch { return {}; }
    }
    salvarRegras() { localStorage.setItem(this.storageKey, JSON.stringify(this.regrasPersonalizadas)); }
    adicionarRegra(sigla, significado) {
        const chave = sigla.trim().toUpperCase();
        if (!chave || !significado.trim()) return;
        this.regrasPersonalizadas[chave] = significado.trim();
        this.salvarRegras();
    }
    obterTodosTermos() { return { ...this.dicionarioBase, ...this.regrasPersonalizadas }; }
    traduzirTermo(termo) {
        if (!termo) return { original: '', traduzido: '', reconhecido: false };
        const chave = termo.trim().toUpperCase();
        const todos = this.obterTodosTermos();
        return todos[chave]
            ? { original: termo, traduzido: todos[chave], reconhecido: true }
            : { original: termo, traduzido: termo, reconhecido: false };
    }
}
