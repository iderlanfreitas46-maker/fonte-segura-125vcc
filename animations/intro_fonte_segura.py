"""
⚡ Fonte Segura 125Vcc — Animação Manim
Cena: Introdução ao Sistema de Fonte Segura

Autor: Iderlan Freitas — Eng. Eletricista
Repositório: github.com/iderlan-freitas/fonte-segura-125vcc

Renderizar:
    manim -pqh intro_fonte_segura.py FonteSeguraIntro
    manim -pql intro_fonte_segura.py FonteSeguraIntro  # rápido
"""

from manim import *
import numpy as np


# ── Paleta de cores do projeto ───────────────────────────────────
COR_FUNDO    = "#050a12"
COR_ACCENT   = "#00c8ff"
COR_ORANGE   = "#ff6b00"
COR_DANGER   = "#ff2b4a"
COR_GREEN    = "#00ff88"
COR_YELLOW   = "#ffcc00"
COR_MUTED    = "#3a5a7a"
COR_TEXT     = "#c8dff5"


class FonteSeguraIntro(Scene):
    """
    Cena 1 — O que é a Fonte Segura 125Vcc?
    Duração estimada: ~60 segundos
    """

    def construct(self):
        # Fundo escuro
        self.camera.background_color = COR_FUNDO

        # ── TÍTULO ────────────────────────────────────────────────
        titulo = Text(
            "FONTE SEGURA",
            font="Monospace",
            font_size=64,
            weight=BOLD,
            color=COR_ACCENT,
        )
        subtitulo = Text(
            "Sistema 125Vcc — Por que ela é crítica?",
            font="Monospace",
            font_size=28,
            color=COR_TEXT,
        )
        autor = Text(
            "Iderlan Freitas  —  Eng. Eletricista",
            font="Monospace",
            font_size=20,
            color=COR_ORANGE,
        )

        grupo_titulo = VGroup(titulo, subtitulo, autor).arrange(DOWN, buff=0.4)
        grupo_titulo.move_to(ORIGIN)

        # Animação de entrada
        self.play(Write(titulo), run_time=1.5)
        self.play(FadeIn(subtitulo, shift=UP * 0.3), run_time=0.8)
        self.play(FadeIn(autor, shift=UP * 0.2), run_time=0.6)
        self.wait(1.5)
        self.play(grupo_titulo.animate.scale(0.65).to_edge(UP, buff=0.4))
        self.wait(0.3)

        # ── LINHA DIVISÓRIA ───────────────────────────────────────
        linha = Line(LEFT * 6, RIGHT * 6, color=COR_ACCENT, stroke_width=1.5)
        linha.next_to(grupo_titulo, DOWN, buff=0.2)
        self.play(Create(linha), run_time=0.5)

        # ── DEFINIÇÃO ─────────────────────────────────────────────
        definicao = Text(
            "Sistema CC que alimenta proteção, comando e controle",
            font="Monospace",
            font_size=22,
            color=COR_TEXT,
        )
        definicao.next_to(linha, DOWN, buff=0.5)
        self.play(FadeIn(definicao), run_time=0.8)
        self.wait(0.5)

        # ── CARGAS CRÍTICAS ───────────────────────────────────────
        cargas_data = [
            ("🔴", "Relés de Proteção",       "50/51  87T  21  27",    COR_DANGER),
            ("🔴", "Bobinas de Disjuntores",   "Trip / Fechamento",     COR_DANGER),
            ("🔴", "SIS / ESD",                "IEC 61511",             COR_DANGER),
            ("🔵", "SCADA / IHM",              "Supervisório",          COR_ACCENT),
            ("🔵", "Telecomunicações",          "Fibra / Rádio",         COR_ACCENT),
            ("💡", "Iluminação Emergência",     "NR-10 / NR-20",         COR_YELLOW),
        ]

        cargas_grupo = VGroup()
        for icone, nome, norma, cor in cargas_data:
            linha_carga = VGroup(
                Text(icone, font_size=20),
                Text(nome, font="Monospace", font_size=20, color=WHITE, weight=BOLD),
                Text(f"  [{norma}]", font="Monospace", font_size=16, color=cor),
            ).arrange(RIGHT, buff=0.3)
            cargas_grupo.add(linha_carga)

        cargas_grupo.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        cargas_grupo.next_to(definicao, DOWN, buff=0.5)
        cargas_grupo.to_edge(LEFT, buff=1.5)

        for item in cargas_grupo:
            self.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.3)

        self.wait(1.5)

        # ── MENSAGEM FINAL ────────────────────────────────────────
        self.play(FadeOut(cargas_grupo), FadeOut(definicao), run_time=0.5)

        mensagem = VGroup(
            Text("Sem 125Vcc", font="Monospace", font_size=40,
                 color=COR_DANGER, weight=BOLD),
            Text("↓", font_size=36, color=COR_MUTED),
            Text("Sem proteção elétrica", font="Monospace", font_size=32,
                 color=COR_YELLOW, weight=BOLD),
            Text("↓", font_size=36, color=COR_MUTED),
            Text("Risco máximo", font="Monospace", font_size=40,
                 color=COR_DANGER, weight=BOLD),
        ).arrange(DOWN, buff=0.3)
        mensagem.center()
        mensagem.shift(DOWN * 0.5)

        for item in mensagem:
            self.play(FadeIn(item, scale=0.8), run_time=0.4)

        self.wait(2)
        self.play(FadeOut(mensagem), run_time=0.8)


