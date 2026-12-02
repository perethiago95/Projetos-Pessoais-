import numpy as np
import pandas as pd
import plotly.graph_objects as go
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

np.random.seed(42)


n_regioes = 200  # quantidade de "áreas" / "bairros" / "cidades" simuladas

# 1.1 Identificação básica8,
ids = np.arange(1, n_regioes + 1)

# Regiões do mundo (simuladas)
regioes_mundo = np.random.choice(
    ["América do Sul", "América do Norte", "Europa", "Ásia", "África", "Oceania"],
    size=n_regioes
)

# País (alguns exemplos)
paises_possiveis = {
    "América do Sul": ["Brasil", "Argentina", "Chile", "Colômbia", "Peru"],
    "América do Norte": ["EUA", "Canadá", "México"],
    "Europa": ["Portugal", "Espanha", "França", "Alemanha", "Itália"],
    "Ásia": ["Japão", "China", "Índia", "Coreia do Sul", "Tailândia"],
    "África": ["África do Sul", "Nigéria", "Quênia", "Egito", "Marrocos"],
    "Oceania": ["Austrália", "Nova Zelândia", "Fiji"]
}

paises = np.array([
    np.random.choice(paises_possiveis[r]) for r in regioes_mundo
])

# Cidade / Área (nome fictício)
cidades = np.array([f"Área_{i}" for i in ids])

# 1.2 Demografia
populacao = np.random.randint(5_000, 2_000_000, size=n_regioes).astype(float)
densidade_pop = populacao / np.random.uniform(10, 500, size=n_regioes)  # hab/km²

faixa_etaria_media = np.random.uniform(25, 45, size=n_regioes)
taxa_emprego = np.random.uniform(0.55, 0.95, size=n_regioes)  # 55% a 95%
renda_media_mensal = np.random.uniform(800, 8000, size=n_regioes)  # em USD

# 1.3 Qualidade do espaço e infraestrutura
indice_qualidade_vida = np.random.uniform(30, 95, size=n_regioes)
indice_seguranca = np.random.uniform(20, 90, size=n_regioes)
indice_poluição = np.random.uniform(10, 90, size=n_regioes)  # quanto maior, pior
area_verde_m2_por_hab = np.random.uniform(0, 60, size=n_regioes)

qualidade_ar = np.random.uniform(30, 100, size=n_regioes)  # índice 0-100
qualidade_agua = np.random.uniform(40, 100, size=n_regioes)

# 1.4 Estabelecimentos e serviços
num_escolas = np.random.poisson(lam=populacao / 5000).astype(int)
num_hospitais = np.random.poisson(lam=populacao / 50000).astype(int)
num_parques = np.random.poisson(lam=populacao / 20000).astype(int)
num_shoppings = np.random.poisson(lam=populacao / 100000).astype(int)
num_restaurantes = np.random.poisson(lam=populacao / 2000).astype(int)
num_academias = np.random.poisson(lam=populacao / 8000).astype(int)

densidade_estabelecimentos = (
    num_escolas + num_hospitais + num_parques +
    num_shoppings + num_restaurantes + num_academias
) / (populacao / 1000)  # por mil habitantes

# 1.5 Economia e mercado imobiliário
preco_m2_usd = np.random.uniform(300, 8000, size=n_regioes)
aluguel_medio_2quartos_usd = preco_m2_usd * np.random.uniform(0.4, 0.9, size=n_regioes)

crescimento_economico_anual = np.random.uniform(-2, 8, size=n_regioes)  # %
desemprego = 1 - taxa_emprego

# 1.6 Mobilidade e transporte
tempo_medio_deslocamento_min = np.random.uniform(10, 90, size=n_regioes)
cobertura_transporte_publico = np.random.uniform(0.2, 0.98, size=n_regioes)  # 0-1
indice_congestionamento = np.random.uniform(10, 95, size=n_regioes)

# 1.7 Educação e saúde
nota_educacao_basica = np.random.uniform(3, 10, size=n_regioes)
leitos_hospital_por_1000 = np.random.uniform(0.5, 8, size=n_regioes)

# 1.8 Variável alvo: "preço médio de imóvel" (em USD)
# Vamos criar uma relação não trivial com várias variáveis
preco_imovel_medio_usd = (
    preco_m2_usd * 70  # base
    + populacao * 0.02
    + indice_qualidade_vida * 800
    + indice_seguranca * 600
    - indice_poluição * 400
    + area_verde_m2_por_hab * 50
    + densidade_estabelecimentos * 3000
    + crescimento_economico_anual * 5000
    - tempo_medio_deslocamento_min * 300
    + cobertura_transporte_publico * 15000
    + np.random.normal(0, 15000, size=n_regioes)  # ruído
)

preco_imovel_medio_usd = np.maximum(preco_imovel_medio_usd, 30000)  # piso

# ==========================
# 2. MONTANDO O DATAFRAME
# ==========================

