import pygame

# Importa as cores definidas no arquivo config.py.
from src.config import COR_BOTAO_JOGAR, COR_FUNDO, COR_TEXTO


def carregar_imagem(caminho, tamanho, manter_proporcao=False):
    """Carrega uma imagem e ajusta seu tamanho."""

    # Carrega a imagem e mantém sua transparência.
    imagem = pygame.image.load(caminho).convert_alpha()

    # Verifica se a proporção original deve ser mantida.
    if manter_proporcao:

        # Cria um retângulo com o tamanho disponível.
        area = pygame.Rect((0, 0), tamanho)

        # Calcula o tamanho que cabe nessa área
        # sem distorcer a imagem.
        tamanho = imagem.get_rect().fit(area).size

    # Redimensiona a imagem e retorna o resultado.
    return pygame.transform.smoothscale(imagem, tamanho)


def carregar_cenario_bancada(largura, altura):
    """Carrega o cenário e define as áreas interativas."""

    # Carrega a imagem principal da bancada.
    fundo = pygame.image.load("assets/imagens/hud_normal.png").convert()

    # Reserva os primeiros 44 pixels da altura da janela.
    area_disponivel = pygame.Rect(0, 44, largura, altura - 44)

    # Calcula onde a imagem da bancada deve aparecer.
    area_fundo = fundo.get_rect().fit(area_disponivel)

    # Calcula os fatores de escala horizontal e vertical.
    escala_x = area_fundo.width / fundo.get_width()
    escala_y = area_fundo.height / fundo.get_height()

    # Define as coordenadas do monitor e dos botões
    # de acordo com a imagem original da bancada.
    areas_originais = {
        "monitor": (527, 142, 607, 422),
        "HUMAN": (1203, 691, 110, 100),
        "AI_GENERATED": (1335, 691, 115, 100),
        "INCONCLUSIVE": (1472, 691, 116, 100),
        "CONSULTAR_PISTAS": (24, 630, 447, 253),
    }

    # Cria um dicionário para guardar as áreas ajustadas.
    areas = {}

    # Percorre cada elemento e suas coordenadas originais.
    for nome, (x, y, largura_area, altura_area) in areas_originais.items():

        # Cria um retângulo ajustado ao tamanho
        # em que a bancada será exibida.
        areas[nome] = pygame.Rect(
            area_fundo.x + round(x * escala_x),
            area_fundo.y + round(y * escala_y),
            round(largura_area * escala_x),
            round(altura_area * escala_y),
        )

    # Separa a área do monitor das áreas dos botões.
    area_monitor = areas.pop("monitor")

    # Carrega a imagem transparente da moldura do computador.
    moldura = pygame.image.load(
        "assets/imagens/computadortransparente.png"
    ).convert_alpha()

    # Recorta a parte interna da moldura que será utilizada.
    contorno_interno = moldura.subsurface((243, 101, 957, 693))

    # Relaciona cada botão à imagem que aparece
    # quando o mouse passa sobre ele.
    arquivos_hover = {
        "HUMAN": "hud_hover_verde.png",
        "AI_GENERATED": "hud_hover_vermelho.png",
        "INCONCLUSIVE": "hud_hover_amarelo.png",
        "CONSULTAR_PISTAS": "hud_hover_pasta.png",
    }

    # Dicionário que armazenará as imagens de hover.
    fundos_hover = {}

    # Percorre as ações e seus arquivos correspondentes.
    for acao, arquivo in arquivos_hover.items():

        # Carrega a imagem de destaque do botão.
        fundo_hover = pygame.image.load(
            f"assets/imagens/{arquivo}"
        ).convert()

        # Ajusta a imagem ao tamanho da bancada.
        fundos_hover[acao] = pygame.transform.smoothscale(
            fundo_hover, area_fundo.size
        )

    # Retorna os elementos necessários para desenhar
    # a bancada e identificar os cliques do jogador.
    return {
        "fundo": pygame.transform.smoothscale(fundo, area_fundo.size),
        "area_fundo": area_fundo,
        "contorno_monitor": pygame.transform.smoothscale(
            contorno_interno, area_monitor.size
        ),
        "area_monitor": area_monitor,
        "areas_controles": areas,
        "fundos_hover": fundos_hover,
    }


def obter_controle(areas_controles, posicao_mouse):
    """Identifica qual controle está sob o mouse."""

    # Percorre as áreas clicáveis da bancada.
    for acao, area in areas_controles.items():

        # Verifica se a posição do mouse está dentro da área.
        if area.collidepoint(posicao_mouse):

            # Retorna o nome da ação correspondente.
            return acao

    # Retorna None se o mouse não estiver sobre um controle.
    return None


