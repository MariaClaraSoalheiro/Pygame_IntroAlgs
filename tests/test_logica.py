
from src.funcoes import (
    classificacao_valida,
    registrar_escolha,
    resumir_partida,
    verificar_derrota,
    verificar_resposta,
    verificar_vitoria,
)

from src.dados import (
    carregar_casos,
    carregar_recorde,
    salvar_recorde,
)

# Testes de Vitória e Derrota

def test_verificar_vitoria_com_condicoes_minimas():
    """Deve vencer com 6 acertos, 1 vida e 10 casos concluídos."""
    assert verificar_vitoria(
        acertos=6, vidas=1, total_casos=10
    ) is True


def test_verificar_vitoria_com_desempenho_maximo():
    """Deve vencer com 10 acertos e 3 vidas."""
    assert verificar_vitoria(
        acertos=10, vidas=3, total_casos=10
    ) is True


def test_nao_vence_antes_de_terminar_os_10_casos():
    """Não deve vencer antes de concluir os 10 casos."""
    assert verificar_vitoria(
        acertos=6, vidas=3, total_casos=6
    ) is False


def test_nao_vence_sem_vidas():
    """Não deve vencer quando não restarem vidas."""
    assert verificar_vitoria(
        acertos=6, vidas=0, total_casos=10
    ) is False


def test_nao_vence_com_menos_de_seis_acertos():
    """Não deve vencer com menos de 6 acertos."""
    assert verificar_vitoria(
        acertos=5, vidas=2, total_casos=10
    ) is False


def test_verificar_derrota_por_zero_vidas():
    """Deve perder imediatamente ao ficar sem vidas."""
    assert verificar_derrota(
        acertos=4, vidas=0, total_casos=5
    ) is True


def test_verificar_derrota_ao_final_com_menos_de_seis_acertos():
    """Deve perder ao concluir os 10 casos com menos de 6 acertos."""
    assert verificar_derrota(
        acertos=5, vidas=2, total_casos=10
    ) is True


def test_nao_perde_durante_partida_com_vidas_restantes():
    """Não deve perder enquanto houver casos e vidas."""
    assert verificar_derrota(
        acertos=2, vidas=1, total_casos=4
    ) is False


def test_nao_perde_ao_cumprir_condicoes_de_vitoria():
    """Não deve perder ao concluir os casos com 6 acertos e 1 vida."""
    assert verificar_derrota(
        acertos=6, vidas=1, total_casos=10
    ) is False


# Testes de Classificação e Respostas

def test_classificacao_valida():
    """Deve aceitar apenas os identificadores das classificações."""
    classificacoes = {
        "HUMAN": "HUMANO",
        "AI_GENERATED": "GERADO POR IA",
        "INCONCLUSIVE": "INCONCLUSIVO",
    }

    assert classificacao_valida(
        "HUMAN", classificacoes
    ) is True

    assert classificacao_valida(
        "AI_GENERATED", classificacoes
    ) is True

    assert classificacao_valida(
        "INCONCLUSIVE", classificacoes
    ) is True

    assert classificacao_valida(
        "CONSULTAR_PISTAS", classificacoes
    ) is False

    assert classificacao_valida(
        None, classificacoes
    ) is False


def test_verificar_resposta_acerto():
    """Deve retornar ACERTO para classificações corretas."""
    assert verificar_resposta(
        "HUMANO", "HUMANO"
    ) == "ACERTO"

    assert verificar_resposta(
        "GERADO POR IA", "GERADO POR IA"
    ) == "ACERTO"


def test_verificar_resposta_erro():
    """Deve retornar ERRO para classificações incorretas."""
    assert verificar_resposta(
        "HUMANO", "GERADO POR IA"
    ) == "ERRO"

    assert verificar_resposta(
        "GERADO POR IA", "HUMANO"
    ) == "ERRO"


# Testes de Estado e Resumo da Partida

def test_registrar_escolha():
    """Deve registrar a resposta associada ao ID do caso."""
    estado = {
        "caso_atual": {"id": 3},
        "escolhas": {},
    }

    registrar_escolha(estado, "HUMANO")

    assert estado["escolhas"][3] == "HUMANO"


def test_registrar_escolha_inconclusiva():
    """Deve registrar quando o jogador pula um caso."""
    estado = {
        "caso_atual": {"id": 4},
        "escolhas": {},
    }

    registrar_escolha(estado, "INCONCLUSIVO")

    assert estado["escolhas"][4] == "INCONCLUSIVO"


def test_resumir_partida():
    """Deve contabilizar corretamente acertos e erros."""
    estado = {
        "casos": [
            {"id": 1, "classificacao": "HUMANO"},
            {"id": 2, "classificacao": "GERADO POR IA"},
            {"id": 3, "classificacao": "HUMANO"},
        ],
        "escolhas": {
            1: "HUMANO",  # ACERTO
            2: "HUMANO",  # ERRO
        },
    }

    resumo = resumir_partida(estado)

    assert resumo["ACERTO"] == 1
    assert resumo["ERRO"] == 1
    assert resumo["INCONCLUSIVO"] == 0


def test_resumir_partida_com_inconclusivo():
    """Deve contar casos pulados separadamente dos erros."""
    estado = {
        "casos": [
            {"id": 1, "classificacao": "HUMANO"},
            {"id": 2, "classificacao": "GERADO POR IA"},
            {"id": 3, "classificacao": "HUMANO"},
        ],
        "escolhas": {
            1: "HUMANO",         # ACERTO
            2: "INCONCLUSIVO",   # CASO PULADO
            3: "GERADO POR IA",  # ERRO
        },
    }

    resumo = resumir_partida(estado)

    assert resumo["ACERTO"] == 1
    assert resumo["ERRO"] == 1
    assert resumo["INCONCLUSIVO"] == 1


def test_resumir_partida_sem_escolhas():
    """Deve retornar zero quando nenhum caso foi respondido."""
    estado = {
        "casos": [
            {"id": 1, "classificacao": "HUMANO"},
        ],
        "escolhas": {},
    }

    resumo = resumir_partida(estado)

    assert resumo["ACERTO"] == 0
    assert resumo["ERRO"] == 0
    assert resumo["INCONCLUSIVO"] == 0


# Testes de Dados e Recorde

def test_carregar_casos_estrutura():
    """Deve carregar 10 casos com as informações obrigatórias."""
    casos = carregar_casos()

    assert len(casos) == 10

    chaves_obrigatorias = {
        "id",
        "publicacao",
        "fonte",
        "autoria",
        "data",
        "pista",
        "classificacao",
    }

    for caso in casos:
        assert chaves_obrigatorias.issubset(caso.keys())


def test_carregar_casos_classificacoes():
    """Todos os casos devem ter classificação HUMANO ou GERADO POR IA."""
    casos = carregar_casos()

    for caso in casos:
        assert caso["classificacao"] in (
            "HUMANO",
            "GERADO POR IA",
        )


def test_salvar_e_carregar_recorde(tmp_path):
    """Deve verificar a leitura e gravação de recordes em arquivo."""
    arquivo_teste = tmp_path / "recorde_teste.txt"

    assert carregar_recorde(arquivo_teste) == 0

    salvar_recorde(arquivo_teste, 80)

    assert carregar_recorde(arquivo_teste) == 80
