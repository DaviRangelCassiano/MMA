# =========================================================
# COMBATE 4.0
# PARTE 1
# DEFINIÇÕES DO MUNDO
# =========================================================

from collections import Counter
import random
import time

# =========================================================
# CONFIGURAÇÕES GERAIS
# =========================================================

TOTAL_RODADAS = 30
TEMPO_ENTRE_RODADAS = 10
MIN_OBSERVACOES = 5
LIMIAR_TENDENCIA = 0.50

# =========================================================
# DISTÂNCIAS
# =========================================================

DISTANCIAS = [
    "curta",
    "media",
    "longa"
]

CURTA = 0
MEDIA = 1
LONGA = 2

# =========================================================
# SAGITALIDADE
# =========================================================

SAGITALIDADES = [
    "destro",
    "canhoto"
]

def inverter_sagitalidade(s):
    if s == "destro":
        return "canhoto"
    return "destro"

def eh_isosagitalidade(x, y):
    return (
        x["sagitalidade"]
        ==
        y["sagitalidade"]
    )

def eh_alosagitalidade(x, y):
    return not eh_isosagitalidade(x, y)

# =========================================================
# LATERALIDADE
# =========================================================

LATERALIDADES = [
    "dianteiro",
    "traseiro"
]

# =========================================================
# INTENSIDADE
# =========================================================

INTENSIDADES = [
    "marcador",
    "danador"
]

# =========================================================
# NÍVEIS
# =========================================================

NIVEIS = [
    "baixo",
    "medio",
    "alto"
]

# =========================================================
# CATEGORIAS
# =========================================================

SOCOS = [
    "icto",
    "loxo",
    "surso"
]

CHUTES = [
    "longue",
    "vipo"
]

# =========================================================
# ATAQUES
# =========================================================

ATAQUES = {
    "icto": {
        "categoria": "soco",
        "distancias": [
            "media",
            "longa"
        ],
        "niveis": [
            "medio",
            "alto"
        ]
    },
    "loxo": {
        "categoria": "soco",
        "distancias": [
            "curta",
            "media"
        ],
        "niveis": [
            "medio",
            "alto"
        ]
    },
    "surso": {
        "categoria": "soco",
        "distancias": [
            "curta"
        ],
        "niveis": [
            "medio",
            "alto"
        ]
    },
    "longue": {
        "categoria": "chute",
        "distancias": [
            "media",
            "longa"
        ],
        "niveis": [
            "alto"
        ]
    },
    "vipo": {
        "categoria": "chute",
        "distancias": [
            "media",
            "longa"
        ],
        "niveis": [
            "baixo",
            "medio",
            "alto"
        ]
    }
}

# =========================================================
# DEFESAS
# =========================================================

DEFESAS = {
    "slip": {
        "tipo": "esquiva",
        "defende": [
            ("icto", None)
        ],
        "perde_para": [
            ("vipo", None)
        ]
    },
    "duck": {
        "tipo": "esquiva",
        "defende": [
            ("loxo", None)
        ],
        "perde_para": [
            ("surso", None)
        ]
    },
    "leg_roll": {
        "tipo": "esquiva",
        "defende": [
            ("vipo", "baixo")
        ],
        "perde_para": "qualquer_outro"
    },
    "septo": {
        "tipo": "bloqueio",
        "defende": [
            ("icto", "alto"),
            ("longue", "alto")
        ],
        "perde_para": "qualquer_outro"
    },
    "Z": {
        "tipo": "bloqueio",
        "defende": [
            ("icto", "alto"),
            ("loxo", "alto"),
            ("surso", "alto"),
            ("longue", "alto"),
            ("vipo", "alto")
        ],
        "perde_para": "qualquer_outro"
    },
    "P": {
        "tipo": "bloqueio",
        "defende": [
            ("vipo", "medio"),
            ("vipo", "baixo")
        ],
        "perde_para": "qualquer_outro"
    }
}

# =========================================================
# VOLVEIOS
# =========================================================

VOLVEIOS = [
    "estatico",
    "invasao",
    "evasao",
    "gazelle",
    "switch",
    "pivo"
]

# =========================================================
# BASES
# =========================================================

BASES = [
    "boxe",
    "tkd"
]

# =========================================================
# COMBATE
# =========================================================

COMBATE = {
    "rodada": 0,
    "distancia": MEDIA
}

# =========================================================
# LUTADOR
# =========================================================