def desenhar_texto_centralizado(tela, texto, fonte, cor, posicao):
    """Desenha um texto centralizado na posição informada."""

    # Transforma o texto em uma superfície do Pygame.
    superficie = fonte.render(texto, False, cor)

    # Cria um retângulo centralizado na posição desejada.
    retangulo = superficie.get_rect(center=posicao)

    # Desenha o texto na tela.
    tela.blit(superficie, retangulo)


def verificar_vitoria(acertos, vidas, total_casos):
    """Verifica se o jogador venceu a partida."""

    # O jogador vence quando termina os 10 casos,
    # acerta pelo menos 6 e ainda possui vidas.
    if total_casos == 10 and acertos >= 6 and vidas > 0:
        return True

    # Caso contrário, ainda não venceu.
    return False


def verificar_derrota(acertos, vidas, total_casos):
    """Verifica se o jogador perdeu a partida."""

    # O jogador perde se ficar sem vidas.
    if vidas <= 0:
        return True

    # O jogador também perde se terminar os 10 casos
    # com menos de 6 respostas corretas.
    if total_casos == 10 and acertos < 6:
        return True

    # Caso contrário, ainda não perdeu.
    return False


def quebrar_linhas(texto, fonte, largura_maxima):
    """Divide um texto em linhas que cabem na largura disponível."""

    # Lista que armazenará as linhas do texto.
    linhas = []

    # Variável que guarda a linha que está sendo formada.
    linha = ""

    # Percorre cada palavra do texto.
    for palavra in texto.split():

        # Tenta adicionar a palavra à linha atual.
        candidata = f"{linha} {palavra}".strip()

        # Verifica se a nova linha ultrapassaria
        # a largura máxima permitida.
        if linha and fonte.size(candidata)[0] > largura_maxima:

            # Guarda a linha que já estava completa.
            linhas.append(linha)

            # Começa uma nova linha com a palavra atual.
            linha = palavra

        else:
            # Mantém a palavra na linha atual.
            linha = candidata

    # Adiciona a última linha, caso exista.
    if linha:
        linhas.append(linha)

    # Retorna a lista com as linhas organizadas.
    return linhas