class FalhaDoSistema(Scene):
    """
    Cena 2 — Simulação de falha em cascata
    O que acontece quando a fonte segura falha
    Duração estimada: ~90 segundos
    """

    def construct(self):
        self.camera.background_color = COR_FUNDO

        # Título da cena
        titulo = Text(
            "CENÁRIO DE FALHA",
            font="Monospace",
            font_size=44,
            color=COR_DANGER,
            weight=BOLD,
        )
        sub = Text(
            "O que acontece quando o banco falha",
            font="Monospace",
            font_size=24,
            color=COR_TEXT,
        )
        VGroup(titulo, sub).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.5)
        self.play(Write(titulo), FadeIn(sub), run_time=1.0)

        linha_topo = Line(LEFT * 6.5, RIGHT * 6.5,
                         color=COR_DANGER, stroke_width=1)
        linha_topo.next_to(sub, DOWN, buff=0.2)
        self.play(Create(linha_topo))
        self.wait(0.3)

        # ── TIMELINE DE EVENTOS ───────────────────────────────────
        eventos = [
            ("T+00:00", "Operação Normal",
             "Rede CA presente. Bancos 100% carregados.\n125Vcc estável em todos os painéis.",
             COR_GREEN),
            ("T+00:02", "Perda da Rede CA",
             "Distúrbio na alimentação principal.\nCarregadores CA/CC desligados.",
             COR_YELLOW),
            ("T+00:05", "Bancos Degradados",
             "Capacidade real comprometida por sulfatação.\nTensão cai abaixo de 100V (80% Vn — NBR 8769).",
             COR_ORANGE),
            ("T+00:08", "Colapso da Proteção",
             "Relés sem alimentação. Disjuntores travados.\nSIS/ESD inoperante. Planta sem proteção.",
             COR_DANGER),
        ]

        y_pos = 1.8
        for tempo, evento, desc, cor in eventos:
            # Timestamp
            ts = Text(tempo, font="Monospace", font_size=18, color=cor)
            ts.move_to(LEFT * 5.5 + UP * y_pos)

            # Ponto
            ponto = Dot(color=cor, radius=0.08)
            ponto.next_to(ts, RIGHT, buff=0.3)

            # Evento
            ev = Text(evento, font="Monospace", font_size=20,
                     color=WHITE, weight=BOLD)
            ev.next_to(ponto, RIGHT, buff=0.3)

            # Descrição
            desc_text = Text(desc, font="Monospace", font_size=14,
                            color=COR_MUTED, line_spacing=1.2)
            desc_text.next_to(ev, DOWN, aligned_edge=LEFT, buff=0.1)

            grupo = VGroup(ts, ponto, ev, desc_text)

            self.play(
                FadeIn(ts, shift=RIGHT * 0.3),
                GrowFromCenter(ponto),
                Write(ev),
                run_time=0.6,
            )
            self.play(FadeIn(desc_text), run_time=0.4)

            if cor == COR_DANGER:
                self.play(
                    Flash(ponto, color=COR_DANGER, flash_radius=0.3),
                    run_time=0.5,
                )

            y_pos -= 1.3
            self.wait(0.3)

        self.wait(1.0)

        # Solução
        solucao = VGroup(
            Text("SOLUÇÃO:", font="Monospace", font_size=24,
                 color=COR_GREEN, weight=BOLD),
            Text("VRLA Selada + BMS Online + Redundância N+1",
                 font="Monospace", font_size=20, color=COR_TEXT),
        ).arrange(RIGHT, buff=0.4)
        solucao.to_edge(DOWN, buff=0.5)

        caixa_sol = SurroundingRectangle(
            solucao, color=COR_GREEN, stroke_width=1.5, buff=0.2
        )
        self.play(Create(caixa_sol), FadeIn(solucao), run_time=0.8)
        self.wait(2)