def criar_lutador(nome):
    return {
        "nome": nome,
        "pontos": 0,
        "sagitalidade": random.choice(
            SAGITALIDADES
        ),
        "base": random.choice(
            BASES
        ),
        # memória de aprendizagem
        "contagem_ataques": Counter(),
        "contagem_defesas": Counter(),
        "contagem_volveios": Counter()
    }

# =========================================================
# INSTÂNCIAS
# =========================================================

X = criar_lutador("X")
Y = criar_lutador("Y")

# =========================================================
# COMBATE 4.0
# PARTE 2.1
# APRENDIZAGEM AVANÇADA + IA ESTRATÉGICA
# =========================================================

# Esta parte complementa a Parte 2.
# Substitui algumas funções e adiciona novas capacidades:
#
# - aprendizagem de aberturas
# - aprendizagem de sequências
# - preferência por esquivas
# - intensidade inteligente
# - exploração de vulnerabilidades
# - memória estatística ampliada

# =========================================================
# MEMÓRIA ESTENDIDA
# =========================================================

def inicializar_memoria_avancada(lutador):
    if "contagem_aberturas" not in lutador:
        lutador["contagem_aberturas"] = Counter()
    if "contagem_sequencias" not in lutador:
        lutador["contagem_sequencias"] = Counter()
    return lutador

# =========================================================
# TENDÊNCIA GENÉRICA
# =========================================================

def detectar_tendencia(contador):
    total = sum(contador.values())
    if total < MIN_OBSERVACOES:
        return None
    item, freq = max(
        contador.items(),
        key=lambda x: x[1]
    )
    if freq / total > LIMIAR_TENDENCIA:
        return item
    return None

# =========================================================
# OBSERVAÇÃO AVANÇADA
# =========================================================

def registrar_observacao_avancada(
    x,
    decisao_y
):
    # --------------------
    # ataque
    # --------------------
    if decisao_y["tipo"] == "ataque":
        primeiro = (
            decisao_y["sequencia"][0]
            ["golpe"]
        )
        x["contagem_aberturas"][
            primeiro
        ] += 1
        x["contagem_ataques"][
            primeiro
        ] += 1
        assinatura = tuple(
            golpe["golpe"]
            for golpe in
            decisao_y["sequencia"]
        )
        x["contagem_sequencias"][
            assinatura
        ] += 1
    # --------------------
    # defesa
    # --------------------
    else:
        x["contagem_defesas"][
            decisao_y["defesa"]
        ] += 1
    # --------------------
    # volveio
    # --------------------
    x["contagem_volveios"][
        decisao_y["volveio"]
    ] += 1

# =========================================================
# TENDÊNCIAS
# =========================================================

def tendencia_abertura(x):
    return detectar_tendencia(
        x["contagem_aberturas"]
    )

def tendencia_sequencia(x):
    return detectar_tendencia(
        x["contagem_sequencias"]
    )

def tendencia_defesa(x):
    return detectar_tendencia(
        x["contagem_defesas"]
    )

def tendencia_ataque(x):
    return detectar_tendencia(
        x["contagem_ataques"]
    )

def tendencia_volveio(x):
    return detectar_tendencia(
        x["contagem_volveios"]
    )

# =========================================================
# CONTRA-GOLPES
# =========================================================

def golpe_contra_defesa(defesa):
    mapa = {
        "duck":
            "surso",
        "slip":
            "vipo",
        "leg_roll":
            "icto",
        "septo":
            "vipo",
        "Z":
            "vipo",
        "P":
            "longue"
    }
    return mapa.get(
        defesa,
        None
    )

# =========================================================
# MELHOR DEFESA
# =========================================================

def melhor_defesa(golpe):
    candidatas = []
    for nome, dados in DEFESAS.items():
        for g, nivel in dados["defende"]:
            if g != golpe:
                continue
            prioridade = (
                2
                if dados["tipo"] == "esquiva"
                else 1
            )
            candidatas.append(
                (
                    prioridade,
                    nome
                )
            )
    if not candidatas:
        return random.choice(
            list(
                DEFESAS.keys()
            )
        )
    candidatas.sort(
        reverse=True
    )
    return candidatas[0][1]

# =========================================================
# INTENSIDADE INTELIGENTE
# =========================================================

