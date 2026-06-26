# Plano de Aula 02: IA Generativa como Assistente e Noções de ML/Big Data

**Tema do Showcase:** Análise em Tempo Real de Ouvidoria/SAC (Streaming, Streamlit e NLP)
**Duração Estimada:** 3 Horas e 15 Minutos (19h00 às 22h15, com intervalo)
**Público-Alvo:** Perfil Executivo / Jurídico (Advogados, Procuradores, Servidores, Gestores)

---

## Estrutura da Aula — 5 Módulos (Teoria → Quiz → Prática)

### Módulo 1 | Fundação de Big Data (19h00 – 19h45) — 45 min

**Slides:** S3 (Abertura) → S4 (Big Data) → S5 (Batch/Streaming) → S6 (Quiz#1)

| Minuto | Ação | Recurso |
|---|---|---|
| 19h00-19h08 | **Abertura:** O visual abstract exibido na capa já situou os alunos no caso de fraude. Ponte: "Lá olhamos para uma foto estática do passado. Mas e o mundo real?" Apresentar o problema do tempo real e a inércia administrativa. | S3 |
| 19h08-19h16 | **Big Data:** 3Vs (Volume, Velocidade, Variedade). A explosão de dados não-estruturados. Impossibilidade de leitura humana. | S4 |
| 19h16-19h30 | **Batch vs Streaming:** Comparação lado a lado. Batch = relatório diário, baixo custo, alta latência. Streaming = decisão em ms, reação imediata a crises. | S5 |
| 19h30-19h42 | **Quiz#1 (Socrative):** 5 opções — 3 plausíveis (híbrida Batch+plantão, Streaming, Power BI 4h). Peer Instruction se < 80% acerto. Resposta: [C]. | S6 |
| 19h42-19h45 | **Prática rápida:** Abrir `reclamacoes_simuladas.json` — ver as 10 reclamações, discutir volume e variedade. | Notebook Cell 1 |

> **Gatilho de transição:** *"Acabamos de ver a arquitetura. Mas quem vai ler esses 10 mil textos por dia? É aqui que entra a IA como assistente."*

---

### Módulo 2 | IA como Assistente + Demo ao Vivo (19h45 – 20h30) — 45 min

**Slides:** S7 (IA Assistente) → S8 (Código) → S9 (Negócios) → Streamlit ao vivo

| Minuto | Ação | Recurso |
|---|---|---|
| 19h45-19h52 | **IA como Assistente:** Não substitui — acelera. Co-pilotagem humano-máquina. Diálogo fluido com dados. Foco estratégico. | S7 |
| 19h52-19h58 | **Assistente de Código:** Democratização do desenvolvimento. IAs geram scripts Python. Protótipos em minutos. O analista desenha a regra; a IA cuida da sintaxe. | S8 |
| 19h58-20h05 | **Assistente de Negócios:** Triagem de e-mails, rascunho de minutas, tradução de métricas em relatórios executivos. Redução de horas para segundos. | S9 |
| 20h05-20h20 | **Demo Streamlit ao vivo:** Abrir navegador com o dashboard rodando. Gráficos em tempo real. *"30 linhas de código — sem fábrica de software."* Mostrar `app.py`: estrutura enxuta, componentes reativos. | S14 + S15 (apoio visual) |
| 20h20-20h30 | **Prática:** Carregar HuggingFace pipeline (ou ver fallback heurístico). Instanciar `ClassificadorOuvidoria`. | Notebook Cells 2 + 3 |

---

### INTERVALO (20h30 – 20h45)

---

### Módulo 3 | NLP — O Cérebro da IA (20h45 – 21h25) — 40 min

**Slides:** S10 (Caso de Negócio) → S11 (NLP) → S12 (Triagem) → S13 (Quiz#2)

| Minuto | Ação | Recurso |
|---|---|---|
| 20h45-20h52 | **Caso de Negócio:** Funil de triagem — milhares de mensagens entram, casos críticos são filtrados. O gargalo jurídico da não-resposta. | S10 |
| 20h52-21h02 | **NLP:** Pipeline texto bruto → sentimento + risco jurídico. Modelos multilíngues leves. Extração de semântica e intenção. Exemplo: "Vou processar vocês!" → Risco 95%, Sentimento Negativo. | S11 |
| 21h02-21h10 | **Triagem em escala:** IA não substitui o advogado — filtra e direciona. Foco humano onde há gravidade. Escalabilidade sob picos de demanda. | S12 |
| 21h10-21h22 | **Quiz#2 (Socrative):** 5 opções — 3 meias-soluções plausíveis (Ctrl+F de palavras, NPS sem risco, chatbot de desculpas). Peer Instruction se < 80% acerto. Resposta: [D]. | S13 |
| 21h22-21h25 | **Prática:** Classificar as 10 reclamações com `classificar_reclamacao()`. Filtrar alertas vermelhos (risco ≥ 90%). Resultado esperado: 3 alertas (IDs #1, #6, #9). | Notebook Cells 4 + 5 |

---

### Módulo 4 | Decisão e Alerta (21h25 – 21h45) — 20 min

**Slides:** S16 (Métricas) → S17 (Custo do Erro) → S18 (Alerta Vermelho)

| Minuto | Ação | Recurso |
|---|---|---|
| 21h25-21h30 | **Métricas:** Precision vs Recall no contexto jurídico. Precisão = evitar alarmes falsos. Recall = não deixar ameaças passarem. Trade-off depende da capacidade operacional. | S16 |
| 21h30-21h35 | **Custo do Erro:** Falso Positivo = bloqueio indevido, atrito, dano moral. Falso Negativo = litígio não detectado, prejuízo financeiro. | S17 |
| 21h35-21h40 | **Alerta Vermelho:** Gatilho >90%. Notificação visual no painel. Fluxo emergencial de mediação. A IA generativa pode inclusive redigir a minuta de acordo preventivo. | S18 |
| 21h40-21h45 | **Prática:** Gerar minuta de acordo para o 1º alerta vermelho com `gerar_minuta_acordo()`. (Opcional: voltar ao Streamlit, clicar "Gerar Minuta", mostrar fluxo de contato.) | Notebook Cell 6 |

---

### Módulo 5 | Mudança Organizacional (21h45 – 22h15) — 30 min

**Slides:** S19 (Reativo/Proativo) → S20 (Quiz#3) → S21 (Takeaways)

| Minuto | Ação | Recurso |
|---|---|---|
| 21h45-21h50 | **Reativo vs Proativo:** Dois fluxos comparados. Reativo: reclamação → silêncio → processo (custo alto). Proativo: reclamação → alerta → acordo (custo baixo). | S19 |
| 21h50-22h02 | **Quiz#3 (Socrative):** 5 opções — 4 contêm erros sutis (elimina revisão humana, 100% precisão, decisão ao algoritmo, elimina atendentes). A correta é a única que descreve mudança cultural, não operacional. Peer Instruction. Resposta: [B]. | S20 |
| 22h02-22h07 | **Debate guiado:** *"Quem aqui já descobriu um problema operacional 30 dias depois, quando o relatório em Excel ficou pronto?"* Conectar com a experiência dos alunos gestores. | — |
| 22h07-22h12 | **Takeaways:** Redução de latência. Humano na decisão. Acesso universal (do Procurador experiente ao profissional em início de carreira). Próxima aula: Storytelling e Casos Finais. | S21 |
| 22h12-22h15 | **Gancho:** *"Nestas duas aulas eu mostrei projetos prontos. Na Aula Final: Storytelling e orientações para os Casos Finais. Até lá!"* | — |

---

## Mapa Rápido: Slides, Quizzes e Notebook

| Módulo | Slides | Quiz | Notebook |
|---|---|---|---|
| 1. Fundação | S3, S4, S5 | S6 (Quiz#1) | Cell 1 — carregar JSON |
| 2. IA Assistente | S7, S8, S9 | — (prática = demo) | Cells 2+3 — HF + Classificador |
| 3. NLP | S10, S11, S12 | S13 (Quiz#2) | Cells 4+5 — classificar + alertas |
| 4. Decisão | S16, S17, S18 | — (prática = minuta) | Cell 6 — minuta de acordo |
| 5. Mudança | S19 | S20 (Quiz#3) | — |
| Fechamento | S21 | — | — |
