export class ExportadorPlanoService {
    static gerarHtmlFormatado(planoAula) {
        const { cabecalho, tema, conteudoLivre } = planoAula;
        const paragrafos = conteudoLivre.split('\n').filter((l) => l.trim() !== '').map((l) => <p style="margin:0 0 10px 0;"></p>).join('');
        return <div style="font-family:Arial,sans-serif;color:#111;max-width:800px;margin:0 auto;">
            <table style="width:100%;border-collapse:collapse;margin-bottom:16px;font-size:13px;">
                <tr><td colspan="2" style="border:1px solid #333;padding:10px;background:#f3f4f6;text-align:center;"><strong></strong><br/><span></span></td></tr>
                <tr><td style="border:1px solid #333;padding:8px;"><strong>Professor(a):</strong> </td><td style="border:1px solid #333;padding:8px;"><strong>Disciplina:</strong> </td></tr>
                <tr><td style="border:1px solid #333;padding:8px;"><strong>Turma:</strong> </td><td style="border:1px solid #333;padding:8px;"><strong>Periodo / C.H.:</strong>  ()</td></tr>
                <tr><td colspan="2" style="border:1px solid #333;padding:8px;"><strong>BNCC:</strong> </td></tr>
            </table>
            <h2 style="font-size:16px;border-bottom:1px solid #333;padding-bottom:6px;">Plano de Aula: </h2>
            <div></div>
        </div>;
    }
    static exportarWord(planoAula) {
        const html = <html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'><head><meta charset='utf-8'></head><body></body></html>;
        const blob = new Blob(['\ufeff', html], { type: 'application/msword' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = Plano_Aula_.doc;
        a.click();
        URL.revokeObjectURL(url);
    }
    static exportarPdf(planoAula) {
        const win = window.open('', '_blank', 'width=900,height=700');
        if (!win) return;
        win.document.write(<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><title>PDF</title></head><body></body></html>);
        win.document.close();
        win.focus();
        setTimeout(() => win.print(), 250);
    }
    static esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
}
