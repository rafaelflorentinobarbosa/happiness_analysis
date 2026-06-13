def classificar_paises(df):
    df['classificacao_pais'] = 'Em desenvolvimento'

    df.loc[
        (df['pib_per_capita'] > 1.7) &
        (df['expectativa_vida'] > 0.67) &
        (df['liberdade'] > 0.5),
        'classificacao_pais'
    ] = 'Desenvolvido'

    return df

def top_paises(df, ano, n=10):
    df_ano = df[df['ano'] == ano]
    return df_ano.sort_values(by='felicidade', ascending=False).head(n)


def bottom_paises(df, ano, n=10):
    df_ano = df[df['ano'] == ano]
    return df_ano.sort_values(by='felicidade', ascending=True).head(n)


def dados_brasil(df):
    return df[df['pais'] == 'Brazil']

