# Coletar fatos

## Fontes

Peça o que a pessoa tiver: currículos antigos, texto do LinkedIn (colado ou exportado em PDF), certificados e avaliações de desempenho. O LinkedIn costuma bloquear acesso automático, então não conte com o link.

Leia cada fonte separadamente antes de juntar. Nenhuma vence por padrão, nem a mais recente.

## Conferir

Compare datas, cargos, vínculo, local, ferramentas, números e formação. Para cada diferença:

- registre em `auditoria/conflitos.md` com as versões e de onde vieram;
- pergunte à pessoa, de preferência com todos os conflitos em uma única mensagem;
- sem resposta, use a versão mais conservadora e deixe como pendente.

Informação ausente em uma fonte não é prova de que ela seja falsa.

## Perguntas que rendem bons itens

Faça poucas por vez, começando pelo emprego mais recente:

- O que existia antes de você chegar e o que mudou por sua causa?
- Que problema você resolveu que ninguém tinha resolvido?
- Quantas pessoas, clientes, pedidos ou áreas isso afetava?
- Como você sabe que deu certo? Quem mediu, e onde?
- O que foi seu e o que foi do time?

Sem número, um resultado observável serve: "passou a ser o processo padrão da área". Não sugira um número para ela aceitar.

## Gravar em `dados/`

- Um macro por fato, em PT e EN quando o texto muda (`\expUmDatasPT`, `\expUmDatasEN`).
- Nomes de macro só aceitam letras: `\expTresEmpresa`, não `\exp3Empresa`.
- Métrica repetida em mais de um currículo vira macro, com a origem no comentário acima.
- Escape `\%`, `\&`, `\$`, `\#` e `\_`. Um `%` solto apaga o resto da linha sem dar erro.
- Apague dos modelos as linhas e os blocos que não se aplicam.

## Escolher variantes

Uma variante é um foco, como `geral`, `lideranca` ou `dados`. Comece com uma. Crie a segunda só se a pessoa busca dois tipos de vaga diferentes: cada variante a mais é um arquivo por idioma para manter. Os fatos são os mesmos; mudam a seleção, a ordem e a ênfase.
