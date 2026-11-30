
# AI, Please!

**AI, Please!** é um jogo de investigação desenvolvido em Python com Pygame, no qual o jogador analisa publicações digitais e tenta identificar se seus conteúdos foram produzidos por seres humanos ou gerados por inteligência artificial.

O jogo possui dez casos investigativos, nos quais o jogador deve analisar informações e pistas antes de tomar suas decisões.

## Como executar

Instale o Pygame:

```bash
pip install pygame
```

Execute o jogo:

```bash
python main.py
```

## Organização dos módulos

- **`main.py`**: inicializa o jogo, cria a janela principal e controla a transição entre as telas.
- **`config.py`**: centraliza as configurações gerais do jogo, como dimensões da janela, cores e constantes.
- **`funcoes.py`**: reúne funções auxiliares, regras de vitória e derrota, controle de acertos e vidas e funcionalidades do tutorial e das telas de resultado.
- **`menu.py`**: controla o menu inicial e a tela de identificação do jogador.
- **`jogo.py`**: gerencia a bancada de investigação, a apresentação das publicações, a consulta de pistas e as escolhas do jogador.
- **`sprites.py`**: gerencia os elementos visuais e os botões utilizados na interface.
- **`dados.py`**: armazena os casos investigativos e funções relacionadas ao carregamento de dados.

## Recursos implementados

- Menu inicial.
- Tela de identificação do jogador.
- Tutorial com explicação dos controles e das regras.
- Dez casos investigativos com imagens e informações complementares.
- Pasta de consulta de pistas e informações.
- Classificação de publicações em HUMAN e AI GENERATED.
- Opção INCONCLUSIVE para pular casos sem penalidade.
- Sistema de três vidas e contador de acertos.
- Progressão automática entre os casos.
- Condições de vitória e derrota.
- Tela de resultado com nome do jogador, acertos e vidas restantes.
- Opção de reiniciar a partida.

## Objetivo do jogo

O jogador deve concluir os dez casos investigativos com pelo menos seis acertos e uma vida restante.

Cada classificação correta acrescenta um acerto ao contador, enquanto cada classificação incorreta reduz uma vida.

A opção INCONCLUSIVE permite avançar para a próxima publicação sem ganhar um acerto ou perder uma vida.

A partida termina quando todos os casos são analisados ou quando o jogador perde todas as vidas.
