# Apresentação de Casos e Projetos

**MBA em Inteligência Artificial e Ciência de Dados — IDP**
**Professor: Dr. Luís Aramis dos Reis Pinheiro**
**Período: 2026.1 | Carga horária: 24h (9h ao vivo + 15h AVA)**

---

## Sobre a Disciplina

Esta disciplina consolida os conteúdos aprendidos ao longo do MBA, promovendo a integração de **Python**, **machine learning**, **big data** e **IA Generativa** em soluções aplicadas reais. Os alunos analisam e debatem projetos práticos construídos pelo professor, conectando conceitos técnicos à tomada de decisão de negócio.

### Objetivos

- Analisar criticamente projetos práticos em Python (Pandas, NumPy, Streamlit)
- Interpretar o impacto de decisões analíticas em problemas reais de negócio
- Diferenciar conceitualmente IA Generativa, Machine Learning preditivo e Big Data
- Reconhecer técnicas de storytelling de dados para comunicação executiva

### Avaliação

Prova Objetiva com 8 questões baseadas na interpretação de cenários de dados e tomada de decisão de negócios a partir dos estudos de caso debatidos em aula. Nenhuma codificação de modelos é exigida.

---

## Aulas

| # | Tema | PDF | Código |
|---|---|---|---|
| 1 | O Ciclo Analítico e Decisão com Dados | [PDF](aula_01_ciclo_analitico/apresentacao_aula01.pdf) | [Notebook](aula_01_ciclo_analitico/caso_pratico_python/notebooks/showcase_analise_fraudes.ipynb) |
| 2 | IA Generativa como Assistente e Noções de ML/Big Data | [PDF](aula_02_ia_generativa/apresentacao_aula02_Final.pdf) | [Notebook](aula_02_ia_generativa/caso_pratico_python/notebooks/showcase_ouvidoria_nlp.ipynb) |
| 3 | Storytelling de Dados e Fechamento | Em breve | Em breve |

---

## Estrutura do Repositório

```
├── aula_01_ciclo_analitico/
│   ├── apresentacao_aula01.pdf          ← Slides da aula
│   ├── plano_de_aula_01.md              ← Plano de aula
│   └── caso_pratico_python/             ← Estudo de caso: Detecção de Fraudes
│       ├── notebooks/                   ← Jupyter Notebook didático
│       └── dados/                       ← Amostra dos dados
│
├── aula_02_ia_generativa/
│   ├── apresentacao_aula02_Final.pdf    ← Slides da aula
│   ├── plano_de_aula_02.md              ← Plano de aula
│   └── caso_pratico_python/             ← Estudo de caso: Ouvidoria com NLP
│       ├── notebooks/                   ← Notebooks (local + Google Colab)
│       ├── src/                         ← Código-fonte (Streamlit + NLP)
│       └── dados/                       ← Dados simulados
│
└── scripts/                             ← Utilitários de compilação LaTeX
```

---

## Como Executar os Projetos

### Aula 1 — Detecção de Fraudes

```bash
cd aula_01_ciclo_analitico/caso_pratico_python
pip install -r requirements.txt
jupyter notebook notebooks/showcase_analise_fraudes.ipynb
```

> ⚠️ **Nota sobre os dados**: O dataset de fraudes (`creditcard_amostra.csv`) é uma **amostra de 5.000 transações** do dataset original de 284.807 registros. Para acessar o dataset completo, baixe de: https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection

### Aula 2 — Ouvidoria com NLP

```bash
cd aula_02_ia_generativa/caso_pratico_python
pip install -r requirements.txt

# Opção 1: Jupyter Notebook (local)
jupyter notebook notebooks/showcase_ouvidoria_nlp.ipynb

# Opção 2: Google Colab (não requer instalação)
# Abra notebooks/showcase_ouvidoria_nlp_colab.ipynb no Colab

# Opção 3: Painel interativo Streamlit
cd src && streamlit run app.py
```

---

## Bibliografia

- PROVOST, Foster; FAWCETT, Tom. **Data Science para Negócios**. Rio de Janeiro: Alta Books, 2016.
- NUSSBAUMER KNAFLIC, Cole. **Storytelling com Dados: um guia sobre visualização de dados para profissionais de negócios**. Rio de Janeiro: Alta Books, 2019.
- BIONI, Bruno. **LGPD e Inteligência Artificial**.
