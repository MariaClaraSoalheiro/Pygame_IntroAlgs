
import pygame

from src.sprites import GerenciadorSprites
from src.dados import carregar_casos
from src.funcoes import carregar_imagem, desenhar_texto_centralizado,verificar_vitoria, verificar_derrota, desenhar_texto_quebrado

from src.config import (
    COR_FUNDO,
    COR_TEXTO,
    COR_ERRO,
    VIDAS_INICIAIS,
    PONTOS_POR_ACERTO,
    TAMANHO_IMAGEM,
    FONTE_TITULO_JOGO,
    FONTE_PUBLICACAO,
    FONTE_STATUS
)


def criar_bancada(largura, altura):

    gerenciador = GerenciadorSprites(largura, altura)

    casos = carregar_casos()
    indice_caso = 0
    caso_atual = casos[indice_caso]

    imagem = None

    if "imagem" in caso_atual:
        imagem = carregar_imagem(caso_atual["imagem"], TAMANHO_IMAGEM)

    estado = {
        "gerenciador": gerenciador,
        "casos": casos,
        "indice_caso": indice_caso,
        "caso_atual": caso_atual,
        "imagem": imagem,
        "pontuacao": 0,
        "acertos": 0,
        "vidas": VIDAS_INICIAIS,
        "mensagem": "",
        "fim_de_jogo": False,
        "fonte": pygame.font.SysFont(None, FONTE_TITULO_JOGO),
        "fonte_publicacao": pygame.font.SysFont(None, FONTE_PUBLICACAO),
        "fonte_status": pygame.font.SysFont(None, FONTE_STATUS)
    }

    return estado

def tratar_evento_bancada(evento, estado):     #macla mexeu aqui

    # Verifica se a partida já foi encerrada.
    if estado["fim_de_jogo"]:

        # Verifica se o jogador clicou com o botão esquerdo do mouse.
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

            # Verifica se o clique aconteceu dentro do botão de reiniciar.
            if estado["gerenciador"].botao_reiniciar.verificar_clique(evento.pos):

                # Reinicia todos os dados da partida.
                reiniciar_bancada(estado)

        # Impede que os botões de classificação sejam utilizados após o fim.
        return

    # Identifica os outros botões clicados durante a partida.
    resultado = estado["gerenciador"].tratar_evento_mouse(evento)

    # Relaciona os botões às classificações dos casos.
    classificacoes = {
        "HUMAN": "HUMANO",
        "AI_GENERATED": "GERADO POR IA",
        "INCONCLUSIVE": "INCONCLUSIVO"
    }

    if resultado == "CONSULTAR_PISTAS":
        estado["mensagem"] = "Consulta de pistas ainda nao disponivel."

    elif resultado in classificacoes:

        resposta = classificacoes[resultado]
        caso_atual = estado["caso_atual"]

        estado["mensagem"] = ""

        # Verifica a classificação escolhida.
        if resposta == caso_atual["classificacao"]:
            estado["pontuacao"] += PONTOS_POR_ACERTO
            estado["acertos"] += 1
        else:
            estado["vidas"] -= 1

        # Conta a publicação que acabou de ser analisada.
        casos_analisados = estado["indice_caso"] + 1

        # Verifica se o jogador venceu.
        vitoria = verificar_vitoria(
            estado["acertos"],
            estado["vidas"],
            casos_analisados
        )

        # Verifica se o jogador perdeu.
        derrota = verificar_derrota(
            estado["acertos"],
            estado["vidas"],
            casos_analisados
        )

        if vitoria:
            estado["fim_de_jogo"] = True
            estado["resultado_final"] = "VITORIA"

        elif derrota:
            estado["fim_de_jogo"] = True
            estado["resultado_final"] = "DERROTA"

        else:
            # Avança para a próxima publicação.
            estado["indice_caso"] += 1

            if estado["indice_caso"] < len(estado["casos"]):

                indice = estado["indice_caso"]
                estado["caso_atual"] = estado["casos"][indice]

                estado["imagem"] = None

                if "imagem" in estado["caso_atual"]:
                    estado["imagem"] = carregar_imagem(
                        estado["caso_atual"]["imagem"],
                        TAMANHO_IMAGEM
                    )

def desenhar_bancada(tela, largura, altura, estado):

    tela.fill(COR_FUNDO)

    fonte = estado["fonte"]
    fonte_publicacao = estado["fonte_publicacao"]
    fonte_status = estado["fonte_status"]

    # Exibindo a pontuacao e as vidas.
    desenhar_texto_centralizado(
        tela, f"Pontos: {estado['pontuacao']}",
        fonte_status, COR_TEXTO, (100, 35)
    )

    desenhar_texto_centralizado(
        tela, f"Vidas: {estado['vidas']}",
        fonte_status, COR_TEXTO, (700, 35)
    )

    # Titulo da bancada.
    desenhar_texto_centralizado(
        tela, "Bancada de Investigacao",
        fonte, COR_TEXTO, (largura // 2, 75)
    )

    # Exibindo a imagem da publicacao.
    imagem = estado["imagem"]

    if imagem is not None:
        retangulo_imagem = imagem.get_rect(center=(largura // 2, 220))
        tela.blit(imagem, retangulo_imagem)

    # Exibe a publicação com quebra automática de linhas.
    desenhar_texto_quebrado(
        tela,
        estado["caso_atual"]["publicacao"],
        fonte_publicacao,
        COR_TEXTO,
        600,                       # Largura máxima do texto.
        (largura // 2, 350)        # Posição centralizada.
    )

    estado["gerenciador"].desenhar_elementos(tela)

    # Verifica se a partida foi encerrada.
    if estado["fim_de_jogo"]:

        # Exibe o resultado final da partida.
        desenhar_texto_centralizado(
            tela,
            estado["resultado_final"],
            fonte,
            COR_ERRO,
            (largura // 2, 510)
        )

        # Desenha o botão de reiniciar na tela.
        estado["gerenciador"].botao_reiniciar.desenhar(tela)

    else:

        # Exibe mensagens durante a partida.
        desenhar_texto_centralizado(
            tela,
            estado["mensagem"],
            fonte_publicacao,
            COR_TEXTO,
            (largura // 2, 530)
        )

def reiniciar_bancada(estado):

    # Volta o índice para o primeiro caso da lista.
    estado["indice_caso"] = 0

    # Define o primeiro caso como a publicação atual.
    estado["caso_atual"] = estado["casos"][0]

    # Limpa a imagem que estava sendo exibida anteriormente.
    estado["imagem"] = None

    # Verifica se o primeiro caso possui uma imagem.
    if "imagem" in estado["caso_atual"]:

        # Carrega novamente a imagem do primeiro caso.
        estado["imagem"] = carregar_imagem(
            estado["caso_atual"]["imagem"],
            TAMANHO_IMAGEM
        )

    # Zera a pontuação do jogador.
    estado["pontuacao"] = 0

    # Zera a quantidade de respostas corretas.
    estado["acertos"] = 0

    # Recupera a quantidade inicial de vidas.
    estado["vidas"] = VIDAS_INICIAIS

    # Limpa qualquer mensagem exibida anteriormente.
    estado["mensagem"] = ""

    # Informa que a partida está ativa novamente.
    estado["fim_de_jogo"] = False

    # Limpa o resultado da partida anterior.
    estado["resultado_final"] = ""