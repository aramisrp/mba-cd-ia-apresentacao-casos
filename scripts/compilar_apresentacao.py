"""
Script universal para compilar qualquer apresentacao LaTeX Beamer do projeto
e fundir com Capa e Encerramento institucionais.

Localiza automaticamente o arquivo .tex, compila com pdflatex (2 passes)
e mescla com capa_institucional.pdf e encerramento_institucional.pdf via pypdf.

Uso:
    python compilar_apresentacao.py <pasta_da_aula>
    python compilar_apresentacao.py ..\\01_Aulas\\Aula_02_IA_Generativa_como_Assistente
"""

import subprocess
import sys
from pathlib import Path

import structlog

logger = structlog.get_logger()

COMPILADORES = ["pdflatex", "lualatex", "xelatex"]
COMPILATION_PASSES = 2
NOME_CAPA = "capa_institucional.pdf"
NOME_ENCERRAMENTO = "encerramento_institucional.pdf"
FATOR_ESCALA_BEAMER = 1.587513


def detectar_compilador() -> str:
    """Detecta qual compilador LaTeX esta disponivel no PATH.

    Returns:
        Nome do executavel do compilador encontrado.
    """
    for comp in COMPILADORES:
        try:
            resultado = subprocess.run(
                [comp, "--version"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            if resultado.returncode == 0:
                logger.info("compilador_detectado", compilador=comp)
                return comp
        except FileNotFoundError:
            continue

    logger.error("nenhum_compilador_latex_encontrado", tentados=COMPILADORES)
    print(
        "[ERRO] Nenhum compilador LaTeX (pdflatex, lualatex, xelatex) encontrado no PATH.\n"
        "Instale o MiKTeX ou TeX Live e verifique as variaveis de ambiente."
    )
    sys.exit(1)


def localizar_tex(pasta_aula: Path) -> Path:
    """Encontra o arquivo .tex principal na pasta da aula.

    Prefere 'apresentacao*.tex' para evitar arquivos de teste.

    Args:
        pasta_aula: Caminho para o diretorio da aula.

    Returns:
        Caminho para o arquivo .tex principal.
    """
    candidatos = sorted(pasta_aula.glob("apresentacao*.tex"))
    if not candidatos:
        candidatos = sorted(pasta_aula.glob("*.tex"))
    if not candidatos:
        logger.error("nenhum_arquivo_tex_encontrado", pasta=str(pasta_aula))
        sys.exit(1)
    if len(candidatos) > 1:
        logger.warning(
            "multiplos_tex_encontrados",
            quantidade=len(candidatos),
            selecionado=candidatos[0].name,
        )
    return candidatos[0]


def compilar_latex(compilador: str, caminho_tex: Path) -> Path:
    """Compila o arquivo LaTeX Beamer.

    Args:
        compilador: Nome do executavel do compilador.
        caminho_tex: Caminho para o arquivo .tex.

    Returns:
        Caminho para o PDF gerado.
    """
    logger.info("compilacao_iniciada", tex=caminho_tex.name, compilador=compilador)

    for passo in range(1, COMPILATION_PASSES + 1):
        logger.info("passo_compilacao", passo=f"{passo}/{COMPILATION_PASSES}")
        resultado = subprocess.run(
            [compilador, "-interaction=nonstopmode", caminho_tex.name],
            cwd=str(caminho_tex.parent),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if resultado.returncode != 0:
            logger.error("falha_compilacao", passo=passo)
            sys.exit(1)

    pdf_gerado = caminho_tex.with_suffix(".pdf")
    if not pdf_gerado.exists():
        logger.error("pdf_nao_encontrado_pos_compilacao", esperado=str(pdf_gerado))
        sys.exit(1)

    logger.info("pdf_beamer_gerado", arquivo=pdf_gerado.name)
    return pdf_gerado


def fundir_pdfs(
    pdf_beamer: Path,
    pdf_capa: Path,
    pdf_encerramento: Path,
    pdf_saida: Path,
) -> None:
    """Mescla capa + slides Beamer + encerramento em um unico PDF.

    Args:
        pdf_beamer: PDF gerado pela compilacao LaTeX.
        pdf_capa: PDF da capa institucional.
        pdf_encerramento: PDF do encerramento institucional.
        pdf_saida: Caminho onde o PDF final sera salvo.
    """
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        logger.error("pypdf_nao_instalado")
        print("[ERRO] Biblioteca 'pypdf' nao encontrada. Instale com: pip install pypdf")
        sys.exit(1)

    writer = PdfWriter()

    if pdf_capa.exists():
        logger.info("inserindo_capa", arquivo=pdf_capa.name)
        for page in PdfReader(pdf_capa).pages:
            writer.add_page(page)
    else:
        logger.warning("capa_nao_encontrada", esperado=str(pdf_capa))

    paginas_beamer = PdfReader(pdf_beamer).pages
    logger.info("inserindo_slides_beamer", quantidade=len(paginas_beamer))
    for page in paginas_beamer:
        page.scale_by(FATOR_ESCALA_BEAMER)
        writer.add_page(page)

    if pdf_encerramento.exists():
        logger.info("inserindo_encerramento", arquivo=pdf_encerramento.name)
        for page in PdfReader(pdf_encerramento).pages:
            writer.add_page(page)
    else:
        logger.warning("encerramento_nao_encontrado", esperado=str(pdf_encerramento))

    with open(pdf_saida, "wb") as f:
        writer.write(f)

    logger.info("pdf_final_gerado", destino=str(pdf_saida))


def main() -> None:
    if len(sys.argv) < 2:
        print("Uso: python compilar_apresentacao.py <pasta_da_aula>")
        print("Ex:  python compilar_apresentacao.py ..\\01_Aulas\\Aula_02_IA_Generativa_como_Assistente")
        sys.exit(1)

    pasta_aula = Path(sys.argv[1]).resolve()
    if not pasta_aula.is_dir():
        logger.error("pasta_aula_invalida", caminho=str(pasta_aula))
        sys.exit(1)

    logger.info("iniciando_processamento", aula=pasta_aula.name)

    compilador = detectar_compilador()
    caminho_tex = localizar_tex(pasta_aula)

    pdf_capa = pasta_aula / NOME_CAPA
    pdf_encerramento = pasta_aula / NOME_ENCERRAMENTO
    pdf_saida = pasta_aula / f"{caminho_tex.stem}_Final.pdf"

    pdf_beamer = compilar_latex(compilador, caminho_tex)
    fundir_pdfs(pdf_beamer, pdf_capa, pdf_encerramento, pdf_saida)

    print(f"\n[OK] Apresentacao final gerada: {pdf_saida.name}")
    print(f"     Pasta: {pasta_aula}")


if __name__ == "__main__":
    main()
