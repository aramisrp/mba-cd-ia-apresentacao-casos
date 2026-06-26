"""
Script universal de QA para auditar qualquer apresentacao LaTeX Beamer do projeto.
Verifica .tex (placeholders, figuras, coordenadas TikZ) e .log (overfull boxes, erros).

Uso:
    python auditar_beamer.py <caminho_para_arquivo.tex>
    python auditar_beamer.py ..\01_Aulas\Aula_02_IA_Generativa_como_Assistente\apresentacao_aula02.tex
"""

import re
import sys
from pathlib import Path
import structlog

logger = structlog.get_logger()

LIMITE_COORDENADA = 5.5
PLACEHOLDERS = [
    "[Preencher]", "[Titulo", "[Título", "Lorem Ipsum", "Lorem ipsum",
    "Lorem", "Subtitulo", "Subtítulo", "Topico", "Tópico", "preencher",
]
FORMATOS_PERMITIDOS = {".pdf", ".png"}


def auditar_estatico(caminho_tex: Path) -> bool:
    """Auditoria estatica do .tex: placeholders, figuras, limites TikZ.

    Args:
        caminho_tex: Caminho absoluto para o arquivo .tex.

    Returns:
        True se passar em todas as verificacoes.
    """
    logger.info("auditoria_estatica_iniciada", arquivo=caminho_tex.name)
    conteudo = caminho_tex.read_text(encoding="utf-8")
    pasta_aula = caminho_tex.parent
    is_ok = True

    # 1. Placeholders e textos ficticios
    for termo in PLACEHOLDERS:
        padrao = re.compile(r"\b" + re.escape(termo) + r"\b", re.IGNORECASE)
        for match in padrao.finditer(conteudo):
            linha = conteudo[: match.start()].count("\n") + 1
            logger.warning("placeholder_encontrado", termo=termo, linha=linha)
            is_ok = False

    # 2. Figuras externas (includegraphics)
    for match in re.finditer(r"\\includegraphics(?:\[.*?\])?\{(.*?)\}", conteudo):
        caminho_relativo = match.group(1)
        caminho_figura = pasta_aula / caminho_relativo
        if not caminho_figura.exists():
            linha = conteudo[: match.start()].count("\n") + 1
            logger.error("figura_nao_encontrada", arquivo=caminho_relativo, linha=linha)
            is_ok = False
        elif caminho_figura.suffix not in FORMATOS_PERMITIDOS:
            linha = conteudo[: match.start()].count("\n") + 1
            logger.error(
                "formato_figura_invalido",
                arquivo=caminho_relativo,
                extensao=caminho_figura.suffix,
                linha=linha,
            )
            is_ok = False

    # 3. Coordenadas TikZ (limite de slide 16:9)
    blocos_tikz = re.finditer(r"\\begin\{tikzpicture\}(.*?)\\end\{tikzpicture\}", conteudo, re.DOTALL)
    for idx, match in enumerate(blocos_tikz):
        for coord in re.finditer(r"\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)", match.group(1)):
            x, y = float(coord.group(1)), float(coord.group(2))
            if abs(x) > LIMITE_COORDENADA or abs(y) > LIMITE_COORDENADA:
                linha = conteudo[: match.start()].count("\n") + 1
                logger.warning(
                    "coordenada_tikz_suspeita",
                    bloco=idx + 1,
                    x=x,
                    y=y,
                    limite=LIMITE_COORDENADA,
                    linha=linha,
                )
                is_ok = False

    if is_ok:
        logger.info("auditoria_estatica_aprovada")
    return is_ok


def auditar_log(caminho_tex: Path) -> bool:
    """Auditoria do arquivo .log de compilacao: overfull boxes e erros.

    Args:
        caminho_tex: Caminho para o .tex (o .log sera inferido).

    Returns:
        True se nenhum problema critico for encontrado.
    """
    caminho_log = caminho_tex.with_suffix(".log")
    if not caminho_log.exists():
        logger.warning("log_nao_encontrado", arquivo=str(caminho_log))
        return False

    logger.info("auditoria_log_iniciada", arquivo=caminho_log.name)
    conteudo = caminho_log.read_text(encoding="utf-8", errors="ignore")
    is_ok = True

    # Overfull hbox (estouro horizontal)
    for match in re.finditer(
        r"Overfull \\hbox \(([0-9.]+)pt too wide\) in paragraph at lines (\d+)--(\d+)",
        conteudo,
    ):
        is_ok = False
        logger.error(
            "overfull_hbox",
            excesso_pt=match.group(1),
            linhas=f"{match.group(2)}-{match.group(3)}",
        )

    # Overfull vbox (estouro vertical)
    for match in re.finditer(r"Overfull \\vbox \(([0-9.]+)pt too (?:high|base)\)", conteudo):
        is_ok = False
        logger.error("overfull_vbox", excesso_pt=match.group(1))

    # Erros LaTeX fatais
    for match in re.finditer(r"^! (.*)", conteudo, re.MULTILINE):
        is_ok = False
        logger.error("erro_latex_fatal", detalhe=match.group(1).strip())

    if is_ok:
        logger.info("auditoria_log_aprovada")
    return is_ok


def main() -> None:
    if len(sys.argv) < 2:
        print("Uso: python auditar_beamer.py <caminho_para_apresentacao.tex>")
        print("Ex:  python auditar_beamer.py ..\\01_Aulas\\Aula_02_IA_Generativa_como_Assistente\\apresentacao_aula02.tex")
        sys.exit(1)

    caminho_tex = Path(sys.argv[1]).resolve()
    if not caminho_tex.exists():
        logger.error("arquivo_tex_nao_encontrado", caminho=str(caminho_tex))
        sys.exit(1)
    if caminho_tex.suffix != ".tex":
        logger.error("arquivo_nao_e_tex", caminho=str(caminho_tex))
        sys.exit(1)

    estatico_ok = auditar_estatico(caminho_tex)
    log_ok = auditar_log(caminho_tex)

    print(f"\n--- RESULTADO DA AUDITORIA BEAMER ---")
    print(f"Auditoria Estatica (.tex): {'PASSOU' if estatico_ok else 'REPROVOU'}")
    print(f"Auditoria de Log   (.log): {'PASSOU' if log_ok else 'REPROVOU'}")

    if not (estatico_ok and log_ok):
        sys.exit(1)


if __name__ == "__main__":
    main()
