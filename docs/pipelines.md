Pipelines são a sequência de componentes de processamento de dados. 

Um pipeline guia a transformação dos dados dentro de um ambiente de machine learning, cada componente trabalha de forma assíncrona e podem ser independentes entre si. 

``` mermaid
flowchart LR
    A["Coleta de Dados"] --> B["Processamento"]
    B --> C["Armazenamento"]
    C --> D["Visualização"]
```