"""
Site do material de estudo — Concurso Soldado PM (PRF-style future concurseiro).
Flask + Markdown. Atualizar via git pull no PythonAnywhere.
"""

from __future__ import annotations

import re
from pathlib import Path

import markdown
from flask import Flask, abort, render_template, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audiobooks"
MATERIAIS_DIR = BASE_DIR

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0

MD_EXTS = ["tables", "toc", "fenced_code", "sane_lists", "nl2br"]

# ---------------------------------------------------------------------------
# Concursos exibidos nos cards da home. Para adicionar: nova entrada aqui +
# (opcional) pasta de matérias. Cards clicáveis abrem o plano de estudo.
# ---------------------------------------------------------------------------
CONCURSOS = [
    {
        "slug": "soldado-pmerj",
        "nome": "Soldado PMERJ",
        "status": "ativo",
        "tag": "2026",
        "descricao": "Material completo: resumos, exercícios resolvidos, "
                     "simulados e audiobooks.",
        "tem_conteudo": True,
    },
    {
        "slug": "bombeiro",
        "nome": "Bombeiro",
        "status": "em-breve",
        "tag": "em breve",
        "descricao": "Preparação em andamento.",
        "tem_conteudo": False,
    },
    {
        "slug": "policial-civil",
        "nome": "Polícia Civil",
        "status": "em-breve",
        "tag": "em breve",
        "descricao": "Preparação em andamento.",
        "tem_conteudo": False,
    },
    {
        "slug": "prf",
        "nome": "PRF",
        "status": "em-breve",
        "tag": "em breve",
        "descricao": "Polícia Rodoviária Federal — em breve.",
        "tem_conteudo": False,
    },
    {
        "slug": "pf",
        "nome": "PF",
        "status": "em-breve",
        "tag": "em breve",
        "descricao": "Polícia Federal — em breve.",
        "tem_conteudo": False,
    },
]

MATERIAS = [
    {"folder": "01_Lingua_Portuguesa", "nome": "Língua Portuguesa", "icone": "✍️",
     "resumo": "Sintaxe, concordância, crase, modalização e interpretação."},
    {"folder": "02_Matematica", "nome": "Matemática", "icone": "📐",
     "resumo": "Raciocínio quantitativo, porcentagem, proporção e juros."},
    {"folder": "03_Raciocinio_Logico", "nome": "Raciocínio Lógico", "icone": "🧩",
     "resumo": "Proposições, tabelas-verdade, sequências e probabilidades."},
    {"folder": "04_Direito_Constitucional", "nome": "Direito Constitucional", "icone": "⚖️",
     "resumo": "Direitos fundamentais, organização do Estado e controle."},
    {"folder": "05_Direito_Administrativo", "nome": "Direito Administrativo", "icone": "🏛️",
     "resumo": "Atos, licitações, improbidade, responsabilidade e regência."},
    {"folder": "06_Direito_Penal", "nome": "Direito Penal", "icone": "🔨",
     "resumo": "Teoria do crime, causas de exclusão e crimes militares."},
    {"folder": "07_Atualidades_Cidadania", "nome": "Atualidades e Cidadania", "icone": "🌍",
     "resumo": "Cidadania, segurança pública e temas em evidência."},
    {"folder": "08_Informatica", "nome": "Informática", "icone": "💻",
     "resumo": "Windows, Office, internet, segurança digital e redes."},
    {"folder": "09_PM_Conhecimentos_Institucionais", "nome": "Conhecimentos Institucionais PM",
     "icone": "👮", "resumo": "Organização, hierarquia, ética e legislação militar."},
    {"folder": "10_Primeiros_Socorros", "nome": "Primeiros Socorros", "icone": "🩺",
     "resumo": "Síndromes, triagem, imobilização e atendimento de urgência."},
]

MATERIAS_MAP = {m["folder"]: m for m in MATERIAS}

