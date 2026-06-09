#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  SISTEMA 125Vcc — ESTUDO TÉCNICO REFINARIA                      ║
║  Ferramenta de Terminal (Rich TUI)                              ║
╚══════════════════════════════════════════════════════════════════╝
"""

import time
import numpy as np
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.columns import Columns
from rich.text import Text
from rich.progress import Progress, BarColumn, TextColumn, TimeElapsedColumn
from rich.layout import Layout
from rich.align import Align
from rich.rule import Rule
from rich.prompt import Prompt, Confirm
from rich import box
import sys
import os

console = Console()

# ─── Parâmetros do sistema ───────────────────────────────────────
PARAMS = {
    "num_bancos":        2,
    "celulas_banco":     60,
    "tensao_celula":     2.0,
    "tensao_flutuacao":  2.17,
    "capacidade_ah":     500,
    "fator_util":        0.80,
    "rendimento":        0.85,
    "corrente_carga":    45,
}

TENSAO_NOM = PARAMS["celulas_banco"] * PARAMS["tensao_celula"]
TENSAO_MIN = TENSAO_NOM * 0.80
TENSAO_MAX = TENSAO_NOM * 1.10
CAP_UTIL   = PARAMS["capacidade_ah"] * PARAMS["fator_util"] * PARAMS["rendimento"]

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def cabecalho():
    console.print()
    console.print(Panel(
        Align.center(
            "[bold cyan]⚡ ESTUDO TÉCNICO — SISTEMA 125Vcc[/bold cyan]\n"
            "[dim]Banco de Baterias | Subestações de Refinaria[/dim]\n"
            "[bold red]Evento registrado: Múltiplas SEs sem fonte segura[/bold red]"
        ),
        border_style="cyan",
        padding=(1, 4),
    ))

# ─────────────────────────────────────────────────────────────────
# MENU 1 — Parâmetros do sistema
# ─────────────────────────────────────────────────────────────────
def menu_parametros():
    console.print(Rule("[bold cyan]PARÂMETROS DO SISTEMA ATUAL[/bold cyan]", style="cyan"))
    t = Table(box=box.ROUNDED, border_style="cyan", show_header=True, header_style="bold cyan")
    t.add_column("Parâmetro",       style="white",      min_width=32)
    t.add_column("Valor",           style="bold yellow", justify="right", min_width=16)
    t.add_column("Norma / Ref.",    style="dim",         min_width=20)

    t.add_row("Número de bancos",               str(PARAMS["num_bancos"]),               "—")
    t.add_row("Células por banco",              str(PARAMS["celulas_banco"]),             "NBR 15254")
    t.add_row("Tensão nominal/célula",          f"{PARAMS['tensao_celula']:.1f} V",       "Chumbo-ácido")
    t.add_row("Tensão de flutuação/célula",     f"{PARAMS['tensao_flutuacao']:.2f} V",    "IEEE 485")
    t.add_row("Tensão nominal do banco",        f"{TENSAO_NOM:.0f} Vcc",                 "60 × 2,0V")
    t.add_row("Tensão mínima (NBR 8769)",       f"[red]{TENSAO_MIN:.0f} Vcc[/red]",      "80% Vn")
    t.add_row("Tensão máxima (NBR 8769)",       f"[green]{TENSAO_MAX:.0f} Vcc[/green]",  "110% Vn")
    t.add_row("Capacidade nominal",             f"{PARAMS['capacidade_ah']} Ah",          "Fabricante")
    t.add_row("Capacidade utilizável (IEEE485)",f"[cyan]{CAP_UTIL:.0f} Ah[/cyan]",       "Fator 0.80 × 0.85")
    t.add_row("Corrente de carga média",        f"{PARAMS['corrente_carga']} A",          "Relés + IHM + Telecom")
    console.print(t)
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU 2 — Simulação de descarga no terminal
# ─────────────────────────────────────────────────────────────────
def simular_descarga(tipo="atual"):
    label      = "Banco Atual (sulfatado)" if tipo == "atual" else "Banco VRLA (novo)"
    saude      = 0.55 if tipo == "atual" else 1.00
    cap_real   = CAP_UTIL * saude
    corrente   = PARAMS["corrente_carga"]
    dt         = 0.1
    t_total    = 10.0
    t_steps    = np.arange(0, t_total, dt)

    console.print(Rule(f"[bold yellow]SIMULAÇÃO DE DESCARGA — {label}[/bold yellow]", style="yellow"))
    console.print()

    falhou = False
    t_falha = None

    with Progress(
        TextColumn("[progress.description]{task.description}"),
        BarColumn(bar_width=50, style="cyan", complete_style="green", finished_style="red"),
        TextColumn("[bold]{task.percentage:>5.1f}%[/bold]"),
        TextColumn("| SOC"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task(f"  Descarregando {label}...", total=len(t_steps))

        rows = []
        for i, t in enumerate(t_steps):
            soc = max(0.0, 100.0 - (corrente * t / cap_real) * 100)
            v = TENSAO_NOM * (0.98 - 0.008*(100 - soc) -
                              0.003 * max(0, (30 - soc)**1.5 if soc < 30 else 0))
            v = max(80, min(v, 132))

            if v < TENSAO_MIN and not falhou:
                falhou  = True
                t_falha = t

            if i % 10 == 0:  # a cada 1h
                status = "[red]FALHA[/red]" if v < TENSAO_MIN else "[green]OK[/green]"
                rows.append((f"{t:.1f}h", f"{v:.1f}V", f"{soc:.1f}%", status))

            progress.update(task, advance=1)
            time.sleep(0.005)

    # Tabela de resultados
    t2 = Table(box=box.SIMPLE, border_style="dim", header_style="bold cyan")
    t2.add_column("Tempo",   justify="center", style="cyan",  min_width=8)
    t2.add_column("Tensão",  justify="right",  style="white", min_width=10)
    t2.add_column("SOC",     justify="right",  style="white", min_width=8)
    t2.add_column("Status",  justify="center",               min_width=10)
    for r in rows:
        t2.add_row(*r)
    console.print(t2)

    if falhou:
        console.print(Panel(
            f"[bold red]✕ FALHA DE TENSÃO em {t_falha:.1f}h[/bold red]\n"
            f"Tensão caiu abaixo de [yellow]{TENSAO_MIN:.0f}V[/yellow] (80% Vn — NBR 8769)\n"
            f"[dim]Relés de proteção sem alimentação a partir de {t_falha:.1f}h[/dim]",
            border_style="red", title="RESULTADO"
        ))
    else:
        console.print(Panel(
            f"[bold green]✓ BANCO SUSTENTOU as {t_total:.0f}h de simulação[/bold green]\n"
            f"Tensão nunca caiu abaixo de {TENSAO_MIN:.0f}V",
            border_style="green", title="RESULTADO"
        ))

    return t_falha

# ─────────────────────────────────────────────────────────────────
# MENU 3 — Dimensionamento IEEE 485
# ─────────────────────────────────────────────────────────────────
def dimensionamento():
    console.print(Rule("[bold cyan]DIMENSIONAMENTO — IEEE 485 / NBR 15254[/bold cyan]", style="cyan"))
    console.print()

    periodos = [
        ("0–1h  (Emergência)",  1, 80,  "Relés + trips + IHM + manobras"),
        ("1–5h  (Sustentado)",  4, 45,  "Relés + IHM + telecom"),
        ("5–8h  (Mínimo)",      3, 25,  "Iluminação + supervisório"),
    ]

    t = Table(box=box.ROUNDED, border_style="cyan", header_style="bold cyan")
    t.add_column("Período",        style="white",  min_width=22)
    t.add_column("Horas",          justify="right",style="cyan",   min_width=7)
    t.add_column("Corrente (A)",   justify="right",style="yellow", min_width=13)
    t.add_column("Consumo (Ah)",   justify="right",style="green",  min_width=13)
    t.add_column("Cargas",         style="dim",    min_width=30)

    total_ah = 0
    for nome, h, i, desc in periodos:
        ah = h * i
        total_ah += ah
        t.add_row(nome, str(h), str(i), f"{ah}", desc)

    t.add_section()
    t.add_row("[bold]TOTAL[/bold]", "8h", "—", f"[bold green]{total_ah} Ah[/bold green]", "")
    console.print(t)

    f_temp   = 1.00
    f_env    = 1.25
    f_design = 1.10
    cap_req  = total_ah / f_temp * f_env * f_design

    t2 = Table(box=box.SIMPLE, border_style="dim", header_style="bold cyan", title="[bold]FATORES DE CORREÇÃO[/bold]")
    t2.add_column("Fator",              style="white",  min_width=28)
    t2.add_column("Valor",              style="yellow", justify="right", min_width=10)
    t2.add_column("Justificativa",      style="dim",    min_width=30)
    t2.add_row("Temperatura sala (25°C)",  "1,00", "Sala climatizada")
    t2.add_row("Envelhecimento (IEEE 485)","1,25", "25% reserva fim de vida")
    t2.add_row("Margem de projeto",        "1,10", "10% segurança")
    t2.add_section()
    t2.add_row("[bold]CAPACIDADE REQUERIDA[/bold]",
               f"[bold cyan]{cap_req:.0f} Ah[/bold cyan]", "60 células × 2,0V")
    console.print(t2)
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU 4 — Comparativo VRLA vs Chumbo-ácido
# ─────────────────────────────────────────────────────────────────
def comparativo():
    console.print(Rule("[bold cyan]COMPARATIVO — CHUMBO-ÁCIDO ABERTO vs VRLA SELADA[/bold cyan]", style="cyan"))
    console.print()

    dados = [
        ("Emissão de H₂",               "ALTA — permanente",       "MÍNIMA — recombinação",   "red",   "green"),
        ("Risco em refinaria (NR-20)",   "CRÍTICO",                 "MUITO BAIXO",             "red",   "green"),
        ("Derramamento de ácido",        "POSSÍVEL",                "PRATICAMENTE NULO",       "red",   "green"),
        ("Manutenção",                   "Semanal/mensal",          "Semestral/anual",         "red",   "green"),
        ("Água destilada",               "NECESSÁRIA",              "NÃO NECESSÁRIA",          "red",   "green"),
        ("Vida útil (25°C)",             "15–20 anos",              "10–15 anos",              "green", "yellow"),
        ("Sensibilidade ao calor",       "MÉDIA",                   "ALTA (>35°C degrada)",    "green", "red"),
        ("Custo inicial",                "MENOR",                   "30–50% MAIOR",            "green", "yellow"),
        ("Custo de manutenção",          "ALTO",                    "BAIXO (-70%)",            "red",   "green"),
        ("Monitoração BMS",              "Manual / laboratorial",   "INTEGRADA online",        "red",   "green"),
        ("Válvula anti-explosão",        "NÃO POSSUI",              "SIM — padrão",            "red",   "green"),
        ("Posição de instalação",        "Apenas vertical",         "Qualquer posição",        "red",   "green"),
    ]

    t = Table(box=box.ROUNDED, border_style="cyan", header_style="bold cyan")
    t.add_column("Critério",              style="white",  min_width=26)
    t.add_column("Chumbo-Ácido Aberto",  min_width=26, justify="left")
    t.add_column("VRLA Selada",          min_width=26, justify="left")

    for crit, pb, vrla, c_pb, c_vrla in dados:
        t.add_row(crit,
                  f"[{c_pb}]{pb}[/{c_pb}]",
                  f"[{c_vrla}]{vrla}[/{c_vrla}]")
    console.print(t)

    console.print(Panel(
        "[bold yellow]⚠ PONTO CRÍTICO — TEMPERATURA EM REFINARIA[/bold yellow]\n\n"
        "A VRLA tem maior sensibilidade à temperatura.\n"
        "[bold]A cada 10°C acima de 25°C, a vida útil reduz à metade[/bold] (Regra de Arrhenius).\n"
        "A sala de baterias [cyan]DEVE ter ar-condicionado dedicado[/cyan] (25°C ±3°C).\n"
        "Sem controle térmico, o chumbo-ácido aberto pode ser mais durável.",
        border_style="yellow", padding=(1, 2)
    ))
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU 5 — Análise financeira ROI
# ─────────────────────────────────────────────────────────────────
def roi():
    console.print(Rule("[bold cyan]ANÁLISE FINANCEIRA — ROI DO PROJETO[/bold cyan]", style="cyan"))
    console.print()

    INV        = 3_500_000
    MANUT_AT   = 280_000
    MANUT_VR   = 80_000
    ECON_MAN   = MANUT_AT - MANUT_VR
    RED_RISCO  = 2_000_000
    RET_ANUAL  = ECON_MAN + RED_RISCO
    EVENTO_8H  = 8_000_000
    PAYBACK_M  = INV / RET_ANUAL * 12

    t = Table(box=box.ROUNDED, border_style="cyan", header_style="bold cyan",
              title="[bold cyan]INDICADORES FINANCEIROS[/bold cyan]")
    t.add_column("Indicador",             style="white",       min_width=32)
    t.add_column("Valor",                 style="bold yellow", justify="right", min_width=18)
    t.add_column("Obs.",                  style="dim",         min_width=24)

    t.add_row("Investimento total (projeto)",  f"R$ {INV/1e6:.1f}M",    "5 subestações")
    t.add_row("Manut. chumbo-ácido/ano",       f"R$ {MANUT_AT/1e3:.0f}k","Atual")
    t.add_row("Manut. VRLA + BMS/ano",         f"R$ {MANUT_VR/1e3:.0f}k","Proposto")
    t.add_row("Economia de manutenção/ano",    f"[green]R$ {ECON_MAN/1e3:.0f}k[/green]", "-70%")
    t.add_row("Redução de risco/ano",          f"[green]R$ {RED_RISCO/1e6:.1f}M[/green]","Prob × Impacto")
    t.add_row("Retorno anual estimado",        f"[bold green]R$ {RET_ANUAL/1e6:.2f}M[/bold green]","Combinado")
    t.add_section()
    t.add_row("Payback simples",               f"[bold cyan]{PAYBACK_M:.0f} meses[/bold cyan]","≈19 meses")
    t.add_row("TIR estimada (15 anos)",        "[bold green]≈ 62%[/bold green]","Excelente")
    t.add_section()
    t.add_row("Custo 1 evento evitado (8h)",   f"[red]R$ {EVENTO_8H/1e6:.0f}M[/red]","Vs R$3,5M projeto")
    t.add_row("ROI líquido de 1 evento",       f"[bold green]+R$ {(EVENTO_8H-INV)/1e6:.1f}M[/bold green]","Pago + sobra")
    console.print(t)

    # Barra visual de payback
    console.print()
    console.print("[bold]PAYBACK VISUAL (meses)[/bold]")
    meses = int(PAYBACK_M)
    barra_total = 36
    feito = min(meses, barra_total)
    bar = "█" * feito + "░" * (barra_total - feito)
    console.print(f"  [cyan]{bar}[/cyan]")
    console.print(f"  [dim]0[/dim]{' ' * (feito - 2)}[bold yellow]{meses}m[/bold yellow]{' ' * (barra_total - feito - 2)}[dim]36m[/dim]")
    console.print()

    console.print(Panel(
        "[bold green]ARGUMENTO EXECUTIVO[/bold green]\n\n"
        f"O investimento de [cyan]R$ {INV/1e6:.1f}M[/cyan] é inferior ao custo de\n"
        f"[red]UM ÚNICO evento de parada de 8h[/red] (R$ {EVENTO_8H/1e6:.0f}M).\n\n"
        "Basta evitar [bold]1 incidente[/bold] para o projeto se pagar com\n"
        f"[green]R$ {(EVENTO_8H-INV)/1e6:.1f}M de retorno líquido.[/green]",
        border_style="green", padding=(1, 2)
    ))
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU 6 — Normas
# ─────────────────────────────────────────────────────────────────
def normas():
    console.print(Rule("[bold cyan]NORMAS E REGULAMENTOS APLICÁVEIS[/bold cyan]", style="cyan"))
    console.print()

    normas_lista = [
        ("NBR 15254",    "Dimensionamento acumuladores chumbo-ácido",        "Banco / Projeto"),
        ("NBR 15389",    "Instalação e montagem VRLA seladas",                "Banco / Projeto"),
        ("NBR 8769",     "Faixa 80–110% Vn para sistema 125Vcc",             "Operação"),
        ("NBR 14039",    "Instalações elétricas MT — subestações",            "Subestação"),
        ("IEEE 485",     "Dimensionamento banco de baterias estacionárias",   "Banco / Projeto"),
        ("IEEE 1188",    "Manutenção de baterias VRLA",                       "Manutenção"),
        ("NR-10",        "Segurança em instalações elétricas",                "Segurança"),
        ("NR-20",        "Segurança com líquidos combustíveis (refinaria)",   "Refinaria"),
        ("ONS",          "Autonomia mínima 5h — serviços auxiliares CC",      "Requisito"),
        ("NBR 10004",    "Resíduo Classe I — bateria chumbo-ácido",           "Descarte"),
        ("CONAMA 401",   "Logística reversa obrigatória de baterias",         "Legal"),
        ("IEC 61511",    "Segurança funcional SIS em processo industrial",    "SIS/ESD"),
    ]

    t = Table(box=box.ROUNDED, border_style="cyan", header_style="bold cyan")
    t.add_column("Norma",        style="bold cyan",  min_width=14)
    t.add_column("Escopo",       style="white",      min_width=44)
    t.add_column("Aplicação",    style="dim yellow", min_width=16)

    for norma, escopo, aplic in normas_lista:
        t.add_row(norma, escopo, aplic)
    console.print(t)
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU 7 — Simulação do evento (animada)
# ─────────────────────────────────────────────────────────────────
def simular_evento():
    console.print(Rule("[bold red]SIMULAÇÃO DO EVENTO — O QUE ACONTECEU ONTEM[/bold red]", style="red"))
    console.print()

    subestacoes = {
        "SE-01 Carga":       True,
        "SE-02 Processo":    True,
        "SE-03 Destilação":  True,
        "SE-04 Caldeira":    True,
        "SE-05 Utilidades":  True,
        "SE-Principal":      True,
    }

    def status_grid():
        cols = []
        for nome, ok in subestacoes.items():
            cor = "green" if ok else "red"
            icone = "●" if ok else "✕"
            cols.append(Panel(
                f"[{cor}]{icone} {nome}[/{cor}]",
                border_style=cor, padding=(0, 1)
            ))
        return Columns(cols, equal=True)

    eventos = [
        (1.5,  "T+00:00", "Operação normal — todas as SEs funcionando normalmente.",   "green", None),
        (2.0,  "T+00:03", "DISTÚRBIO na rede CA. Subestação principal perde energia.",  "yellow", "SE-Principal"),
        (1.5,  "T+00:05", "Carregadores DESLIGADOS. Bancos assumindo carga...",         "yellow", None),
        (1.5,  "T+00:06", "ALERTA: bancos com sulfatação — capacidade comprometida!",  "red",    None),
        (1.5,  "T+00:08", "CRÍTICO: tensão 125Vcc caiu abaixo de 100V!",               "red",    None),
        (1.5,  "T+00:09", "FALHA: Relés de proteção sem alimentação — SE-01 e SE-02!", "red",    ["SE-01 Carga","SE-02 Processo"]),
        (1.5,  "T+00:12", "SE-03 Destilação e SE-04 Caldeira sem proteção!",           "red",    ["SE-03 Destilação","SE-04 Caldeira"]),
        (1.5,  "T+00:18", "SE-05 Utilidades comprometida! Refinaria operando CEGA.",   "red",    ["SE-05 Utilidades"]),
        (2.0,  "T+01:20", "CA restabelecida. Carregadores voltando. Normalizando...",  "green",  "RESTORE"),
    ]

    for delay, timestamp, msg, cor, acao in eventos:
        time.sleep(delay)
        console.print(f"  [{cor}][{timestamp}][/{cor}] {msg}")

        if acao == "RESTORE":
            for k in subestacoes:
                subestacoes[k] = True
        elif isinstance(acao, list):
            for se in acao:
                subestacoes[se] = False
        elif acao and acao in subestacoes:
            subestacoes[acao] = False

        console.print(status_grid())
        console.print()

    console.print(Panel(
        "[bold red]DURAÇÃO DO EVENTO: ~80 minutos sem fonte segura[/bold red]\n"
        "[yellow]Durante este período:[/yellow]\n"
        "  • Relés de proteção sem alimentação\n"
        "  • Disjuntores sem bobina de trip\n"
        "  • SIS/ESD sem sinal de controle\n"
        "  • Refinaria operando sem proteção elétrica\n\n"
        "[bold green]COM O PROJETO PROPOSTO: este evento NÃO teria acontecido.[/bold green]",
        border_style="red", title="[bold]CONCLUSÃO DO EVENTO[/bold]", padding=(1, 2)
    ))
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU 8 — Plano de projeto
# ─────────────────────────────────────────────────────────────────
def plano_projeto():
    console.print(Rule("[bold cyan]PLANO DE IMPLANTAÇÃO DO PROJETO[/bold cyan]", style="cyan"))
    console.print()

    fases = [
        ("0", "Auditoria e Laudo Técnico",     30,  80_000,   "Teste de descarga, termografia, resistência interna, laudo completo"),
        ("1", "Projeto Básico e Aprovação",    60,  150_000,  "Dimensionamento (NBR/IEEE), arquitetura, projeto elétrico/civil"),
        ("1a","Laudo Classificação Área NR-20", 30, 0,        "Confirmar zona de risco nas salas de bateria — incluso na Fase 1"),
        ("2", "Substituição SE Prioritária",   90,  800_000,  "Banco VRLA + BMS piloto + comissionamento + testes de autonomia"),
        ("3", "Rollout Geral + BMS SCADA",    180, 2_500_000, "Demais SEs + integração SCADA + adequação civil (A/C, contenção)"),
        ("4", "Entrega Final e Treinamento",   30,  0,        "Comissionamento geral, treinamento, documentação as built — incluso"),
    ]

    t = Table(box=box.ROUNDED, border_style="cyan", header_style="bold cyan")
    t.add_column("Fase", style="bold cyan",  min_width=6)
    t.add_column("Nome", style="white",      min_width=30)
    t.add_column("Dias", style="yellow",     justify="right", min_width=6)
    t.add_column("Custo",style="green",      justify="right", min_width=14)
    t.add_column("Descrição", style="dim",   min_width=40)

    total_custo = 0
    total_dias  = 0
    for fase, nome, dias, custo, desc in fases:
        custo_str = f"R$ {custo/1e3:.0f}k" if custo > 0 else "[dim]Incluso[/dim]"
        t.add_row(fase, nome, str(dias), custo_str, desc)
        total_custo += custo
        if fase not in ("1a","4"):
            total_dias = max(total_dias, 30+60+90+180+30)

    t.add_section()
    t.add_row("[bold]TOTAL[/bold]", "", "~390 dias",
              f"[bold green]R$ {total_custo/1e6:.2f}M[/bold green]", "~13 meses")
    console.print(t)
    console.print()

    console.print(Panel(
        "[bold green]DECISÃO RECOMENDADA[/bold green]\n\n"
        "► Aprovar IMEDIATAMENTE Fase 0 + Fase 1\n"
        f"► Investimento inicial: [cyan]R$ 230k[/cyan]\n"
        "► Iniciar obras na SE mais crítica em até 90 dias\n\n"
        "[yellow]O evento de ontem demonstra que o risco está materializado.[/yellow]\n"
        "[dim]1 evento evitado = projeto pago com R$ 4,5M de sobra[/dim]",
        border_style="green", padding=(1, 2)
    ))
    console.print()

# ─────────────────────────────────────────────────────────────────
# MENU PRINCIPAL
# ─────────────────────────────────────────────────────────────────
def menu_principal():
    opcoes = {
        "1": ("Parâmetros do sistema atual",        menu_parametros),
        "2": ("Simulação do evento (animada)",       simular_evento),
        "3": ("Curva de descarga — Banco atual",     lambda: simular_descarga("atual")),
        "4": ("Curva de descarga — VRLA (proposto)", lambda: simular_descarga("vrla")),
        "5": ("Dimensionamento IEEE 485",            dimensionamento),
        "6": ("Comparativo VRLA vs Chumbo-ácido",   comparativo),
        "7": ("Análise financeira e ROI",            roi),
        "8": ("Plano de implantação (fases)",        plano_projeto),
        "9": ("Normas e regulamentos",               normas),
        "0": ("Sair",                                None),
    }

    while True:
        clear()
        cabecalho()

        t = Table(box=box.ROUNDED, border_style="dim", show_header=False)
        t.add_column("Op",    style="bold cyan",  min_width=4)
        t.add_column("Módulo",style="white",      min_width=40)

        for k, (nome, _) in opcoes.items():
            cor = "red" if k == "0" else "white"
            t.add_row(f"[cyan][{k}][/cyan]", f"[{cor}]{nome}[/{cor}]")

        console.print(Align.center(t))
        console.print()

        escolha = Prompt.ask("[bold cyan]Escolha uma opção[/bold cyan]",
                             choices=list(opcoes.keys()), default="1")

        if escolha == "0":
            console.print(Panel("[bold cyan]Encerrando. Até logo![/bold cyan]",
                                border_style="cyan"))
            break

        clear()
        cabecalho()
        opcoes[escolha][1]()
        console.print()
        input("  Pressione ENTER para voltar ao menu...")

if __name__ == "__main__":
    menu_principal()