class DiagramaUnifilar(Scene):
    """
    Cena 3 — Diagrama Unifilar animado do sistema 125Vcc
    Construção progressiva do diagrama
    Duração estimada: ~120 segundos
    """

    def construct(self):
        self.camera.background_color = COR_FUNDO

        # Título
        titulo = Text("DIAGRAMA UNIFILAR — 125Vcc",
                     font="Monospace", font_size=36,
                     color=COR_ACCENT, weight=BOLD)
        titulo.to_edge(UP, buff=0.3)
        self.play(Write(titulo), run_time=0.8)

        subtitulo = Text(
            "Rede CA → Carregador → Banco → Barra 125Vcc → Cargas Críticas",
            font="Monospace", font_size=16, color=COR_MUTED,
        )
        subtitulo.next_to(titulo, DOWN, buff=0.2)
        self.play(FadeIn(subtitulo), run_time=0.5)

        # ── NÍVEL 1 — REDE CA ─────────────────────────────────────
        box_ca = Rectangle(width=3.5, height=0.7,
                          color=COR_ACCENT, fill_color=COR_ACCENT,
                          fill_opacity=0.12)
        box_ca.move_to(UP * 2.8)
        label_ca = Text("REDE CA", font="Monospace", font_size=18,
                       color=COR_ACCENT, weight=BOLD)
        label_ca.move_to(box_ca)
        self.play(Create(box_ca), Write(label_ca), run_time=0.6)

        # ── NÍVEL 2 — CARREGADOR ─────────────────────────────────
        seta1 = Arrow(box_ca.get_bottom(), box_ca.get_bottom() + DOWN * 0.8,
                     color=COR_ORANGE, stroke_width=3)
        self.play(Create(seta1), run_time=0.4)

        box_carreg = Rectangle(width=3.5, height=0.7,
                              color=COR_ORANGE, fill_color=COR_ORANGE,
                              fill_opacity=0.12)
        box_carreg.next_to(seta1, DOWN, buff=0)
        label_c = Text("CARREGADOR CA/CC  (N+1)",
                      font="Monospace", font_size=16,
                      color=COR_ORANGE, weight=BOLD)
        label_c.move_to(box_carreg)
        self.play(Create(box_carreg), Write(label_c), run_time=0.6)

        # ── NÍVEL 3 — BANCOS VRLA ─────────────────────────────────
        # Banco A
        box_a = Rectangle(width=2.8, height=0.85,
                         color=COR_GREEN, fill_color=COR_GREEN,
                         fill_opacity=0.10)
        box_a.move_to(LEFT * 2.8 + UP * 0.3)
        label_a = VGroup(
            Text("BANCO A", font="Monospace", font_size=16,
                 color=COR_GREEN, weight=BOLD),
            Text("60 cél × 2V  |  VRLA",
                 font="Monospace", font_size=12, color=COR_MUTED),
        ).arrange(DOWN, buff=0.1).move_to(box_a)

        # Banco B
        box_b = Rectangle(width=2.8, height=0.85,
                         color=COR_GREEN, fill_color=COR_GREEN,
                         fill_opacity=0.10)
        box_b.move_to(RIGHT * 2.8 + UP * 0.3)
        label_b = VGroup(
            Text("BANCO B", font="Monospace", font_size=16,
                 color=COR_GREEN, weight=BOLD),
            Text("60 cél × 2V  |  VRLA",
                 font="Monospace", font_size=12, color=COR_MUTED),
        ).arrange(DOWN, buff=0.1).move_to(box_b)

        seta_a = Arrow(
            box_carreg.get_bottom() + LEFT * 0.8,
            box_a.get_top(),
            color=COR_GREEN, stroke_width=2,
        )
        seta_b = Arrow(
            box_carreg.get_bottom() + RIGHT * 0.8,
            box_b.get_top(),
            color=COR_GREEN, stroke_width=2,
        )

        self.play(
            Create(seta_a), Create(seta_b),
            Create(box_a), Create(box_b),
            run_time=0.7,
        )
        self.play(
            FadeIn(label_a), FadeIn(label_b),
            run_time=0.5,
        )

        # ── BARRA 125Vcc ──────────────────────────────────────────
        barra = Rectangle(width=10, height=0.45,
                         color=COR_ACCENT, fill_color=COR_ACCENT,
                         fill_opacity=0.20)
        barra.move_to(DOWN * 0.9)
        label_barra = Text("BARRA  125Vcc",
                          font="Monospace", font_size=18,
                          color=COR_ACCENT, weight=BOLD)
        label_barra.move_to(barra)

        seta_ba = Arrow(box_a.get_bottom(), barra.get_top() + LEFT * 2.5,
                       color=COR_GREEN, stroke_width=2)
        seta_bb = Arrow(box_b.get_bottom(), barra.get_top() + RIGHT * 2.5,
                       color=COR_GREEN, stroke_width=2)
        seta_bc = Arrow(box_carreg.get_bottom(), barra.get_top(),
                       color=COR_ORANGE, stroke_width=2)

        self.play(
            Create(seta_ba), Create(seta_bb), Create(seta_bc),
            run_time=0.5,
        )
        self.play(Create(barra), Write(label_barra), run_time=0.6)

        # Pulso na barra
        pulso = Rectangle(width=0, height=0.45,
                         fill_color=COR_ACCENT, fill_opacity=0.5,
                         stroke_width=0)
        pulso.move_to(barra.get_left())
        pulso.align_to(barra, LEFT)
        self.play(
            pulso.animate.stretch_to_fit_width(10).move_to(barra),
            run_time=0.8,
        )
        self.play(FadeOut(pulso), run_time=0.4)

        # ── CARGAS CRÍTICAS ───────────────────────────────────────
        cargas = [
            ("RELÉS\n50/51/87",  COR_DANGER, LEFT * 4.0),
            ("DISJ.\nTrip",      COR_DANGER, LEFT * 2.0),
            ("SIS\nESD",         COR_DANGER, ORIGIN),
            ("SCADA\nIHM",       COR_ACCENT, RIGHT * 2.0),
            ("ILUM.\nEmerg.",     COR_YELLOW, RIGHT * 4.0),
        ]

        setas_cargas = VGroup()
        caixas_cargas = VGroup()

        for nome, cor, pos in cargas:
            seta = Arrow(
                barra.get_bottom() + pos,
                barra.get_bottom() + pos + DOWN * 0.8,
                color=cor, stroke_width=2,
            )
            box_c = Rectangle(width=1.5, height=0.7,
                             color=cor, fill_color=cor,
                             fill_opacity=0.12)
            box_c.next_to(seta, DOWN, buff=0)
            lbl = Text(nome, font="Monospace", font_size=13,
                      color=cor, weight=BOLD)
            lbl.move_to(box_c)
            setas_cargas.add(seta)
            caixas_cargas.add(VGroup(box_c, lbl))

        self.play(
            *[Create(s) for s in setas_cargas],
            run_time=0.5,
        )
        for item in caixas_cargas:
            self.play(Create(item[0]), Write(item[1]), run_time=0.3)

        self.wait(1.5)

        # Autor
        autor = Text("Iderlan Freitas  —  Eng. Eletricista  |  IEEE 485 · NBR 15254",
                    font="Monospace", font_size=13, color=COR_MUTED)
        autor.to_edge(DOWN, buff=0.2)
        self.play(FadeIn(autor), run_time=0.5)
        self.wait(2)


