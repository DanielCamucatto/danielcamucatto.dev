import { render, screen, waitFor } from '@testing-library/react';
import Depoimentos from '../components/home/Depoimentos';
import { LanguageProvider } from '../contexts/LanguageContext';

describe('link direto para os depoimentos', () => {
  const rolar = jest.fn();

  beforeEach(() => {
    rolar.mockClear();
    Element.prototype.scrollIntoView = rolar;
    global.fetch = jest.fn().mockResolvedValue({
      ok: true,
      json: async () => ({ ativo: true, chaveTurnstile: 'chave-de-teste', lista: [] }),
    }) as unknown as typeof fetch;
  });

  afterEach(() => {
    window.location.hash = '';
  });

  const montar = () => render(<LanguageProvider><Depoimentos /></LanguageProvider>);

  it('rola até a seção e abre o formulário quando a URL tem #depoimentos', async () => {
    window.location.hash = '#depoimentos';
    const { container } = montar();
    await waitFor(() => expect(container.querySelector('#form-depoimento')).not.toBeNull());
    await waitFor(() => expect(rolar).toHaveBeenCalled());
  });

  it('não mexe na página sem a âncora', async () => {
    const { container } = montar();
    await screen.findByRole('button');
    expect(container.querySelector('#form-depoimento')).toBeNull();
    expect(rolar).not.toHaveBeenCalled();
  });
});