df = pd.DataFrame({
    "id": ids,
    "regiao_mundo": regioes_mundo,
    "pais": paises,
    "cidade": cidades,
    
    # Demografia
    "populacao": populacao,
    "densidade_pop": densidade_pop,
    "faixa_etaria_media": faixa_etaria_media,
    "taxa_emprego": taxa_emprego,
    "renda_media_mensal_usd": renda_media_mensal,
    
    # Qualidade do espaço
    "indice_qualidade_vida": indice_qualidade_vida,
    "indice_seguranca": indice_seguranca,
    "indice_poluição": indice_poluição,
    "area_verde_m2_por_hab": area_verde_m2_por_hab,
    "qualidade_ar": qualidade_ar,
    "qualidade_agua": qualidade_agua,
    
    # Estabelecimentos
    "num_escolas": num_escolas,
    "num_hospitais": num_hospitais,
    "num_parques": num_parques,
    "num_shoppings": num_shoppings,
    "num_restaurantes": num_restaurantes,
    "num_academias": num_academias,
    "densidade_estabelecimentos": densidade_estabelecimentos,
    
    # Economia e imóveis
    "preco_m2_usd": preco_m2_usd,
    "aluguel_medio_2quartos_usd": aluguel_medio_2quartos_usd,
    "crescimento_economico_anual": crescimento_economico_anual,
    "desemprego": desemprego,
    "preco_imovel_medio_usd": preco_imovel_medio_usd,
    
    # Mobilidade
    "tempo_medio_deslocamento_min": tempo_medio_deslocamento_min,
    "cobertura_transporte_publico": cobertura_transporte_publico,
    "indice_congestionamento": indice_congestionamento,
    
    # Educação e saúde
    "nota_educacao_basica": nota_educacao_basica,
    "leitos_hospital_por_1000": leitos_hospital_por_1000,
})

# ==========================
# 3. EXEMPLO DE USO: TREINAR REDE NEURAL
# ==========================

# Selecionar variáveis de entrada (features)
features = [
    "populacao",
    "densidade_pop",
    "renda_media_mensal_usd",
    "indice_qualidade_vida",
    "indice_seguranca",
    "indice_poluição",
    "area_verde_m2_por_hab",
    "densidade_estabelecimentos",
    "preco_m2_usd",
    "crescimento_economico_anual",
    "tempo_medio_deslocamento_min",
    "cobertura_transporte_publico",
    "nota_educacao_basica",
]

X = df[features].values
y = df["preco_imovel_medio_usd"].values

print("🤖 Normalizando dados e treinando Rede Neural Multivariável...")

escalador_X = StandardScaler()
X_normalizado = escalador_X.fit_transform(X)

rede_neural = MLPRegressor(
    hidden_layer_sizes=(64, 32),
    max_iter=5000,
    random_state=42,
    learning_rate_init=0.01,
    early_stopping=True,
    validation_fraction=0.15
)

rede_neural.fit(X_normalizado, y)
print("✅ Rede Neural treinada com sucesso!")

# ==========================
# 4. EXEMPLO DE GRÁFICO INTERATIVO (POPULAÇÃO vs PREÇO)
# ==========================

fig = go.Figure()

# Pontos reais
fig.add_trace(go.Scatter(
    x=df["populacao"],
    y=df["preco_imovel_medio_usd"],
    mode="markers",
    name="Dados Reais (Sintéticos)",
    marker=dict(color="#1f77b4", size=10, line=dict(width=1, color="white")),
    hovertemplate=(
        "<b>%{text}</b><br>"
        "População: %{x:,.0f}<br>"
        "Preço médio imóvel: US$ %{y:,.2f}<br>"
        "Região: %{customdata.0}<br>"
        "País: %{customdata.1}<br>"
        "Qualidade de vida: %{customdata.2:.1f}<br>"
        "<extra></extra>"
    ),
    text=df["cidade"],
    customdata=df[["regiao_mundo", "pais", "indice_qualidade_vida"]].values
))

# Curva de tendência (simulada)
pop_sim = np.linspace(df["populacao"].min(), df["populacao"].max(), 200)
# Para simplificar, vamos fixar outras variáveis na mediana e variar só população
X_base = df[features].median().values.reshape(1, -1)
X_tendencia = np.tile(X_base, (len(pop_sim), 1))
idx_pop = features.index("populacao")
X_tendencia[:, idx_pop] = pop_sim

X_tendencia_norm = escalador_X.transform(X_tendencia)
y_tendencia = rede_neural.predict(X_tendencia_norm)

fig.add_trace(go.Scatter(
    x=pop_sim,
    y=y_tendencia,
    mode="lines",
    name="Tendência da Rede Neural",
    line=dict(color="#ff7f0e", width=3)
))

fig.update_layout(
    title=dict(text="Preço Médio de Imóveis vs População (Dados Multivariados)", x=0.5),
    xaxis=dict(title="População", gridcolor="rgba(200,200,200,0.3)"),
    yaxis=dict(title="Preço Médio do Imóvel (USD)", gridcolor="rgba(200,200,200,0.3)"),
    template="plotly_white",
    hovermode="closest",
    legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
)

print("📊 Abrindo gráfico no navegador...")
fig.show(renderer="browser")

# ==========================
# 5. EXEMPLO DE FILTROS PARA SELEÇÃO E COMPARAÇÃO
# ==========================

# Exemplo: filtrar por região
df_america_sul = df[df["regiao_mundo"] == "América do Sul"]

# Exemplo: filtrar por faixa de população
df_grandes_cidades = df[df["populacao"] > 500_000]

# Exemplo: filtrar por qualidade de vida alta
df_alta_qualidade = df[df["indice_qualidade_vida"] > 75]

# Exemplo: ordenar por preço
df_ordenado_preco = df.sort_values("preco_imovel_medio_usd", ascending=False)

# Mostrar algumas linhas
print("\n🔎 Primeiras 10 linhas do dataset:")
print(df.head(10).to_string())

print("\n🔎 Filtrando por América do Sul:")
print(df_america_sul[["cidade", "pais", "populacao", "preco_imovel_medio_usd", "indice_qualidade_vida"]].head(10))