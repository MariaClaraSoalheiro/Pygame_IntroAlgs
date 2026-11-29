
# Importa a biblioteca Pygame, responsável pela janela,
# pelos eventos do teclado e mouse e pelo desenho na tela.
import pygame

# Importa a classe responsável pelos controles do jogo.
from src.sprites import GerenciadorSprites

# Importa a função que fornece os casos de investigação.
from src.dados import carregar_casos

# Importa as funções auxiliares utilizadas na bancada.
from src.funcoes import (
    carregar_cenario_bancada,
    carregar_imagem,
    classificacao_valida,
    desenhar_pistas,
    desenhar_texto_centralizado,
    obter_controle,
    registrar_escolha,
    verificar_vitoria,
    verificar_derrota,
)

# Importa as configurações do jogo, como cores,
# quantidade inicial de vidas, pontuação e fontes.
from src.config import (
    COR_FUNDO,
    COR_TEXTO,
    COR_ERRO,
    VIDAS_INICIAIS,
    PONTOS_POR_ACERTO,
    FONTE_TITULO_JOGO,
    FONTE_PUBLICACAO,
    FONTE_STATUS,
    FONTE_RESUMO,
)


def carregar_imagem_caso(caso, cenario):
    """
    Carrega a imagem de uma publicação.

    Se o caso não possuir imagem, retorna None.
    Isso evita que o jogo apresente erro ao tentar
    acessar uma imagem inexistente.
    """

    # Verifica se o dicionário do caso possui
    # a chave chamada "imagem".
    if "imagem" not in caso:
        return None

    # Obtém o tamanho disponível no monitor
    # desenhado na interface do jogo.
    tamanho_monitor = cenario["area_monitor"].size

    # Carrega a imagem e ajusta seu tamanho
    # sem perder a proporção original.
    return carregar_imagem(
        caso["imagem"],
        tamanho_monitor,
        manter_proporcao=True
    )


def criar_bancada(largura, altura):
    """
    Cria a bancada de investigação.

    Essa função prepara os casos, a interface,
    a imagem inicial e todas as informações
    necessárias para começar uma partida.
    """

    # Carrega a lista de casos cadastrados.
    casos = carregar_casos()

    # O primeiro elemento de uma lista possui índice 0.
    indice_caso = 0

    # Seleciona o primeiro caso da investigação.
    caso_atual = casos[indice_caso]

    # Carrega o cenário visual da bancada,
    # incluindo o fundo e as áreas dos controles.
    cenario = carregar_cenario_bancada(largura, altura)

    # Cria o gerenciador dos botões usando as áreas
    # de clique definidas no cenário.
    gerenciador = GerenciadorSprites(
        cenario["areas_controles"]
    )

    # Carrega a imagem do primeiro caso,
    # caso exista uma imagem cadastrada.
    imagem = carregar_imagem_caso(
        caso_atual,
        cenario
    )

    # O dicionário estado guarda todas as informações
    # que podem ser consultadas ou modificadas
    # durante a partida.
    estado = {

        # Objeto responsável pelos controles.
        "gerenciador": gerenciador,

        # Lista com todos os casos do jogo.
        "casos": casos,

        # Posição do caso atual na lista.
        "indice_caso": indice_caso,

        # Informações da publicação atual.
        "caso_atual": caso_atual,

        # Guarda as respostas dadas pelo jogador.
        "escolhas": {},

        # Imagem da publicação atual.
        "imagem": imagem,

        # Informações visuais da bancada.
        "cenario": cenario,

        # Pontuação inicial do jogador.
        "pontuacao": 0,

        # Quantidade de respostas corretas.
        "acertos": 0,

        # Quantidade inicial de vidas.
        "vidas": VIDAS_INICIAIS,

        # Controla se as pistas estão abertas.
        "pistas_visiveis": False,

        # Indica se a partida terminou.
        "fim_de_jogo": False,

        # Guarda o resultado final da partida.
        "resultado_final": "",

        # Fonte utilizada nos títulos.
        "fonte": pygame.font.SysFont(
            None,
            FONTE_TITULO_JOGO
        ),

        # Fonte utilizada nas publicações.
        "fonte_publicacao": pygame.font.SysFont(
            None,
            FONTE_PUBLICACAO
        ),

        # Fonte utilizada para pontos e vidas.
        "fonte_status": pygame.font.SysFont(
            None,
            FONTE_STATUS
        ),

        # Fonte utilizada no resumo e nas pistas.
        "fonte_resumo": pygame.font.Font(
            None,
            FONTE_RESUMO
        ),
    }

    # Devolve o estado inicial para o jogo.
    return estado


