# Currículo sob medida

Uma skill para assistentes como o Claude Code e o Cursor. Você conta sua experiência uma vez, e ela gera currículos em PDF, em português e inglês, adaptados a cada vaga. Ela não inventa experiência: o que a vaga pede e você não tem aparece em uma lista à parte.

## Instalar

1. Clone ou baixe este repositório. A pasta inteira, com o nome `curriculo-sob-medida`, vai em:
   - Claude Code: `~/.claude/skills/`
   - Cursor: `.cursor/skills/`, dentro da pasta em que for trabalhar

   Com Git, para o Claude Code:

   ```bash
   git clone https://github.com/MatsuF12/skill-curriculo-sob-medida ~/.claude/skills/curriculo-sob-medida
   ```

   Se baixar o ZIP, renomeie a pasta extraída para `curriculo-sob-medida`.

2. Tenha Python 3.8 ou mais novo.
3. Instale o LaTeX, que gera o PDF:
   - Linux ou macOS: `bash ~/.claude/skills/curriculo-sob-medida/scripts/instalar_latex.sh` (ajuste o caminho se usar o Cursor)
   - Windows: [MiKTeX](https://miktex.org/download), aceitando instalar pacotes automaticamente

## Usar

Abra uma conversa nova e peça, por exemplo:

> Crie meu currículo em ~/meu-curriculo. Vou anexar o antigo e colar meu LinkedIn.

> Adapte meu currículo para esta vaga de analista na empresa X: [cole a descrição]

> Monte histórias STAR para minha entrevista de quinta.

Se faltar informação, ela pergunta antes de escrever. Não precisa ter tudo pronto: "quero fazer meu currículo" já basta para começar.

## Cuidados

- Seu currículo fica na pasta que você escolher, separado da skill. Se usar Git, deixe o repositório privado.
- O que você escreve ou anexa é processado pelo assistente que você usa. Não cole dados confidenciais da empresa.
- Leia o PDF inteiro antes de enviar. O verificador pega números sem origem, mas não julga exageros.

O visual é adaptado do [Jake's Resume](https://github.com/jakegut/resume), de Jake Gutierrez, sob a [licença MIT](LICENCA-TEMPLATE.txt).
