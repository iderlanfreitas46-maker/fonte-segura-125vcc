# ⚡ Fonte Segura 125Vcc — Sistema de Corrente Contínua Industrial

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![Manim](https://img.shields.io/badge/Manim-Community-green?logo=manim)](https://www.manim.community/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)](https://jupyter.org)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Iderlan%20Freitas-blue?logo=linkedin)](https://linkedin.com/in/iderlan-freitas)

> **Estudo técnico completo sobre sistemas de fonte segura 125Vcc em instalações industriais.**  
> Animações educativas com Manim, notebooks Jupyter e diagramas técnicos.

---

## 📋 Sobre o Projeto

Este repositório contém um estudo técnico aprofundado sobre o **sistema de corrente contínua 125Vcc** — a espinha dorsal da proteção elétrica industrial.

O sistema 125Vcc é responsável por alimentar:
- 🔴 Relés de proteção (50/51, 87T, 21, 27)
- 🔴 Bobinas de abertura/fechamento de disjuntores
- 🔴 SIS/ESD — Sistema Instrumentado de Segurança (IEC 61511)
- 🔵 SCADA / IHM — Supervisório e interfaces de operação
- 🔵 Telecomunicações de emergência
- 💡 Iluminação de emergência (NR-10 / NR-20)

---

## 🎬 Animações (Manim)

| Cena | Descrição | Arquivo |
|------|-----------|---------|
| `FonteSeguraIntro` | O que é a Fonte Segura 125Vcc | `animations/intro_fonte_segura.py` |
| `FalhaDoSistema` | Simulação de falha em cascata | `animations/falha_sistema.py` |
| `DiagramaUnifilar` | Diagrama unifilar animado | `animations/diagrama_unifilar.py` |
| `ComparativoBaterias` | Chumbo-ácido vs VRLA | `animations/comparativo_baterias.py` |
| `DimensionamentoIEEE` | Cálculo IEEE 485 animado | `animations/dimensionamento_ieee485.py` |

### Renderizar animações

```bash
# Qualidade baixa (desenvolvimento)
manim -pql animations/intro_fonte_segura.py FonteSeguraIntro

# Qualidade alta (produção)
manim -pqh animations/intro_fonte_segura.py FonteSeguraIntro

# Todas as cenas
manim -pqh animations/intro_fonte_segura.py
```

---

## 📓 Notebooks Jupyter

| Notebook | Descrição |
|----------|-----------|
| `01_parametros_sistema.ipynb` | Parâmetros e cálculos do banco |
| `02_curva_descarga.ipynb` | Simulação da curva de descarga |
| `03_dimensionamento_ieee485.ipynb` | Dimensionamento completo IEEE 485 |
| `04_diagrama_unifilar.ipynb` | Diagrama unifilar interativo |
| `05_comparativo_tecnologias.ipynb` | VRLA vs Chumbo-ácido |
| `06_roi_financeiro.ipynb` | Análise financeira e ROI |
| `07_cronograma_implantacao.ipynb` | Gantt de implantação |

```bash
jupyter notebook notebooks/
```

---

## 🗂️ Estrutura do Repositório

```
fonte-segura-125vcc/
│
├── animations/                  # Cenas Manim
│   ├── intro_fonte_segura.py    # Introdução ao sistema
│   ├── falha_sistema.py         # Simulação de falha
│   ├── diagrama_unifilar.py     # Diagrama animado
│   ├── comparativo_baterias.py  # Comparativo tecnológico
│   └── dimensionamento_ieee485.py # Cálculo IEEE 485
│
├── notebooks/                   # Jupyter Notebooks
│   ├── 01_parametros_sistema.ipynb
│   ├── 02_curva_descarga.ipynb
│   ├── 03_dimensionamento_ieee485.ipynb
│   ├── 04_diagrama_unifilar.ipynb
│   ├── 05_comparativo_tecnologias.ipynb
│   ├── 06_roi_financeiro.ipynb
│   └── 07_cronograma_implantacao.ipynb
│
├── assets/
│   ├── images/                  # Imagens e figuras
│   └── diagrams/                # Diagramas técnicos
│
├── scripts/
│   ├── gerar_pdf.py             # Geração do relatório PDF
│   ├── terminal_125vcc.py       # Interface TUI (Rich)
│   └── calculos_ieee485.py      # Funções de cálculo
│
├── docs/
│   ├── normas.md                # Normas aplicáveis
│   ├── glossario.md             # Glossário técnico
│   └── referencias.md           # Referências
│
├── media/                       # Vídeos gerados pelo Manim
│
├── requirements.txt             # Dependências Python
├── environment.yml              # Ambiente Conda
└── README.md                    # Este arquivo
```

---

## ⚙️ Instalação

### Opção 1 — Conda (Anaconda) — Recomendado

```bash
conda env create -f environment.yml
conda activate fonte-segura-125vcc
```

### Opção 2 — pip

```bash
pip install -r requirements.txt
```

### Dependências do sistema (para Manim)

**Windows (Chocolatey):**
```bash
choco install ffmpeg miktex
```

**Linux:**
```bash
sudo apt install ffmpeg texlive-latex-base
```

---

## 📐 Normas Aplicáveis

| Norma | Escopo |
|-------|--------|
| **NBR 15254** | Dimensionamento de acumuladores chumbo-ácido |
| **NBR 15389** | Instalação de baterias VRLA seladas |
| **NBR 8769** | Faixa de operação 80–110% Vn |
| **IEEE 485** | Dimensionamento de bancos estacionários |
| **IEEE 1188** | Manutenção de baterias VRLA |
| **NR-10** | Segurança em instalações elétricas |
| **NR-20** | Segurança com líquidos combustíveis |
| **ONS** | Autonomia mínima 5h para auxiliares CC |
| **IEC 61511** | Segurança funcional SIS/ESD |

---

## 👤 Autor

**Iderlan Freitas**  
Engenheiro Eletricista — Sistemas de Potência e Controle  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?logo=linkedin&logoColor=white)](https://linkedin.com/in/iderlan-freitas)

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 🙏 Referências e Inspiração

- [Angelo Hafner](https://github.com/angelohafner) — Animações técnicas com Manim para engenharia elétrica
- [3Blue1Brown / Manim](https://github.com/3b1b/manim) — Engine de animação matemática
- [Manim Community](https://www.manim.community/) — Versão comunitária do Manim