def criar_tutorial(largura, altura):
    """Prepara os elementos da tela de tutorial."""

    # Calcula o tamanho do painel com base na janela.
    lado = min(largura, altura) - 64

    # Cria o retângulo do painel.
    painel = pygame.Rect(0, 0, lado, lado)

    # Centraliza o painel na janela.
    painel.center = (largura // 2, altura // 2)

    # Cria o botão usado para avançar no tutorial.
    botao = pygame.Rect(0, 0, 212, 54)

    # Posiciona o botão próximo à parte inferior do painel.
    botao.midbottom = (painel.centerx, painel.bottom - 42)

    # Cria uma superfície com suporte à transparência.
    fundo = pygame.Surface((largura, altura), pygame.SRCALPHA)

    # Aplica uma cor escura semitransparente ao fundo.
    fundo.fill((4, 8, 16, 176))

    # Define a fonte dos textos do tutorial.
    fonte_texto = pygame.font.Font(None, 36)

    # Define o conteúdo das etapas do tutorial.
    # Cada etapa possui um texto e, opcionalmente, uma imagem.
    conteudo = [
        (
            "Você é um investigador. Seu trabalho é identificar "
            "se as publicações foram feitas por humanos ou por "
            "Inteligência Artificial.",
            None,
        ),
        (
            "Use o botão verde se a publicação foi feita por um humano.",
            "botao_verde.png",
        ),
        (
            "Caso a publicação tenha sido feita por IA, "
            "aperte o botão vermelho.",
            "botao_vermelho.png",
        ),
        (
            "Se não souber a resposta, aperte o botão amarelo. "
            "O caso será pulado sem perder vidas ou ganhar acertos.",
            "botao_amarelo.png",
        ),
        (
            "Você tem acesso a uma pasta com informações sobre "
            "a publicação. Analise essas pistas antes de decidir.",
            "pasta.png",
        ),
        (
            # Nova etapa: explica as condições do jogo.
            "REGRAS DA INVESTIGAÇÃO\n"
            "Você analisará 10 publicações.\n"
            "Começa com 3 vidas.\n"
            "Cada acerto conta como 1 resposta correta.\n"
            "Cada erro faz perder 1 vida.\n"
            "Inconclusivo pula o caso sem penalidade.\n"
            "Para vencer: termine os 10 casos com pelo menos "
            "6 acertos e 1 vida restante.\n"
            "Se as vidas acabarem, você perde imediatamente.",
            None,
        ),
    ]

    # Lista que armazenará as etapas preparadas.
    quadros = []

    # Percorre os textos e arquivos das etapas.
    for texto, arquivo in conteudo:

        # Inicialmente, a etapa não possui imagem.
        imagem = None

        # Verifica se existe um arquivo de imagem associado.
        if arquivo is not None:

            # Carrega a imagem mantendo sua proporção.
            imagem = carregar_imagem(
                f"assets/imagens/{arquivo}",
                (210, 140),
                manter_proporcao=True
            )

        # Divide o texto em linhas para caber no painel.
        linhas = []

        # Separa os parágrafos quando houver uma quebra de linha.
        for paragrafo in texto.split("\n"):

            # Divide cada parágrafo em linhas menores.
            linhas.extend(
                quebrar_linhas(
                    paragrafo,
                    fonte_texto,
                    painel.width - 108
                )
            )

        # Guarda o texto organizado e a imagem da etapa.
        quadros.append((linhas, imagem))

    # Retorna as informações utilizadas pelo tutorial.
    return {
        "painel": painel,
        "botao": botao,
        "fundo": fundo,
        "quadros": quadros,
        "indice": 0,
        "fonte_texto": fonte_texto,
        "fonte_controles": pygame.font.Font(None, 28),
    }

def tratar_evento_tutorial(evento, estado):
    """Controla os cliques no botão do tutorial."""

    # Ignora eventos que não sejam cliques do botão esquerdo.
    if evento.type != pygame.MOUSEBUTTONDOWN or evento.button != 1:
        return False

    # Ignora cliques fora do botão do tutorial.
    if not estado["botao"].collidepoint(evento.pos):
        return False

    # Se o jogador está na última etapa, informa
    # que o tutorial foi concluído.
    if estado["indice"] == len(estado["quadros"]) - 1:
        return True

    # Avança para a próxima etapa do tutorial.
    estado["indice"] += 1

    # Retorna False porque o tutorial ainda não terminou.
    return False


def desenhar_tutorial(tela, estado):
    """Desenha a etapa atual do tutorial na tela."""

    # Recupera os elementos guardados no estado do tutorial.
    painel = estado["painel"]
    botao = estado["botao"]
    fonte_texto = estado["fonte_texto"]
    fonte_controles = estado["fonte_controles"]

    # Obtém o número da etapa atual.
    indice = estado["indice"]

    # Calcula a quantidade total de etapas.
    total_quadros = len(estado["quadros"])

    # Recupera o texto e a imagem da etapa atual.
    linhas, imagem = estado["quadros"][indice]

    # Desenha o fundo escurecido do tutorial.
    tela.blit(estado["fundo"], (0, 0))

    # Desenha o painel principal.
    pygame.draw.rect(
        tela,
        COR_FUNDO,
        painel,
        border_radius=10
    )

    # Desenha a borda do painel.
    pygame.draw.rect(
        tela,
        (67, 98, 119),
        painel,
        width=2,
        border_radius=10
    )

    # Mostra o número da etapa atual e o total.
    desenhar_texto_centralizado(
        tela,
        f"{indice + 1} de {total_quadros}",
        fonte_controles,
        (143, 197, 226),
        (painel.centerx, painel.top + 54)
    )

    # Verifica se estamos na última etapa do tutorial.
    ultima_etapa = indice == total_quadros - 1

    # A última etapa mostra as regras de forma organizada.
    if ultima_etapa:

        # Cria fontes para o título e as regras.
        fonte_titulo = pygame.font.Font(None, 42)
        fonte_regra = pygame.font.Font(None, 31)
        fonte_detalhe = pygame.font.Font(None, 26)

        # Desenha o título da última etapa.
        desenhar_texto_centralizado(
            tela,
            "REGRAS DA INVESTIGAÇÃO",
            fonte_titulo,
            COR_TEXTO,
            (painel.centerx, painel.top + 105)
        )

        # Desenha uma linha abaixo do título.
        pygame.draw.line(
            tela,
            (67, 98, 119),
            (painel.left + 60, painel.top + 145),
            (painel.right - 60, painel.top + 145),
            2
        )

        # Define as regras do jogo.
        # Cada regra possui um título e uma explicação.
        regras = [
            (
                "10 PUBLICAÇÕES",
                "Analise todos os casos."
            ),
            (
                "3 VIDAS",
                "Cada erro faz perder uma vida."
            ),
            (
                "INCONCLUSIVO",
                "Pula o caso sem perder vida ou ganhar acerto."
            ),
            (
                "PARA VENCER",
                "Termine os 10 casos com 6 acertos e 1 vida."
            ),
            (
                "DERROTA",
                "Ficar sem vidas encerra a partida."
            )
        ]

        # Define o início e o fim da área das regras.
        inicio_y = painel.top + 195
        fim_y = botao.top - 65

        # Calcula o espaço entre as regras.
        espacamento = (
            (fim_y - inicio_y) / (len(regras) - 1)
        )

        # Percorre todas as regras.
        for numero, (titulo, descricao) in enumerate(regras):

            # Calcula a posição vertical da regra.
            y = int(inicio_y + numero * espacamento)

            # Define a cor padrão dos títulos.
            cor_titulo = (143, 197, 226)

            # Destaca a condição de vitória em verde.
            if titulo == "PARA VENCER":
                cor_titulo = (80, 200, 120)

            # Destaca a condição de derrota em vermelho.
            elif titulo == "DERROTA":
                cor_titulo = (220, 80, 80)

            # Desenha o título da regra.
            desenhar_texto_centralizado(
                tela,
                titulo,
                fonte_regra,
                cor_titulo,
                (painel.centerx, y)
            )

            # Desenha a explicação abaixo do título.
            desenhar_texto_centralizado(
                tela,
                descricao,
                fonte_detalhe,
                COR_TEXTO,
                (painel.centerx, y + 29)
            )

    # As outras etapas continuam com o visual original.
    else:

        # Define a posição central do texto.
        centro_texto = painel.centery - 26

        # Verifica se a etapa possui uma imagem.
        if imagem is not None:

            # Ajusta o texto para deixar espaço à imagem.
            centro_texto = painel.top + painel.height * 2 // 5

            # Calcula a posição central da imagem.
            centro_imagem = (
                painel.centerx,
                painel.top + painel.height * 2 // 3
            )

            # Desenha a imagem da etapa.
            tela.blit(
                imagem,
                imagem.get_rect(center=centro_imagem)
            )

        # Calcula o espaçamento entre as linhas do texto.
        espaco_linhas = fonte_texto.get_linesize() + 6

        # Calcula a posição da primeira linha.
        linha_y = (
            centro_texto
            - (len(linhas) - 1) * espaco_linhas // 2
        )

        # Percorre todas as linhas da etapa.
        # IMPORTANTE: este for fica dentro do else,
        # pois a última etapa usa outro formato.
        for linha in linhas:

            # Desenha a linha centralizada.
            desenhar_texto_centralizado(
                tela,
                linha,
                fonte_texto,
                COR_TEXTO,
                (painel.centerx, linha_y)
            )

            # Avança para a próxima linha.
            linha_y += espaco_linhas

    # Define o texto do botão.
    # Na última etapa, mostra "Começar".
    # Nas anteriores, mostra "Avançar".
    rotulo = "Começar" if ultima_etapa else "Avançar"

    # Desenha o botão do tutorial.
    pygame.draw.rect(
        tela,
        COR_BOTAO_JOGAR,
        botao,
        border_radius=6
    )

    # Desenha o texto centralizado dentro do botão.
    desenhar_texto_centralizado(
        tela,
        rotulo,
        fonte_controles,
        COR_TEXTO,
        botao.center
    )

def desenhar_pistas(tela, area_monitor, caso, fonte):
    """Exibe as informações e pistas do caso atual."""

    # Cria um painel um pouco menor que a área do monitor.
    painel = area_monitor.inflate(-34, -34)

    # Desenha o fundo do painel de pistas.
    pygame.draw.rect(tela, COR_FUNDO, painel, border_radius=6)

    # Desenha o título do painel.
    desenhar_texto_centralizado(
        tela, "Pistas da publicação", fonte, COR_TEXTO,
        (painel.centerx, painel.top + 36)
    )

    # Monta as primeiras linhas com os dados da publicação.
    linhas = [
        f"Fonte: {caso['fonte']}",
        f"Autoria: {caso['autoria']}",
        f"Data: {caso['data']}"
    ]

    # Adiciona uma linha vazia para separar as informações.
    linhas.append("")

    # Divide a pista em linhas e acrescenta à lista.
    linhas.extend(quebrar_linhas(caso["pista"], fonte, painel.width - 36))

    # Define a posição vertical da primeira linha.
    linha_y = painel.top + 80

    # Percorre todas as linhas de informação.
    for linha in linhas:

        # Desenha a linha centralizada no painel.
        desenhar_texto_centralizado(
            tela, linha, fonte, COR_TEXTO, (painel.centerx, linha_y)
        )

        # Atualiza a posição para a próxima linha.
        linha_y += fonte.get_linesize() + 5

    # Mostra a instrução para fechar o painel de pistas.
    desenhar_texto_centralizado(
        tela, "Clique na pasta para voltar", fonte, (143, 197, 226),
        (painel.centerx, painel.bottom - 30)
    )


def registrar_escolha(estado, resposta):
    """Registra a classificação escolhida pelo jogador."""

    # Recupera o caso que está sendo analisado.
    caso_atual = estado["caso_atual"]

    # Obtém o identificador desse caso.
    id_caso = caso_atual["id"]

    # Recupera o dicionário das escolhas da partida.
    escolhas = estado["escolhas"]

    # Guarda a resposta associada ao identificador do caso.
    escolhas[id_caso] = resposta


def classificacao_valida(resultado, classificacoes):
    """Verifica se o resultado corresponde a uma classificação."""

    # Retorna True se o resultado estiver no dicionário
    # de classificações disponíveis.
    return resultado in classificacoes

def verificar_resposta(resposta, classificacao_correta):
    """Verifica se a classificação escolhida está correta."""

    # Compara a resposta do jogador com a classificação
    # correta do caso, incluindo INCONCLUSIVO.
    if resposta == classificacao_correta:

        # Retorna ACERTO quando as classificações são iguais.
        return "ACERTO"

    # Retorna ERRO quando as classificações são diferentes.
    return "ERRO"


def avancar_caso(estado):
    """Avança para o próximo caso ou encerra a partida."""

    # Verifica se o jogador ficou sem vidas.
    if estado["vidas"] == 0:

        # Marca que a partida terminou.
        estado["fim_de_jogo"] = True

        # Encerra a função.
        return

    # Calcula o índice do próximo caso.
    proximo_indice = estado["indice_caso"] + 1

    # Recupera a lista de casos da partida.
    casos = estado["casos"]

    # Verifica se ainda existe um próximo caso.
    if proximo_indice < len(casos):

        # Recupera os dados do próximo caso.
        proximo_caso = casos[proximo_indice]

        # Recupera a área do monitor.
        area_monitor = estado["cenario"]["area_monitor"]

        # Inicialmente, o caso não possui imagem carregada.
        imagem = None

        # Verifica se o caso possui uma imagem cadastrada.
        if "imagem" in proximo_caso:

            # Carrega a imagem somente quando ela existe.
            imagem = carregar_imagem(
                proximo_caso["imagem"],
                area_monitor.size,
                manter_proporcao=True
            )

        # Atualiza o caso atual.
        estado["caso_atual"] = proximo_caso

        # Atualiza a imagem do monitor.
        # Se não existir imagem, o valor será None.
        estado["imagem"] = imagem

    else:
        # Encerra a partida quando não houver mais casos.
        estado["fim_de_jogo"] = True

    # Atualiza o índice do caso.
    estado["indice_caso"] = proximo_indice


def resumir_partida(estado):
    """Conta acertos, erros e casos pulados pelo jogador."""

    # Cria os contadores de cada resultado.
    resumo = {
        "ACERTO": 0,
        "ERRO": 0,
        "INCONCLUSIVO": 0,
    }

    # Recupera as escolhas registradas.
    escolhas = estado["escolhas"]

    # Percorre todos os casos da partida.
    for caso in estado["casos"]:

        # Obtém o identificador do caso.
        id_caso = caso["id"]

        # Ignora os casos que ainda não foram respondidos.
        if id_caso not in escolhas:
            continue

        # Recupera a resposta escolhida pelo jogador.
        resposta = escolhas[id_caso]

        # Verifica se o jogador pulou o caso.
        if resposta == "INCONCLUSIVO":

            # Registra o caso como inconclusivo,
            # sem contabilizar acerto ou erro.
            resumo["INCONCLUSIVO"] += 1

            # Passa para o próximo caso.
            continue

        # Recupera a classificação correta.
        classificacao_correta = caso["classificacao"]

        # Verifica se a resposta está correta.
        avaliacao = verificar_resposta(
            resposta,
            classificacao_correta
        )

        # Atualiza o contador correspondente.
        resumo[avaliacao] += 1

    # Retorna o resumo da partida.
    return resumo
