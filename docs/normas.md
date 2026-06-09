# 📋 Normas e Regulamentos Aplicáveis

## Sistema de Fonte Segura 125Vcc — Industrial

---

### Normas Brasileiras (ABNT)

| Norma | Título | Aplicação |
|-------|--------|-----------|
| **NBR 15254** | Acumuladores elétricos chumbo-ácido estacionários — Dimensionamento | Cálculo da capacidade do banco |
| **NBR 15389** | Acumuladores elétricos estacionários de chumbo-ácido regulados por válvula (VRLA) — Instalação e montagem | Instalação de bancos VRLA |
| **NBR 8769** | Equipamentos elétricos — Faixa de tensão | Operação 80–110% Vn |
| **NBR 14039** | Instalações elétricas de média tensão | Subestações e distribuição |
| **NBR 10004** | Resíduos sólidos — Classificação | Descarte Classe I — baterias |

---

### Normas Internacionais (IEEE)

| Norma | Título | Aplicação |
|-------|--------|-----------|
| **IEEE 485** | Recommended Practice for Sizing Lead-Acid Batteries for Stationary Applications | Dimensionamento — método Ampère-Hora |
| **IEEE 1187** | Recommended Practice for Installation Design and Installation of Valve-Regulated Lead-Acid Batteries for Stationary Applications | Instalação de VRLA |
| **IEEE 1188** | Recommended Practice for Maintenance, Testing, and Replacement of Valve-Regulated Lead-Acid Batteries for Stationary Applications | Manutenção VRLA |
| **IEEE 450** | Recommended Practice for Maintenance, Testing, and Replacement of Vented Lead-Acid Batteries for Stationary Applications | Manutenção chumbo-ácido aberto |

---

### Normas Regulamentadoras (MTE)

| NR | Título | Aplicação |
|----|--------|-----------|
| **NR-10** | Segurança em Instalações e Serviços em Eletricidade | Trabalho com baterias e sistemas elétricos |
| **NR-20** | Segurança e Saúde no Trabalho com Inflamáveis e Combustíveis | Salas de bateria com H₂ |
| **NR-35** | Trabalho em Altura | Instalação em racks elevados |

---

### Normas Internacionais de Segurança

| Norma | Título | Aplicação |
|-------|--------|-----------|
| **IEC 61511** | Functional safety — Safety Instrumented Systems | SIS/ESD alimentado por 125Vcc |
| **IEC 62485-2** | Safety requirements for secondary batteries — Part 2: Stationary batteries | Segurança geral |

---

### Regulamentações Setoriais

| Documento | Emissor | Aplicação |
|-----------|---------|-----------|
| **Procedimentos de Rede** | ONS | Autonomia mínima 5h para auxiliares CC |
| **CONAMA 401/2008** | CONAMA | Logística reversa de baterias |

---

### Parâmetros Normativos Chave

#### NBR 8769 — Faixa de Tensão
```
Tensão nominal:     125Vcc
Tensão mínima:       100Vcc  (80% de 125V)
Tensão máxima:       137,5Vcc (110% de 125V)
Tensão flutuação:    130,2Vcc (2,17V/célula × 60)
Tensão equalização:  144,0Vcc (2,40V/célula × 60)
```

#### IEEE 485 — Fatores de Dimensionamento
```
Fator temperatura (25°C):    1,00
Fator temperatura (30°C):    1,11
Fator temperatura (35°C):    1,25
Fator envelhecimento:        1,25  (25% reserva fim de vida)
Fator margem de projeto:     1,10  (10% margem)
```

#### Regra de Arrhenius — VRLA e Temperatura
```
Cada 10°C acima de 25°C → vida útil reduzida à metade
25°C → 100% da vida útil
35°C → 50% da vida útil
45°C → 25% da vida útil
```
