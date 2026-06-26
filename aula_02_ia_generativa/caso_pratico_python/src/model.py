"""
Módulo de NLP para análise de sentimentos e classificação de risco jurídico.
"""

import re
from datetime import datetime
from typing import TypedDict


class AnaliseResultado(TypedDict):
    sentimento: str
    sentimento_score: float
    risco_juridico: float
    palavras_chave: list[str]


class ClassificadorOuvidoria:
    """Classificador de texto para Ouvidoria/SAC usando heurísticas e IA."""

    def __init__(self) -> None:
        # Palavras-chave associadas a risco jurídico elevado no contexto brasileiro
        self._termos_risco_alto = [
            r"processar",
            r"processo",
            r"justiça",
            r"judicial",
            r"advogado",
            r"juiz",
            r"danos\s+morais",
            r"dano\s+moral",
            r"constituição",
            r"direitos",
            r"direito\s+garantido",
            r"mandado\s+de\s+segurança",
            r"ministério\s+público",
            r"representação",
            r"procon",
            r"relação\s+de\s+consumo",
            r"liminar",
            r"tutela",
            r"prevaricação",
            r"ilegal",
            r"abuso",
        ]

        # Palavras-chave associadas a sentimento negativo geral
        self._termos_negativos = [
            r"absurdo",
            r"incompetência",
            r"falta\s+de\s+respeito",
            r"desrespeito",
            r"ruim",
            r"péssimo",
            r"horroroso",
            r"palhaçada",
            r"vergonha",
            r"frustrado",
            r"odeio",
            r"indignado",
            r"revoltado",
            r"inadmissível",
        ]

        # Palavras-chave associadas a sentimento positivo
        self._termos_positivos = [
            r"excelente",
            r"parabéns",
            r"ótimo",
            r"bom",
            r"prestativo",
            r"atenciosa",
            r"rápido",
            r"eficiente",
            r"agradeço",
            r"recomendo",
        ]

        # Inicializa flag de modelo de IA (Pode ser estendido para carregar transformers)
        self.is_ia_loaded = False
        self._load_huggingface_model()

    def _load_huggingface_model(self) -> None:
        """Tenta carregar o pipeline do HuggingFace de forma silenciosa e segura."""
        try:
            # Importa aqui para evitar lentidão se não for instalado/utilizado
            from transformers import pipeline

            # Modelo multilíngue leve para sentimento
            self._nlp_pipeline = pipeline(
                "sentiment-analysis",
                model="lxyuan/distilbert-base-multilingual-cased-sentiments-student",
                device=-1,  # CPU por padrão para maior compatibilidade
            )
            self.is_ia_loaded = True
        except Exception:
            # Fallback silencioso: qualquer falha (torch ausente, transformers quebrado, rede offline)
            # faz o sistema operar com o motor heuristico, garantindo que o painel nunca caia
            self.is_ia_loaded = False

    def analisar_texto(self, texto: str) -> AnaliseResultado:
        """Analisa o texto de reclamação e extrai sentimento, risco e palavras-chave.

        Args:
            texto: Texto bruto da reclamação.

        Returns:
            Dicionário com sentimento, pontuação de sentimento, risco jurídico e palavras-chave.
        """
        texto_limpo = texto.lower()

        # 1. Encontra palavras-chave encontradas no texto
        palavras_encontradas: list[str] = []

        # Palavras de risco
        for termo in self._termos_risco_alto:
            matches = re.findall(termo, texto_limpo)
            if matches:
                # Usa o termo sem expressão regular para exibição bonita
                termo_formatado = termo.replace(r"\s+", " ").replace("\\", "")
                palavras_encontradas.append(termo_formatado)

        # 2. Análise de Risco Jurídico (Baseada em heurística semântica ponderada)
        contagem_risco = len(palavras_encontradas)
        # Calcula risco básico
        if contagem_risco == 0:
            risco = 5.0  # Risco basal mínimo
        elif contagem_risco == 1:
            risco = 45.0
        elif contagem_risco == 2:
            risco = 75.0
        else:
            risco = min(95.0 + (contagem_risco - 3) * 2.0, 99.0)

        # Se houver menção explícita a advogado, processo ou ação judicial, eleva risco para pelo menos 90%
        if any(
            w in texto_limpo
            for w in [
                "processar",
                "advogado",
                "juiz",
                "justiça",
                "judicial",
                "mandado de segurança",
            ]
        ):
            risco = max(risco, 92.0)

        # 3. Análise de Sentimento (IA ou Heurística)
        sentimento = "Neutro"
        sentimento_score = 0.5

        if self.is_ia_loaded:
            try:
                # Executa o modelo HuggingFace
                predicao = self._nlp_pipeline(texto[:512])[0]
                label_model = predicao["label"].upper()
                score_model = predicao["score"]

                if "POSITIVE" in label_model:
                    sentimento = "Positivo"
                    sentimento_score = score_model
                elif "NEGATIVE" in label_model:
                    sentimento = "Negativo"
                    sentimento_score = score_model
                else:
                    sentimento = "Neutro"
                    sentimento_score = score_model
            except Exception:
                # Fallback de sentimento em caso de erro na IA
                sentimento, sentimento_score = self._analise_sentimento_heuristica(texto_limpo)
        else:
            # Fallback de sentimento se IA não foi carregada
            sentimento, sentimento_score = self._analise_sentimento_heuristica(texto_limpo)

        return {
            "sentimento": sentimento,
            "sentimento_score": float(sentimento_score),
            "risco_juridico": float(risco),
            "palavras_chave": list(set(palavras_encontradas)),
        }

    def _analise_sentimento_heuristica(self, texto_limpo: str) -> tuple[str, float]:
        """Calcula sentimento com base na contagem de palavras-chave positivas e negativas."""
        positivas = 0
        negativas = 0

        for termo in self._termos_positivos:
            if re.search(termo, texto_limpo):
                positivas += 1

        for termo in self._termos_negativos:
            if re.search(termo, texto_limpo):
                negativas += 1

        # Lógica de decisão
        if positivas > negativas:
            sentimento = "Positivo"
            score = 0.5 + (positivas - negativas) * 0.15
        elif negativas > positivas:
            sentimento = "Negativo"
            score = 0.5 + (negativas - positivas) * 0.15
        else:
            sentimento = "Neutro"
            score = 0.5

        score = min(max(score, 0.1), 0.99)
        return sentimento, score


