const TRECHO = 150;

// Data no assunto e trecho do texto: avisos iguais são agrupados na caixa de entrada
export const avisoDeDepoimento = (nome: string, texto: string, quando = new Date()) => {
  const limpo = texto.trim();
  const trecho = limpo.length > TRECHO ? `${limpo.slice(0, TRECHO).trimEnd()}…` : limpo;
  return {
    _subject: `Novo depoimento pendente no site (${quando.toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })})`,
    message: `${nome} enviou um depoimento:\n\n"${trecho}"\n\nRevise em https://danielcamucatto.dev.br/admin/depoimentos/`,
  };
};
