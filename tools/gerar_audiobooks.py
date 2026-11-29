"""
Gera audiobooks (MP3) a partir dos arquivos .md do material de estudo.
Voz: pt-BR-AntonioNeural (edge-tts)

Uso:
    python tools/gerar_audiobooks.py            # gera tudo
    python tools/gerar_audiobooks.py --force    # regenera mesmo se existir
"""

import argparse
import asyncio
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    import edge_tts
except ImportError:
    print("Instale edge-tts: pip install edge-tts")
    sys.exit(1)

VOICE = "pt-BR-AntonioNeural"
BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "audiobooks"
TMP = OUT / "_tmp_chunks"

# (arquivo .md, subpasta de saída, nome do mp3)
ALVOS = [
    ("01_Lingua_Portuguesa/01_Resumo.md", "01_Lingua_Portuguesa", "01_Resumo.mp3"),
    ("01_Lingua_Portuguesa/02_Exercicios_Resolvidos.md", "01_Lingua_Portuguesa", "02_Exercicios_Resolvidos.mp3"),
    ("02_Matematica/01_Resumo.md", "02_Matematica", "01_Resumo.mp3"),
    ("02_Matematica/02_Exercicios_Resolvidos.md", "02_Matematica", "02_Exercicios_Resolvidos.mp3"),
    ("03_Raciocinio_Logico/01_Resumo.md", "03_Raciocinio_Logico", "01_Resumo.mp3"),
    ("03_Raciocinio_Logico/02_Exercicios_Resolvidos.md", "03_Raciocinio_Logico", "02_Exercicios_Resolvidos.mp3"),
    ("04_Direito_Constitucional/01_Resumo.md", "04_Direito_Constitucional", "01_Resumo.mp3"),
    ("04_Direito_Constitucional/02_Exercicios_Resolvidos.md", "04_Direito_Constitucional", "02_Exercicios_Resolvidos.mp3"),
    ("05_Direito_Administrativo/01_Resumo.md", "05_Direito_Administrativo", "01_Resumo.mp3"),
    ("05_Direito_Administrativo/02_Exercicios_Resolvidos.md", "05_Direito_Administrativo", "02_Exercicios_Resolvidos.mp3"),
    ("06_Direito_Penal/01_Resumo.md", "06_Direito_Penal", "01_Resumo.mp3"),
    ("06_Direito_Penal/02_Exercicios_Resolvidos.md", "06_Direito_Penal", "02_Exercicios_Resolvidos.mp3"),
    ("07_Atualidades_Cidadania/01_Resumo_e_Questoes.md", "07_Atualidades_Cidadania", "01_Resumo_e_Questoes.mp3"),
    ("08_Informatica/01_Resumo_e_Questoes.md", "08_Informatica", "01_Resumo_e_Questoes.mp3"),
    ("09_PM_Conhecimentos_Institucionais/01_Resumo_e_Questoes.md", "09_PM_Conhecimentos_Institucionais", "01_Resumo_e_Questoes.mp3"),
    ("10_Primeiros_Socorros/01_Resumo_e_Questoes.md", "10_Primeiros_Socorros", "01_Resumo_e_Questoes.mp3"),
]

# Matérias que ganham MP3 "completo" (resumo + resolvidos concatenados)
COMPLETOS = [
    ("01_Lingua_Portuguesa", "Lingua_Portuguesa_Completo.mp3", ["01_Resumo.mp3", "02_Exercicios_Resolvidos.mp3"]),
    ("02_Matematica", "Matematica_Completo.mp3", ["01_Resumo.mp3", "02_Exercicios_Resolvidos.mp3"]),
    ("03_Raciocinio_Logico", "Raciocinio_Logico_Completo.mp3", ["01_Resumo.mp3", "02_Exercicios_Resolvidos.mp3"]),
    ("04_Direito_Constitucional", "Direito_Constitucional_Completo.mp3", ["01_Resumo.mp3", "02_Exercicios_Resolvidos.mp3"]),
    ("05_Direito_Administrativo", "Direito_Administrativo_Completo.mp3", ["01_Resumo.mp3", "02_Exercicios_Resolvidos.mp3"]),
    ("06_Direito_Penal", "Direito_Penal_Completo.mp3", ["01_Resumo.mp3", "02_Exercicios_Resolvidos.mp3"]),
]

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2190-\u21FF\u2700-\u27BF\uFE0F\u200D]"
)


