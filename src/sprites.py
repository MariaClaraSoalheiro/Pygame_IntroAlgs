
# Importa a biblioteca Pygame, responsável por
# identificar os eventos do mouse.
import pygame

# Importa a função que identifica qual área
# interativa da bancada recebeu um clique.
from src.funcoes import obter_controle


class GerenciadorSprites:
    """
    Gerencia os controles interativos da bancada.

    A classe identifica os cliques do jogador
    e informa qual botão foi selecionado.
    """

    def __init__(self, areas_controles):
        """
        Inicializa o gerenciador de controles.

        Recebe um dicionário contendo as áreas
        clicáveis dos botões da bancada.
        """

        # Guarda as posições e os tamanhos das
        # áreas clicáveis de cada botão.
        self.areas_controles = areas_controles

    def tratar_evento_mouse(self, evento):
        """
        Verifica se o jogador clicou em algum botão.

        Retorna o nome da ação selecionada ou None
        quando nenhum controle foi acionado.
        """

        # Verifica se ocorreu um clique do mouse.
        if evento.type == pygame.MOUSEBUTTONDOWN:

            # Verifica se foi utilizado o botão esquerdo.
            if evento.button == 1:

                # Identifica qual área da bancada
                # contém a posição do clique.
                return obter_controle(
                    self.areas_controles,
                    evento.pos
                )

        # Retorna None quando o evento não corresponde
        # a um clique em algum controle.
        return None
