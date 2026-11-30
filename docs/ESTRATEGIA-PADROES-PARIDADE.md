# Atualização da estratégia — padrões de paridade

**Projeto:** SuperFácil — LOTOF-CIL-APP  
**Referência:** SUPERFACIL-PARIDADE-20261130-001  
**Data:** 30/11/2026  
**Status:** especificação registrada; integração da interface e anexação do XLSX aguardam validação técnica.

## Objetivo

Acrescentar à estratégia existente uma etapa de análise e escolha de padrões de pares/ímpares, preservando a regra de exclusão de exatamente cinco dezenas: dois pares e três ímpares.

## Fluxo funcional

1. O usuário seleciona exatamente 2 dezenas pares e 3 ímpares para excluir, entre 01 e 25.
2. O sistema valida a composição da exclusão e apresenta as 20 dezenas restantes, separadas em pares e ímpares.
3. O sistema calcula a paridade de cada concurso histórico: quantidade de pares e quantidade de ímpares nas 15 dezenas sorteadas.
4. A tela apresenta:
   - distribuição histórica dos padrões;
   - frequência absoluta e percentual de cada padrão;
   - sequência dos padrões dos concursos mais recentes;
   - comparação do padrão do último concurso com os anteriores;
   - seleção manual de um padrão ou sugestão estatística.
5. O usuário escolhe a quantidade de jogos.
6. O gerador cria jogos distintos com 15 dezenas, usando somente as 20 disponíveis e respeitando o padrão de paridade selecionado.
7. O sistema informa custo com base no preço vigente configurado e permite copiar os jogos.

## Padrões de paridade

Representação: **P/I**, em que P = quantidade de pares e I = quantidade de ímpares no resultado de 15 dezenas. Exemplos: 7/8 significa 7 pares e 8 ímpares; 6/9 significa 6 pares e 9 ímpares.

A imagem de referência mostra a sequência recente:
- Concurso 3841: 7/8
- Concurso 3840: 6/9
- Concurso 3839: 7/8

Esses três registros são exemplos visuais fornecidos pelo usuário. A planilha XLSX anexada nesta atualização deve ser tratada como fonte para recalcular e validar o histórico completo até o concurso 3841 antes de publicar frequências ou rankings.

## Regras de validação

- Exclusão: exatamente 5 dezenas, sendo 2 pares e 3 ímpares.
- Disponíveis: exatamente 20 dezenas, sem duplicidade.
- Cada jogo: exatamente 15 dezenas distintas, todas pertencentes às 20 disponíveis.
- Paridade do jogo: deve corresponder ao padrão selecionado.
- Se um padrão não puder ser formado com as 20 dezenas disponíveis, deve ser desabilitado e explicado, nunca gerar jogo inválido.
- Frequências devem apresentar denominador (quantidade de concursos analisados), janela e data de atualização.
- A sequência deve estar ordenada por número de concurso, do mais recente para o mais antigo.
- O sistema não deve chamar frequência histórica de previsão nem sugerir garantia ou aumento comprovado de probabilidade.

## Lógica de viabilidade

Se após as exclusões restarem E pares e O ímpares (E + O = 20), um padrão P/I será viável somente quando:
- P <= E;
- I <= O;
- P + I = 15.

A quantidade de combinações distintas daquele padrão é C(E,P) × C(O,I). A geração pode selecionar jogos dessa classe, sem repetição.

## Apresentação sugerida

### Cartão “Padrões históricos”
- Padrão (ex.: 7 pares / 8 ímpares)
- Ocorrências na janela
- Percentual da janela
- Posição no ranking de frequência

### Cartão “Últimos concursos”
Lista cronológica com concurso, data e padrão P/I, destacando o último resultado.

### Cartão “Escolher padrão”
- Seleção manual de um padrão viável;
- opção “Sugerir padrões” ordenada pela frequência histórica;
- aviso de que a frequência descreve o passado e não prevê o próximo sorteio.

## Fonte de dados

Arquivo fornecido nesta atualização: `loto_facil_asloterias_ate_concurso_3841_sorteio.xlsx`.

Antes de usar a planilha como fonte publicada, conferir abas, cabeçalhos, integridade dos concursos, duplicidades, lacunas, datas e recálculo de pares/ímpares. A anexação do arquivo binário ao repositório GitHub ainda precisa ser concluída e confirmada.

## Escopo desta especificação

Esta documentação não declara que a nova tela, a importação do XLSX, a sincronização com Supabase ou o deploy já foram implementados. A integração deve preservar os componentes e serviços existentes no projeto.