def md_para_fala(texto: str) -> str:
    """Converte markdown em texto limpo para TTS."""
    # blocos de código
    texto = re.sub(r"```.*?```", "", texto, flags=re.S)
    texto = re.sub(r"`[^`]*`", "", texto)
    # imagens e links
    texto = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", texto)
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)
    # emojis e símbolos de seta
    texto = EMOJI_RE.sub("", texto)
    texto = texto.replace("\u2192", " para ")
    texto = texto.replace("\u2713", " ok ").replace("\u2717", " erro ")
    # títulos: remove apenas as cerquilhas
    texto = re.sub(r"^#{1,6}\s*", "", texto, flags=re.M)
    # negrito/itálico
    texto = texto.replace("**", "").replace("__", "")
    texto = re.sub(r"(?<!\w)[*_]([^*_]+)[*_](?!\w)", r"\1", texto)
    # citações e separadores
    texto = re.sub(r"^>\s?", "", texto, flags=re.M)
    texto = re.sub(r"^[-*_]{3,}\s*$", "", texto, flags=re.M)

    # tabelas -> linhas faladas
    def tabela(m: re.Match) -> str:
        linhas = []
        for linha in m.group(0).splitlines():
            linha = linha.strip()
            if not linha.startswith("|"):
                continue
            celulas = [c.strip() for c in linha.strip("|").split("|")]
            if celulas and all(re.fullmatch(r":?-{2,}:?", c) for c in celulas if c):
                continue
            linhas.append("; ".join(celulas))
        return "\n".join(linhas) + "\n"

    texto = re.sub(r"(?:^\|.*\|$\n?)+", tabela, texto, flags=re.M)
    # marcas de lista
    texto = re.sub(r"^\s*[-+]\s+", "", texto, flags=re.M)
    texto = re.sub(r"^\s*\d+\.\s+", "", texto, flags=re.M)
    # linhas com apenas símbolos
    texto = re.sub(r"^[\s\-_=*#|]+$", "", texto, flags=re.M)
    # espaços excedentes
    texto = re.sub(r"[ \t]+", " ", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    return texto.strip()


def fatiar(texto: str, max_chars: int = 3000) -> list[str]:
    paragrafos = [p.strip() for p in texto.split("\n\n") if p.strip()]
    partes: list[str] = []
    atual = ""
    for p in paragrafos:
        if atual and len(atual) + len(p) + 2 > max_chars:
            partes.append(atual)
            atual = p
        else:
            atual = f"{atual}\n\n{p}" if atual else p
    if atual:
        partes.append(atual)
    return partes


async def tts_chunk(texto: str, destino: Path, tentativas: int = 3) -> None:
    for i in range(tentativas):
        try:
            com = edge_tts.Communicate(texto, VOICE)
            await com.save(str(destino))
            return
        except Exception as e:  # noqa: BLE001
            if i == tentativas - 1:
                raise
            await asyncio.sleep(2.0 * (i + 1))


async def gerar_mp3(md: Path, mp3: Path) -> None:
    texto = md_para_fala(md.read_text(encoding="utf-8"))
    partes = fatiar(texto)
    TMP.mkdir(parents=True, exist_ok=True)
    # prefixo único evita colisão de cache entre matérias (mesmo nome de arquivo)
    base = f"{md.parent.name}__{md.stem}"
    arquivos: list[Path] = []
    for idx, parte in enumerate(partes):
        alvo = TMP / f"{base}_{idx:04d}.mp3"
        if not alvo.exists() or alvo.stat().st_size == 0:
            await tts_chunk(parte, alvo)
            await asyncio.sleep(0.25)
        arquivos.append(alvo)
    mp3.parent.mkdir(parents=True, exist_ok=True)
    if len(arquivos) == 1:
        shutil.copyfile(arquivos[0], mp3)
    else:
        lst = TMP / f"{base}_list.txt"
        lst.write_text(
            "".join(f"file '{a.as_posix()}'\n" for a in arquivos), encoding="utf-8"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c", "copy", str(mp3)],
            check=True, capture_output=True,
        )


def concatenar(entradas: list[Path], saida: Path) -> None:
    lst = saida.with_suffix(".txt")
    lst.write_text(
        "".join(f"file '{e.as_posix()}'\n" for e in entradas), encoding="utf-8"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(saida)],
        check=True, capture_output=True,
    )
    lst.unlink(missing_ok=True)


def duracao(mp3: Path) -> str:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(mp3)],
        capture_output=True, text=True,
    )
    try:
        seg = float(r.stdout.strip())
        return f"{int(seg // 60)}min{int(seg % 60):02d}s"
    except ValueError:
        return "?"


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    t0 = time.time()
    print(f"Voz: {VOICE}\n")

    for rel, pasta, nome in ALVOS:
        md = BASE / rel
        mp3 = OUT / pasta / nome
        if not md.exists():
            print(f"[AVISO] nao encontrado: {rel}")
            continue
        if mp3.exists() and not args.force:
            print(f"[skip] {pasta}/{nome}")
            continue
        print(f"[gerando] {pasta}/{nome} ...", flush=True)
        await gerar_mp3(md, mp3)
        print(f"          ok ({duracao(mp3)}, {mp3.stat().st_size // 1024} KB)")

    print("\n[concatenados]")
    for pasta, nome, partes in COMPLETOS:
        saida = OUT / pasta / nome
        if saida.exists() and not args.force:
            print(f"[skip] {pasta}/{nome}")
            continue
        entradas = [OUT / pasta / p for p in partes]
        if not all(e.exists() for e in entradas):
            print(f"[AVISO] faltam partes de {nome}")
            continue
        concatenar(entradas, saida)
        print(f"[ok] {pasta}/{nome} ({duracao(saida)}, {saida.stat().st_size // 1024} KB)")

    if TMP.exists():
        shutil.rmtree(TMP, ignore_errors=True)

    total = sum(f.stat().st_size for f in OUT.rglob("*.mp3"))
    print(f"\nConcluido em {time.time() - t0:.0f}s | total: {total / 1024 / 1024:.1f} MB")

    # auditoria: detecta MP3s duplicados (mesmo hash = cache contaminado)
    import hashlib
    vistos: dict[str, str] = {}
    duplicados = 0
    for f in sorted(OUT.rglob("*.mp3")):
        h = hashlib.md5(f.read_bytes()).hexdigest()
        rel = str(f.relative_to(OUT))
        if h in vistos:
            print(f"[DUP] {rel} == {vistos[h]}")
            duplicados += 1
        else:
            vistos[h] = rel
    print("Auditoria: OK, sem duplicados." if not duplicados else f"ATENCAO: {duplicados} duplicado(s)!")


if __name__ == "__main__":
    asyncio.run(main())