def reiniciar_bancada(estado):
    """
    Reinicia a partida.

    Essa função recupera as condições iniciais
    sem precisar fechar e abrir o jogo novamente.
    """

    # Volta para o primeiro caso da lista.
    estado["indice_caso"] = 0

    # Define o primeiro caso como o caso atual.
    estado["caso_atual"] = estado["casos"][0]

    # Recarrega a imagem do primeiro caso.
    estado["imagem"] = carregar_imagem_caso(
        estado["caso_atual"],
        estado["cenario"]
    )

    # Zera a pontuação acumulada.
    estado["pontuacao"] = 0

    # Zera a quantidade de acertos.
    estado["acertos"] = 0

    # Recupera as vidas iniciais.
    estado["vidas"] = VIDAS_INICIAIS

    # Apaga as respostas da partida anterior.
    estado["escolhas"] = {}

    # Fecha a visualização das pistas.
    estado["pistas_visiveis"] = False

    # Indica que a partida voltou a ficar ativa.
    estado["fim_de_jogo"] = False

    # Apaga o resultado da partida anterior.
    estado["resultado_final"] = ""


def tratar_evento_bancada(evento, estado):
    """
    Processa os eventos da bancada.

    Identifica os botões utilizados pelo jogador,
    verifica as respostas, atualiza a pontuação,
    controla as vidas e verifica o fim da partida.
    """

    # Verifica se a partida já terminou.
    if estado["fim_de_jogo"]:

        # Verifica se alguma tecla foi pressionada.
        if evento.type == pygame.KEYDOWN:

            # Se a tecla pressionada for R,
            # o jogador poderá começar novamente.
            if evento.key == pygame.K_r:
                reiniciar_bancada(estado)

        # Impede que outras ações sejam realizadas
        # enquanto a partida estiver encerrada.
        return

    # Identifica qual controle foi acionado.
    resultado = estado["gerenciador"].tratar_evento_mouse(
        evento
    )

    # Relaciona os nomes internos dos botões
    # com as classificações utilizadas no jogo.
    classificacoes = {
        "HUMAN": "HUMANO",
        "AI_GENERATED": "GERADO POR IA",
        "INCONCLUSIVE": "INCONCLUSIVO",
    }

    # Verifica se o jogador clicou na pasta de pistas.
    if resultado == "CONSULTAR_PISTAS":

        # Inverte a situação das pistas:
        # se estavam fechadas, abre;
        # se estavam abertas, fecha.
        estado["pistas_visiveis"] = not estado[
            "pistas_visiveis"
        ]

    # Verifica se o jogador escolheu uma classificação.
    elif classificacao_valida(resultado, classificacoes):

        # Converte o botão clicado na resposta escolhida.
        resposta = classificacoes[resultado]

        # Obtém as informações do caso atual.
        caso_atual = estado["caso_atual"]

        # Registra a escolha do jogador no histórico.
        registrar_escolha(estado, resposta)

        # Fecha as pistas após o jogador responder.
        estado["pistas_visiveis"] = False

        # Compara a resposta escolhida com
        # a classificação correta do caso.
        if resposta == caso_atual["classificacao"]:

            # Acrescenta pontos quando o jogador acerta.
            estado["pontuacao"] += PONTOS_POR_ACERTO

            # Aumenta a quantidade de acertos.
            estado["acertos"] += 1

        else:

            # Retira uma vida quando o jogador erra.
            estado["vidas"] -= 1

        # Calcula quantos casos já foram analisados.
        # Somamos 1 porque os índices começam em zero.
        casos_analisados = estado["indice_caso"] + 1

        # Verifica se o jogador cumpriu
        # as condições necessárias para vencer.
        vitoria = verificar_vitoria(
            estado["acertos"],
            estado["vidas"],
            casos_analisados
        )

        # Verifica se o jogador cumpriu
        # alguma condição de derrota.
        derrota = verificar_derrota(
            estado["acertos"],
            estado["vidas"],
            casos_analisados
        )

        # Se a condição de vitória for verdadeira:
        if vitoria:

            # Encerra a partida.
            estado["fim_de_jogo"] = True

            # Guarda o resultado de vitória.
            estado["resultado_final"] = "VITORIA"

        # Se a condição de derrota for verdadeira:
        elif derrota:

            # Encerra a partida.
            estado["fim_de_jogo"] = True

            # Guarda o resultado de derrota.
            estado["resultado_final"] = "DERROTA"

        # Se o jogador ainda não venceu nem perdeu:
        else:

            # Avança para a próxima publicação.
            estado["indice_caso"] += 1

            # Obtém o índice atualizado.
            indice = estado["indice_caso"]

            # Verifica se ainda existem casos disponíveis.
            if indice < len(estado["casos"]):

                # Atualiza o caso que será apresentado.
                estado["caso_atual"] = estado["casos"][indice]

                # Carrega a imagem do novo caso,
                # caso ele possua uma imagem.
                estado["imagem"] = carregar_imagem_caso(
                    estado["caso_atual"],
                    estado["cenario"]
                )


