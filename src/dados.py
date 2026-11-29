def salvar_recorde(caminho_arquivo, pontuacao):
    """Salva a pontuação recorde em arquivo texto."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))


def carregar_recorde(caminho_arquivo):
    """Carrega o recorde salvo; retorna 0 se não existir valor válido."""
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if conteudo == "":
                return 0

            return int(conteudo)

    except FileNotFoundError:
        return 0


def carregar_casos():
    """Retorna os 10 casos de investigação do jogo."""

    casos = [
        # CASO 1 - TRABALHO ACADÊMICO
        {
            "id": 1,
            "publicacao": "Terminei meu trabalho sobre inteligência artificial após três dias de pesquisa!",
            "fonte": "Plataforma acadêmica fictícia",
            "autoria": "Estudante universitário",
            "data": "18/11/2026",
            "pista": (
                "O documento possui várias versões anteriores e referências "
                "organizadas. Entretanto, não existem registros verificáveis "
                "de como o texto foi produzido."
            ),
            "classificacao": "INCONCLUSIVO"
        },

        # CASO 2 - CAMPANHA PUBLICITÁRIA
        {
            "id": 2,
            "publicacao": "Conheça nosso novo resort nas montanhas com piscinas suspensas!",
            "fonte": "Agência de publicidade fictícia",
            "autoria": "Equipe de marketing",
            "data": "20/11/2026",
            "pista": (
                "A agência utiliza fotografias reais e projetos digitais. "
                "O registro de produção deste anúncio indica que a imagem "
                "foi criada por um sistema generativo."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 3 - FOTOGRAFIA DE FESTIVAL
        {
            "id": 3,
            "publicacao": "Registro de uma apresentação musical no festival cultural da cidade.",
            "fonte": "Arquivo fotográfico fictício",
            "autoria": "Fotógrafo do evento",
            "data": "21/11/2026",
            "pista": (
                "A iluminação parece artificial e as cores foram intensificadas. "
                "O acervo contém o arquivo fotográfico original e outras "
                "imagens da mesma sequência."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 4 - NOTÍCIA AUTOMATIZADA
        {
            "id": 4,
            "publicacao": "Biblioteca comunitária registra aumento de visitantes após reforma.",
            "fonte": "Portal de notícias fictício",
            "autoria": "Redação do portal",
            "data": "22/11/2026",
            "pista": (
                "Os dados foram verificados por um editor humano. "
                "Entretanto, o histórico editorial registra que "
                "a primeira versão do texto foi produzida por IA."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 5 - DISCURSO VIRAL
        {
            "id": 5,
            "publicacao": "Discurso de representante estudantil viraliza nas redes sociais.",
            "fonte": "Perfil universitário fictício",
            "autoria": "Não confirmada",
            "data": "23/11/2026",
            "pista": (
                "O texto aparece em diferentes perfis com pequenas alterações. "
                "Um detector automático apontou possível uso de IA, "
                "mas não há registro original verificável."
            ),
            "classificacao": "INCONCLUSIVO"
        },

        # CASO 6 - ILUSTRAÇÃO DE LIVRO
        {
            "id": 6,
            "publicacao": "Divulgando a capa ilustrada do meu primeiro livro de fantasia.",
            "fonte": "Portfólio artístico fictício",
            "autoria": "Ilustradora independente",
            "data": "24/11/2026",
            "pista": (
                "O desenho apresenta características semelhantes às de "
                "imagens generativas. Porém, o portfólio contém esboços, "
                "camadas de edição e registros sucessivos do processo manual."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 7 - AVALIAÇÃO DE PRODUTO
        {
            "id": 7,
            "publicacao": "Comprei esse fone e fiquei impressionado com a qualidade do som!",
            "fonte": "Loja virtual fictícia",
            "autoria": "Cliente verificado",
            "data": "25/11/2026",
            "pista": (
                "O perfil possui um histórico de compras. Entretanto, "
                "o registro interno da plataforma informa que esta avaliação "
                "foi produzida automaticamente por um sistema de IA."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 8 - FENÔMENO NATURAL
        {
            "id": 8,
            "publicacao": "Um fenômeno luminoso raro apareceu sobre as montanhas ontem à noite!",
            "fonte": "Rede social fictícia",
            "autoria": "Perfil de fotografia",
            "data": "26/11/2026",
            "pista": (
                "Existem relatos de fenômenos semelhantes na região. "
                "A imagem foi republicada várias vezes, perdeu seus "
                "metadados originais e não possui fonte verificável."
            ),
            "classificacao": "INCONCLUSIVO"
        },

        # CASO 9 - CARTA DE APRESENTAÇÃO
        {
            "id": 9,
            "publicacao": "Gostaria de apresentar minha candidatura para a vaga de estágio.",
            "fonte": "Plataforma profissional fictícia",
            "autoria": "Candidato identificado",
            "data": "27/11/2026",
            "pista": (
                "O texto é formal e muito bem estruturado. "
                "O histórico do documento contém anotações pessoais, "
                "revisões sucessivas e registros verificáveis "
                "de escrita realizados pelo candidato."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 10 - RECEITA AUTOMATIZADA
        {
            "id": 10,
            "publicacao": "Aprenda a preparar uma sobremesa simples com apenas quatro ingredientes!",
            "fonte": "Blog culinário fictício",
            "autoria": "Equipe editorial",
            "data": "28/11/2026",
            "pista": (
                "A receita apresenta ingredientes comuns e instruções "
                "plausíveis. O histórico editorial registra que o texto "
                "foi criado por um sistema generativo e publicado "
                "após revisão humana."
            ),
            "classificacao": "GERADO POR IA"
        }
    ]

    return casos
