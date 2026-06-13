# 🌍 Análise da Felicidade Mundial

## 🎯 Problema de Negócio

**Quais fatores mais influenciam a felicidade dos países ao longo do tempo e como o Brasil se compara aos países mais e menos felizes?**

---

## 📌 Sobre o Projeto

Este projeto realiza uma análise exploratória dos dados do **World Happiness Report**, com o objetivo de entender os principais fatores que impactam a felicidade ao redor do mundo.

A aplicação foi desenvolvida com **Streamlit**, permitindo visualizações interativas e análise dinâmica por ano e por país.

---

## 🚀 Funcionalidades

* 📊 Ranking dos países mais e menos felizes
* 🌍 Mapa interativo da felicidade mundial
* 📈 Evolução da felicidade ao longo do tempo
* 🔎 Filtro dinâmico por país
* 📊 Correlação entre felicidade e fatores como:

  * PIB
  * Apoio social
  * Expectativa de vida
* 🔥 Heatmap de correlação entre variáveis
* 🇧🇷 Análise detalhada do Brasil
* ⚖️ Comparação entre fatores de felicidade

---

## 🛠️ Tecnologias Utilizadas

* Python
* Pandas
* NumPy
* Matplotlib
* Streamlit

---

## 🧹 Tratamento dos Dados

Foram realizadas as seguintes etapas:

* Remoção de valores duplicados
* Tratamento de dados nulos
* Padronização e renomeação de colunas
* Criação de variáveis auxiliares para análise

---

## 📊 Principais Insights

* Países com maior PIB tendem a apresentar maior nível de felicidade
* Apoio social é um dos fatores mais relevantes
* Expectativa de vida também possui forte correlação com felicidade
* O Brasil apresenta variações ao longo dos anos, mantendo posição intermediária

---

## 📈 Como Executar o Projeto

### 1. Criar ambiente virtual

```bash
python -m venv .venv
```

### 2. Ativar ambiente

**Windows (PowerShell):**

```bash
.venv\Scripts\Activate.ps1
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Executar aplicação

```bash
streamlit run app.py
```

---

## 📁 Estrutura do Projeto

```
projeto_felicidade/
│
├── app.py                # Interface Streamlit
├── data/
│   └── happiness.csv    # Dataset (Kaggle)
│
├── src/
│   ├── data_loader.py   # Carregamento dos dados
│   ├── data_cleaning.py # Limpeza e tratamento
│   ├── analysis.py      # Funções de análise
│   └── plots.py         # Visualizações
│
├── requirements.txt
├── felicidade.ipynb     # Testes
└── README.md
```

---

## 📌 Conclusão

A felicidade está fortemente associada a fatores econômicos e sociais. Países com maior desenvolvimento apresentam melhores índices de bem-estar.

O Brasil, embora possua potencial, ainda enfrenta desafios estruturais que impactam seus níveis de felicidade.

---

## 💡 Possíveis Melhorias Futuras

* 📊 Comparação entre múltiplos países
* 🤖 Modelos de previsão de felicidade (Machine Learning)
* 📈 Séries temporais mais avançadas
* 🌎 Dashboard com deploy online (Streamlit Cloud)

---

## 👨‍💻 Autor

Rafael Florentino Barbosa
