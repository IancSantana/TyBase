export class ExportadorPlanoService {
    static gerarHtmlFormatado(planoAula) {
        const { cabecalho, tema, conteudoLivre } = planoAula;
        const paragrafos = conteudoLivre.split('\n').filter((l) => l.trim() !== '').map((l) => `<p style="margin:0 0 10px 0;">${this.esc(l)}</p>`).join('');
        return `<div style="font-family:Arial,sans-serif;color:#111;max-width:800px;margin:0 auto;">
            <table style="width:100%;border-collapse:collapse;margin-bottom:16px;font-size:13px;">
                <tr><td colspan="2" style="border:1px solid #333;padding:10px;background:#f3f4f6;text-align:center;"><strong>${this.esc(cabecalho.escola)}</strong><br/><span>${this.esc(cabecalho.rede)}</span></td></tr>
                <tr><td style="border:1px solid #333;padding:8px;"><strong>Professor(a):</strong> ${this.esc(cabecalho.professor)}</td><td style="border:1px solid #333;padding:8px;"><strong>Disciplina:</strong> ${this.esc(cabecalho.disciplina)}</td></tr>
                <tr><td style="border:1px solid #333;padding:8px;"><strong>Turma:</strong> ${this.esc(cabecalho.turma)}</td><td style="border:1px solid #333;padding:8px;"><strong>Período / C.H.:</strong> ${this.esc(cabecalho.periodo)} (${this.esc(cabecalho.cargaHoraria)})</td></tr>
                <tr><td colspan="2" style="border:1px solid #333;padding:8px;"><strong>BNCC:</strong> ${this.esc(cabecalho.codigoBncc)}</td></tr>
            </table>
            <h2 style="font-size:16px;border-bottom:1px solid #333;padding-bottom:6px;">Plano de Aula: ${this.esc(tema || 'Sem título')}</h2>
            <div>${paragrafos || '<p><em>Sem conteúdo.</em></p>'}</div>
        </div>`;
    }
    static exportarWord(planoAula) {
        const html = `<html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'><head><meta charset='utf-8'></head><body>${this.gerarHtmlFormatado(planoAula)}</body></html>`;
        const blob = new Blob(['\ufeff', html], { type: 'application/msword' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `Plano_Aula_${(planoAula.tema || 'TyDados').replace(/\s+/g, '_')}.doc`;
        a.click();
        URL.revokeObjectURL(url);
    }
    static exportarPdf(planoAula) {
        const win = window.open('', '_blank', 'width=900,height=700');
        if (!win) return;
        win.document.write(`<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><title>PDF</title></head><body>${this.gerarHtmlFormatado(planoAula)}</body></html>`);
        win.document.close();
        win.focus();
        setTimeout(() => win.print(), 250);
    }
    static esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
}
