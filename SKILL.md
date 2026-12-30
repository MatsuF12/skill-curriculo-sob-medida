---
name: curriculo-sob-medida
description: >-
  Monta, adapta e revisa currículos em PDF (português e inglês) a partir de uma
  fonte única de fatos, sem inventar experiência. Use quando a pessoa pedir para
  criar ou atualizar o currículo, adaptar o currículo a uma vaga, comparar uma
  descrição de vaga com sua experiência, alinhar o LinkedIn com o currículo ou
  preparar histórias STAR para entrevistas.
---

# Currículo sob medida

Cada fato fica em um só lugar e alimenta todos os currículos:

```
dados/  ->  curriculos/<variante>-<idioma>.tex  ->  vagas/<empresa>/  ->  PDF
fatos       texto-base                             cópia adaptada
```

## Regras que valem sempre

1. **Não invente nem aumente.** Empresa, cargo, data, ferramenta, responsabilidade e número precisam vir da pessoa ou de um documento dela. Ela pedir ou a vaga exigir não muda isso.
2. **Habilidade listada não é experiência.** Não atribua uma ferramenta a um emprego sem confirmação. O que está em estudo aparece como estudo.
3. **Não resolva conflito em silêncio.** Se as fontes discordam, registre em `auditoria/conflitos.md` e pergunte.
4. **Estimativa aparece como estimativa**, também no currículo.
5. **Adaptar a uma vaga não altera `dados/` nem `curriculos/`.** Fato novo que surgir na conversa entra primeiro em `dados/`, com o aval da pessoa.
6. **Os dados são pessoais.** Não envie o conteúdo a serviços externos nem faça commit ou push sem pedido.

## Antes de escrever: há informação suficiente?

Faça esta checagem em todo pedido de currículo, novo ou adaptado. Primeiro leia o que a pessoa já enviou e o que existe em `dados/`; não pergunte o que já está lá.

- **Não veio nada:** não gere currículo de exemplo. Peça o currículo antigo ou o texto do LinkedIn. Se ela não tiver, faça a entrevista de `references/coletar-fatos.md`.
- **Falta algo essencial:** pergunte antes de escrever. O essencial está em "Mínimo para começar", no mesmo arquivo.
- **Há o essencial, mas os itens estão fracos** (só tarefas, sem contexto ou resultado): pergunte sobre os 2 ou 3 mais importantes antes de redigir.
- **Falta só o opcional:** siga em frente e diga no final o que deixaria o currículo mais forte.

Como perguntar: até 5 perguntas por mensagem, das mais importantes para as menos, com um exemplo curto de resposta quando ajudar. Aceite "não sei" e "não tenho" sem insistir. Se ela pedir para seguir mesmo assim, faça com o que existe, deixe `PREENCHER` no que for essencial, omita o resto e avise que ainda não está pronto para enviar.

## Scripts

Rode com `python3` (no Windows, `python` ou `py`). `<skill>` é a pasta deste arquivo.

| Script | Uso |
| --- | --- |
| `<skill>/scripts/novo_projeto.py <pasta> --variantes geral --idiomas pt en` | Cria o projeto; não sobrescreve arquivos |
| `<skill>/scripts/verificar.py --projeto <pasta> [--vaga <slug>]` | Aponta campos vazios, `%` sem barra, números sem origem e termos novos |
| `<skill>/scripts/compilar.py --projeto <pasta> [--vaga <slug>] [--copiar-para <destino>]` | Gera os PDFs em `saida/` |
| `<skill>/scripts/instalar_latex.sh` | Instala o TinyTeX sem sudo (Linux e macOS). Baixa da internet: peça autorização antes |

No Windows, o LaTeX vem do MiKTeX (https://miktex.org/download).

## Qual fluxo seguir

**Primeira vez, ou fatos novos.** Leia `references/coletar-fatos.md`. Crie o projeto, preencha `dados/` e só então escreva os currículos.

**Escrever ou melhorar textos.** Leia `references/escrever-itens.md`.

**Adaptar a uma vaga.** Leia `references/adaptar-vaga.md`. O resultado fica em `vagas/<slug>/`.

**Entrevista ou LinkedIn.** Leia `references/entrevista-e-linkedin.md`.

## Antes de entregar

1. Rode `verificar.py`. Corrija todo ERRO e avalie cada AVISO.
2. Rode `compilar.py`. O alvo é até 2 páginas, sem texto passando da margem.
3. Leia o texto final inteiro. O script não percebe uma frase que exagera um fato verdadeiro.
4. Abra o PDF, se o ambiente permitir. Senão, diga à pessoa que a parte visual não foi conferida.
5. Informe o que mudou, o que ficou de fora e o que ela ainda precisa confirmar.