class ComparativoBaterias(Scene):
    """
    Cena 4 — Comparativo: Chumbo-Ácido Aberto vs VRLA Selada
    Duração estimada: ~75 segundos
    """

    def construct(self):
        self.camera.background_color = COR_FUNDO

        titulo = Text("CHUMBO-ÁCIDO  vs  VRLA SELADA",
                     font="Monospace", font_size=34,
                     color=COR_ACCENT, weight=BOLD)
        titulo.to_edge(UP, buff=0.4)
        self.play(Write(titulo), run_time=0.8)

        # Cabeçalhos
        cab_pb = Text("⚠ Chumbo-Ácido Aberto",
                     font="Monospace", font_size=20, color=COR_DANGER)
        cab_vr = Text("✅ VRLA Selada",
                     font="Monospace", font_size=20, color=COR_GREEN)

        cab_pb.move_to(LEFT * 3.2 + UP * 1.8)
        cab_vr.move_to(RIGHT * 3.2 + UP * 1.8)

        linha_v = Line(UP * 2.5, DOWN * 3.5, color=COR_MUTED,
                      stroke_width=0.8, stroke_opacity=0.4)

        self.play(Write(cab_pb), Write(cab_vr), Create(linha_v), run_time=0.7)

        # Critérios
        criterios = [
            ("Emissão de H₂",       "ALTA — permanente",      "Mínima — recombinação",    COR_DANGER, COR_GREEN),
            ("Risco industrial",     "CRÍTICO",                "MUITO BAIXO",              COR_DANGER, COR_GREEN),
            ("Manutenção",           "Semanal / mensal",       "Semestral / anual",        COR_DANGER, COR_GREEN),
            ("Água destilada",       "NECESSÁRIA",             "NÃO necessária",           COR_DANGER, COR_GREEN),
            ("BMS integrado",        "Manual / laboratorial",  "Online — Modbus/SCADA",    COR_DANGER, COR_GREEN),
            ("Custo inicial",        "Menor",                  "30–50% maior",             COR_GREEN,  COR_YELLOW),
            ("Sensib. temperatura",  "Média",                  "Alta — >35°C degrada",     COR_GREEN,  COR_DANGER),
        ]

        y = 1.1
        for crit, val_pb, val_vr, cor_pb, cor_vr in criterios:
            # Critério
            tc = Text(crit, font="Monospace", font_size=15, color=COR_MUTED)
            tc.move_to(UP * y)

            # Valor PB
            tvp = Text(val_pb, font="Monospace", font_size=14,
                      color=cor_pb, weight=BOLD)
            tvp.move_to(LEFT * 3.2 + UP * y)

            # Valor VRLA
            tvv = Text(val_vr, font="Monospace", font_size=14,
                      color=cor_vr, weight=BOLD)
            tvv.move_to(RIGHT * 3.2 + UP * y)

            self.play(
                FadeIn(tc, shift=LEFT * 0.2),
                FadeIn(tvp, shift=RIGHT * 0.2),
                FadeIn(tvv, shift=LEFT * 0.2),
                run_time=0.35,
            )
            y -= 0.72

        self.wait(1.0)

        # Nota temperatura
        nota = VGroup(
            Text("⚠ VRLA: cada 10°C acima de 25°C → vida útil ÷ 2",
                 font="Monospace", font_size=16, color=COR_YELLOW),
            Text("Sala de baterias: A/C dedicado  25°C ±3°C (obrigatório)",
                 font="Monospace", font_size=15, color=COR_MUTED),
        ).arrange(DOWN, buff=0.2)
        nota.to_edge(DOWN, buff=0.4)

        caixa_nota = SurroundingRectangle(nota, color=COR_YELLOW,
                                          stroke_width=1, buff=0.2)
        self.play(Create(caixa_nota), FadeIn(nota), run_time=0.7)
        self.wait(2)


