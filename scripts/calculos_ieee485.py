"""
⚡ Fonte Segura 125Vcc — Cálculos IEEE 485 / NBR 15254
Módulo de funções para dimensionamento de banco de baterias

Autor: Iderlan Freitas — Eng. Eletricista
"""

import numpy as np
from dataclasses import dataclass, field
from typing import List, Tuple


# ── Parâmetros normativos ────────────────────────────────────────
TENSAO_NOMINAL_V    = 125.0   # Vcc
TENSAO_MIN_PCT      = 0.80    # NBR 8769: 80% Vn
TENSAO_MAX_PCT      = 1.10    # NBR 8769: 110% Vn
TENSAO_CELULA_V     = 2.0     # V/célula (chumbo-ácido / VRLA)
TENSAO_FLUTUACAO_V  = 2.17    # V/célula em flutuação
TENSAO_EQUALIZACAO  = 2.40    # V/célula em equalização
FATOR_UTIL          = 0.80    # IEEE 485: fator de utilização
FATOR_RENDIMENTO    = 0.85    # Rendimento do banco
FATOR_ENVELH        = 1.25    # IEEE 485: 25% reserva fim de vida
FATOR_MARGEM        = 1.10    # Margem de projeto


@dataclass
class Periodo:
    """Período de descarga para o perfil de carga (IEEE 485)."""
    nome:      str
    horas:     float
    corrente:  float   # Ampères
    descricao: str = ""

    @property
    def consumo_ah(self) -> float:
        return self.corrente * self.horas


@dataclass
class ParametrosBanco:
    """Parâmetros do banco de baterias."""
    num_celulas:    int     = 60
    capacidade_ah:  float   = 500.0
    tecnologia:     str     = "VRLA"
    temperatura_c:  float   = 25.0
    saude_pct:      float   = 100.0   # SOH em %

    @property
    def tensao_nominal(self) -> float:
        return self.num_celulas * TENSAO_CELULA_V

    @property
    def tensao_flutuacao(self) -> float:
        return self.num_celulas * TENSAO_FLUTUACAO_V

    @property
    def tensao_min(self) -> float:
        return self.tensao_nominal * TENSAO_MIN_PCT

    @property
    def tensao_max(self) -> float:
        return self.tensao_nominal * TENSAO_MAX_PCT

    @property
    def fator_temperatura(self) -> float:
        """Fator de correção pela temperatura (IEEE 485)."""
        if self.temperatura_c <= 25:
            return 1.00
        elif self.temperatura_c <= 30:
            return 1.11
        elif self.temperatura_c <= 35:
            return 1.25
        elif self.temperatura_c <= 40:
            return 1.43
        else:
            return 1.67

    @property
    def capacidade_utilizavel(self) -> float:
        return (self.capacidade_ah
                * FATOR_UTIL
                * FATOR_RENDIMENTO
                * (self.saude_pct / 100))


def dimensionar_banco(
    periodos: List[Periodo],
    temperatura_c: float = 25.0,
    num_celulas: int = 60,
) -> dict:
    """
    Dimensiona o banco de baterias pelo método Ampère-Hora (IEEE 485).

    Args:
        periodos: Lista de períodos de descarga
        temperatura_c: Temperatura da sala de baterias
        num_celulas: Número de células em série

    Returns:
        Dicionário com os resultados do dimensionamento
    """
    # Consumo total bruto
    total_ah = sum(p.consumo_ah for p in periodos)

    # Fator de temperatura
    if temperatura_c <= 25:
        fator_temp = 1.00
    elif temperatura_c <= 30:
        fator_temp = 1.11
    elif temperatura_c <= 35:
        fator_temp = 1.25
    else:
        fator_temp = 1.43

    # Capacidade requerida com fatores de correção
    cap_requerida = (total_ah / fator_temp) * FATOR_ENVELH * FATOR_MARGEM

    # Tensões do banco
    tensao_nominal = num_celulas * TENSAO_CELULA_V

    return {
        "periodos":          periodos,
        "total_ah_bruto":    total_ah,
        "fator_temperatura": fator_temp,
        "fator_envelhecimento": FATOR_ENVELH,
        "fator_margem":      FATOR_MARGEM,
        "capacidade_requerida_ah": round(cap_requerida, 0),
        "num_celulas":       num_celulas,
        "tensao_nominal_v":  tensao_nominal,
        "tensao_min_v":      round(tensao_nominal * TENSAO_MIN_PCT, 1),
        "tensao_max_v":      round(tensao_nominal * TENSAO_MAX_PCT, 1),
        "tensao_flutuacao_v": round(num_celulas * TENSAO_FLUTUACAO_V, 1),
    }


