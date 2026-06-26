# Showcase Aula 01: O Ciclo Analítico e a Tradução do Problema de Negócio

Este repositório contém o material prático e a documentação para a **Aula 01** da disciplina **Apresentação de Casos e Projetos** do MBA em Inteligência Artificial e Ciência de Dados (IDP).

O caso de uso aborda a **Detecção de Fraudes em Cartão de Crédito**, com foco em dados altamente desbalanceados e na tomada de decisões estratégicas sobre os custos do erro (Falsos Positivos vs. Falsos Negativos).

---

## 📂 Estrutura do Diretório

```text
caso_pratico_python/
├── dados/
│   └── brutos/
│       └── creditcard.csv     # Dataset real de transações do Kaggle (~144 MB)
├── notebooks/
│   └── showcase_analise_fraudes.ipynb  # Notebook Jupyter principal com storytelling
├── scripts/
│   ├── download_data.py       # Script para baixar o dataset caso não esteja presente
│   └── criar_notebook.py      # Script utilitário gerador do notebook
├── README.md                  # Este guia pedagógico e técnico
└── requirements.txt           # Dependências necessárias do Python
```

---

## 🚀 Como Preparar e Executar a Aula

### 1. Requisitos de Ambiente
Certifique-se de ter um ambiente virtual ativo e instale as dependências:
```bash
# Com o seu ambiente virtual ativo (.venv), instale as bibliotecas
pip install -r requirements.txt
```

### 2. Rodar o Notebook
Inicie o Jupyter Lab / Jupyter Notebook e abra o arquivo `notebooks/showcase_analise_fraudes.ipynb`:
```bash
jupyter notebook notebooks/showcase_analise_fraudes.ipynb
```
*Dica pedagógica:* Antes do início da aula, certifique-se de executar **Kernel -> Restart & Run All** para validar que todas as saídas de gráficos e tabelas estão pré-carregadas e prontas para exibição.

---

## 👨‍🏫 Guia de Condução e Storytelling Didático

Esta aula é direcionada a alunos com **Perfil Executivo e Jurídico** (advogados, gestores, analistas de compliance). O objetivo **não é ensiná-los a programar**, mas sim ensiná-los a **interpretar, auditar e decidir com base em dados**.

Abaixo está o roteiro de integração entre a prática em Python (Notebook) e as atividades interativas (Quizzes Socrative).

### Passo 1: Abertura e Tradução do Problema (19h00 - 19h30)
*   **Narrativa:** Defina o problema antes de olhar para o código. Questione os alunos: *"Qual o impacto para a empresa se liberarmos uma transação fraudulenta? E se bloquearmos o cartão de um cliente legítimo por engano?"*
*   **📚 Quiz Socrative #1:** Execute a questão sobre o primeiro passo de um projeto de ciência de dados. A resposta correta deve ser a **Tradução do problema de negócio e definição da métrica de sucesso**.

### Passo 2: Aquisição e Entendimento (19h45 - 20h30)
*   **Showcase Python (Parte 1):** Abra o notebook e mostre o `df_transacoes.head()`.
    *   *Ponto de Atenção:* Explique que o banco anonimizou as variáveis `V1` a `V28` via PCA para proteger a privacidade dos titulares das contas. Isso ajuda o gestor a focar na análise das métricas e não em tentar adivinhar o significado de cada coluna de comportamento privado.
*   **Estatística Descritiva:** Mostre o `df_transacoes['Amount'].describe()`. Destaque os valores das transações (média de ~88 Euros, mas com máximo de 25.691 Euros).
*   **O Grande Desbalanceamento:** Mostre o `df_transacoes['Class'].value_counts()`. Demonstre que **99,82%** das transações são legítimas e apenas **0,172%** são fraudes.

### Passo 3: A Armadilha da Acurácia (20h45 - 21h00)
*   **Showcase Python (Parte 2):** Provoque a turma. *"Se meu modelo disser que ninguém é fraude, qual será o percentual de acerto?"*
*   Execute as células do **Modelo Ingênuo** (`DummyClassifier`). O resultado será de **99,82% de acurácia global**.
*   **📚 Quiz Socrative #2:** Faça a pergunta do Quiz 2. Os alunos devem perceber que um modelo com 99% de acurácia em dados desbalanceados pode ser inútil e causar a falência do negócio, pois não detectou nenhuma fraude real.

### Passo 4: Resolução de ML e Matriz de Confusão (21h15 - 21h35)
*   **Showcase Python (Parte 3):** Apresente o modelo real de **Árvore de Decisão** e gere a **Matriz de Confusão**.
*   Explique detalhadamente os quadrantes da matriz com foco em:
    *   **Falsos Positivos (Bloqueios Injustificados):** Transações normais previstas como fraude. Conecte com o Direito do Consumidor, danos morais por bloqueio indevido de transação legítima no caixa e o custo de SAC/Ouvidoria.
    *   **Falsos Negativos (Fraudes que passaram):** Transações fraudulentas previstas como normais. Conecte com a perda financeira de estorno para o banco.
*   **📚 Quiz Socrative #3:** Execute o Quiz 3 sobre o dilema do Custo do Erro Jurídico vs. Financeiro ao ajustar a sensibilidade do algoritmo.

---

## ⚖️ Conexão de Negócios e Compliance
O notebook serve como base empírica para mostrar que a modelagem matemática não é neutra. Cada decisão técnica de "sensibilidade" do modelo transfere o risco de um lado para o outro (perda financeira por fraudadores vs. insatisfação/processos do consumidor por falsos bloqueios).
