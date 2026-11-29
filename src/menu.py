import pygame

# Importa do arquivo config.py as configurações
# de cores, tamanhos de fontes e tamanho do botão.
from src.config import (
    COR_FUNDO,           # Cor de fundo da tela do menu.
    COR_TEXTO,           # Cor utilizada nos textos.
    COR_BOTAO_JOGAR,     # Cor do botão JOGAR.
    FONTE_TITULO_MENU,   # Tamanho da fonte do título.
    FONTE_BOTAO_MENU,    # Tamanho da fonte do botão.
    TAMANHO_BOTAO_MENU   # Largura e altura do botão.
)

# Importa uma função que desenha textos centralizados
# em uma posição específica da tela.
from src.funcoes import desenhar_texto_centralizado


def criar_menu(largura, altura):
    """
    Cria os elementos necessários para o menu inicial.

    Recebe a largura e a altura da janela.
    Retorna as duas fontes e o retângulo do botão JOGAR.
    """

    # Cria a fonte que será utilizada no título do jogo.
    fonte_titulo = pygame.font.SysFont(
        None,
        FONTE_TITULO_MENU
    )

    # Cria a fonte utilizada no texto do botão JOGAR.
    fonte_botao = pygame.font.SysFont(
        None,
        FONTE_BOTAO_MENU
    )

    # Cria um retângulo que representa a área do botão.
    # A posição inicial é (0, 0).
    # O * separa a largura e a altura da tupla
    # TAMANHO_BOTAO_MENU.
    botao_jogar = pygame.Rect(
        0, 0, *TAMANHO_BOTAO_MENU
    )

    # Posiciona o centro do botão horizontalmente
    # no meio da tela e verticalmente a 2/3 da altura.
    botao_jogar.center = (
        largura // 2,
        int(altura * 2 / 3)
    )

    # Retorna os elementos para serem utilizados
    # nas outras funções do menu.
    return fonte_titulo, fonte_botao, botao_jogar


def tratar_evento_menu(evento, botao_jogar):
    """
    Verifica se o jogador clicou no botão JOGAR.

    Retorna True quando o botão é clicado.
    Caso contrário, retorna False.
    """

    # Verifica se ocorreu um evento de pressionar
    # algum botão do mouse.
    if evento.type == pygame.MOUSEBUTTONDOWN:

        # Verifica se o botão pressionado foi o esquerdo.
        # No Pygame, o número 1 representa o botão esquerdo.
        if evento.button == 1:

            # Verifica se a posição do clique está
            # dentro do retângulo do botão JOGAR.
            if botao_jogar.collidepoint(evento.pos):

                # Informa que o jogador clicou em JOGAR.
                return True

    # Retorna False quando o jogador não clicou
    # no botão JOGAR.
    return False


def desenhar_menu(
    tela,
    largura,
    altura,
    fonte_titulo,
    fonte_botao,
    botao_jogar
):
    """
    Desenha todos os elementos visuais do menu inicial.

    Recebe a tela, suas dimensões, as fontes
    e o retângulo do botão JOGAR.
    """

    # Preenche toda a tela com a cor de fundo
    # definida no arquivo config.py.
    tela.fill(COR_FUNDO)

    # Desenha o título "AI, Please!" centralizado
    # horizontalmente e a 1/3 da altura da tela.
    desenhar_texto_centralizado(
        tela,
        "AI, Please!",
        fonte_titulo,
        COR_TEXTO,
        (largura // 2, altura // 3)
    )

    # Desenha o retângulo que representa
    # visualmente o botão JOGAR.
    pygame.draw.rect(
        tela,                  # Superfície onde será desenhado.
        COR_BOTAO_JOGAR,       # Cor de preenchimento do botão.
        botao_jogar,           # Posição e tamanho do botão.
        border_radius=8        # Arredonda os cantos do botão.
    )

    # Escreve "JOGAR" no centro do retângulo,
    # utilizando a fonte e a cor configuradas.
    desenhar_texto_centralizado(
        tela,
        "JOGAR",
        fonte_botao,
        COR_TEXTO,
        botao_jogar.center
    )


def criar_identificacao(largura, altura):
    """Cria os elementos da tela de identificação."""

    # Cria as fontes para o título e para o nome.
    fonte_titulo = pygame.font.SysFont(None, 46)
    fonte_texto = pygame.font.SysFont(None, 34)

    # Cria o campo em que o jogador digitará seu nome.
    campo_nome = pygame.Rect(0, 0, 360, 55)
    campo_nome.center = (largura // 2, altura // 2)

    # Cria o botão CONTINUAR.
    botao_continuar = pygame.Rect(0, 0, 200, 50)
    botao_continuar.center = (largura // 2, altura // 2 + 100)

    # Retorna os elementos e o nome inicialmente vazio.
    return {
        "nome": "",
        "fonte_titulo": fonte_titulo,
        "fonte_texto": fonte_texto,
        "campo_nome": campo_nome,
        "botao_continuar": botao_continuar,
    }


def tratar_evento_identificacao(evento, estado):
    """Recebe o nome digitado pelo jogador."""

    # Verifica se alguma tecla foi pressionada.
    if evento.type == pygame.KEYDOWN:

        # Apaga o último caractere ao pressionar Backspace.
        if evento.key == pygame.K_BACKSPACE:
            estado["nome"] = estado["nome"][:-1]

        # Permite continuar ao pressionar Enter.
        elif evento.key == pygame.K_RETURN:
            if estado["nome"].strip() != "":
                return True

        # Adiciona as letras digitadas ao nome.
        elif evento.unicode.isprintable():

            # Limita o nome a 20 caracteres.
            if len(estado["nome"]) < 20:
                estado["nome"] += evento.unicode

    # Verifica se o jogador clicou no botão CONTINUAR.
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

        # Confere se o clique ocorreu dentro do botão.
        if estado["botao_continuar"].collidepoint(evento.pos):

            # Só continua se o jogador digitou um nome.
            if estado["nome"].strip() != "":
                return True

    # Permanece na identificação enquanto não houver confirmação.
    return False


def desenhar_identificacao(tela, largura, altura, estado):
    """Desenha a tela para digitar o nome."""

    # Preenche a tela com a cor de fundo.
    tela.fill(COR_FUNDO)

    # Desenha o título.
    desenhar_texto_centralizado(
        tela,
        "IDENTIFICAÇÃO DO INVESTIGADOR",
        estado["fonte_titulo"],
        COR_TEXTO,
        (largura // 2, altura // 3)
    )

    # Desenha o fundo do campo de nome.
    pygame.draw.rect(
        tela,
        (40, 50, 65),
        estado["campo_nome"],
        border_radius=8
    )

    # Desenha a borda do campo.
    pygame.draw.rect(
        tela,
        COR_TEXTO,
        estado["campo_nome"],
        width=2,
        border_radius=8
    )

    # Exibe o nome digitado ou a instrução inicial.
    texto_nome = estado["nome"]

    if texto_nome == "":
        texto_nome = "Digite seu nome"

    desenhar_texto_centralizado(
        tela,
        texto_nome,
        estado["fonte_texto"],
        COR_TEXTO,
        estado["campo_nome"].center
    )

    # Desenha o botão CONTINUAR.
    pygame.draw.rect(
        tela,
        COR_BOTAO_JOGAR,
        estado["botao_continuar"],
        border_radius=8
    )

    # Escreve CONTINUAR no centro do botão.
    desenhar_texto_centralizado(
        tela,
        "CONTINUAR",
        estado["fonte_texto"],
        COR_TEXTO,
        estado["botao_continuar"].center
    )