def simular_descarga(
    banco: ParametrosBanco,
    corrente_a: float,
    tempo_total_h: float = 12.0,
    dt: float = 0.05,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Simula a curva de descarga do banco.

    Args:
        banco: Parâmetros do banco
        corrente_a: Corrente de descarga em Ampères
        tempo_total_h: Duração da simulação em horas
        dt: Passo de tempo em horas

    Returns:
        Tupla (tempo, tensao, soc) como arrays numpy
    """
    t = np.arange(0, tempo_total_h, dt)
    cap_real = banco.capacidade_utilizavel

    # SOC
    soc = np.clip(100.0 - (corrente_a * t / cap_real) * 100, 0, 100)

    # Tensão durante descarga (modelo simplificado)
    v = banco.tensao_nominal * (
        0.98
        - 0.008 * (100 - soc)
        - 0.003 * np.where(soc < 30, (30 - soc) ** 1.5, 0)
    )
    v = np.clip(v, banco.tensao_nominal * 0.70, banco.tensao_flutuacao)

    return t, v, soc


def autonomia_horas(
    tensao: np.ndarray,
    tempo: np.ndarray,
    tensao_minima: float = None,
    banco: ParametrosBanco = None,
) -> float:
    """
    Calcula a autonomia do banco até atingir a tensão mínima.

    Args:
        tensao: Array de tensão
        tempo: Array de tempo
        tensao_minima: Tensão mínima de operação (padrão: 80% Vn)
        banco: Parâmetros do banco (para calcular tensão mínima)

    Returns:
        Autonomia em horas
    """
    if tensao_minima is None and banco is not None:
        tensao_minima = banco.tensao_min
    elif tensao_minima is None:
        tensao_minima = TENSAO_NOMINAL_V * TENSAO_MIN_PCT

    idx = np.argmax(tensao < tensao_minima)
    return tempo[idx] if idx > 0 else tempo[-1]


def fator_arrhenius(temperatura_c: float, temp_ref: float = 25.0) -> float:
    """
    Calcula o fator de redução de vida útil pela Regra de Arrhenius.
    Cada 10°C acima da referência → vida útil reduzida à metade.

    Args:
        temperatura_c: Temperatura de operação em °C
        temp_ref: Temperatura de referência (padrão: 25°C)

    Returns:
        Fator multiplicador da vida útil (1.0 = 100% da vida útil)
    """
    delta = temperatura_c - temp_ref
    return 0.5 ** (delta / 10.0)


def imprimir_resultados(resultado: dict):
    """Imprime os resultados do dimensionamento de forma formatada."""
    print("=" * 60)
    print("  DIMENSIONAMENTO — IEEE 485 / NBR 15254")
    print("=" * 60)
    print(f"  Número de células         : {resultado['num_celulas']}")
    print(f"  Tensão nominal do banco   : {resultado['tensao_nominal_v']:.1f} Vcc")
    print(f"  Tensão mínima (80% Vn)    : {resultado['tensao_min_v']:.1f} Vcc")
    print(f"  Tensão máxima (110% Vn)   : {resultado['tensao_max_v']:.1f} Vcc")
    print(f"  Tensão de flutuação       : {resultado['tensao_flutuacao_v']:.1f} Vcc")
    print("-" * 60)
    print(f"  Consumo total bruto       : {resultado['total_ah_bruto']:.0f} Ah")
    print(f"  Fator temperatura         : {resultado['fator_temperatura']:.2f}")
    print(f"  Fator envelhecimento      : {resultado['fator_envelhecimento']:.2f}")
    print(f"  Fator margem de projeto   : {resultado['fator_margem']:.2f}")
    print("-" * 60)
    print(f"  CAPACIDADE REQUERIDA      : {resultado['capacidade_requerida_ah']:.0f} Ah")
    print("=" * 60)


# ── Exemplo de uso ───────────────────────────────────────────────
if __name__ == "__main__":
    # Perfil de carga típico industrial
    perfil = [
        Periodo("0–1h  Emergência",  1, 80,  "Relés + trips + IHM + manobras"),
        Periodo("1–5h  Sustentado",  4, 45,  "Relés + IHM + telecom"),
        Periodo("5–8h  Mínimo",      3, 25,  "Iluminação + supervisório"),
    ]

    resultado = dimensionar_banco(perfil, temperatura_c=25.0, num_celulas=60)
    imprimir_resultados(resultado)

    # Simulação de descarga
    banco_atual = ParametrosBanco(
        num_celulas=60, capacidade_ah=500,
        tecnologia="Chumbo-Ácido", saude_pct=55
    )
    banco_vrla = ParametrosBanco(
        num_celulas=60, capacidade_ah=500,
        tecnologia="VRLA", saude_pct=100
    )

    t, v_at, soc_at = simular_descarga(banco_atual, corrente_a=45)
    t, v_vr, soc_vr = simular_descarga(banco_vrla,  corrente_a=45)

    auto_at = autonomia_horas(v_at, t, banco=banco_atual)
    auto_vr = autonomia_horas(v_vr, t, banco=banco_vrla)

    print(f"\n  Autonomia banco atual  : {auto_at:.1f}h "
          f"{'✓ OK' if auto_at >= 5 else '✗ ABAIXO DE 5h (ONS)'}")
    print(f"  Autonomia banco VRLA   : {auto_vr:.1f}h "
          f"{'✓ OK' if auto_vr >= 5 else '✗ ABAIXO DE 5h (ONS)'}")

    # Arrhenius
    print("\n  Fator de vida útil VRLA por temperatura:")
    for t_c in [25, 30, 35, 40, 45]:
        fat = fator_arrhenius(t_c)
        print(f"    {t_c}°C → {fat:.0%} da vida útil")
