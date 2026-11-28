import { avisoDeDepoimento } from '../utils/aviso-depoimento';

describe('aviso de depoimento por e-mail', () => {
  it('leva a data no assunto e o texto na mensagem', () => {
    const aviso = avisoDeDepoimento('Pessoa Teste', ' Texto curto ', new Date('2026-11-28T21:29:12Z'));
    expect(aviso._subject).toContain('28/11/2026');
    expect(aviso._subject).toContain('18:29:12');
    expect(aviso.message).toContain('"Texto curto"');
    expect(aviso.message).toContain('/admin/depoimentos/');
  });

  it('corta texto longo', () => {
    const { message } = avisoDeDepoimento('Pessoa Teste', 'a'.repeat(500));
    expect(message).toContain(`"${'a'.repeat(150)}…"`);
  });
});
