import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Ler os dados do arquivo
    df = pd.read_csv('epa-sea-level.csv')

    # Criar o gráfico de dispersão
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(x='Year', y='CSIRO Adjusted Sea Level', data=df)

    # Criar a primeira linha de melhor ajuste (todos os dados)
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    slope = res.slope
    intercept = res.intercept
    
    # Gerar os pontos para a linha de previsão até 2050
    x_predict = range(df['Year'].min(), 2051)
    y_predict = [slope * x + intercept for x in x_predict]
    ax.plot(x_predict, y_predict, 'r', label='Best Fit Line (All Data)')

    # Criar a segunda linha de melhor ajuste (dados de 2000 em diante)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    slope_recent = res_recent.slope
    intercept_recent = res_recent.intercept
    
    # Gerar os pontos para a segunda linha de previsão até 2050
    x_predict_recent = range(2000, 2051)
    y_predict_recent = [slope_recent * x + intercept_recent for x in x_predict_recent]
    ax.plot(x_predict_recent, y_predict_recent, 'g', label='Best Fit Line (Since 2000)')

    # Adicionar rótulos e título
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    
    # Salvar o gráfico e retornar os dados para teste (NÃO MODIFICAR)
    plt.savefig('sea_level_plot.png')
    return plt.gca()