# ---------------------------------------------------------------------------
# Material de estudo por vaga/área (conteúdo + links + modelos).
# Para adicionar: crie .md em material/<slug>/ e registre aqui.
# ---------------------------------------------------------------------------
MATERIAIS = [
    {
        "slug": "analista-dados",
        "nome": "Analista de Dados",
        "vaga": "Michelin · Manaus (AM)",
        "descricao": "Conteúdo, links e modelos para a vaga de Analista de Dados: SQL, Power BI, Excel, Python, estatística, ágil, inglês e entrevista.",
        "topicos": [
            {"slug": "sql", "nome": "SQL", "icone": "🗄️",
             "arquivo": "01_SQL.md",
             "resumo": "SELECT, JOINs, agregações, CTEs e consultas-modelo."},
            {"slug": "power-bi", "nome": "Power BI", "icone": "📊",
             "arquivo": "02_Power_BI.md",
             "resumo": "Power Query, modelagem, DAX e layout de dashboard."},
            {"slug": "excel", "nome": "Excel Avançado", "icone": "📗",
             "arquivo": "03_Excel_avancado.md",
             "resumo": "Fórmulas, tabela dinâmica, Power Query e Power Pivot."},
            {"slug": "python", "nome": "Python para Dados", "icone": "🐍",
             "arquivo": "04_Python_para_Dados.md",
             "resumo": "pandas, limpeza de dados, análise e gráficos."},
            {"slug": "estatistica", "nome": "Estatística", "icone": "📈",
             "arquivo": "05_Estatistica.md",
             "resumo": "Média, desvio, correlação, regressão e KPIs."},
            {"slug": "agil", "nome": "Ágil (Scrum/Kanban)", "icone": "🔁",
             "arquivo": "06_Agil_Scrum_Kanban.md",
             "resumo": "Scrum, Kanban, cerimônias e priorização."},
            {"slug": "ingles", "nome": "Inglês Técnico", "icone": "🌐",
             "arquivo": "07_Ingles_Tecnico.md",
             "resumo": "Vocabulário, gramática de teste e frases de entrevista."},
            {"slug": "modelos", "nome": "Modelos e Entrevista", "icone": "📄",
             "arquivo": "08_Modelos_e_Entrevista.md",
             "resumo": "CV, STAR, README, dicionário de dados e perguntas técnicas."},
            {"slug": "ferramentas", "nome": "Onde Praticar", "icone": "🛠️",
             "arquivo": "09_Ferramentas_Praticar.md",
             "resumo": "Sites e apps para simular SQL, Power BI, Excel, Python no celular/PC."},
            {"slug": "simulado", "nome": "Simulado Técnico", "icone": "📝",
             "arquivo": "10_Simulado_Tecnico.md",
             "resumo": "24 questões com gabarito: SQL, Power BI, Excel, lógica e inglês."},
            {"slug": "portfolio", "nome": "Projeto de Portfólio", "icone": "💼",
             "arquivo": "11_Projeto_Portfolio.md",
             "resumo": "Projeto guiado passo a passo para publicar no GitHub."},
            {"slug": "case", "nome": "Case Prático Michelin", "icone": "🏭",
             "arquivo": "12_Case_Michelin.md",
             "resumo": "Cenário de negócio, KPIs, SQL e roteiro-modelo de resposta."},
            {"slug": "logica", "nome": "Raciocínio Lógico", "icone": "🧠",
             "arquivo": "13_Raciocinio_Logico.md",
             "resumo": "Porcentagem, sequências, tabelas, lógica verbal e treino diário."},
        ],
    },
]
MATERIAIS_MAP = {m["slug"]: m for m in MATERIAIS}

# ---------------------------------------------------------------------------
# Planos de estudo — para adicionar um novo plano: crie o .md em planos/ e
# adicione uma entrada aqui. A seção /planos/ lista tudo automaticamente.
# ---------------------------------------------------------------------------
PLANOS = [
    {
        "slug": "analista-dados-15-dias",
        "nome": "Plano Express · 15 dias",
        "vaga": "Michelin · Analista de Dados · Manaus",
        "tag": "15 dias",
        "descricao": "Para quem já tem base em dados: só o essencial para os "
                     "testes online e a entrevista técnica.",
        "arquivo": "analista-dados-15-dias.md",
    },
    {
        "slug": "analista-dados-30-dias",
        "nome": "Plano Focado · 30 dias",
        "vaga": "Michelin · Analista de Dados · Manaus",
        "tag": "30 dias",
        "descricao": "2h por dia: SQL, Power BI, ágil e portfólio — do "
                     "intermediário ao pronto.",
        "arquivo": "analista-dados-30-dias.md",
    },
    {
        "slug": "analista-dados-60-dias",
        "nome": "Plano Completo · 60 dias",
        "vaga": "Michelin · Analista de Dados · Manaus",
        "tag": "60 dias",
        "descricao": "Do zero: Python, estatística, SQL, Power BI e portfólio "
                     "completo em 12 semanas.",
        "arquivo": "analista-dados-60-dias.md",
    },
]


def _titulo_arquivo(stem: str) -> str:
    """02_Exercicios_Resolvidos -> Exercícios Resolvidos"""
    nome = re.sub(r"^\d+_", "", stem).replace("_", " ").strip()
    acentos = {
        "Resumo": "Resumo",
        "Exercicios Resolvidos": "Exercícios Resolvidos",
        "Para Resolver": "Para Resolver",
        "Resumo e Questoes": "Resumo e Questões",
    }
    return acentos.get(nome, nome.title())


def _arquivos_materia(folder: str) -> list[dict]:
    pasta = MATERIAIS_DIR / folder
    if not pasta.is_dir():
        return []
    itens = []
    for f in sorted(pasta.glob("*.md")):
        itens.append({
            "nome": _titulo_arquivo(f.stem),
            "arquivo": f.stem,
            "tamanho": f.stat().st_size,
        })
    return itens


def _ler_markdown(rel: str) -> tuple[str, str]:
    alvo = (MATERIAIS_DIR / rel).resolve()
    if not str(alvo).startswith(str(MATERIAIS_DIR.resolve())) or not alvo.is_file():
        abort(404)
    texto = alvo.read_text(encoding="utf-8")
    titulo = alvo.stem
    m = re.match(r"^#\s+(.+)$", texto, re.M)
    if m:
        titulo = m.group(1).strip()
    html = markdown.markdown(texto, extensions=MD_EXTS)
    return titulo, html


