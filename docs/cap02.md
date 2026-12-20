# Capítulo — Projeto de ML de ponta a ponta

## Conceitos-chave

A idea do capitulo é realizar um projeto de ponta a ponta, seguindo esses passos

1. Analisar o panorama geral.
2. Obter os dados.
3. Identificar e visualizar os dados para obter informações úteis.
4. Preparar os dados para os algoritmos do aprendizado de máquina.
5. Selecionar e treinar um modelo.
6. Aperfeiçoar o modelo.
7. Apresentar a solução.
8. Colocar em produção, monitorar e fazer a manutenção do sistema

### Aprendizados

* [Pipelines](pipelines.md)
* [Medidas de desempenho](cap2_medidas_de_desempenho.md)
    
## O problema

Preciso criar um modelo de regressão para prever o preço do imóvel para uma determinada região, pois minha empresa utilizará essa informação para outro algorítimo que irá avaliar se vale a pena investir na área

## Código de referência

📓 [Notebook do capítulo]({{ nb() }})

## Exercícios

<!-- Soluções dos exercícios -->

## Insights e dúvidas

<!-- O que me confundiu, o que ficou claro -->
Ao criar um dataframe de teste e de treinamento é sempre importante definir um conjunto fixo, pois com o tempo o algorítimo verá todo o conjunto de dados.

O conjunto de teste precisa ser representativo, no exemplo do preço das casas, a renda média é importante, então o conjunto de testes deve conter uma proporção semelhante de informações do conjunto total

O treinamento dos escaolanemtnos devem ser realizados apenas com os conjuntos de treinamento
