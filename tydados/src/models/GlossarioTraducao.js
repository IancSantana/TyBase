export class GlossarioTraducao {
    constructor(storageKey = 'tydados_glossario_v1') {
        this.storageKey = storageKey;
        this.dicionarioBase = {
            MAT: 'Matematica', PORT: 'Lingua Portuguesa', HIST: 'Historia', GEO: 'Geografia',
            CIEN: 'Ciencias', BIO: 'Biologia', FIS: 'Fisica', QUI: 'Quimica',
            GEOM: 'Geometria', ALG: 'Algebra', INTERP: 'Interpretacao de Texto', GRAM: 'Gramatica',
            AV1: 'Avaliacao 1', AV2: 'Avaliacao 2', REC: 'Recuperacao', F: 'Falta', FJ: 'Falta Justificada'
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
