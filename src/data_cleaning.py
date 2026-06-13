def clean_data(df):
    # Padronizar nomes
    df.columns = df.columns.str.lower()

    # Renomear para nomes amigáveis
    df = df.rename(columns={
        'happiness_score': 'felicidade',
        'explained_log_gdp_per_capita': 'pib_per_capita',
        'explained_social_support': 'apoio_social',
        'explained_healthy_life_expectancy': 'expectativa_vida',
        'explained_freedom': 'liberdade',
        'explained_generosity': 'generosidade',
        'explained_corruption': 'ausencia_corrupcao',
        'country': 'pais',
        'year': 'ano'
    })

    # Remover duplicados
    df = df.drop_duplicates()

    # Tratamento de valores nulos
    df['expectativa_vida'] = df['expectativa_vida'].fillna(df['expectativa_vida'].median())

    df['dystopia_plus_residual'] = df['dystopia_plus_residual'].fillna(
        df['dystopia_plus_residual'].median()
    )

    df['liberdade'] = df['liberdade'].fillna(df['liberdade'].mean())

    return df


