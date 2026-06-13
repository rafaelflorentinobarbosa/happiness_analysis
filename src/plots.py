import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

def grafico_top10(df):
    plt.figure()

    # gerar cores automaticamente
    cores = plt.cm.tab10(np.linspace(0, 1, len(df)))

    plt.barh(df['pais'], df['felicidade'], color=cores)
    plt.xlabel('Felicidade')
    plt.title('Top 10 Países Mais Felizes')
    plt.gca().invert_yaxis()

    return plt


def grafico_brasil(df):
    plt.figure()
    
    plt.plot(
        df['ano'], 
        df['felicidade'], 
        marker='o' 
    )
    
    plt.title('Evolução da Felicidade ao Longo dos Anos')
    plt.xlabel('Ano')
    plt.ylabel('Felicidade')
    
    return plt


def grafico_correlacao(df):
    plt.figure()

    # separar grupos
    desenvolvidos = df[df['classificacao_pais'] == 'Desenvolvido']
    em_desenvolvimento = df[df['classificacao_pais'] == 'Em desenvolvimento']

    # plotar cada grupo
    plt.scatter(
        em_desenvolvimento['pib_per_capita'],
        em_desenvolvimento['felicidade'],
        label='Em desenvolvimento'
    )

    plt.scatter(
        desenvolvidos['pib_per_capita'],
        desenvolvidos['felicidade'],
        label='Desenvolvido'
    )

    # labels
    plt.xlabel('PIB per capita')
    plt.ylabel('Pontuação de Felicidade')
    plt.title('Relação entre PIB per Capita e Felicidade')

    # legenda
    plt.legend()

    return plt

def grafico_heatmap(df):
    # selecionar colunas relevantes
    colunas = [
        'felicidade',
        'pib_per_capita',
        'apoio_social',
        'expectativa_vida',
        'liberdade',
        'generosidade',
        'ausencia_corrupcao'
    ]
    
    df_corr = df[colunas]

    # calcular correlação
    corr = df_corr.corr()

    # plotar
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlação entre variáveis')

    return plt

def mapa_felicidade(df, ano):
    df_ano = df[df['ano'] == ano]

    # mapa base
    fig = px.choropleth(
        df_ano,
        locations="pais",
        locationmode="country names",
        color="felicidade",
        color_continuous_scale="viridis"
    )

    # adicionar texto nos países
    fig.add_trace(go.Scattergeo(
        locations=df_ano['pais'],
        locationmode='country names',
        text=round(df_ano['felicidade'], 2),
        mode='text'
    ))

    fig.update_layout(
        title="Felicidade no Mundo",
    )

    return fig


def grafico_fatores_felicidade(df):
    plt.figure(figsize=(10, 6))

    # ordenar para ficar bonito no gráfico
    df = df.sort_values(by='felicidade')

    paises = df['pais']

    # fatores
    pib = df['pib_per_capita']
    social = df['apoio_social']
    vida = df['expectativa_vida']
    liberdade = df['liberdade']
    generosidade = df['generosidade']
    corrupcao = df['ausencia_corrupcao']

    # barras empilhadas
    plt.barh(paises, pib, label='PIB per capita')
    plt.barh(paises, social, left=pib, label='Apoio social')
    plt.barh(paises, vida, left=pib+social, label='Expectativa de vida')
    plt.barh(paises, liberdade, left=pib+social+vida, label='Liberdade')
    plt.barh(paises, generosidade, left=pib+social+vida+liberdade, label='Generosidade')
    plt.barh(paises, corrupcao, left=pib+social+vida+liberdade+generosidade, label='Ausência de corrupção')

    plt.xlabel('Contribuição para felicidade')
    plt.title('Fatores que contribuem para felicidade (Top 10 países)')
    plt.legend()

    return plt

def grafico_fatores_brasil(df):
    brasil = df[df['pais'] == 'Brazil']
    brasil_mean = brasil.mean(numeric_only=True)

    fatores = [
        'pib_per_capita',
        'apoio_social',
        'expectativa_vida',
        'liberdade',
        'generosidade',
        'ausencia_corrupcao'
    ]

    valores = brasil_mean[fatores]

    # 🎨 cores diferentes para cada barra
    cores = ['#1f77b4', '#2ca02c', '#ff7f0e', '#9467bd', '#d62728', '#17becf']

    plt.figure()
    plt.bar(fatores, valores, color=cores)

    plt.title('Fatores da Felicidade - Brasil')
    plt.xlabel('Fatores')
    plt.ylabel('Contribuição')
    plt.xticks(rotation=45)

    return plt


def grafico_comparacao_fatores(df, ano):
    df_ano = df[df['ano'] == ano]

    top1 = df_ano.sort_values(by='felicidade', ascending=False).iloc[0]
    bottom1 = df_ano.sort_values(by='felicidade', ascending=True).iloc[0]
    brasil = df_ano[df_ano['pais'] == 'Brazil'].iloc[0]

    fatores = [
        'pib_per_capita',
        'apoio_social',
        'expectativa_vida',
        'liberdade',
        'generosidade',
        'ausencia_corrupcao'
    ]

    valores_top = top1[fatores].values
    valores_brasil = brasil[fatores].values
    valores_bottom = bottom1[fatores].values

    x = np.arange(len(fatores))
    width = 0.25

    plt.figure(figsize=(10,6))

    plt.bar(x - width, valores_top, width, label=top1['pais'])
    plt.bar(x, valores_brasil, width, label='Brazil')
    plt.bar(x + width, valores_bottom, width, label=bottom1['pais'])

    plt.xticks(x, fatores, rotation=45)
    plt.ylabel('Contribuição')
    plt.title(f'Comparação de Fatores de Felicidade ({ano})')

    plt.legend()

    # 👇 felicidade embaixo
    plt.figtext(
        0.5, -0.09,
        f'{top1["pais"]}: {top1["felicidade"]:.2f}   |   '
        f'Brazil: {brasil["felicidade"]:.2f}   |   '
        f'{bottom1["pais"]}: {bottom1["felicidade"]:.2f}',
        ha='center'
    )

    return plt

def grafico_apoio_vs_felicidade(df):
    plt.figure(figsize=(8,6))

    # garantir dados limpos
    df_clean = df[['apoio_social', 'felicidade', 'pib_per_capita']].dropna()

    x = df_clean['apoio_social']
    y = df_clean['felicidade']

    # SCATTER
    scatter = plt.scatter(
        x,
        y,
        c=df_clean['pib_per_capita'],
        cmap='viridis',
        alpha=0.7
    )

    plt.colorbar(scatter, label='PIB per capita')

    # ⚠️ proteger o polyfit
    if len(x) > 1:
        coef = np.polyfit(x, y, 1)
        poly1d_fn = np.poly1d(coef)

        plt.plot(
            x,
            poly1d_fn(x),
            color='red',
            linewidth=2,
            label='Linha de tendência'
        )

    plt.xlabel('Apoio Social')
    plt.ylabel('Felicidade')
    plt.title('Relação entre Apoio Social e Felicidade')
    plt.legend()

    return plt