def desenhar_bancada(tela, largura, altura, estado, interativa=True):
    """
    Desenha todos os elementos visuais da bancada.

    Mostra o cenário, a publicação, as informações
    da partida, as pistas e a tela de resultado.
    """

    # Preenche a tela com a cor de fundo.
    tela.fill(COR_FUNDO)

    # Obtém as informações do cenário.
    cenario = estado["cenario"]

    # Obtém a área onde o fundo será desenhado.
    area_fundo = cenario["area_fundo"]

    # Obtém a área do monitor da bancada.
    area_monitor = cenario["area_monitor"]

    # Obtém as áreas clicáveis dos controles.
    areas_controles = cenario["areas_controles"]

    # Seleciona a imagem padrão do cenário.
    fundo = cenario["fundo"]

    # Verifica se a interface está interativa,
    # se a partida continua e se o mouse está ativo.
    if (
        interativa
        and not estado["fim_de_jogo"]
        and pygame.mouse.get_focused()
    ):

        # Descobre sobre qual controle o mouse está.
        controle = obter_controle(
            areas_controles,
            pygame.mouse.get_pos()
        )

        # Se existir uma imagem de destaque para
        # esse controle, utiliza essa imagem.
        fundo = cenario["fundos_hover"].get(
            controle,
            fundo
        )

    # Desenha o cenário da bancada na tela.
    tela.blit(fundo, area_fundo)

    # Obtém as fontes que serão utilizadas.
    fonte = estado["fonte"]
    fonte_publicacao = estado["fonte_publicacao"]
    fonte_status = estado["fonte_status"]

    # Mostra a pontuação atual do jogador.
    desenhar_texto_centralizado(
        tela,
        f"Pontos: {estado['pontuacao']}",
        fonte_status,
        COR_TEXTO,
        (100, 22)
    )

    # Mostra a quantidade de vidas restantes.
    desenhar_texto_centralizado(
        tela,
        f"Vidas: {estado['vidas']}",
        fonte_status,
        COR_TEXTO,
        (largura - 100, 22)
    )

    # Desenha o título da bancada.
    desenhar_texto_centralizado(
        tela,
        "Bancada de Investigação",
        fonte,
        COR_TEXTO,
        (largura // 2, 22)
    )

    # Obtém a imagem da publicação atual.
    imagem = estado["imagem"]

    # Só tenta desenhar a imagem se ela existir.
    if imagem is not None:

        # Centraliza a imagem na área do monitor.
        retangulo_imagem = imagem.get_rect(
            center=area_monitor.center
        )

        # Desenha a imagem no monitor.
        tela.blit(imagem, retangulo_imagem)

    # Desenha a moldura do monitor por cima da imagem.
    tela.blit(
        cenario["contorno_monitor"],
        area_monitor
    )

    # Obtém as informações do caso atual.
    caso_atual = estado["caso_atual"]

    # Desenha o texto da publicação na parte
    # inferior da bancada.
    desenhar_texto_centralizado(
        tela,
        caso_atual["publicacao"],
        fonte_publicacao,
        COR_TEXTO,
        (area_fundo.centerx, area_fundo.bottom - 13)
    )

    # Verifica se a partida terminou.
    if estado["fim_de_jogo"]:

        # Cria um painel dentro da área do monitor.
        painel = area_monitor.inflate(-14, -118)

        # Desenha o fundo do painel de resultado.
        pygame.draw.rect(
            tela,
            COR_FUNDO,
            painel,
            border_radius=6
        )

        # Mostra se o jogador venceu ou perdeu.
        desenhar_texto_centralizado(
            tela,
            estado["resultado_final"],
            fonte,
            COR_ERRO,
            (painel.centerx, painel.centery - 50)
        )

        # Mostra quantas respostas foram corretas.
        desenhar_texto_centralizado(
            tela,
            f"Acertos: {estado['acertos']}",
            estado["fonte_resumo"],
            COR_TEXTO,
            (painel.centerx, painel.centery)
        )

        # Informa como iniciar uma nova partida.
        desenhar_texto_centralizado(
            tela,
            "Pressione R para reiniciar",
            estado["fonte_resumo"],
            COR_TEXTO,
            (painel.centerx, painel.centery + 45)
        )

    # Se a partida não terminou e as pistas
    # estiverem abertas, mostra as informações.
    elif estado["pistas_visiveis"]:

        # Desenha as pistas do caso atual no monitor.
        desenhar_pistas(
            tela,
            area_monitor,
            caso_atual,
            estado["fonte_resumo"]
        )
