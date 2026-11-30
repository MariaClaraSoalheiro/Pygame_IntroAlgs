# AI, Please!

Projeto da disciplina de Introdução a Algoritmos, desenvolvido em Python utilizando Pygame.

O AI, Please! é um jogo de investigação sobre inteligência artificial e análise crítica de conteúdos digitais. O projeto foi desenvolvido como trabalho final da disciplina, utilizando o template oficial disponibilizado para a turma.

## Integrantes do grupo

- Maria Clara Soalheiro Bessa
- Mateus Evaristo Melo
- Priscilla Louzada Nesio
- Ian Souza Maciel

## Estrutura do projeto

- `main.py`: arquivo principal responsável por iniciar o jogo e controlar a transição entre as diferentes telas.
- `src/`: contém os módulos responsáveis pelo funcionamento do jogo:
- `config.py`: define as configurações gerais, como dimensões da janela, cores e constantes.
- `dados.py`: armazena os casos investigativos e contém funções relacionadas ao carregamento e salvamento de dados.
- `funcoes.py`: reúne funções auxiliares e regras do jogo, como verificação de respostas, controle de acertos e vidas, condições de vitória e derrota, tutorial e exibição das pistas.
- `jogo.py`: controla a bancada de investigação, a apresentação dos casos e a interação do jogador com os botões.
- `menu.py`: gerencia o menu inicial e a tela de identificação do jogador.
- `sprites.py`: organiza os elementos visuais utilizados na interface.
- `assets/imagens/`: contém as imagens das publicações e os elementos gráficos utilizados na interface do jogo.
- `docs/`: contém a documentação do projeto, incluindo o arquivo `proposta.MD`, que apresenta o planejamento e as regras do jogo.
- `tests/`: contém o arquivo `test_logica.py`, com testes automatizados para verificar funções da lógica do jogo.
- `requirements.txt`: informa as dependências necessárias para executar o projeto.

## Descrição do jogo

AI, Please! é um jogo de investigação inspirado na dinâmica de inspeção de documentos de Papers, Please.

O jogador assume o papel de um investigador responsável por analisar publicações digitais e identificar se seus conteúdos foram produzidos por seres humanos ou gerados por inteligência artificial.

As publicações apresentam imagens e informações que simulam conteúdos encontrados em redes sociais. Durante a investigação, o jogador pode consultar uma pasta com pistas e informações complementares para auxiliar na classificação.

O jogo possui dez casos investigativos, com diferentes publicações e evidências.

Antes de iniciar a investigação, o jogador informa seu nome e acompanha um tutorial que explica os controles e as regras.

## Objetivo do jogador

Analisar as dez publicações digitais e identificar corretamente quais foram produzidas por seres humanos e quais foram geradas por inteligência artificial.

Para vencer, o jogador deverá concluir os dez casos com pelo menos seis acertos e manter pelo menos uma vida restante.

O jogo incentiva a análise crítica das informações e a importância de avaliar as evidências antes de tomar uma decisão.

## Regras do jogo

- O jogador começa com 3 vidas e zero acertos.
- O jogo possui 10 casos investigativos.
- Cada publicação possui uma classificação correta: HUMAN ou AI GENERATED.
- Uma classificação correta acrescenta 1 ao contador de acertos.
- Uma classificação incorreta reduz uma vida.
- A opção INCONCLUSIVE permite pular a publicação sem ganhar um acerto e sem perder uma vida.
- O jogador pode consultar pistas e informações complementares antes de tomar sua decisão.
- Após cada escolha, o jogo avança para a próxima publicação.
- A quantidade de acertos e as vidas restantes são acompanhadas durante a partida.
- O jogador vence ao concluir os 10 casos com pelo menos 6 acertos e 1 vida restante.
- O jogador perde imediatamente se ficar sem vidas.
- Também ocorre derrota ao concluir os 10 casos com menos de 6 acertos.
- Ao final, é apresentada uma tela de vitória ou derrota, com o resultado da investigação e a opção de reiniciar.

## Controles

- **Mouse:** navegar pelos menus, avançar pelo tutorial e selecionar as opções disponíveis.
- **Teclado:** digitar o nome do jogador na tela de identificação.
- **HUMAN:** classificar a publicação como produzida por um ser humano.
- **AI GENERATED:** classificar a publicação como gerada por inteligência artificial.
- **INCONCLUSIVE:** pular a publicação sem ganhar um acerto ou perder uma vida.
- **Consultar Pistas e Informações:** abrir a pasta de investigação para visualizar informações complementares sobre a publicação.
- **Reiniciar:** começar uma nova partida após a tela de resultado.
- **Fechar janela:** encerrar o jogo.

## Como executar o projeto

Clone o repositório:

```bash
git clone https://github.com/MariaClaraSoalheiro/Pygame_IntroAlgs.git
cd Pygame_IntroAlgs
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o jogo:

```bash
python main.py
```

## Testes

O projeto possui testes automatizados desenvolvidos com pytest, localizados na pasta `tests/`.

Os testes verificam funções relacionadas às regras do jogo, incluindo condições de vitória e derrota, validação de classificações, registro de escolhas, resumo da partida e carregamento de dados.

Para executar os testes, utilize o comando abaixo na pasta principal do projeto:

```bash
python -m pytest
```

## Observações

- O jogo foi desenvolvido utilizando Python e Pygame.
- A interface possui menu inicial, identificação do jogador, tutorial, bancada de investigação e tela de resultado.
- Os dez casos possuem informações e pistas previamente definidas, sem necessidade de utilizar uma inteligência artificial real durante a execução.
- O código está organizado em módulos, separados conforme suas responsabilidades.
- O projeto foi desenvolvido de forma autoral pelo grupo, utilizando como base o template oficial da disciplina e tendo como inspiração a dinâmica de inspeção de Papers, Please.
