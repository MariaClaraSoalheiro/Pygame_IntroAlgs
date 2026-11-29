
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

        # Cria o botão de reiniciar, centralizado na tela.
        "botao_reiniciar": pygame.Rect(
            largura // 2 - 90,
            altura // 2 + 90,
            180,
            45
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

        # Verifica se o jogador pressionou a tecla R.
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_r:

            # Reinicia a partida.
            reiniciar_bancada(estado)

        # Verifica se o jogador clicou com o botão esquerdo.
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

            # Verifica se o clique aconteceu dentro do botão REINICIAR.
            if estado["botao_reiniciar"].collidepoint(evento.pos):

                # Reinicia a partida.
                reiniciar_bancada(estado)

        # Impede que o jogo continue processando
        # os botões de classificação após o fim da partida.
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

       
        # Verifica se o jogador decidiu não classificar o caso.
        if resposta == "INCONCLUSIVO":

            # O jogador não ganha pontos.
            # Não ganha acertos.
            # Também não perde nenhuma vida.
            # O código continuará normalmente para o próximo caso.
            pass

        # Se o jogador escolheu HUMANO ou GERADO POR IA,
        # verifica se acertou a classificação.
        elif resposta == caso_atual["classificacao"]:

            # Adiciona 10 pontos pela resposta correta.
            estado["pontuacao"] += PONTOS_POR_ACERTO

            # Aumenta a quantidade de acertos.
            estado["acertos"] += 1

        # Se a classificação estiver errada, perde uma vida.
        else:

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

        # Se a condição de derrota for verdadeira:
        if derrota:
        
            # Encerra a partida.
            estado["fim_de_jogo"] = True
        
            # Guarda o resultado de derrota.
            estado["resultado_final"] = "DERROTA"

        # Se a condição de vitória for verdadeira:
        elif vitoria:

            # Encerra a partida.
            estado["fim_de_jogo"] = True

            # Guarda o resultado de vitória.
            estado["resultado_final"] = "VITORIA"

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
    """Desenha a bancada, as pistas e o resultado final da partida."""

    # Preenche a tela com a cor de fundo do jogo.
    tela.fill(COR_FUNDO)

    # Recupera as informações visuais da bancada.
    cenario = estado["cenario"]

    # Recupera a posição do fundo da bancada.
    area_fundo = cenario["area_fundo"]

    # Recupera a área onde aparece a publicação.
    area_monitor = cenario["area_monitor"]

    # Recupera as áreas clicáveis dos controles.
    areas_controles = cenario["areas_controles"]

    # Seleciona a imagem normal da bancada.
    fundo = cenario["fundo"]

    # Verifica se o jogo está ativo e se o mouse
    # está dentro da janela.
    if (
        interativa
        and not estado["fim_de_jogo"]
        and pygame.mouse.get_focused()
    ):

        # Descobre se o mouse está sobre algum controle.
        controle = obter_controle(
            areas_controles,
            pygame.mouse.get_pos()
        )

        # Se existir uma imagem de destaque para esse
        # controle, ela será utilizada como fundo.
        fundo = cenario["fundos_hover"].get(controle, fundo)

    # Desenha a bancada na tela.
    tela.blit(fundo, area_fundo)

    # Recupera as fontes utilizadas no jogo.
    fonte = estado["fonte"]
    fonte_publicacao = estado["fonte_publicacao"]
    fonte_status = estado["fonte_status"]
    fonte_resumo = estado["fonte_resumo"]

    # Mostra a quantidade de acertos do jogador.
    # O total de casos da partida é 10.
    desenhar_texto_centralizado(
        tela,
        f"Acertos: {estado['acertos']}/10",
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

    # Mostra o título da bancada.
    desenhar_texto_centralizado(
        tela,
        "Bancada de Investigação",
        fonte,
        COR_TEXTO,
        (largura // 2, 22)
    )

    # Recupera a imagem do caso atual.
    imagem = estado["imagem"]

    # Verifica se o caso possui uma imagem.
    if imagem is not None:

        # Centraliza a imagem dentro do monitor.
        retangulo_imagem = imagem.get_rect(
            center=area_monitor.center
        )

        # Desenha a imagem do caso.
        tela.blit(imagem, retangulo_imagem)

    # Desenha a moldura do monitor sobre a imagem.
    tela.blit(
        cenario["contorno_monitor"],
        area_monitor
    )

    # Recupera as informações do caso atual.
    caso_atual = estado["caso_atual"]

    # Mostra o texto da publicação na bancada.
    desenhar_texto_centralizado(
        tela,
        caso_atual["publicacao"],
        fonte_publicacao,
        COR_TEXTO,
        (area_fundo.centerx, area_fundo.bottom - 13)
    )

    
    # Verifica se a partida terminou.
    if estado["fim_de_jogo"]:

        # Cria um painel grande no centro da janela.
        painel = pygame.Rect(
            largura // 2 - 250,
            altura // 2 - 180,
            500,
            360
        )

        # Desenha o fundo do painel.
        pygame.draw.rect(
            tela,
            (35, 45, 60),
            painel,
            border_radius=12
        )

        # Desenha uma borda ao redor do painel.
        pygame.draw.rect(
            tela,
            COR_TEXTO,
            painel,
            width=3,
            border_radius=12
        )

        # Escolhe a cor do resultado.
        if estado["resultado_final"] == "VITORIA":
            cor_resultado = (80, 200, 120)
        else:
            cor_resultado = (220, 80, 80)

        # Mostra VITORIA ou DERROTA em destaque.
        desenhar_texto_centralizado(
            tela,
            estado["resultado_final"],
            fonte,
            cor_resultado,
            (painel.centerx, painel.top + 55)
        )

        # Mostra o nome do jogador.
        desenhar_texto_centralizado(
            tela,
            f"Jogador: {estado['nome_jogador']}",
            fonte_resumo,
            COR_TEXTO,
            (painel.centerx, painel.top + 115)
        )

        # Mostra a quantidade de acertos.
        desenhar_texto_centralizado(
            tela,
            f"Acertos: {estado['acertos']}/10",
            fonte_resumo,
            COR_TEXTO,
            (painel.centerx, painel.top + 155)
        )

        # Mostra as vidas restantes.
        desenhar_texto_centralizado(
            tela,
            f"Vidas restantes: {estado['vidas']}",
            fonte_resumo,
            COR_TEXTO,
            (painel.centerx, painel.top + 195)
        )

        # Posiciona o botão REINICIAR dentro do painel.
        botao_reiniciar = estado["botao_reiniciar"]

        botao_reiniciar.center = (
            painel.centerx,
            painel.top + 285
        )

        # Desenha o botão.
        pygame.draw.rect(
            tela,
            (46, 139, 87),
            botao_reiniciar,
            border_radius=8
        )

        # Escreve REINICIAR no botão.
        desenhar_texto_centralizado(
            tela,
            "REINICIAR",
            fonte_resumo,
            COR_TEXTO,
            botao_reiniciar.center
        )

    # Se a partida não terminou, mostra as pistas
    # quando o jogador solicitar.
    elif estado["pistas_visiveis"]:

        desenhar_pistas(
            tela,
            area_monitor,
            caso_atual,
            fonte_resumo
        )