class DimensionamentoIEEE485(Scene):
    """
    Cena 5 — Dimensionamento do Banco pela IEEE 485
    Cálculo animado passo a passo
    Duração estimada: ~90 segundos
    """

    def construct(self):
        self.camera.background_color = COR_FUNDO

        titulo = Text("DIMENSIONAMENTO — IEEE 485",
                     font="Monospace", font_size=36,
                     color=COR_ACCENT, weight=BOLD)
        titulo.to_edge(UP, buff=0.4)
        self.play(Write(titulo), run_time=0.8)

        # Perfil de carga
        perfil_titulo = Text("Perfil de Carga — 3 Períodos",
                            font="Monospace", font_size=22,
                            color=COR_TEXT)
        perfil_titulo.next_to(titulo, DOWN, buff=0.5)
        self.play(FadeIn(perfil_titulo), run_time=0.5)

        periodos = [
            ("0 – 1h", "Emergência",    "80A",  "80 Ah",   COR_DANGER),
            ("1 – 5h", "Sustentado",    "45A",  "180 Ah",  COR_YELLOW),
            ("5 – 8h", "Mínimo",        "25A",  "75 Ah",   COR_GREEN),
        ]

        tabela = VGroup()
        for periodo, tipo, corrente, ah, cor in periodos:
            linha_tab = VGroup(
                Text(periodo,   font="Monospace", font_size=18, color=cor),
                Text(tipo,      font="Monospace", font_size=18, color=COR_TEXT),
                Text(corrente,  font="Monospace", font_size=18, color=cor, weight=BOLD),
                Text(ah,        font="Monospace", font_size=18, color=cor, weight=BOLD),
            ).arrange(RIGHT, buff=0.8)
            tabela.add(linha_tab)

        tabela.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        tabela.next_to(perfil_titulo, DOWN, buff=0.5)
        tabela.to_edge(LEFT, buff=1.5)

        for linha in tabela:
            self.play(FadeIn(linha, shift=RIGHT * 0.2), run_time=0.4)

        self.wait(0.5)

        # Total
        total_linha = Line(LEFT * 6, RIGHT * 0,
                          color=COR_MUTED, stroke_width=0.8)
        total_linha.next_to(tabela, DOWN, buff=0.2)
        total = VGroup(
            Text("TOTAL BRUTO:", font="Monospace", font_size=20,
                 color=COR_TEXT, weight=BOLD),
            Text("335 Ah", font="Monospace", font_size=24,
                 color=COR_ACCENT, weight=BOLD),
        ).arrange(RIGHT, buff=0.5)
        total.next_to(total_linha, DOWN, buff=0.2)
        total.to_edge(LEFT, buff=1.5)

        self.play(Create(total_linha), FadeIn(total), run_time=0.5)
        self.wait(0.5)

        # Fatores de correção
        fatores_titulo = Text("Fatores de Correção (IEEE 485):",
                            font="Monospace", font_size=18,
                            color=COR_ORANGE)
        fatores_titulo.to_edge(RIGHT, buff=0.5)
        fatores_titulo.shift(UP * 1.5)
        self.play(FadeIn(fatores_titulo), run_time=0.4)

        fatores = [
            ("Temperatura (25°C)", "× 1,00"),
            ("Envelhecimento",     "× 1,25"),
            ("Margem projeto",     "× 1,10"),
        ]

        fat_grupo = VGroup()
        for nome, valor in fatores:
            fl = VGroup(
                Text(nome,  font="Monospace", font_size=16, color=COR_TEXT),
                Text(valor, font="Monospace", font_size=16,
                     color=COR_YELLOW, weight=BOLD),
            ).arrange(RIGHT, buff=0.5)
            fat_grupo.add(fl)

        fat_grupo.arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fat_grupo.next_to(fatores_titulo, DOWN, buff=0.3)
        fat_grupo.to_edge(RIGHT, buff=0.5)

        for fl in fat_grupo:
            self.play(FadeIn(fl), run_time=0.3)

        self.wait(0.5)

        # Capacidade requerida
        cap_req = VGroup(
            Text("CAPACIDADE REQUERIDA:",
                 font="Monospace", font_size=20,
                 color=COR_GREEN, weight=BOLD),
            Text("461 Ah",
                 font="Monospace", font_size=36,
                 color=COR_GREEN, weight=BOLD),
            Text("60 células × 2,0V  |  VRLA / AGM",
                 font="Monospace", font_size=16,
                 color=COR_MUTED),
        ).arrange(DOWN, buff=0.2)
        cap_req.to_edge(DOWN, buff=0.5)
        cap_req.shift(RIGHT * 1.5)

        caixa_cap = SurroundingRectangle(cap_req, color=COR_GREEN,
                                         stroke_width=1.5, buff=0.25)
        self.play(Create(caixa_cap), FadeIn(cap_req), run_time=0.8)
        self.wait(2)

        # Assinatura
        ass = Text(
            "Iderlan Freitas  —  Eng. Eletricista  |  NBR 15254 · IEEE 485",
            font="Monospace", font_size=13, color=COR_MUTED,
        )
        ass.to_edge(DOWN, buff=0.15)
        self.play(FadeIn(ass), run_time=0.4)
        self.wait(1.5)
