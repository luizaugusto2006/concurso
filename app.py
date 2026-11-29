"""
Site do material de estudo — Concurso Soldado PM (PRF-style future concurseiro).
Flask + Markdown. Atualizar via git pull no PythonAnywhere.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import markdown
from flask import Flask, abort, render_template, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audiobooks"
MATERIAIS_DIR = BASE_DIR
DATA_DIR = BASE_DIR / "data"
PROGRESS_FILE = DATA_DIR / "progress.json"

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0

MD_EXTS = ["tables", "toc", "fenced_code", "sane_lists", "nl2br"]

# ---------------------------------------------------------------------------
# Matérias por concurso. base_dir: relativo à raiz do repo ("" = raiz).
# ---------------------------------------------------------------------------
MATERIAS_PMERJ = [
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

MATERIAS_BOMBEIRO = [
    {"folder": "01_Lingua_Portuguesa", "nome": "Língua Portuguesa", "icone": "✍️",
     "resumo": "Interpretação, gramática e redação oficial."},
    {"folder": "02_Matematica_RLM", "nome": "Matemática e RLM", "icone": "📐",
     "resumo": "Cálculos, proporção, lógica e problemas."},
    {"folder": "03_Direito_Constitucional", "nome": "Direito Constitucional", "icone": "⚖️",
     "resumo": "Direitos fundamentais, organização do Estado e segurança pública."},
    {"folder": "04_Direito_Penal_Militar", "nome": "Direito Penal e Militar", "icone": "🔨",
     "resumo": "Crimes, penas, CPM e procedimento militar."},
    {"folder": "05_Legislacao_Bombeiro", "nome": "Legislação Bombeiro Militar", "icone": "🚒",
     "resumo": "Organização, hierarquia, ética e legislação CBM."},
    {"folder": "06_Primeiros_Socorros_Combate", "nome": "Primeiros Socorros e Combate a Incêndio", "icone": "🧯",
     "resumo": "APH, triagem, incêndio, salvamento e prevenção."},
    {"folder": "07_Atualidades_Informatica", "nome": "Atualidades e Informática", "icone": "💻",
     "resumo": "Temas atuais, cidadania, Windows, Office e segurança digital."},
    {"folder": "11_Simulados", "nome": "Simulados", "icone": "📝",
     "resumo": "Simulados completos no estilo da prova."},
]

MATERIAS_PC = [
    {"folder": "01_Lingua_Portuguesa", "nome": "Língua Portuguesa", "icone": "✍️",
     "resumo": "Interpretação, gramática e redação."},
    {"folder": "02_Raciocinio_Logico", "nome": "Raciocínio Lógico", "icone": "🧩",
     "resumo": "Proposições, lógica, conjuntos e problemas."},
    {"folder": "03_Informatica", "nome": "Informática", "icone": "💻",
     "resumo": "Sistemas, redes, segurança e ferramentas."},
    {"folder": "04_Direito_Constitucional", "nome": "Direito Constitucional", "icone": "⚖️",
     "resumo": "CF/88, direitos fundamentais e poderes."},
    {"folder": "05_Direito_Administrativo", "nome": "Direito Administrativo", "icone": "🏛️",
     "resumo": "Atos, agentes, poderes e improbidade."},
    {"folder": "06_Direito_Penal", "nome": "Direito Penal", "icone": "🔨",
     "resumo": "Parte geral e crimes em espécie."},
    {"folder": "07_Direito_Processual_Penal", "nome": "Direito Processual Penal", "icone": "📜",
     "resumo": "Inquérito, ação penal, provas e prisões."},
    {"folder": "08_Legislacao_Especial", "nome": "Legislação Especial", "icone": "🚔",
     "resumo": "Drogas, armas, crimes hediondos, Maria da Penha e ECA."},
    {"folder": "11_Simulados", "nome": "Simulados", "icone": "📝",
     "resumo": "Simulados completos no estilo da prova."},
]

MATERIAS_PRF_MEDIO = [
    {"folder": "01_Lingua_Portuguesa", "nome": "Língua Portuguesa", "icone": "✍️",
     "resumo": "Interpretação, gramática e texto oficial."},
    {"folder": "02_Matematica_RLM", "nome": "Matemática e RLM", "icone": "📐",
     "resumo": "Cálculos, proporções, lógica e conjuntos."},
    {"folder": "03_Informatica", "nome": "Informática", "icone": "💻",
     "resumo": "Windows, Office, redes e segurança."},
    {"folder": "04_Etica_Cidadania", "nome": "Ética e Cidadania", "icone": "🤝",
     "resumo": "Ética no serviço público e direitos do cidadão."},
    {"folder": "05_Legislacao_Transito", "nome": "Legislação de Trânsito (CTB)", "icone": "🚦",
     "resumo": "CTB, infrações, crimes de trânsito e normas."},
    {"folder": "06_Direito_Constitucional_Administrativo", "nome": "Noções de Dir. Constitucional e Administrativo", "icone": "⚖️",
     "resumo": "CF/88, organização do Estado e atos administrativos."},
    {"folder": "11_Simulados", "nome": "Simulados", "icone": "📝",
     "resumo": "Simulados completos no estilo da prova."},
]

MATERIAS_PRF_SUPERIOR = [
    {"folder": "01_Lingua_Portuguesa", "nome": "Língua Portuguesa", "icone": "✍️",
     "resumo": "Interpretação, gramática e coesão."},
    {"folder": "02_Raciocinio_Logico_Matematica", "nome": "Raciocínio Lógico-Matemático", "icone": "📐",
     "resumo": "Lógica, estatística e matemática."},
    {"folder": "03_Informatica", "nome": "Informática", "icone": "💻",
     "resumo": "Sistemas, redes, segurança e dados."},
    {"folder": "04_Fisica_Etica_Geopolitica", "nome": "Física, Ética e Geopolítica", "icone": "🌎",
     "resumo": "Física aplicada, ética no serviço público e geopolítica."},
    {"folder": "05_Legislacao_Transito", "nome": "Legislação de Trânsito", "icone": "🚦",
     "resumo": "CTB, resoluções e crimes de trânsito."},
    {"folder": "06_Direito_Administrativo", "nome": "Direito Administrativo", "icone": "🏛️",
     "resumo": "Atos, poderes, licitações e responsabilidade."},
    {"folder": "07_Direito_Constitucional", "nome": "Direito Constitucional", "icone": "⚖️",
     "resumo": "CF/88, direitos fundamentais e controle."},
    {"folder": "08_Direito_Penal_Processual", "nome": "Direito Penal e Processual Penal", "icone": "🔨",
     "resumo": "Crimes, inquérito, ação penal e prisões."},
    {"folder": "09_Legislacao_Especial_Direitos_Humanos", "nome": "Legislação Especial e Direitos Humanos", "icone": "📜",
     "resumo": "Drogas, desarmamento, abusos e direitos humanos."},
    {"folder": "11_Simulados", "nome": "Simulados", "icone": "📝",
     "resumo": "Simulados completos no estilo da prova."},
]

MATERIAS_PF = [
    {"folder": "01_Lingua_Portuguesa", "nome": "Língua Portuguesa", "icone": "✍️",
     "resumo": "Interpretação, gramática e texto."},
    {"folder": "02_Raciocinio_Logico", "nome": "Raciocínio Lógico", "icone": "🧩",
     "resumo": "Proposições, argumentos e conjuntos."},
    {"folder": "03_Informatica", "nome": "Informática", "icone": "💻",
     "resumo": "Segurança, redes, banco de dados e nuvem."},
    {"folder": "04_Direito_Administrativo", "nome": "Direito Administrativo", "icone": "🏛️",
     "resumo": "Atos, poderes, licitações e agentes."},
    {"folder": "05_Direito_Constitucional", "nome": "Direito Constitucional", "icone": "⚖️",
     "resumo": "CF/88, direitos e organização do Estado."},
    {"folder": "06_Direito_Penal", "nome": "Direito Penal", "icone": "🔨",
     "resumo": "Parte geral e crimes em espécie."},
    {"folder": "07_Direito_Processual_Penal", "nome": "Direito Processual Penal", "icone": "📜",
     "resumo": "Inquérito, provas, prisões e ação penal."},
    {"folder": "08_Legislacao_Especial", "nome": "Legislação Especial", "icone": "🚔",
     "resumo": "Drogas, lavagem, armas, organizações criminosas e terrorismo."},
    {"folder": "09_Contabilidade", "nome": "Contabilidade Geral", "icone": "📊",
     "resumo": "Patrimônio, demonstrações e análise."},
    {"folder": "11_Simulados", "nome": "Simulados", "icone": "📝",
     "resumo": "Simulados completos no estilo da prova."},
]

CONCURSOS = [
    {
        "slug": "soldado-pmerj",
        "nome": "Soldado PMERJ",
        "status": "ativo",
        "tag": "2026",
        "descricao": "Material completo: resumos, exercícios resolvidos, simulados e audiobooks.",
        "tem_conteudo": True,
        "base_dir": "",
        "materias": MATERIAS_PMERJ,
    },
    {
        "slug": "bombeiro",
        "nome": "Bombeiro",
        "status": "ativo",
        "tag": "novo",
        "descricao": "Material de estudo para concurso de Bombeiro Militar.",
        "tem_conteudo": True,
        "base_dir": "concursos/bombeiro",
        "materias": MATERIAS_BOMBEIRO,
    },
    {
        "slug": "policial-civil",
        "nome": "Polícia Civil",
        "status": "ativo",
        "tag": "novo",
        "descricao": "Material para cargos de Polícia Civil (nível médio/superior).",
        "tem_conteudo": True,
        "base_dir": "concursos/policial-civil",
        "materias": MATERIAS_PC,
    },
    {
        "slug": "prf-nivel-medio",
        "nome": "PRF — Nível Médio",
        "status": "ativo",
        "tag": "novo",
        "descricao": "Polícia Rodoviária Federal — cargo de nível médio.",
        "tem_conteudo": True,
        "base_dir": "concursos/prf-nivel-medio",
        "materias": MATERIAS_PRF_MEDIO,
    },
    {
        "slug": "prf-nivel-superior",
        "nome": "PRF — Nível Superior",
        "status": "ativo",
        "tag": "novo",
        "descricao": "Polícia Rodoviária Federal — cargo de nível superior (Policial).",
        "tem_conteudo": True,
        "base_dir": "concursos/prf-nivel-superior",
        "materias": MATERIAS_PRF_SUPERIOR,
    },
    {
        "slug": "pf",
        "nome": "PF",
        "status": "ativo",
        "tag": "novo",
        "descricao": "Polícia Federal — material base para cargos policiais.",
        "tem_conteudo": True,
        "base_dir": "concursos/pf",
        "materias": MATERIAS_PF,
    },
]

CONCURSOS_MAP = {c["slug"]: c for c in CONCURSOS}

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

CRONOGRAMAS = {
    "soldado-pmerj": {
        "30": [("Sem 1", "Português + Matemática", "Gramática base, leitura, porcentagem/regra de três"), ("Sem 2", "RLM + Informática", "Proposições, tabelas-verdade, Windows/Office/segurança"), ("Sem 3", "Constitucional + Administrativo + Penal", "Art.5º/37/144, atos, crimes e penas"), ("Sem 4", "Institucionais PM + Socorros + Simulados", "Revisão, 2 simulados, erros")],
        "60": [("Sem 1-2", "Base: Português e Matemática", "2h/dia teoria + 30min exercícios"), ("Sem 3-4", "RLM e Informática", "Exercícios diários e revisão semanal"), ("Sem 5-6", "Direito (Const/Adm/Penal)", "Mapas mentais e questões"), ("Sem 7", "PM Institucional, Socorros, Atualidades", "Leitura + questões"), ("Sem 8", "Simulados e revisão dirigida", "Corrigir erros e refazer")],
        "90": [("Mês 1", "Fundamentos", "Português, Matemática, RLM - aprender do zero + resumo"), ("Mês 2", "Direitos e Informática", "Constitucional, Adm, Penal, Informática"), ("Mês 3", "Específicas e desempenho", "PM, Socorros, Atualidades, simulados semanais")],
    },
    "bombeiro": {
        "30": [("Sem 1", "Português + Matemática/RLM", "Base e exercícios"), ("Sem 2", "Constitucional + Penal Militar", "Art.5/37/144, CPM noções"), ("Sem 3", "Legislação CBM + APH/Combate", "Procedimentos e segurança"), ("Sem 4", "Atualidades/Informática + revisão", "Simulado e erros")],
        "60": [("Sem 1-2", "Básicas", "Português e Mat/RLM"), ("Sem 3-4", "Direito", "Constitucional e Penal Militar"), ("Sem 5-6", "Específicas CBM", "Legislação, APH, combate a incêndio"), ("Sem 7-8", "Atualidades, Informática e simulados", "Revisão final")],
        "90": [("Mês 1", "Básicas", "Aprenda do zero + exercícios"), ("Mês 2", "Direito e legislação", "CF, CPM, CBM"), ("Mês 3", "APH/Combate e simulados", "Prática e revisão")],
    },
    "policial-civil": {
        "30": [("Sem 1", "Português + RLM + Informática", "Base rápida"), ("Sem 2", "Constitucional + Administrativo", "Artigos-chave e atos"), ("Sem 3", "Penal + Processual Penal", "Crimes, inquérito, prisões"), ("Sem 4", "Legislação Especial + simulados", "Drogas, armas, Maria da Penha")],
        "60": [("Sem 1-2", "Básicas", "Português, RLM, Informática"), ("Sem 3-4", "Direito público", "Const e Adm"), ("Sem 5-6", "Penal e PP", "Teoria + prática"), ("Sem 7-8", "Leg. Especial e simulados", "Revisão dirigida")],
        "90": [("Mês 1", "Básicas", "Fundamentos e exercícios"), ("Mês 2", "Direito", "Const, Adm, Penal, PP"), ("Mês 3", "Legislação especial e simulados", "Desempenho")],
    },
    "prf-nivel-medio": {
        "30": [("Sem 1", "Português + Mat/RLM", "Gramática e cálculos"), ("Sem 2", "Informática + Ética/Cidadania", "Sistemas e conduta"), ("Sem 3", "CTB", "Infrações, penalidades, crimes"), ("Sem 4", "Const/Adm + revisão", "Simulados")],
        "60": [("Sem 1-2", "Básicas", "Português e Mat/RLM"), ("Sem 3-4", "Info, Ética e Cidadania", "Questões"), ("Sem 5-6", "CTB", "Lei seca + questões"), ("Sem 7-8", "Const/Adm e simulados", "Revisão")],
        "90": [("Mês 1", "Básicas", "Português, Mat/RLM"), ("Mês 2", "CTB e Informática", "Núcleo do edital"), ("Mês 3", "Ética/Const/Adm e simulados", "Revisão final")],
    },
    "prf-nivel-superior": {
        "30": [("Sem 1", "Português + RLM + Informática", "Base"), ("Sem 2", "CTB + Penal/PP", "Trânsito e processo"), ("Sem 3", "Const + Adm + Leg. Especial/DH", "Leis-chave"), ("Sem 4", "Física/Ética/Geo + simulados", "Revisão")],
        "60": [("Sem 1-2", "Básicas", "Português, RLM, Info"), ("Sem 3-4", "CTB e Penal/PP", "Peso alto"), ("Sem 5-6", "Const, Adm, Leg. Especial/DH", "Questões"), ("Sem 7-8", "Física/Ética/Geo e simulados", "Fechamento")],
        "90": [("Mês 1", "Básicas e CTB", "Fundação"), ("Mês 2", "Direitos e Leg. Especial", "Núcleo jurídico"), ("Mês 3", "Complementares e simulados", "Desempenho")],
    },
    "pf": {
        "30": [("Sem 1", "Português + RLM + Informática", "Base e segurança da informação"), ("Sem 2", "Const + Adm", "Artigos e atos"), ("Sem 3", "Penal + PP + Leg. Especial", "Leis penais"), ("Sem 4", "Contabilidade + simulados", "Balanço, DRE e revisão")],
        "60": [("Sem 1-2", "Básicas", "Português, RLM, Info"), ("Sem 3-4", "Direito público", "Const e Adm"), ("Sem 5-6", "Penal, PP, Leg. Especial", "Núcleo policial"), ("Sem 7-8", "Contabilidade e simulados", "Revisão")],
        "90": [("Mês 1", "Básicas e Info", "Fundação"), ("Mês 2", "Direito", "Const, Adm, Penal, PP"), ("Mês 3", "Leg. Especial, Contabilidade e simulados", "Desempenho")],
    },
}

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
        "Aprenda do Zero": "Aprenda do Zero",
    }
    return acentos.get(nome, nome.title())


def _resolve_dir(concurso: dict, folder: str = "") -> Path:
    base = (MATERIAIS_DIR / concurso.get("base_dir", "")).resolve()
    alvo = (base / folder).resolve() if folder else base
    if not str(alvo).startswith(str(MATERIAIS_DIR.resolve())):
        abort(404)
    return alvo


def _arquivos_materia(concurso: dict, folder: str) -> list[dict]:
    pasta = _resolve_dir(concurso, folder)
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


def _ler_markdown_arquivo(alvo: Path) -> tuple[str, str]:
    if not str(alvo).startswith(str(MATERIAIS_DIR.resolve())) or not alvo.is_file():
        abort(404)
    texto = alvo.read_text(encoding="utf-8")
    titulo = alvo.stem
    m = re.match(r"^#\s+(.+)$", texto, re.M)
    if m:
        titulo = m.group(1).strip()
    html = markdown.markdown(texto, extensions=MD_EXTS)
    return titulo, html


def _ler_markdown(rel: str) -> tuple[str, str]:
    return _ler_markdown_arquivo((MATERIAIS_DIR / rel).resolve())


def _load_progress() -> dict:
    if not PROGRESS_FILE.exists():
        return {"answered": {}, "done": {}}
    try:
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {"answered": {}, "done": {}}


def _save_progress(data: dict) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PROGRESS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _parse_gabarito(texto: str) -> dict[int, str]:
    gab = {}
    secao = texto.split("GABARITO")[-1] if "GABARITO" in texto.upper() else texto
    # tabelas: suporta múltiplas colunas (Q|R|Q|R...)
    for linha in secao.splitlines():
        if "|" not in linha:
            continue
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        nums = [int(c) for c in celulas if re.fullmatch(r"\d+", c)]
        letras = [c.upper() for c in celulas if re.fullmatch(r"[A-Ea-e]", c)]
        if nums and len(nums) == len(letras):
            for n, l in zip(nums, letras):
                gab[n] = l
    # fallback: "1. A" ou "1 - A"
    if not gab:
        for m in re.finditer(r"(?m)^\s*(\d+)[\.\)\-:]\s*([A-Ea-e])\b", secao):
            gab.setdefault(int(m.group(1)), m.group(2).upper())
    return gab


def _parse_quiz(texto: str) -> list[dict]:
    gab = _parse_gabarito(texto)
    corpo = re.split(r"(?im)^#.*GABARITO|^##.*GABARITO|^\*\*GABARITO", texto)[0]
    # formato 1: **1.** enunciado / formato 2: **QUESTÃO 1 — ...** ou **QUESTÃO 1**
    partes = re.split(r"(?im)^\*\*(?:QUEST[ÃA]O\s*)?(\d+)[\.\)\-–—:\*]*\s*(.*)$", corpo)
    questoes = []
    # split yields [pre, num, restOfTitleLine, block, num, rest, block, ...]
    i = 1
    while i + 2 <= len(partes):
        num = int(partes[i])
        titulo_linha = partes[i + 1].replace("*", "").strip(" -–—:")
        bloco = partes[i + 2]
        i += 3
        linhas = [l.rstrip() for l in bloco.splitlines() if l.strip()]
        enunciado_linhas = [titulo_linha] if titulo_linha else []
        opcoes = []
        for l in linhas:
            m = re.match(r"^([A-Ea-e])\)\s*(.+)", l.strip())
            if m:
                opcoes.append({"letra": m.group(1).upper(), "texto": m.group(2).strip()})
            elif not opcoes and not l.startswith("---") and not l.startswith("#"):
                enunciado_linhas.append(l.strip())
        if not opcoes:
            for m in re.finditer(r"([A-Ea-e])\)\s*([^A-Ea-e\)]+?)(?=\s+[A-Ea-e]\)|$)", bloco):
                opcoes.append({"letra": m.group(1).upper(), "texto": m.group(2).strip()})
        enunciado = " ".join(enunciado_linhas).strip()
        if enunciado and opcoes:
            questoes.append({"num": num, "enunciado": enunciado, "opcoes": opcoes, "correta": gab.get(num, "")})
    return questoes


def _cards_materias(concurso: dict) -> list[dict]:
    cards = []
    for m in concurso.get("materias", []):
        arqs = _arquivos_materia(concurso, m["folder"])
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
    c = CONCURSOS_MAP.get(slug)
    if c is None:
        abort(404)
    cards = _cards_materias(c) if c.get("tem_conteudo") else []
    cronos = CRONOGRAMAS.get(slug, {})
    return render_template("concurso.html", concurso=c, cards=cards,
                           cronogramas=cronos, concursos=CONCURSOS)


# compat: rotas antigas do PMERJ
@app.route("/materia/<folder>/")
def materia_legacy(folder: str):
    c = CONCURSOS_MAP["soldado-pmerj"]
    if folder not in {m["folder"] for m in c["materias"]}:
        abort(404)
    return materia(c["slug"], folder)


@app.route("/materia/<folder>/<arquivo>/")
def pagina_legacy(folder: str, arquivo: str):
    c = CONCURSOS_MAP["soldado-pmerj"]
    if folder not in {m["folder"] for m in c["materias"]}:
        abort(404)
    return pagina(c["slug"], folder, arquivo)


@app.route("/<slug>/materia/<folder>/")
def materia(slug: str, folder: str):
    c = CONCURSOS_MAP.get(slug)
    if c is None:
        abort(404)
    mapa = {m["folder"]: m for m in c.get("materias", [])}
    if folder not in mapa:
        abort(404)
    m = mapa[folder]
    arqs = _arquivos_materia(c, folder)
    if not arqs:
        abort(404)
    return render_template("materia.html", concurso=c, materia=m, arquivos=arqs,
                           concursos=CONCURSOS)


@app.route("/<slug>/materia/<folder>/<arquivo>/")
def pagina(slug: str, folder: str, arquivo: str):
    c = CONCURSOS_MAP.get(slug)
    if c is None or not re.fullmatch(r"[A-Za-z0-9_\-]+", arquivo):
        abort(404)
    mapa = {m["folder"]: m for m in c.get("materias", [])}
    if folder not in mapa:
        abort(404)
    m = mapa[folder]
    base = _resolve_dir(c)
    alvo = (base / folder / f"{arquivo}.md").resolve()
    titulo, html = _ler_markdown_arquivo(alvo)
    arqs = _arquivos_materia(c, folder)
    idx = next((i for i, a in enumerate(arqs) if a["arquivo"] == arquivo), None)
    anterior = arqs[idx - 1] if idx is not None and idx > 0 else None
    proximo = (arqs[idx + 1]
               if idx is not None and idx + 1 < len(arqs) else None)
    rel_key = f"{slug}/{folder}/{arquivo}"
    return render_template("pagina.html", concurso=c, materia=m, titulo=titulo,
                           html=html, arquivo=arquivo, rel_key=rel_key,
                           anterior=anterior, proximo=proximo, concursos=CONCURSOS)


@app.route("/audiobooks/")
def audiobooks():
    grupos = []
    for c in CONCURSOS:
        for m in c.get("materias", []):
            candidatos = [AUDIO_DIR / m["folder"], AUDIO_DIR / c["slug"] / m["folder"]]
            pasta = next((p for p in candidatos if p.is_dir()), None)
            if pasta is None:
                continue
            faixas = []
            for f in sorted(pasta.glob("*.mp3")):
                rel = f.relative_to(AUDIO_DIR).as_posix()
                faixas.append({
                    "nome": f.stem.replace("_", " "),
                    "url": f"/audio/{rel}",
                    "tamanho": f.stat().st_size,
                })
            if faixas:
                grupos.append({"materia": m, "concurso": c, "faixas": faixas})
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
# Quiz, progresso e revisão
# ---------------------------------------------------------------------------
@app.route("/api/progress", methods=["GET"])
def api_progress_get():
    return _load_progress()


@app.route("/api/progress", methods=["POST"])
def api_progress_post():
    data = _load_progress()
    body = request.get_json(force=True, silent=True) or {}
    done = body.get("done") or {}
    answered = body.get("answered") or {}
    data.setdefault("done", {}).update(done)
    ans = data.setdefault("answered", {})
    for k, v in answered.items():
        ans[k] = v  # mantém último estado; inclui acertos/erros
    _save_progress(data)
    return {"ok": True, "total_done": len([1 for v in data["done"].values() if v]),
            "total_answered": len(data["answered"])}


@app.route("/revisao/")
def revisao():
    return render_template("revisao.html", concursos=CONCURSOS)


# ---------------------------------------------------------------------------
# Busca global
# ---------------------------------------------------------------------------
def _url_para_arquivo(path: Path) -> str | None:
    try:
        rel = path.resolve().relative_to(MATERIAIS_DIR.resolve()).as_posix()
    except Exception:
        return None
    partes = rel.split("/")
    if partes[0] == "concursos" and len(partes) >= 4:
        slug, pasta, arq = partes[1], partes[2], Path(partes[3]).stem
        return f"/{slug}/materia/{pasta}/{arq}/"
    if partes[0] == "material" and len(partes) >= 3:
        vaga = partes[1]
        arq = Path(partes[2]).stem
        mat = MATERIAIS_MAP.get(vaga)
        if mat:
            t = next((x for x in mat["topicos"] if x["arquivo"] == Path(partes[2]).name), None)
            if t:
                return f"/material/{vaga}/{t['slug']}/"
    if partes[0] == "planos" and len(partes) >= 2:
        slug = Path(partes[1]).stem
        p = next((x for x in PLANOS if Path(x["arquivo"]).stem == slug), None)
        if p:
            return f"/planos/{p['slug']}/"
    if len(partes) == 2 and re.match(r"^\d+_", partes[0]):
        return f"/soldado-pmerj/materia/{partes[0]}/{Path(partes[1]).stem}/"
    if partes[0] == "11_Simulados" and len(partes) == 2:
        return f"/soldado-pmerj/materia/11_Simulados/{Path(partes[1]).stem}/"
    return None


@app.route("/busca/")
def busca():
    q = (request.args.get("q") or "").strip()
    resultados = []
    if len(q) >= 2:
        ql = q.lower()
        for md in MATERIAIS_DIR.rglob("*.md"):
            rp = md.as_posix()
            if "/data/" in rp or "/.git/" in rp or "/__pycache__/" in rp:
                continue
            try:
                texto = md.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if ql not in texto.lower():
                continue
            url = _url_para_arquivo(md)
            if not url:
                continue
            idx = texto.lower().find(ql)
            ini = max(0, idx - 120)
            fim = min(len(texto), idx + 180)
            trecho = texto[ini:fim].replace("\n", " ").strip()
            trecho = re.sub(r"\s+", " ", trecho)
            titulo = re.search(r"(?m)^#\s+(.+)$", texto)
            resultados.append({"titulo": titulo.group(1).strip() if titulo else md.stem, "url": url, "trecho": trecho, "arquivo": md.relative_to(MATERIAIS_DIR).as_posix()})
            if len(resultados) >= 40:
                break
    return render_template("busca.html", q=q, resultados=resultados, concursos=CONCURSOS)


# ---------------------------------------------------------------------------
# Edital / banca
# ---------------------------------------------------------------------------
@app.route("/edital/", methods=["GET", "POST"])
def edital():
    relatorio = None
    if request.method == "POST":
        texto = (request.form.get("edital") or "").strip()
        slug = request.form.get("concurso") or ""
        banca = (request.form.get("banca") or "").strip()
        c = CONCURSOS_MAP.get(slug)
        if c and texto:
            tl = texto.lower()
            cobertas, faltando = [], []
            for m in c.get("materias", []):
                nome = m["nome"].lower()
                palavras = [p for p in re.split(r"\W+", nome) if len(p) > 3]
                achou = any(p in tl for p in palavras) or nome in tl
                (cobertas if achou else faltando).append(m["nome"])
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            (DATA_DIR / "editais").mkdir(parents=True, exist_ok=True)
            from datetime import datetime
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            (DATA_DIR / "editais" / f"{stamp}-{slug}.json").write_text(
                json.dumps({"concurso": slug, "banca": banca, "texto": texto[:20000], "cobertas": cobertas, "faltando": faltando}, ensure_ascii=False, indent=2),
                encoding="utf-8")
            relatorio = {"concurso": c, "banca": banca, "cobertas": cobertas, "faltando": faltando, "total": len(c.get("materias", []))}
    return render_template("edital.html", concursos=CONCURSOS, relatorio=relatorio)


@app.route("/<slug>/quiz/<folder>/<arquivo>/")
def quiz_page(slug: str, folder: str, arquivo: str):
    c = CONCURSOS_MAP.get(slug)
    if c is None or not re.fullmatch(r"[A-Za-z0-9_\-]+", arquivo):
        abort(404)
    mapa = {m["folder"]: m for m in c.get("materias", [])}
    if folder not in mapa:
        abort(404)
    m = mapa[folder]
    alvo = (_resolve_dir(c) / folder / f"{arquivo}.md").resolve()
    texto = alvo.read_text(encoding="utf-8")
    questoes = _parse_quiz(texto)
    rel_key_base = f"{slug}/{folder}/{arquivo}"
    return render_template("quiz.html", concurso=c, materia=m, arquivo=arquivo,
                           questoes=questoes, rel_key_base=rel_key_base,
                           concursos=CONCURSOS)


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