def gerar_minuta_acordo(texto_reclamacao: str) -> str:
    """Gera uma minuta de acordo preventivo baseada na queixa do cidadão."""
    texto_limpo = texto_reclamacao.lower()

    if any(x in texto_limpo for x in ["bloqueio", "bloqueado", "suspenso", "suspensão"]):
        assunto = "Desbloqueio de Serviço e Compensação Financeira"
        proposta = (
            "1. Realizaremos o desbloqueio imediato do serviço solicitado em até 2 horas úteis.\n"
            "2. Concederemos um crédito de compensação correspondente a 15% sobre o valor da última fatura.\n"
            "3. O cidadão concorda em dar quitação plena do ocorrido, extinguindo eventuais litígios administrativos."
        )
    elif any(
        x in texto_limpo
        for x in ["cobrança", "abusiva", "indevida", "pagamento", "valor", "tarifa"]
    ):
        assunto = "Ressarcimento de Valores e Acordo de Quitação"
        proposta = (
            "1. Procederemos ao estorno em dobro do valor contestado pelo cidadão na conta indicada.\n"
            "2. Isentaremos a cobrança de tarifas administrativas adicionais na próxima fatura.\n"
            "3. O cidadão declara resolvido o incidente e abdica de prosseguir com reclamações perante o Procon ou vias judiciais."
        )
    elif any(x in texto_limpo for x in ["demora", "atendimento", "espera", "fila", "tempo"]):
        assunto = "Pedido de Desculpas Formal e Atendimento Prioritário"
        proposta = (
            "1. Apresentamos nossas sinceras desculpas pela falha de atendimento relatada.\n"
            "2. Cadastraremos o cidadão no canal de Atendimento Executivo Prioritário nas próximas solicitações.\n"
            "3. Concederemos um voucher de cortesia no valor de R$ 50,00 como reparação pelo transtorno operacional."
        )
    else:
        assunto = "Acordo de Resolução Administrativa Preventiva"
        proposta = (
            "1. Comprometemo-nos a revisar internamente a solicitação do cidadão com prioridade de nível 1.\n"
            "2. Oferecemos um canal direto com um supervisor dedicado para sanar a pendência em até 24 horas.\n"
            "3. As partes celebram este termo de entendimento mútuto visando a composição amigável da lide."
        )

    minuta = f"""MINUTA DE ACORDO EXTRAJUDICIAL PREVENTIVO

Assunto: {assunto}
Ref: Solicitação/Reclamação do Cidadão

Prezado(a) Cidadão(ã),

Considerando os termos de sua manifestação formalizada em nosso sistema de Ouvidoria, propomos o presente acordo administrativo para resolução célere do litígio:

{proposta}

Caso concorde com estes termos, por favor, clique em aceitar. A assinatura deste termo extingue a demanda perante a Ouvidoria de forma amigável.

Brasília/DF, {datetime.now().strftime("%d/%m/%Y")}

[Ouvidoria Geral - IDP]
[Coordenação de Conciliação Preventiva]"""
    return minuta
