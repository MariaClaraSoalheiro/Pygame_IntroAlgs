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
    """Retorna os 10 casos fictícios de investigação do jogo."""

    casos = [

        # CASO 1 - TRABALHO ACADÊMICO
        {
            "id": 1,
            "publicacao": (
                "Depois de três dias pesquisando, finalmente terminei "
                "meu trabalho sobre os impactos da IA na educação!"
            ),
            "fonte": "Rede acadêmica fictícia",
            "autoria": "Estudante universitário",
            "data": "18/11/2026",
            "pista": (
                "O histórico mostra alterações feitas em diferentes dias, "
                "incluindo correções de argumentos e comentários do professor. "
                "Há também rascunhos manuscritos com ideias presentes "
                "na versão final."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 2 - PUBLICIDADE DE RESORT
        {
            "id": 2,
            "publicacao": (
                "Imagine passar as férias em um resort suspenso "
                "entre montanhas, com piscinas de borda infinita!"
            ),
            "fonte": "Agência de turismo fictícia",
            "autoria": "Equipe de publicidade",
            "data": "20/11/2026",
            "pista": (
                "A imagem apresenta reflexos incompatíveis com a posição "
                "do sol e detalhes diferentes em estruturas repetidas. "
                "A agência não possui fotografias do local, apenas "
                "arquivos digitais utilizados na campanha."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 3 - FESTIVAL CULTURAL
        {
            "id": 3,
            "publicacao": (
                "Uma noite inesquecível! Confira alguns registros "
                "do festival cultural realizado ontem."
            ),
            "fonte": "Página cultural fictícia",
            "autoria": "Fotógrafo do evento",
            "data": "21/11/2026",
            "pista": (
                "As cores intensas levantaram suspeitas de manipulação. "
                "Entretanto, o fotógrafo apresentou uma sequência "
                "de fotos do mesmo momento, com diferentes ângulos, "
                "além do arquivo original da câmera."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 4 - NOTÍCIA AUTOMATIZADA
        {
            "id": 4,
            "publicacao": (
                "Biblioteca comunitária registra aumento de visitantes "
                "após reforma e ampliação do espaço de leitura."
            ),
            "fonte": "Portal de notícias fictício",
            "autoria": "Redação do portal",
            "data": "22/11/2026",
            "pista": (
                "A notícia apresenta dados corretos, mas utiliza "
                "expressões muito semelhantes às de outras matérias "
                "publicadas pelo portal. O histórico mostra que um "
                "sistema automatizado preparou o rascunho inicial, "
                "posteriormente revisado por um editor."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 5 - DISCURSO ESTUDANTIL
        {
            "id": 5,
            "publicacao": (
                "Precisamos transformar nossa escola em um lugar "
                "onde todas as vozes sejam ouvidas e respeitadas!"
            ),
            "fonte": "Perfil estudantil fictício",
            "autoria": "Representante estudantil",
            "data": "23/11/2026",
            "pista": (
                "O discurso contém frases genéricas e repetições "
                "de ideias. No histórico da publicação, há um "
                "registro de solicitação para gerar um discurso "
                "motivacional, seguido de pequenas edições."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 6 - ILUSTRAÇÃO DE FANTASIA
        {
            "id": 6,
            "publicacao": (
                "Finalmente posso revelar a capa do meu primeiro "
                "livro de fantasia! Foram meses trabalhando nela."
            ),
            "fonte": "Portfólio artístico fictício",
            "autoria": "Ilustradora independente",
            "data": "24/11/2026",
            "pista": (
                "A ilustração apresenta elementos que lembram imagens "
                "geradas por IA. Porém, o portfólio inclui esboços "
                "iniciais, estudos de composição e gravações "
                "do processo de pintura digital."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 7 - AVALIAÇÃO DE FONE
        {
            "id": 7,
            "publicacao": (
                "Esse fone superou minhas expectativas! O áudio "
                "é incrível, a bateria dura muito e o conforto "
                "é excelente. Recomendo!"
            ),
            "fonte": "Loja virtual fictícia",
            "autoria": "Cliente verificado",
            "data": "25/11/2026",
            "pista": (
                "O perfil realmente realizou uma compra. Porém, "
                "a avaliação foi publicada poucos segundos após "
                "a entrega e possui uma estrutura quase idêntica "
                "à de dezenas de comentários sobre produtos diferentes. "
                "O registro da plataforma indica geração automática."
            ),
            "classificacao": "GERADO POR IA"
        },

        # CASO 8 - FENÔMENO NATURAL
        {
            "id": 8,
            "publicacao": (
                "Nunca tinha visto algo assim! O céu ficou iluminado "
                "por alguns minutos durante a noite nas montanhas."
            ),
            "fonte": "Comunidade de fotografia fictícia",
            "autoria": "Fotógrafo amador",
            "data": "26/11/2026",
            "pista": (
                "A imagem parece surreal, com cores muito intensas. "
                "Entretanto, outros moradores registraram o mesmo "
                "fenômeno em horários próximos. O autor apresentou "
                "o arquivo original e fotografias anteriores "
                "e posteriores ao acontecimento."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 9 - CARTA DE APRESENTAÇÃO
        {
            "id": 9,
            "publicacao": (
                "Tenho interesse na vaga de estágio e acredito "
                "que minhas experiências acadêmicas podem "
                "contribuir para a equipe."
            ),
            "fonte": "Plataforma profissional fictícia",
            "autoria": "Candidato identificado",
            "data": "27/11/2026",
            "pista": (
                "A carta utiliza linguagem formal e frases comuns "
                "em textos gerados automaticamente. Porém, "
                "o histórico contém versões anteriores com "
                "anotações pessoais, mudanças de estrutura "
                "e comentários feitos pelo próprio candidato."
            ),
            "classificacao": "HUMANO"
        },

        # CASO 10 - RECEITA CULINÁRIA
        {
            "id": 10,
            "publicacao": (
                "Sobremesa rápida para o fim de semana: "
                "uma receita cremosa usando apenas quatro ingredientes!"
            ),
            "fonte": "Blog culinário fictício",
            "autoria": "Equipe editorial",
            "data": "28/11/2026",
            "pista": (
                "A receita parece possível, mas algumas medidas "
                "e tempos de preparo são inconsistentes. "
                "O histórico editorial mostra que o texto "
                "foi produzido a partir de uma solicitação "
                "automática e depois recebeu pequenas correções."
            ),
            "classificacao": "GERADO POR IA"
        }

    ]

    return casos