def intensidade_inteligente(
    golpe,
    defesa_prevista
):
    # sem previsão
    if defesa_prevista is None:
        return random.choice(
            INTENSIDADES
        )
    vulneravel = (
        golpe_contra_defesa(
            defesa_prevista
        )
        ==
        golpe
    )
    if vulneravel:
        return "danador"
    return "marcador"

# =========================================================
# GOLPE VÁLIDO
# =========================================================

def golpe_valido(distancia):
    distancia_nome = (
        DISTANCIAS[
            distancia
        ]
    )
    validos = []
    for nome, dados in ATAQUES.items():
        if (
            distancia_nome
            in
            dados["distancias"]
        ):
            validos.append(
                nome
            )
    return random.choice(
        validos
    )

# =========================================================
# GERAÇÃO DE GOLPE
# =========================================================

def gerar_golpe_inteligente(
    nome,
    defesa_prevista=None
):
    return {
        "golpe":
            nome,
        "nivel":
            random.choice(
                ATAQUES[nome]["niveis"]
            ),
        "lado":
            random.choice(
                LATERALIDADES
            ),
        "intensidade":
            intensidade_inteligente(
                nome,
                defesa_prevista
            )
    }

# =========================================================
# SEQUÊNCIA INTELIGENTE
# =========================================================

def gerar_sequencia_inteligente(
    distancia,
    primeiro_golpe=None,
    defesa_prevista=None
):
    tamanho = random.randint(
        1,
        5
    )
    sequencia = []
    # --------------------
    # golpe inicial
    # --------------------
    if primeiro_golpe:
        sequencia.append(
            gerar_golpe_inteligente(
                primeiro_golpe,
                defesa_prevista
            )
        )
        tamanho -= 1
    # --------------------
    # restante
    # --------------------
    for _ in range(tamanho):
        nome = golpe_valido(
            distancia
        )
        sequencia.append(
            gerar_golpe_inteligente(
                nome,
                defesa_prevista
            )
        )
    return sequencia

# =========================================================
# ANÁLISE GLOBAL
# =========================================================

def analisar_y(x):
    return {
        "abertura":
            tendencia_abertura(
                x
            ),
        "sequencia":
            tendencia_sequencia(
                x
            ),
        "ataque":
            tendencia_ataque(
                x
            ),
        "defesa":
            tendencia_defesa(
                x
            ),
        "volveio":
            tendencia_volveio(
                x
            )
    }

# =========================================================
# VOLVEIO DE X
# =========================================================

def escolher_volveio_x(
    x,
    y
):
    # pivô obrigatório
    if eh_isosagitalidade(
        x,
        y
    ):
        return "pivo"
    return random.choice([
        "estatico",
        "invasao",
        "evasao",
        "gazelle",
        "switch"
    ])

# =========================================================
# DECISÃO RANDÔMICA DE Y
# =========================================================

def decidir_y(distancia):

    tipo = random.choice(
        ["ataque", "defesa"]
    )

    if tipo == "ataque":
        return {
            "tipo": "ataque",
            "sequencia": gerar_sequencia_inteligente(
                distancia
            ),
            "volveio": random.choice(
                VOLVEIOS
            )
        }

    return {
        "tipo": "defesa",
        "defesa": random.choice(
            list(DEFESAS.keys())
        ),
        "volveio": random.choice(
            VOLVEIOS
        )
    }

# =========================================================
# DECISÃO ESTRATÉGICA DE X
# =========================================================

def decidir_x_avancado(
    x,
    y,
    distancia
):
    analise = analisar_y(
        x
    )
    # =====================================================
    # TENDÊNCIA DE DEFESA
    # =====================================================
    if analise["defesa"]:
        defesa_prevista = (
            analise["defesa"]
        )
        golpe_explorador = (
            golpe_contra_defesa(
                defesa_prevista
            )
        )
        return {
            "tipo":
                "ataque",
            "sequencia":
                gerar_sequencia_inteligente(
                    distancia,
                    golpe_explorador,
                    defesa_prevista
                ),
            "volveio":
                escolher_volveio_x(
                    x,
                    y
                )
        }
    # =====================================================
    # TENDÊNCIA OFENSIVA
    # =====================================================
    if analise["ataque"]:
        return {
            "tipo":
                "defesa",
            "defesa":
                melhor_defesa(
                    analise["ataque"]
                ),
            "volveio":
                escolher_volveio_x(
                    x,
                    y
                )
        }
    # =====================================================
    # SEM TENDÊNCIA
    # =====================================================
    tipo = random.choice(
        [
            "ataque",
            "defesa"
        ]
    )
    if tipo == "ataque":
        return {
            "tipo":
                "ataque",
            "sequencia":
                gerar_sequencia_inteligente(
                    distancia
                ),
            "volveio":
                escolher_volveio_x(
                    x,
                    y
                )
        }
    return {
        "tipo":
            "defesa",
        "defesa":
            random.choice(
                list(
                    DEFESAS.keys()
                )
            ),
        "volveio":
            escolher_volveio_x(
                x,
                y
            )
    }

