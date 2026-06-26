# Plano de Aula 01: O Ciclo Analítico e a Tradução do Problema de Negócio

**Tema do Showcase:** Análise de Fraudes (Dados Desbalanceados, Ética e Falsos Positivos)
**Duração Estimada:** 3 Horas e 15 Minutos (19h00 às 22h15, com intervalo)
**Público-Alvo:** Perfil Executivo / Jurídico (Advogados, Procuradores, Servidores, Gestores)

---

## Estrutura da Aula (Cronograma: 19h00 às 22h15)

### 1. Abertura e Alinhamento Executivo (19h00 - 19h30)
*   **(19h00 - 19h10) Boas Vindas:** Apresentação da disciplina e da metodologia (Ninguém vai codar, todos vão analisar e decidir).
*   **(19h10 - 19h20) O Problema Real:** Introduza o caso da aula. *"Imaginem que somos diretores de compliance de um banco ou órgão público. Identificar fraudes é fácil quando você olha um caso por dia, mas e quando você tem 5 milhões de transações diárias?"*
*   **(19h20 - 19h30) Teoria (Baseado em Foster Provost):** Explique que a Ciência de Dados começa ANTES dos dados. Começa definindo o problema: *"Qual é o custo de aprovar uma fraude versus o custo de bloquear um cliente legítimo?"*

### 2. Quiz Socrative #1: Tradução do Problema (19h30 - 19h45)
*(Peer Instruction: Alunos respondem. Se < 80% acerto, 5 min de Breakout Rooms para debaterem)*
> **Questão 1 (Foco em Estratégia - Foster Provost)**
> Qual deve ser o passo número um, antes de abrirmos qualquer software ou escrevemos código em Python, ao iniciarmos um projeto analítico para investigar desvios em contratos públicos?
> *   [A] Limpar e tratar a base de dados usando bibliotecas avançadas. *(Distrator técnico)*
> *   [B] Aplicar algoritmos de inteligência artificial de fronteira para encontrar os padrões soltos. *(Distrator de "hype")*
> *   **[C] Traduzir o problema de negócio e definir exatamente qual será a métrica de sucesso da análise. (CORRETA)**
> *   [D] Contratar mais engenheiros de dados para criar um cluster Hadoop. *(Distrator burocrático)*

### 3. O Showcase Prático em Python - Parte 1 (19h45 - 20h30)
*(Compartilhamento de tela do Notebook Jupyter)*
*   **(19h45 - 20h05) Aquisição e Entendimento dos Dados (Pandas):** 
    *   Mostre o `df.head()` e traduza para eles o que significa cada linha (uma transação).
*   **(20h05 - 20h30) Estatística e Limpeza:** 
    *   Mostre o `df.describe()`. Explique como a estatística clássica nos ajuda a encontrar comportamentos anômalos.
    *   Rode um `df['fraude'].value_counts()`. Mostre que 99.8% das transações são legítimas e 0.2% são fraudes.

### INTERVALO (20h30 - 20h45)

### 4. O Showcase Prático em Python - Parte 2 (20h45 - 21h00)
*   **(20h45 - 21h00) A Armadilha da Acurácia:** 
    *   *Gatilho Didático:* Provoque os alunos. *"Se eu criar um modelo burro que diz que NINGUÉM é fraude, ele terá 99.8% de acerto (Acurácia). O chefe ficaria feliz com 99% de acerto? Não, o banco iria à falência!"*

### 5. Quiz Socrative #2: Dados Desbalanceados (21h00 - 21h15)
*(Peer Instruction: Alunos respondem. Se < 80% acerto, 5 min de Breakout Rooms para debaterem)*
> **Questão 2 (Foco no Showcase - Dados Desbalanceados)**
> Em nosso estudo de caso de cartões de crédito, descobrimos que 99% das transações são normais e apenas 1% é fraude. Um desenvolvedor entrega um modelo de Inteligência Artificial para você, orgulhoso por ter atingido **99% de Acurácia global**. Como gestor e tomador de decisão, qual deve ser a sua reação?
> *   **[A] Rejeitar o modelo, pois um sistema que chuta que "ninguém é fraude" também terá 99% de acurácia, mas não serve para o nosso propósito de negócio. (CORRETA)**
> *   [B] Aprovar imediatamente, afinal 99% de precisão estatística é a meta de ouro para qualquer operação financeira. *(Pegadinha perigosa)*
> *   [C] Aprovar, desde que o modelo tenha sido programado em Python e rode em nuvem. *(Distrator vazio)*
> *   [D] Rejeitar, porque modelos de detecção de fraude exigem obrigatoriamente 100% de acurácia devido a leis de compliance. *(Falsa premissa, nenhum modelo acerta 100%)*

### 6. O Showcase Prático em Python - Parte 3 (21h15 - 21h35)
*   **(21h15 - 21h35) A Resolução do ML (Matriz de Confusão):** 
    *   Rode o modelo (Árvore de Decisão) e mostre a **Matriz de Confusão**. 
    *   *Foco no perfil jurídico:* Discuta a diferença dolorosa entre o **Falso Positivo** (bloquear cartão do cliente) e o **Falso Negativo** (deixar a fraude passar).

### 7. Quiz Socrative #3: O Custo do Erro Jurídico (21h35 - 21h50)
*(Peer Instruction: Alunos respondem. Se < 80% acerto, 5 min de Breakout Rooms)*
> **Questão 3 (Foco Jurídico / Gestão - Matriz de Confusão)**
> Ao ajustar a "sensibilidade" do seu algoritmo antifraude, você é confrontado com um dilema. Se aumentar muito a sensibilidade, o que inevitavelmente acontecerá no mundo real e que impactará o departamento jurídico/SAC?
> *   [A] O modelo ficará lento e os servidores custarão mais caro. *(Distrator técnico)*
> *   **[B] Aumentarão os "Falsos Positivos", bloqueando injustamente clientes honestos, o que gerará atritos de consumo e processos judiciais. (CORRETA)**
> *   [C] O número de Falsos Negativos (fraudadores passando impunes) vai aumentar drasticamente. *(Conceito invertido)*
> *   [D] A acurácia do modelo subirá para 100%, agradando a diretoria executiva. *(Mito do ML)*

### 8. Fechamento e Encerramento (21h50 - 22h15)
*   **(21h50 - 22h10) Resumo e Debates Jurídicos:** Com base nos erros das questões 2 e 3, chame os Advogados/Procuradores da turma para explicarem a dor de cabeça legal de um falso positivo. Ancore o código na vivência deles.
*   **(22h10 - 22h12) Conclusões da Aula:** O Python e a Estatística são apenas o "motor". O volante é a decisão humana. 
*   **(22h12 - 22h15) Gancho para a Aula 2:** *"Hoje vocês viram o trabalho pesado do Cientista de Dados. Mas e se uma IA Generativa pudesse ler a tabela inteira e já entregar o insight? Esse será o choque de produtividade da nossa próxima aula!"*
