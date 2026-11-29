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
    """Retorna os casos que serão analisados pelo jogador."""

    casos = [
        {
            "id": 1,
            "publicacao": "Terminei meu trabalho sobre inteligência artificial depois de três dias de pesquisa!",
            "fonte": "Documento acadêmico",
            "autoria": "Estudante universitário",
            "data": "Não informada",
            "pista": "O histórico apresenta várias versões do documento. O texto possui referências bibliográficas e uma estrutura organizada. Não existem registros verificáveis sobre o processo de produção.",
            "classificacao": "INCONCLUSIVO"
        },
        {
            "id": 2,
            "publicacao": "Conheça o novo resort nas montanhas, com paisagens incríveis e piscinas suspensas!",
            "fonte": "Agência de publicidade",
            "autoria": "Equipe de criação",
            "data": "Não informada",
            "pista": "As imagens apresentam aparência fotográfica. O portfólio da agência contém fotografias reais e projetos digitais. Os arquivos de produção registram o uso de um gerador de imagens por IA.",
            "classificacao": "GERADO POR IA"
        },
        {
            "id": 3,
            "publicacao": "Registro da apresentação de uma banda no festival cultural da cidade.",
            "fonte": "Acervo do festival",
            "autoria": "Fotógrafo do evento",
            "data": "Não informada",
            "pista": "A fotografia apresenta ajustes de contraste e saturação. O acervo original contém outros registros da mesma apresentação, feitos em momentos próximos.",
            "classificacao": "HUMANO"
        },
        {
            "id": 4,
            "publicacao": "Nova biblioteca comunitária registra aumento de visitantes após reforma.",
            "fonte": "Portal de notícias",
            "autoria": "Redação do portal",
            "data": "Não informada",
            "pista": "Os dados apresentados correspondem a registros oficiais. A publicação passou pela revisão de um editor humano. O histórico editorial informa que a primeira versão do texto foi gerada por um sistema de IA.",
            "classificacao": "GERADO POR IA"
        },
        {
            "id": 5,
            "publicacao": "Discurso emocionante de um representante estudantil viraliza nas redes sociais.",
            "fonte": "Redes sociais",
            "autoria": "Perfil de notícias universitárias",
            "data": "Não informada",
            "pista": "O texto circula em diferentes perfis com pequenas alterações. Uma ferramenta automática apontou alta probabilidade de geração por IA. Não foi localizado um arquivo original ou registro verificável de autoria.",
            "classificacao": "INCONCLUSIVO"
        },
        {
            "id": 6,
            "publicacao": "Experiência incrível! O atendimento foi excelente e os pratos estavam deliciosos. Com certeza voltarei!",
            "fonte": "Plataforma de avaliações",
            "autoria": "Cliente identificado pelo perfil",
            "data": "Não informada",
            "pista": "O perfil possui avaliações de diferentes estabelecimentos. O texto apresenta expressões semelhantes às encontradas em outras avaliações. Não existem registros sobre a ferramenta utilizada para produzir o comentário.",
            "classificacao": "INCONCLUSIVO"
        },
        {
            "id": 7,
            "publicacao": "Conheça o projeto sustentável que promete transformar o centro da cidade.",
            "fonte": "Portfólio de arquitetura",
            "autoria": "Escritório de arquitetura",
            "data": "Não informada",
            "pista": "O projeto apresenta imagens realistas. O escritório utiliza softwares de modelagem e renderização 3D. Os arquivos de produção registram que uma ferramenta de IA gerou as imagens conceituais.",
            "classificacao": "GERADO POR IA"
        },
        {
            "id": 8,
            "publicacao": "Representação das camadas internas de uma célula vegetal para fins educacionais.",
            "fonte": "Material didático universitário",
            "autoria": "Equipe de pesquisa",
            "data": "Não informada",
            "pista": "A ilustração apresenta estruturas identificadas com legendas. O material possui referências bibliográficas. O arquivo original registra a criação em um programa de desenho digital, mas não informa a origem de todos os elementos utilizados.",
            "classificacao": "INCONCLUSIVO"
        },
        {
            "id": 9,
            "publicacao": "Estamos procurando novos talentos para integrar nossa equipe de desenvolvimento!",
            "fonte": "Página oficial de uma empresa",
            "autoria": "Departamento de Recursos Humanos",
            "data": "Não informada",
            "pista": "A publicação apresenta linguagem formal e estrutura organizada. O histórico registra uma primeira versão criada por um sistema de IA. A versão publicada contém alterações da equipe de comunicação.",
            "classificacao": "GERADO POR IA"
        },
        {
            "id": 10,
            "publicacao": "Uma manhã inesquecível durante minha viagem pelo litoral.",
            "fonte": "Perfil pessoal em rede social",
            "autoria": "Viajante",
            "data": "Não informada",
            "pista": "A fotografia apresenta características de captura por câmera digital. O arquivo possui informações de data, horário e dispositivo. O registro original está disponível em um álbum pessoal com outras fotografias da mesma viagem.",
            "classificacao": "HUMANO"
        }

    ]

    return casos
