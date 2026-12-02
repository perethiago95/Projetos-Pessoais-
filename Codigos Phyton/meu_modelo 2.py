import numpy as np
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor

# 1. PREPARAÇÃO DOS DADOS
tamanho_casas = np.array([[40], [60], [80], [100], [120], [150]])
precos_reais = np.array([150000, 220000, 310000, 380000, 460000, 580000])

print("🤖 Treinando a Rede Neural (isso pode levar alguns segundos)...")

# 2. ESCOLHA E CONFIGURAÇÃO DA REDE NEURAL (MLP)
# Criamos uma rede com 2 camadas ocultas de 10 neurônios cada
rede_neural = MLPRegressor(
    hidden_layer_sizes=(10, 10), 
    max_iter=5000, 
    random_state=42,
    learning_rate_init=0.01
)

# 3. TREINAMENTO
rede_neural.fit(tamanho_casas, precos_reais)
print("✅ Rede Neural treinada!")

# 4. GERANDO DADOS PARA O GRÁFICO VISUAL
# Criamos uma linha contínua de tamanhos de 30m² a 160m² para ver a curva da IA
tamanhos_linha = np.linspace(30, 160, 100).reshape(-1, 1)
previsoes_linha = rede_neural.predict(tamanhos_linha)
# 5. CONSTRUINDO O GRÁFICO VISUAL
plt.figure(figsize=(8, 5))

# Desenha os pontos reais como bolas azuis
plt.scatter(tamanho_casas, precos_reais, color='blue', label='Dados Reais (Casas)', s=100)

# Desenha a linha de aprendizado da Rede Neural em vermelho
plt.plot(tamanhos_linha, previsoes_linha, color='red', linewidth=2, label='Previsão da Rede Neural')

# Customização do gráfico
plt.title('Visualizando o Aprendizado da Rede Neural')
plt.xlabel('Tamanho da Casa (m²)')
plt.ylabel('Preço (R$)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

print("📊 Abrindo a janela do gráfico...")
# Mostra o gráfico na tela
plt.show()