# =========================================================
# INICIALIZAÇÃO
# =========================================================

inicializar_memoria_avancada(X)
inicializar_memoria_avancada(Y)

# =========================================================
# COMBATE 4.0
# PARTE 3
# MOTOR DE RESOLUÇÃO
# =========================================================

# =========================================================
# DISTÂNCIA
# =========================================================

def aplicar_volveios(
    distancia,
    volveio_x,
    volveio_y
):
    delta = 0
    for v in [volveio_x, volveio_y]:
        if v == "invasao":
            delta -= 1
        elif v == "evasao":
            delta += 1
        elif v == "gazelle":
            delta -= 1
    distancia += delta
    distancia = max(
        CURTA,
        min(LONGA, distancia)
    )
    return distancia

# =========================================================
# SWITCH
# =========================================================

def aplicar_switch(lutador):
    lutador["sagitalidade"] = (
        inverter_sagitalidade(
            lutador["sagitalidade"]
        )
    )

# =========================================================
# PIVÔ
# =========================================================

def pivo_ativo(x, y):
    return (
        eh_isosagitalidade(
            x,
            y
        )
    )

# =========================================================
# GOLPE VÁLIDO
# =========================================================

def golpe_valido_na_distancia(
    golpe,
    distancia
):
    distancia_nome = (
        DISTANCIAS[
            distancia
        ]
    )
    return (
        distancia_nome
        in
        ATAQUES[
            golpe
        ]["distancias"]
    )

# =========================================================
# INTENSIDADE REAL
# =========================================================

def intensidade_real(
    golpe,
    lutador
):
    intensidade = (
        golpe["intensidade"]
    )
    categoria = (
        ATAQUES[
            golpe["golpe"]
        ]["categoria"]
    )
    lado = (
        golpe["lado"]
    )
    # ----------------------------------
    # lado dianteiro
    # ----------------------------------
    if lado == "dianteiro":
        return "marcador"
    # ----------------------------------
    # lado traseiro
    # ----------------------------------
    if intensidade != "danador":
        return "marcador"
    # ----------------------------------
    # base boxe
    # ----------------------------------
    if lutador["base"] == "boxe":
        if categoria != "soco":
            return "marcador"
    # ----------------------------------
    # base tkd
    # ----------------------------------
    if lutador["base"] == "tkd":
        if categoria != "chute":
            return "marcador"
    return "danador"

# =========================================================
# PONTUAÇÃO
# =========================================================

def pontuacao_golpe(
    golpe,
    lutador
):
    intensidade = intensidade_real(
        golpe,
        lutador
    )
    if intensidade == "danador":
        return 2
    return 1

# =========================================================
# DEFESA FUNCIONA
# =========================================================

def defesa_funciona(
    defesa,
    golpe,
    nivel
):
    for g, n in DEFESAS[
        defesa
    ]["defende"]:
        if g != golpe:
            continue
        if n is None:
            return True
        if n == nivel:
            return True
    return False

# =========================================================
# DEFESA VULNERÁVEL
# =========================================================

def defesa_vulneravel(
    defesa,
    golpe,
    nivel
):
    perde = DEFESAS[
        defesa
    ]["perde_para"]
    if perde == "qualquer_outro":
        return not defesa_funciona(
            defesa,
            golpe,
            nivel
        )
    for g, n in perde:
        if g != golpe:
            continue
        if n is None:
            return True
        if n == nivel:
            return True
    return False

# =========================================================
# GAZELLE
# =========================================================

def bonus_gazelle(
    resultado,
    defesa_tipo
):
    if defesa_tipo == "esquiva":
        return resultado
    if resultado == 0.5:
        return 1
    return resultado

# =========================================================
# GOLPE VS DEFESA
# =========================================================

