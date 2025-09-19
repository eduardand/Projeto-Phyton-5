# 📈 Previsor de Aumento do Nível do Mar

Este é um projeto desenvolvido como parte do currículo de **Análise de Dados com Python** da [freeCodeCamp](https://www.freecodecamp.org/).

O objetivo do projeto é analisar um conjunto de dados sobre a mudança global do nível do mar desde 1880. Usando regressão linear, o script prevê o nível do mar no futuro, até o ano 2050, com base em duas tendências diferentes.

## 📊 Gráfico Gerado

O script gera o seguinte gráfico, que é salvo como `sea_level_plot.png`:

![Gráfico de Aumento do Nível do Mar](sea_level_plot.png)

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pandas:** Para manipulação e análise dos dados.
* **Matplotlib:** Para a visualização e criação do gráfico.
* **SciPy:** Para o cálculo da regressão linear.

## ✨ Funcionalidades

O script `sea_level_predictor.py` realiza as seguintes tarefas:

1.  **Importa** os dados do arquivo `epa-sea-level.csv` usando Pandas.
2.  **Cria** um gráfico de dispersão com os dados históricos.
3.  **Calcula e plota** uma linha de melhor ajuste (regressão linear) usando **todos os dados** para prever o nível do mar até 2050.
4.  **Calcula e plota** uma segunda linha de melhor ajuste, usando apenas os dados a partir do **ano 2000**, para criar uma previsão baseada na aceleração recente do aumento do nível do mar.
5.  **Adiciona** títulos e rótulos informativos ao gráfico para facilitar a interpretação.

## 🚀 Como Executar o Projeto

Para executar este projeto em seu ambiente local, siga os passos abaixo.

1.  **Clone o repositório ou baixe os arquivos**
    Se estiver usando git:
    ```bash
    git clone [https://URL-DO-SEU-REPOSITORIO.git](https://URL-DO-SEU-REPOSITORIO.git)
    cd nome-da-pasta
    ```
    Ou simplesmente certifique-se de que todos os arquivos do projeto (`main.py`, `sea_level_predictor.py`, `epa-sea-level.csv`, etc.) estão na mesma pasta.

2.  **Crie um ambiente virtual (Recomendado)**
    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```

3.  **Instale as dependências**
    O arquivo `requirements.txt` contém todas as bibliotecas necessárias. Instale-as com o seguinte comando:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o script principal**
    O arquivo `main.py` irá chamar sua função e rodar os testes.
    ```bash
    python main.py
    ```

5.  **Verifique o resultado**
    Após a execução, um arquivo de imagem chamado `sea_level_plot.png` será criado na pasta do projeto. A saída no terminal indicará se os testes foram aprovados.

