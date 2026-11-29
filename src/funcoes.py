import pygame


def carregar_imagem(caminho, tamanho):
    imagem = pygame.image.load(caminho).convert_alpha()
    imagem = pygame.transform.smoothscale(imagem, tamanho)

    return imagem


def desenhar_texto_centralizado(tela, texto, fonte, cor, posicao):
    superficie = fonte.render(texto, False, cor)
    retangulo = superficie.get_rect(center=posicao)

    tela.blit(superficie, retangulo)

def verificar_vitoria(acertos, vidas, total_casos):   #macla
    """Verifica se o jogador venceu a partida."""

    if total_casos == 10 and acertos >= 6 and vidas > 0:
        return True

    return False

def verificar_derrota(acertos, vidas, total_casos):   #macla
    """Verifica se o jogador perdeu a partida."""

    if vidas <= 0:
        return True

    if total_casos == 10 and acertos < 6:
        return True

    return False

def desenhar_texto_quebrado(tela, texto, fonte, cor, largura_maxima, posicao):
    """Desenha um texto distribuído em várias linhas."""

    # Divide o texto em palavras.
    palavras = texto.split(" ")

    linhas = []
    linha_atual = ""

    # Verifica cada palavra para decidir onde quebrar a linha.
    for palavra in palavras:

        # Testa como ficaria a linha com a próxima palavra.
        teste = linha_atual + " " + palavra if linha_atual else palavra

        # Verifica se o texto ultrapassa a largura permitida.
        if fonte.size(teste)[0] <= largura_maxima:
            linha_atual = teste

        else:
            # Guarda a linha anterior e inicia uma nova.
            linhas.append(linha_atual)
            linha_atual = palavra

    # Adiciona a última linha.
    if linha_atual:
        linhas.append(linha_atual)

    # Calcula a altura total do texto.
    altura_linha = fonte.get_linesize()
    altura_total = len(linhas) * altura_linha

    # Define a posição inicial para centralizar verticalmente.
    y = posicao[1] - altura_total // 2

    # Desenha cada linha na tela.
    for linha in linhas:
        superficie = fonte.render(linha, True, cor)
        retangulo = superficie.get_rect(center=(posicao[0], y + altura_linha // 2))

        tela.blit(superficie, retangulo)

        y += altura_linha