def resolver_golpe_vs_defesa(
    golpe,
    defesa,
    lutador,
    gazelle=False
):
    nome = golpe["golpe"]
    nivel = golpe["nivel"]
    # ----------------------------
    # defesa vulnerável
    # ----------------------------
    if defesa_vulneravel(
        defesa,
        nome,
        nivel
    ):
        return {
            "pontos": 2,
            "continua": True
        }
    # ----------------------------
    # defesa funciona
    # ----------------------------
    if defesa_funciona(
        defesa,
        nome,
        nivel
    ):
        tipo = DEFESAS[
            defesa
        ]["tipo"]
        if tipo == "esquiva":
            return {
                "pontos": 0,
                "continua": False
            }
        pontos = 0.5
        if gazelle:
            pontos = bonus_gazelle(
                pontos,
                tipo
            )
        return {
            "pontos": pontos,
            "continua": False
        }
    # ----------------------------
    # golpe entrou
    # ----------------------------
    return {
        "pontos":
            pontuacao_golpe(
                golpe,
                lutador
            ),
        "continua": True
    }

# =========================================================
# SEQUÊNCIA VS DEFESA
# =========================================================

def resolver_sequencia_vs_defesa(
    sequencia,
    defesa,
    lutador,
    volveio
):
    total = 0
    for i, golpe in enumerate(
        sequencia
    ):
        gazelle = (
            i == 0
            and
            volveio == "gazelle"
        )
        resultado = (
            resolver_golpe_vs_defesa(
                golpe,
                defesa,
                lutador,
                gazelle
            )
        )
        total += (
            resultado["pontos"]
        )
        if not resultado[
            "continua"
        ]:
            break
    return total

# =========================================================
# ATAQUE VS ATAQUE
# =========================================================

def resolver_ataque_vs_ataque(
    ataque_x,
    ataque_y,
    lutador_x,
    lutador_y
):
    px = 0
    py = 0
    for golpe in ataque_x[
        "sequencia"
    ]:
        px += pontuacao_golpe(
            golpe,
            lutador_x
        )
    for golpe in ataque_y[
        "sequencia"
    ]:
        py += pontuacao_golpe(
            golpe,
            lutador_y
        )
    return px, py

# =========================================================
# FILTRO DE PIVÔ
# =========================================================

def aplicar_pivo(
    decisao_y
):
    if decisao_y["tipo"] != "ataque":
        return
    for golpe in (
        decisao_y["sequencia"]
    ):
        golpe["lado"] = (
            "dianteiro"
        )

# =========================================================
# RESOLVER RODADA
# =========================================================

def resolver_rodada(
    x,
    y,
    dx,
    dy,
    distancia
):
    # ----------------------------------
    # switch
    # ----------------------------------
    if dx["volveio"] == "switch":
        aplicar_switch(x)
    if dy["volveio"] == "switch":
        aplicar_switch(y)
    # ----------------------------------
    # pivô obrigatório
    # ----------------------------------
    if pivo_ativo(
        x,
        y
    ):
        aplicar_pivo(dy)
    # ----------------------------------
    # distância
    # ----------------------------------
    nova_distancia = (
        aplicar_volveios(
            distancia,
            dx["volveio"],
            dy["volveio"]
        )
    )
    # ----------------------------------
    # ataque vs ataque
    # ----------------------------------
    if (
        dx["tipo"] == "ataque"
        and
        dy["tipo"] == "ataque"
    ):
        px, py = (
            resolver_ataque_vs_ataque(
                dx,
                dy,
                x,
                y
            )
        )
    # ----------------------------------
    # ataque vs defesa
    # ----------------------------------
    elif dx["tipo"] == "ataque":
        px = (
            resolver_sequencia_vs_defesa(
                dx["sequencia"],
                dy["defesa"],
                x,
                dx["volveio"]
            )
        )
        py = 0
    # ----------------------------------
    # defesa vs ataque
    # ----------------------------------
    elif dy["tipo"] == "ataque":
        py = (
            resolver_sequencia_vs_defesa(
                dy["sequencia"],
                dx["defesa"],
                y,
                dy["volveio"]
            )
        )
        px = 0
    # ----------------------------------
    # defesa vs defesa
    # ----------------------------------
    else:
        px = 0
        py = 0
    return {
        "pontos_x": px,
        "pontos_y": py,
        "distancia": nova_distancia
    }

# =========================================================
# COMBATE 4.0
# PARTE 4
# EXECUÇÃO
# =========================================================

# =========================================================
# FORMATADORES
# =========================================================

