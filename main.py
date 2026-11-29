import pygame

# Importa as configurações principais do jogo.
from src.config import LARGURA_TELA, ALTURA_TELA, TITULO_JOGO, FPS

# Importa as funções do menu e da identificação.
from src.menu import (
    criar_menu,
    tratar_evento_menu,
    desenhar_menu,
    criar_identificacao,
    tratar_evento_identificacao,
    desenhar_identificacao
)

# Importa as funções da bancada de investigação.
from src.jogo import (
    criar_bancada,
    tratar_evento_bancada,
    desenhar_bancada
)

# Importa as funções do tutorial.
from src.funcoes import (
    criar_tutorial,
    desenhar_tutorial,
    tratar_evento_tutorial
)


def main():
    """Executa o jogo e controla suas diferentes telas."""

    # Inicializa o Pygame.
    pygame.init()

    # Cria a janela do jogo.
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))

    # Define o título da janela.
    pygame.display.set_caption(TITULO_JOGO)

    # Cria o relógio que controla o FPS.
    relogio = pygame.time.Clock()

    # Prepara os elementos do menu inicial.
    fonte_titulo, fonte_botao, botao_jogar = criar_menu(
        LARGURA_TELA, ALTURA_TELA
    )

    # Cria o estado da tela de identificação.
    estado_identificacao = criar_identificacao(
        LARGURA_TELA, ALTURA_TELA
    )

    # O jogo começa no menu inicial.
    tela_atual = "menu"

    # A bancada e o tutorial ainda não foram criados.
    estado_bancada = None
    estado_tutorial = None

    # Controla se o jogo deve continuar executando.
    rodando = True

    # Loop principal do jogo.
    while rodando:

        # Percorre os eventos do Pygame.
        for evento in pygame.event.get():

            # Fecha o jogo quando o usuário fecha a janela.
            if evento.type == pygame.QUIT:
                rodando = False

            # Processa os eventos do menu inicial.
            elif tela_atual == "menu":

                # Verifica se o jogador clicou em JOGAR.
                iniciar_jogo = tratar_evento_menu(
                    evento, botao_jogar
                )

                # Abre a tela de identificação.
                if iniciar_jogo:

                    # Limpa o nome para uma nova identificação.
                    estado_identificacao["nome"] = ""

                    # Muda para a tela de identificação.
                    tela_atual = "identificacao"

            # Processa os eventos da tela de identificação.
            elif tela_atual == "identificacao":

                # Verifica se o jogador confirmou o nome.
                confirmou_nome = tratar_evento_identificacao(
                    evento, estado_identificacao
                )

                if confirmou_nome:

                    # Cria a bancada de investigação.
                    estado_bancada = criar_bancada(
                        LARGURA_TELA, ALTURA_TELA
                    )

                    # Guarda o nome digitado no estado do jogo.
                    estado_bancada["nome_jogador"] = (
                        estado_identificacao["nome"].strip()
                    )

                    # Prepara o tutorial.
                    estado_tutorial = criar_tutorial(
                        LARGURA_TELA, ALTURA_TELA
                    )

                    # Abre o tutorial.
                    tela_atual = "tutorial"

            # Processa os eventos do tutorial.
            elif tela_atual == "tutorial":

                # Verifica se o tutorial terminou.
                if tratar_evento_tutorial(evento, estado_tutorial):

                    # Limpa o estado do tutorial.
                    estado_tutorial = None

                    # Inicia a investigação.
                    tela_atual = "bancada"

            # Processa os eventos da bancada.
            elif tela_atual == "bancada":

                tratar_evento_bancada(evento, estado_bancada)

        # Encerra o loop se a janela foi fechada.
        if not rodando:
            break

        # Desenha o menu inicial.
        if tela_atual == "menu":

            desenhar_menu(
                tela,
                LARGURA_TELA,
                ALTURA_TELA,
                fonte_titulo,
                fonte_botao,
                botao_jogar
            )

        # Desenha a tela de identificação.
        elif tela_atual == "identificacao":

            desenhar_identificacao(
                tela,
                LARGURA_TELA,
                ALTURA_TELA,
                estado_identificacao
            )

        # Desenha a bancada e, quando necessário, o tutorial.
        else:

            desenhar_bancada(
                tela,
                LARGURA_TELA,
                ALTURA_TELA,
                estado_bancada,
                interativa=tela_atual == "bancada"
            )

            # Desenha o tutorial sobre a bancada.
            if tela_atual == "tutorial":
                desenhar_tutorial(tela, estado_tutorial)

        # Atualiza a imagem exibida na janela.
        pygame.display.flip()

        # Controla a quantidade de quadros por segundo.
        relogio.tick(FPS)

    # Finaliza o Pygame ao sair do jogo.
    pygame.quit()


# Executa a função principal quando o arquivo é iniciado.
if __name__ == "__main__":
    main()
