# Showcase Prático: Ouvidoria e SAC em Tempo Real com NLP

Este diretório contém o estudo de caso prático para a **Aula 2: Integração de ML, Big Data e IA Generativa**. 

O objetivo do projeto é demonstrar como criar um sistema automatizado que monitora reclamações de cidadãos (Ouvidoria) ou clientes (SAC) em tempo real, utilizando Processamento de Linguagem Natural (NLP) para estimar a probabilidade de judicialização e apoiar a tomada de decisão preventiva.

---

## 📁 Estrutura de Pastas

```text
caso_pratico_python/
├── dados/
│   └── brutos/
│       └── reclamacoes_simuladas.json # Banco de dados de reclamações
├── notebooks/
│   └── showcase_ouvidoria_nlp.ipynb   # Tutorial didático passo a passo
├── src/
│   ├── app.py                         # Painel interativo (Streamlit)
│   └── model.py                       # Motor de classificação NLP e redação
├── README.md                          # Este arquivo
└── requirements.txt                   # Dependências da aplicação
```

---

## 🚀 Como Executar Localmente

### 1. Criar e Ativar Ambiente Virtual
Recomenda-se o uso de um ambiente virtual para evitar conflitos de bibliotecas. No terminal, execute:

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual (Windows)
.venv\Scripts\activate

# Ativar ambiente virtual (Linux/macOS)
source .venv/bin/activate
```

### 2. Instalar Dependências
Instale as bibliotecas necessárias listadas no arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 3. Executar o Painel Interativo (Streamlit)
Navegue até a pasta src e rode o painel Streamlit:

```bash
cd src
streamlit run app.py
```

O seu navegador padrão abrirá automaticamente o painel no endereço `http://localhost:8501`.

---

## 🧠 Detalhes Técnicos da Inteligência Artificial

A inteligência analítica do sistema é separada em dois blocos no arquivo `model.py`:
1. **Sentimento (IA Generativa/HuggingFace):** Utiliza o modelo pré-treinado multilíngue `lxyuan/distilbert-base-multilingual-cased-sentiments-student` para predizer a polaridade do texto (Positivo, Neutro ou Negativo).
2. **Risco Jurídico (Heurística Ponderada):** Varre o texto em busca de expressões linguísticas específicas do ordenamento jurídico e de defesa do consumidor no Brasil (ex: *processo*, *danos morais*, *procon*, *Constituição*, *advogado*) para mensurar a probabilidade de judicialização.
3. **Mecanismo de Fallback:** Em caso de ausência de conexão com a internet ou falta de suporte a GPU/Transformers, o sistema executa automaticamente um modelo alternativo baseado em regras heurísticas para garantir que o painel funcione de forma estável.
