"""Ingestão e auditoria conservadora de metadados de notícias.

As 127 entradas são CANDIDATAS, não notícias verificadas. Este módulo não abre
URLs nem infere legalidade, enquadramentos ou datas a partir de títulos.
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

REQUIRED = ("ID", "Fonte", "Título", "URL")
TRACKING_KEYS = {"fbclid", "gclid", "msclkid", "mc_cid", "mc_eid", "igshid", "ref_src"}
SENSITIVE_GENRES = ("opinião", "opiniao", "premium", "áudio", "audio", "podcast", "entrevista", "especial")
SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS artigos (
    id TEXT PRIMARY KEY,
    fonte TEXT NOT NULL,
    data_publicacao_registada TEXT,
    ano_registado INTEGER,
    titulo TEXT NOT NULL,
    url TEXT NOT NULL,
    url_canonica TEXT,
    formato TEXT,
    ambito TEXT,
    temas_potenciais TEXT,
    grupo_evento TEXT,
    origem_recolha TEXT,
    estado_triagem TEXT,
    evidencia_data TEXT,
    acesso_texto TEXT,
    direitos_mineracao TEXT,
    notas TEXT,
    proxima_verificacao TEXT,
    data_parseavel INTEGER NOT NULL DEFAULT 0,
    data_verificada INTEGER NOT NULL DEFAULT 0,
    elegibilidade_validada INTEGER NOT NULL DEFAULT 0,
    frame_dominante_humano TEXT,
    ator_humano TEXT,
    texto_integral_armazenado INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_artigos_ano ON artigos(ano_registado);
CREATE INDEX IF NOT EXISTS idx_artigos_fonte ON artigos(fonte);
CREATE INDEX IF NOT EXISTS idx_artigos_url_canonica ON artigos(url_canonica);
CREATE TABLE IF NOT EXISTS paragrafos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    artigo_id TEXT NOT NULL REFERENCES artigos(id) ON DELETE CASCADE,
    ordem INTEGER NOT NULL,
    texto TEXT NOT NULL,
    base_licenca TEXT NOT NULL,
    UNIQUE(artigo_id, ordem)
);
CREATE TABLE IF NOT EXISTS anotacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    artigo_id TEXT NOT NULL REFERENCES artigos(id) ON DELETE CASCADE,
    paragrafo_id INTEGER REFERENCES paragrafos(id) ON DELETE CASCADE,
    unidade TEXT NOT NULL CHECK(unidade IN ('artigo','paragrafo')),
    anotador TEXT NOT NULL,
    manual_versao TEXT NOT NULL,
    frame_dominante TEXT,
    oportunidade INTEGER CHECK(oportunidade IN (0,1) OR oportunidade IS NULL),
    risco INTEGER CHECK(risco IN (0,1) OR risco IS NULL),
    competencias INTEGER CHECK(competencias IN (0,1) OR competencias IS NULL),
    ator_tipo TEXT,
    observacoes TEXT,
    criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


def clean(value: str | None) -> str:
    return (value or "").strip()


def normalize_url(url: str) -> str:
    """Remove apenas parâmetros comuns de tracking e normaliza host/barra final.

    URLs distintas não são consideradas o mesmo artigo sem revisão humana.
    """
    url = clean(url)
    if not url:
        return ""
    try:
        parts = urlsplit(url)
        if parts.scheme.lower() not in ("http", "https") or not parts.netloc:
            return ""
        host = parts.netloc.lower().removeprefix("www.")
        query = [
            (k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
            if not k.lower().startswith("utm_") and k.lower() not in TRACKING_KEYS
        ]
        path = parts.path.rstrip("/") or "/"
        return urlunsplit(("https", host, path, urlencode(query, doseq=True), ""))
    except ValueError:
        return ""


def parse_date(raw: str) -> tuple[str | None, int]:
    raw = clean(raw)
    if not raw:
        return None, 0
    try:
        dt = datetime.strptime(raw, "%Y-%m-%d").date()
    except ValueError:
        return None, 0
    return dt.isoformat(), 1


def parse_year(raw: str) -> int | None:
    raw = clean(raw)
    return int(raw) if re.fullmatch(r"(?:19|20)\d{2}", raw) else None


def normalize_title(title: str) -> str:
    title = unicodedata.normalize("NFKD", title.casefold())
    title = "".join(c for c in title if not unicodedata.combining(c))
    return " ".join(re.findall(r"\w+", title, flags=re.UNICODE))


def read_candidates(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.is_file():
        raise FileNotFoundError(f"Catálogo não encontrado: {csv_path}")
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        cols = reader.fieldnames or []
        missing = [k for k in REQUIRED if k not in cols]
        if missing:
            raise ValueError(f"Colunas em falta no CSV: {missing}")
        return [r for r in reader if any(clean(v) for v in r.values())]


def import_candidates(csv_path: Path, database: Path) -> dict:
    rows = read_candidates(csv_path)
    database.parent.mkdir(parents=True, exist_ok=True)
    ids: set[str] = set()
    for i, row in enumerate(rows, start=2):
        key = clean(row.get("ID"))
        if not key or key in ids:
            raise ValueError(f"ID vazio/duplicado na linha {i}: {key!r}")
        ids.add(key)
    with sqlite3.connect(database) as db:
        db.executescript(SCHEMA)
        # Atualiza metadados sem apagar futuras anotações ou parágrafos.
        for row in rows:
            date, parseable = parse_date(row.get("Data de publicação", ""))
            year = parse_year(row.get("Ano", ""))
            if year is None and date:
                year = int(date[:4])
            items = {
                "id": clean(row.get("ID")),
                "fonte": clean(row.get("Fonte")),
                "data_publicacao_registada": date,
                "ano_registado": year,
                "titulo": clean(row.get("Título")),
                "url": clean(row.get("URL")),
                "url_canonica": normalize_url(row.get("URL", "")),
                "formato": clean(row.get("Tipo/formato")),
                "ambito": clean(row.get("Âmbito do acontecimento")),
                "temas_potenciais": clean(row.get("Temas potenciais (não validados)")),
                "grupo_evento": clean(row.get("Grupo de estudo/evento")),
                "origem_recolha": clean(row.get("Origem da recolha")),
                "estado_triagem": clean(row.get("Estado de triagem")),
                "evidencia_data": clean(row.get("Evidência da data")),
                "acesso_texto": clean(row.get("Texto integral")),
                "direitos_mineracao": clean(row.get("Direitos de mineração")),
                "notas": clean(row.get("Notas / riscos")),
                "proxima_verificacao": clean(row.get("Próxima verificação")),
                "data_parseavel": parseable,
            }
            names = list(items)
            values = ",".join("?" for _ in names)
            updates = ",".join(f"{name}=excluded.{name}" for name in names if name != "id")
            db.execute(
                f"INSERT INTO artigos ({','.join(names)}) VALUES ({values}) "
                f"ON CONFLICT(id) DO UPDATE SET {updates}",
                list(items.values()),
            )
        db.commit()
    return {"linhas_csv": len(rows), "ids_unicos": len(ids), "base_sqlite": str(database)}


def csv_out(path: Path, rows: list[dict], columns: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({c: row.get(c, "") for c in columns})


def audit(database: Path, output_dir: Path) -> dict:
    if not database.is_file():
        raise FileNotFoundError(f"Base não encontrada: {database}")
    output_dir.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(database) as db:
        db.row_factory = sqlite3.Row
        rows = [dict(r) for r in db.execute("SELECT * FROM artigos ORDER BY id")]
    if not rows:
        raise ValueError("A base não contém notícias candidatas")

    by_url = defaultdict(list)
    by_title = defaultdict(list)
    by_event = defaultdict(list)
    coverage_year = Counter()
    coverage_month = Counter()
    for r in rows:
        if r["url_canonica"]:
            by_url[r["url_canonica"]].append(r["id"])
        if r["titulo"]:
            by_title[normalize_title(r["titulo"])].append(r["id"])
        if r["grupo_evento"]:
            by_event[r["grupo_evento"]].append(r["id"])
        y = r["ano_registado"]
        coverage_year[(r["fonte"], str(y) if y else "Sem ano")]+=1
        m = (r["data_publicacao_registada"] or "")[:7] or "Sem data completa"
        coverage_month[(r["fonte"], m)]+=1

    flagged = []
    for r in rows:
        flags = []
        if not r["url_canonica"]:
            flags.append("URL_INVALIDA")
        if not r["data_publicacao_registada"]:
            flags.append("DATA_COMPLETA_EM_FALTA")
        if not r["ano_registado"]:
            flags.append("ANO_EM_FALTA")
        if r["data_publicacao_registada"] and r["ano_registado"] and int(r["data_publicacao_registada"][:4])!=r["ano_registado"]:
            flags.append("ANO_DIVERGENTE")
        if r["url_canonica"] and len(by_url[r["url_canonica"]])>1:
            flags.append("URL_REPETIDA")
        if r["titulo"] and len(by_title[normalize_title(r["titulo"])])>1:
            flags.append("TITULO_NORMALIZADO_REPETIDO")
        if r["grupo_evento"] and len(by_event[r["grupo_evento"]])>1:
            flags.append("MESMO_EVENTO_VERIFICAR_TEXTO")
        if any(s in (r["formato"] or "").casefold() for s in SENSITIVE_GENRES):
            flags.append("FORMATO_REVER")
        if not r["data_verificada"]:
            flags.append("DATA_NAO_VALIDADA_NA_FONTE")
        if not r["elegibilidade_validada"]:
            flags.append("ELEGIBILIDADE_NAO_VALIDADA")
        if "por confirmar" in (r["direitos_mineracao"] or "").casefold():
            flags.append("DIREITOS_PENDENTES")
        flagged.append({
            "ID":r["id"],"Fonte":r["fonte"],"Data_registada":r["data_publicacao_registada"] or "",
            "Ano_registado":r["ano_registado"] or "", "Título":r["titulo"],
            "URL":r["url"],"Formato":r["formato"],"Estado_triagem":r["estado_triagem"],
            "Grupo_evento":r["grupo_evento"],"Alertas":";".join(flags),
            "Revisao_manual":"Pendente",
        })

    pairs = []
    for mapping, kind in [(by_url,"MESMA_URL"),(by_title,"MESMO_TITULO")]:
        for key, ids in mapping.items():
            if len(ids)>1:
                pairs.append({"Tipo":kind,"IDs":";".join(sorted(ids)),"Chave":key})
    for group, ids in by_event.items():
        if len(ids)>1:
            pairs.append({"Tipo":"MESMO_ESTUDO_OU_EVENTO","IDs":";".join(sorted(ids)),"Chave":group})
    # Nota: proximidade editorial não implica duplicação de conteúdo. Revisão humana obrigatória.

    csv_out(output_dir/"auditoria_candidatos.csv",flagged,list(flagged[0]))
    csv_out(output_dir/"cobertura_por_ano.csv",[
        {"Fonte":s,"Ano":y,"Noticias_candidatas":count}
        for (s,y), count in sorted(coverage_year.items())],
        ["Fonte","Ano","Noticias_candidatas"])
    csv_out(output_dir/"cobertura_por_mes.csv",[
        {"Fonte":s,"Mes":m,"Noticias_candidatas":count}
        for (s,m), count in sorted(coverage_month.items())],
        ["Fonte","Mes","Noticias_candidatas"])
    csv_out(output_dir/"grupos_possiveis_duplicados.csv",pairs,["Tipo","IDs","Chave"])

    counts=Counter(r["fonte"] for r in rows)
    issues=Counter(flag for row in flagged for flag in row["Alertas"].split(";") if flag)
    result={
        "total_candidatas":len(rows),
        "fontes_distintas":len(counts),
        "contagens_por_fonte":dict(sorted(counts.items())),
        "datas_completas_registadas":sum(bool(r["data_publicacao_registada"]) for r in rows),
        "datas_completas_em_falta":sum(not r["data_publicacao_registada"] for r in rows),
        "datas_confirmadas_por_verificacao_humana":sum(bool(r["data_verificada"]) for r in rows),
        "elegibilidade_validada":sum(bool(r["elegibilidade_validada"]) for r in rows),
        "textos_integrais_armazenados":sum(bool(r["texto_integral_armazenado"]) for r in rows),
        "alertas_por_tipo":dict(sorted(issues.items())),
        "grupos_duplicados_ou_mesmo_evento":len(pairs),
        "NOTA":"Metadados exploratórios, sem validação de URLs/datas/autorizações. Não interpretar como corpus definitivo.",
    }
    (output_dir/"resumo_auditoria.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return result
