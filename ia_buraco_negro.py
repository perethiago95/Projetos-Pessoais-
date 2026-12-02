import pygame
import numpy as np
import sys
from sklearn.neural_network import MLPRegressor

# 1. TREINANDO A IA PARA APRENDER A FORÇA GRAVITACIONAL INTERNA
print("🧠 Treinando a Rede Neural para mapear a gravidade extrema...")
distancias = np.array([[30.0], [50.0], [100.0], [200.0], [400.0]])
forcas_reais = np.array([500.0, 250.0, 80.0, 20.0, 2.0]) # Constante gravitacional simulada

ia_gravidade = MLPRegressor(hidden_layer_sizes=(15, 15), max_iter=3000, random_state=42)
ia_gravidade.fit(distancias, forcas_reais)
print("✅ IA integrada ao simulador de física!")

# 2. CONFIGURAÇÕES DA TELA E DO BURACO NEGRO
LARGURA, ALTURA = 1000, 700
CENTRO_X, CENTRO_Y = LARGURA // 2, ALTURA // 2
RAIO_HORIZONTE = 25  # Ponto de não retorno

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Simulação IA: Buraco Negro Interativo (Arraste e Solte)")
relogio = pygame.time.Clock()

# 3. GERANDO ESTRELAS FIXAS DE FUNDO
rng = np.random.default_rng(42)
estrelas = [(rng.integers(0, LARGURA), rng.integers(0, ALTURA), rng.uniform(0.2, 1.0)) for _ in range(120)]

# Lista para guardar os objetos e detritos espaciais inseridos pelo usuário
objetos = []

class ObjetoEspacial:
    def __init__(self, x, y, vx, vy):
        self.x = float(x)
        self.y = float(y)
        self.vx = float(vx)
        self.vy = float(vy)
        self.trail = [] # Rastro visual do objeto
        self.ativo = True

    def atualizar(self):
        # Calcula a distância vetorial até o centro do buraco negro
        dx = CENTRO_X - self.x
        dy = CENTRO_Y - self.y
        dist = np.sqrt(dx**2 + dy**2)

        # Checa se o objeto foi sugado para o Horizonte de Eventos
        if dist <= RAIO_HORIZONTE:
            self.ativo = False
            return

        # A IA prevê a força da gravidade com base na distância atual do objeto
        forca_g = ia_gravidade.predict([[dist]])[0]
        forca_g = np.clip(forca_g, 0, 800) # Evita bugs numéricos no limite

        # Calcula a aceleração nos eixos X e Y
        ax = (forca_g * dx) / (dist + 1e-5) * 0.05
        ay = (forca_g * dy) / (dist + 1e-5) * 0.05

        # Atualiza a velocidade e a posição do objeto (Física de Órbita)
        self.vx += ax
        self.vy += ay
        self.x += self.vx
        self.y += self.vy

        # Guarda o histórico para desenhar o rastro galáctico
        self.trail.append((int(self.x), int(self.y)))
        if len(self.trail) > 40:
            self.trail.pop(0)

    def desenhar(self):
        if len(self.trail) > 1:
            pygame.draw.lines(tela, (255, 69, 0), False, self.trail, 2) # Rastro laranja
        pygame.draw.circle(tela, (0, 255, 200), (int(self.x), int(self.y)), 6) # Objeto ciano

# 4. LOOP PRINCIPAL DA SIMULAÇÃO
clicando = False
pos_inicial_clique = (0, 0)

while True:
    tela.fill((2, 2, 8)) # Vácuo do espaço profundo
    pos_mouse_atual = pygame.mouse.get_pos()

    # Desenha as estrelas de fundo com opacidade variada
    for x, y, brilho in estrelas:
        cor = int(255 * brilho)
        tela.set_at((x, y), (cor, cor, cor))

    # Eventos de clique do mouse e encerramento
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1: # Clique com o botão esquerdo
                clicando = True
                pos_inicial_clique = evento.pos
                
        elif evento.type == pygame.MOUSEBUTTONUP:
            if evento.button == 1 and clicando:
                clicando = False
                pos_final_clique = evento.pos
                # Calcula o vetor de lançamento com base no tamanho do arrasto do mouse
                vx = (pos_inicial_clique[0] - pos_final_clique[0]) * 0.15
                vy = (pos_inicial_clique[1] - pos_final_clique[1]) * 0.15
                # Cria e adiciona o novo planeta/objeto no espaço
                objetos.append(ObjetoEspacial(pos_inicial_clique[0], pos_inicial_clique[1], vx, vy))

    # Se o usuário estiver arrastando o mouse, desenha a linha de estilingue (mira de vetor)
    if clicando:
        pygame.draw.line(tela, (255, 255, 255), pos_inicial_clique, pos_mouse_atual, 2)
        pygame.draw.circle(tela, (0, 255, 200), pos_inicial_clique, 6)

    # Atualiza e renderiza todos os objetos ativos na simulação
    for obj in objetos[:]:
        if obj.ativo:
            obj.atualizar()
            obj.desenhar()
        else:
            objetos.remove(obj) # Limpa os objetos da memória após serem engolidos

    # Desenha o Disco de Acreção Estético (Anel de poeira girando ao redor do Buraco Negro)
    tempo = pygame.time.get_ticks() * 0.002
    for r in range(RAIO_HORIZONTE + 5, RAIO_HORIZONTE + 60, 4):
        for a in range(0, 360, 45):
            rad = np.radians(a) + (tempo / (r * 0.05))
            px = int(CENTRO_X + r * np.cos(rad))
            py = int(CENTRO_Y + r * np.sin(rad))
            pygame.draw.circle(tela, (255, 140, 0), (px, py), 1)

    # Desenha o Horizonte de Eventos Central (Sombra preta absoluta do Buraco Negro)
    pygame.draw.circle(tela, (0, 0, 0), (CENTRO_X, CENTRO_Y), RAIO_HORIZONTE)
    pygame.draw.circle(tela, (255, 255, 255), (CENTRO_X, CENTRO_Y), RAIO_HORIZONTE, 1) # Borda do Horizonte

    # Interface de Instruções na Tela
    fonte = pygame.font.SysFont("Arial", 16)
    texto_instrucao = fonte.render("🖱️ Clique, arraste e solte o mouse em qualquer direção para lançar um planeta!", True, (200, 200, 200))
    texto_contagem = fonte.render(f"🪐 Planetas Ativos em Órbita: {len(objetos)}", True, (0, 255, 200))
    tela.blit(texto_instrucao, (20, 20))
    tela.blit(texto_contagem, (20, 45))

    pygame.display.flip()
    relogio.tick(60) # Trava o simulador estável em 60 Frames por Segundo (FPS)
