# Gabarito Oficial dos Quizzes — Aula 01: O Ciclo Analítico

Este documento apresenta as respostas corretas, justificativas pedagógicas detalhadas e análises dos distratores para os três quizzes interativos aplicados no Socrative durante a Aula 01.

---

## 🎯 Quiz #1: Tradução do Problema (Estratégia e Escopo)

### Pergunta
Qual deve ser o passo número um, antes de abrirmos qualquer software ou escrevermos código em Python, ao iniciarmos um projeto analítico para investigar desvios em contratos públicos?

### Alternativas
- [A] Limpar e tratar a base de dados usando bibliotecas avançadas.
- [B] Aplicar algoritmos de inteligência artificial de fronteira para encontrar os padrões soltos.
- **[C] Traduzir o problema de negócio e definir exatamente qual será a métrica de sucesso da análise. (CORRETA)**
- [D] Contratar mais engenheiros de dados para criar um cluster Hadoop.

### 📝 Justificativa Detalhada
- **Por que a [C] está Correta?**
  De acordo com a metodologia de Ciência de Dados para Negócios (baseada em Foster Provost), o ciclo analítico obrigatoriamente se inicia no entendimento e na tradução do problema de negócio. Sem definir o objetivo estratégico e a métrica de sucesso (ex: "reduzir desvios em contratos em 15% minimizando auditorias inúteis"), qualquer código ou processamento estatístico subsequente será executado sem rumo, gerando análises desconectadas da realidade institucional.
- **Análise dos Distratores**:
  - **[A] é incorreta (Distrator Técnico)**: O tratamento e a limpeza dos dados só podem ser feitos de forma inteligente quando sabemos quais perguntas os dados precisam responder. Caso contrário, perde-se tempo tratando variáveis irrelevantes.
  - **[B] é incorreta (Distrator de Hype)**: Aplicar modelos complexos diretamente (o "chute tecnológico") sem definir o escopo é o erro mais comum em IA, gerando overfitting e métricas sem valor operacional.
  - **[D] é incorreta (Distrator Burocrático)**: A contratação de infraestrutura (Hadoop, Big Data) é um investimento de engenharia que não resolve a formulação lógica do problema analítico em si.

---

## ⚖️ Quiz #2: Dados Desbalanceados (A Armadilha da Acurácia)

### Pergunta
Em nosso estudo de caso de cartões de crédito, descobrimos que 99% das transações são normais e apenas 1% é fraude. Um desenvolvedor entrega um modelo de Inteligência Artificial para você, orgulhoso por ter atingido **99% de Acurácia global**. Como gestor e tomador de decisão, qual deve ser a sua reação?

### Alternativas
- **[A] Rejeitar o modelo, pois um sistema que chuta que "ninguém é fraude" também terá 99% de acurácia, mas não serve para o nosso propósito de negócio. (CORRETA)**
- [B] Aprovar imediatamente, afinal 99% de precisão estatística é a meta de ouro para qualquer operação financeira.
- [C] Aprovar, desde que o modelo tenha sido programado em Python e rode em nuvem.
- [D] Rejeitar, porque modelos de detecção de fraude exigem obrigatoriamente 100% de acurácia devido a leis de compliance.

### 📝 Justificativa Detalhada
- **Por que a [A] está Correta?**
  A acurácia global é o percentual de acertos gerais do modelo. Em bases altamente desbalanceadas (como 99% legítimos e 1% fraude), um classificador burro/ingênuo (*Dummy*) que simplesmente prevê que todas as transações são legítimas atingirá exatamente 99% de acurácia sem nunca detectar uma única fraude. O modelo é inútil para o negócio porque o custo de não detectar fraudes (Falsos Negativos) continua intacto, apesar do número bonito de acurácia.
- **Análise dos Distratores**:
  - **[B] é incorreta (Pegadinha Gerencial)**: 99% parece um número excelente em cenários balanceados (como cara ou coroa), mas é enganoso em eventos raros. Confunde a taxa bruta de acerto com a eficácia de detecção do evento de interesse.
  - **[C] é incorreta (Distrator Vazio)**: A linguagem de programação (Python) ou a infraestrutura (nuvem) são meios de execução, mas não corrigem a falha lógica da métrica de avaliação utilizada.
  - **[D] é incorreta (Falsa Premissa)**: Nenhum modelo de IA com dados reais atinge 100% de acerto. A gestão de compliance deve focar em governança de riscos e calibração de limites aceitáveis, não em utopia estatística.

---

## 🔨 Quiz #3: O Custo do Erro Jurídico (Threshold e Matriz de Confusão)

### Pergunta
Ao ajustar a "sensibilidade" do seu algoritmo antifraude, você é confrontado com um dilema. Se aumentar muito a sensibilidade, o que inevitavelmente acontecerá no mundo real e que impactará o departamento jurídico/SAC?

### Alternativas
- [A] O modelo ficará lento e os servidores custarão mais caro.
- **[B] Aumentarão os "Falsos Positivos", bloqueando injustamente clientes honestos, o que gerará atritos de consumo e processos judiciais. (CORRETA)**
- [C] O número de Falsos Negativos (fraudadores passando impunes) vai aumentar drasticamente.
- [D] A acurácia do modelo subirá para 100%, agradando a diretoria executiva.

### 📝 Justificativa Detalhada
- **Por que a [B] está Correta?**
  A sensibilidade (*recall*) mede a capacidade do modelo de capturar fraudes reais. Para capturar quase todas as fraudes, o modelo precisa se tornar mais agressivo, diminuindo o seu nível de tolerância (*threshold*). Isso faz com que transações legítimas atípicas caiam na malha fina. Consequentemente, o número de **Falsos Positivos** (bloqueios indevidos) dispara. No mundo real, bloquear indevidamente a compra de um cliente honesto gera constrangimento e atrito de consumo, gerando responsabilidade civil objetiva por falha no serviço (Código de Defesa do Consumidor) e enxurradas de processos por danos morais.
- **Análise dos Distratores**:
  - **[A] é incorreta (Distrator Técnico)**: O ajuste de sensibilidade altera apenas o limiar matemático de decisão (`threshold`), não alterando a complexidade computacional ou o tempo de execução do modelo.
  - **[C] é incorreta (Conceito Invertido)**: Ao aumentar a sensibilidade, o modelo detecta mais fraudadores, o que significa que o número de Falsos Negativos (fraudadores impunes) na verdade diminui.
  - **[D] é incorreta (Mito da Perfeição)**: Aumentar a sensibilidade a níveis extremos destrói a acurácia global e a precisão do modelo devido ao aumento maciço de falsos alarmes.
