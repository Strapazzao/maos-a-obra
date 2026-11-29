# Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras & TensorFlow

Meus estudos e anotações do livro de **Aurélien Géron**, escritos em Python
(Scikit-Learn, Keras & TensorFlow).

## Estrutura

Cada capítulo do livro tem uma pasta com notebooks e experimentos:

```
cap01_visao_geral_ml/            # Cap. 1 – A visão geral do ML
cap02_projeto_ponta_a_ponta/     # Cap. 2 – Projeto de ML de ponta a ponta
cap03_classificacao/             # Cap. 3 – Classificação
cap04_treinando_modelos/         # Cap. 4 – Treinando modelos
cap05_svms/                      # Cap. 5 – Máquinas de Vetores de Suporte
cap06_arvores_decisao/           # Cap. 6 – Árvores de Decisão
cap07_ensemble_random_forests/   # Cap. 7 – Ensemble Learning e Random Forests
cap08_pca/                       # Cap. 8 – Redução de Dimensionalidade
cap09_aprendizado_nao_supervisionado/  # Cap. 9 – Aprendizado Não Supervisionado
cap10_intro_redes_neurais_keras/ # Cap. 10 – Introdução a RNs com Keras
cap11_treinamento_redes_profundas/     # Cap. 11 – Treinando Redes Profundas
cap12_modelos_customizados_tf/   # Cap. 12 – Modelos e Treinamento Customizados
cap13_carregando_preprocessando_dados/ # Cap. 13 – Dados com TensorFlow
cap14_computer_vision/           # Cap. 14 – Visão Computacional (CNNs)
cap15_processando_sequencias_rnn/ # Cap. 15 – Sequências com RNNs e CNNs
cap16_nlp_rnn_attention/         # Cap. 16 – NLP com RNNs e Attention
cap17_autoencoders_gans/         # Cap. 17 – Autoencoders, GANs e Modelos de Difusão
cap18_aprendizado_por_reforco/   # Cap. 18 – Reinforcement Learning
cap19_treinamento_deploy_escala/ # Cap. 19 – Treinamento e Deploy em Escala
```

## Ambiente

Projeto usa [uv](https://docs.astral.sh/uv/) com Python 3.12:

```bash
uv sync          # cria .venv e instala dependências
uv run jupyter lab   # abre o Jupyter com o ambiente correto
```

Os datasets baixados (em `data/`) e modelos treinados não são versionados no git.

## Site de anotações

Os resumos de cada capítulo são publicados com MkDocs em
**https://strapazzao.github.io/maos-a-obra/** (deploy automático via GitHub Actions
quando `docs/` muda).

Para pré-visualizar localmente:

```bash
uv run --group docs mkdocs serve
```

As anotações ficam em `docs/capXX.md`; notebooks e experimentos, em `capXX_*/`.
