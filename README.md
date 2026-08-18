# 🐍 Snake Game — Edição Especial

Um clone estilizado do clássico jogo da cobrinha, desenvolvido em **Python**, com modos de jogo, chefão perseguidor, mapas temáticos e trilha sonora selecionável — indo além da versão tradicional do jogo.

Projeto pessoal criado para explorar lógica de jogos, manipulação de imagens em tempo real, gerenciamento de estado de tela e persistência de dados em Python.

---

## 📋 Sobre o projeto

Diferente do Snake clássico, este projeto adiciona uma camada extra de progressão: mapas temáticos com identidade visual própria, um modo "aventura" com um inimigo que persegue o jogador (o chefão), uma mecânica de evolução ao coletar um item especial, e recordes salvos individualmente para cada combinação de mapa e modo.

---

## ✨ Funcionalidades

- **2 modos de jogo**
  - **Clássico**: a experiência tradicional, focada em pontuação e sobrevivência
  - **Aventura**: inclui um inimigo que persegue o jogador pelo mapa; ao coletar a fruta especial, a cobra evolui e passa a poder vencer o confronto com o inimigo
- **3 mapas temáticos**, cada um com paleta de cores, inimigo, comida e trilha sonora próprios:
  - 🏜️ Areia da Perdição
  - 🌊 Abismo Azul
  - 🌋 Inferno de Magma
- **Obstáculos dinâmicos**, que mudam de posição periodicamente durante a partida
- **Crescimento visual progressivo** da cobra, com sprites redimensionados dinamicamente conforme a pontuação
- **Seleção de trilha sonora** antes de cada partida
- **Sistema de recordes persistente**, salvo separadamente para cada combinação de mapa + modo
- **Tela de fim de jogo** com resumo da partida (tempo jogado, pontuação, recorde, mapa e modo) e opção de reiniciar

---

## 🛠️ Tecnologias utilizadas

- **Python**
- **Turtle** — motor gráfico e de eventos do jogo
- **Pygame** (`pygame.mixer`) — reprodução de trilha sonora
- **Pillow (PIL)** — redimensionamento dinâmico dos sprites da cobra em diferentes estágios de crescimento

---

## 📁 Estrutura do projeto

```
snake_game/
├── main_snake.py             # Lógica principal do jogo (telas, mecânicas, loop de jogo)
├── imagens_snake/             # Sprites dos mapas, personagens e itens
├── music_snake/                # Trilhas sonoras disponíveis
└── records_maps_mode/          # Recordes salvos por mapa e modo (.txt)
```

---

## 🚀 Como executar o projeto localmente

### Pré-requisitos
- Python 3.10+ (consulte o arquivo `.python-version` do repositório para a versão exata)

### Passo a passo

```bash
# Clone o repositório
git clone https://github.com/Gustavo263/Snake_game.git
cd Snake_game/snake_game

# Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# Instale as dependências
pip install pygame pillow

# Execute o jogo
python main_snake.py
```

---

## 🎮 Como jogar

1. Na tela inicial, escolha entre o modo **Clássico** ou **Aventura**.
2. Selecione um dos três mapas disponíveis.
3. Escolha a trilha sonora da partida.
4. Controle a cobra com **W, A, S, D** (cima, esquerda, baixo, direita).
5. Colete a comida para crescer e pontuar; desvie dos obstáculos e das bordas do mapa.
6. No modo Aventura, fuja do inimigo até coletar a fruta especial — a partir daí, é possível confrontá-lo e vencer.

---

## 🗺️ Possíveis melhorias futuras

- Implementar corpo segmentado da cobra (crescimento por segmentos, como no Snake clássico)
- Migrar a engine gráfica de `turtle` para `pygame` puro, para maior controle de performance e efeitos
- Adicionar `requirements.txt` para facilitar a instalação de dependências
- Extrair coordenadas e constantes fixas do código para um arquivo de configuração
- Adicionar efeitos sonoros (ao comer, colidir, evoluir)
- Adicionar mais obstáculos e elementos visuais aos mapas
- Escrever testes automatizados para as funções de lógica de jogo e persistência de recordes

---

## 👤 Autor

**Gustavo Lemes**
Estudante de Engenharia de Software | Python & Django

- LinkedIn: [linkedin.com/in/lemesgustavo](https://www.linkedin.com/in/lemesgustavo)
- E-mail: gustavo.2006lemes@gmail.com

---

## 📄 Licença

Este projeto foi desenvolvido para fins de estudo e portfólio pessoal.