def texto_golpe(g):
    return (
        f'{g["golpe"]}'
        f' ({g["lado"]}, '
        f'{g["nivel"]}, '
        f'{g["intensidade"]})'
    )

def imprimir_decisao(nome, decisao):
    print(f"\n{nome}")
    print(
        "Tipo:",
        decisao["tipo"]
    )
    if decisao["tipo"] == "ataque":
        print("Sequência:")
        for i, golpe in enumerate(
            decisao["sequencia"],
            start=1
        ):
            print(
                f"  {i}.",
                texto_golpe(golpe)
            )
    else:
        print(
            "Defesa:",
            decisao["defesa"]
        )
    print(
        "Volveio:",
        decisao["volveio"]
    )

# =========================================================
# STATUS
# =========================================================

def imprimir_status_lutador(l):
    print(
        "Sagitalidade:",
        l["sagitalidade"]
    )
    print(
        "Base:",
        l["base"]
    )
    print(
        "Pontos:",
        l["pontos"]
    )

# =========================================================
# TENDÊNCIAS
# =========================================================

def imprimir_tendencias_x(x):
    analise = analisar_y(x)
    print("\nTENDÊNCIAS DETECTADAS")
    print(
        "Abertura:",
        analise["abertura"]
    )
    print(
        "Sequência:",
        analise["sequencia"]
    )
    print(
        "Ataque:",
        analise["ataque"]
    )
    print(
        "Defesa:",
        analise["defesa"]
    )
    print(
        "Volveio:",
        analise["volveio"]
    )

# =========================================================
# UMA RODADA
# =========================================================

def executar_rodada(
    numero,
    x,
    y,
    distancia
):
    print(
        "\n================================================="
    )
    print(
        f"RODADA {numero}"
    )
    print(
        "================================================="
    )
    # ----------------------------------
    # decisões
    # ----------------------------------
    dx = decidir_x_avancado(
        x,
        y,
        distancia
    )
    dy = decidir_y(
        distancia
    )
    # ----------------------------------
    # imprimir decisões
    # ----------------------------------
    imprimir_decisao(
        "X",
        dx
    )
    imprimir_decisao(
        "Y",
        dy
    )
    # ----------------------------------
    # resolver
    # ----------------------------------
    resultado = resolver_rodada(
        x,
        y,
        dx,
        dy,
        distancia
    )
    # ----------------------------------
    # pontuação
    # ----------------------------------
    x["pontos"] += (
        resultado["pontos_x"]
    )
    y["pontos"] += (
        resultado["pontos_y"]
    )
    # ----------------------------------
    # observação
    # ----------------------------------
    registrar_observacao_avancada(
        x,
        dy
    )
    # ----------------------------------
    # relatório
    # ----------------------------------
    print("\nRESULTADO")
    print(
        "Pontos X na rodada:",
        resultado["pontos_x"]
    )
    print(
        "Pontos Y na rodada:",
        resultado["pontos_y"]
    )
    print(
        "Distância:",
        DISTANCIAS[
            resultado["distancia"]
        ]
    )
    print("\nSTATUS X")
    imprimir_status_lutador(
        x
    )
    print("\nSTATUS Y")
    imprimir_status_lutador(
        y
    )
    imprimir_tendencias_x(
        x
    )
    return resultado["distancia"]

# =========================================================
# RESULTADO FINAL
# =========================================================

def resultado_final(x, y):
    print(
        "\n================================================="
    )
    print(
        "RESULTADO FINAL"
    )
    print(
        "================================================="
    )
    print(
        "PONTOS X:",
        x["pontos"]
    )
    print(
        "PONTOS Y:",
        y["pontos"]
    )
    if x["pontos"] > y["pontos"]:
        print("\nVENCEDOR: X")
    elif y["pontos"] > x["pontos"]:
        print("\nVENCEDOR: Y")
    else:
        print("\nEMPATE")

# =========================================================
# LOOP PRINCIPAL
# =========================================================

def executar_combate():
    distancia = COMBATE[
        "distancia"
    ]
    for rodada in range(
        1,
        TOTAL_RODADAS + 1
    ):
        distancia = executar_rodada(
            rodada,
            X,
            Y,
            distancia
        )
        time.sleep(
            TEMPO_ENTRE_RODADAS
        )
    resultado_final(
        X,
        Y
    )

# =========================================================
# INÍCIO
# =========================================================

if __name__ == "__main__":
    executar_combate()