def _cards_materias() -> list[dict]:
    cards = []
    for m in MATERIAS:
        arqs = _arquivos_materia(m["folder"])
        cards.append({**m, "arquivos": arqs, "n_arquivos": len(arqs)})
    return cards


# ---------------------------------------------------------------------------
# Rotas
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html", concursos=CONCURSOS, planos=PLANOS)


@app.route("/<slug>/")
def concurso(slug: str):
    """Plano de estudo do concurso (cards de matérias ou 'em breve')."""
    c = next((x for x in CONCURSOS if x["slug"] == slug), None)
    if c is None:
        abort(404)
    cards = _cards_materias() if c.get("tem_conteudo") else []
    return render_template("concurso.html", concurso=c, cards=cards,
                           concursos=CONCURSOS)


@app.route("/materia/<folder>/")
def materia(folder: str):
    if folder not in MATERIAS_MAP:
        abort(404)
    m = MATERIAS_MAP[folder]
    arqs = _arquivos_materia(folder)
    if not arqs:
        abort(404)
    return render_template("materia.html", materia=m, arquivos=arqs,
                           concursos=CONCURSOS)


@app.route("/materia/<folder>/<arquivo>/")
def pagina(folder: str, arquivo: str):
    if folder not in MATERIAS_MAP or not re.fullmatch(r"[A-Za-z0-9_\-]+", arquivo):
        abort(404)
    rel = f"{folder}/{arquivo}.md"
    titulo, html = _ler_markdown(rel)
    m = MATERIAS_MAP[folder]
    arqs = _arquivos_materia(folder)
    idx = next((i for i, a in enumerate(arqs) if a["arquivo"] == arquivo), None)
    anterior = arqs[idx - 1] if idx is not None and idx > 0 else None
    proximo = (arqs[idx + 1]
               if idx is not None and idx + 1 < len(arqs) else None)
    return render_template("pagina.html", materia=m, titulo=titulo, html=html,
                           arquivo=arquivo, anterior=anterior, proximo=proximo,
                           concursos=CONCURSOS)


@app.route("/audiobooks/")
def audiobooks():
    grupos = []
    for m in MATERIAS:
        pasta = AUDIO_DIR / m["folder"]
        if not pasta.is_dir():
            continue
        faixas = []
        for f in sorted(pasta.glob("*.mp3")):
            faixas.append({
                "nome": f.stem.replace("_", " "),
                "url": f"/audio/{m['folder']}/{f.name}",
                "tamanho": f.stat().st_size,
            })
        if faixas:
            grupos.append({"materia": m, "faixas": faixas})
    return render_template("audiobooks.html", grupos=grupos,
                           concursos=CONCURSOS)


@app.route("/planos/")
def planos_index():
    return render_template("planos.html", planos=PLANOS, concursos=CONCURSOS)


@app.route("/planos/<slug>/")
def plano(slug: str):
    item = next((p for p in PLANOS if p["slug"] == slug), None)
    if item is None:
        abort(404)
    titulo, html = _ler_markdown(f"planos/{item['arquivo']}")
    return render_template("plano.html", plano=item, titulo=titulo, html=html,
                           planos=PLANOS, concursos=CONCURSOS)


# ---------------------------------------------------------------------------
# Material de estudo (conteúdo + links + modelos)
# ---------------------------------------------------------------------------
@app.route("/material/")
def material_index():
    return render_template("material_index.html", materiais=MATERIAIS,
                           concursos=CONCURSOS)


@app.route("/material/<vaga>/")
def material_vaga(vaga: str):
    mat = MATERIAIS_MAP.get(vaga)
    if mat is None:
        abort(404)
    return render_template("material_topicos.html", material=mat,
                           concursos=CONCURSOS)


@app.route("/material/<vaga>/<topico>/")
def material_topico(vaga: str, topico: str):
    mat = MATERIAIS_MAP.get(vaga)
    if mat is None:
        abort(404)
    t = next((x for x in mat["topicos"] if x["slug"] == topico), None)
    if t is None:
        abort(404)
    titulo, html = _ler_markdown(f"material/{vaga}/{t['arquivo']}")
    idx = next((i for i, x in enumerate(mat["topicos"]) if x["slug"] == topico), None)
    anterior = mat["topicos"][idx - 1] if idx is not None and idx > 0 else None
    proximo = (mat["topicos"][idx + 1]
               if idx is not None and idx + 1 < len(mat["topicos"]) else None)
    return render_template("material_topico.html", material=mat, topico=t,
                           titulo=titulo, html=html, anterior=anterior,
                           proximo=proximo, concursos=CONCURSOS)


@app.route("/audio/<path:nome>")
def audio(nome: str):
    return send_from_directory(AUDIO_DIR, nome, conditional=True,
                               mimetype="audio/mpeg")


@app.errorhandler(404)
def nao_encontrado(_e):
    return render_template("404.html", concursos=CONCURSOS), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
