export const USUARIO_GITHUB = /^[a-z\d](?:[a-z\d]|-(?=[a-z\d])){0,38}$/i;

// Aceita o usuário, @usuário ou o link do perfil, que é o que muita gente cola
export const usuarioGithub = (valor: string) =>
  valor
    .trim()
    .replace(/^(?:https?:\/\/)?(?:www\.)?github\.com\/([^/?#]*).*$/i, '$1')
    .replace(/^@/, '');
