#!/usr/bin/env python3
"""Auditoria HTTP aos metadados; nunca guarda textos integrais de notícias."""
import csv
import json
import re
import time
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from difflib import SequenceMatcher
from html.parser import HTMLParser
from pathlib import Path
from urllib import error, request
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/catalogo_candidatos_127.csv"
OUT = ROOT / "data/audits/auditoria_127.csv"
SUMMARY = ROOT / "reports/AUDITORIA_127.md"
UA = "AcademicNewsMetadataAudit/1.0 (+https://github.com/rafael7780/tese-noticias)"

def ymd(raw):
    m = re.search(r"\b((?:19|20)\d{2})[-/](\d{2})[-/](\d{2})", raw or "")
    if not m: return ""
    v = "-".join(m.groups())
    try:
        d = datetime.strptime(v, "%Y-%m-%d")
        return v if 1990 <= d.year <= 2027 else ""
    except ValueError: return ""

def norm(value):
    v = unicodedata.normalize("NFKD", (value or "").casefold())
    return " ".join(re.findall(r"\w+", "".join(c for c in v if not unicodedata.combining(c))))

class Meta(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.og_title = ""
        self.dates = []
        self.in_title = False
        self.in_json = False
        self.json = ""
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "title": self.in_title = True
        if tag == "script": self.in_json = "ld+json" in d.get("type","").lower()
        if tag == "meta":
            key = (d.get("property") or d.get("name") or d.get("itemprop") or "").lower()
            val = d.get("content", "")
            if key == "og:title": self.og_title = val[:300]
            if key in {"article:published_time","datepublished","pubdate","date","dc.date.issued","citation_publication_date"}:
                self.dates.append((key,val))
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "script": self.in_json = False
    def handle_data(self, data):
        if self.in_title and len(self.title) < 350: self.title += data
        if self.in_json and len(self.json) < 35000: self.json += data
    def values(self):
        for key,v in self.dates:
            found = ymd(v)
            if found: return found, "meta:" + key, (self.og_title or self.title).strip()
        match = re.search(r'["\x27]datePublished["\x27]\s*:\s*["\x27]([^"\x27]+)',self.json,re.I)
        return (ymd(match.group(1)) if match else ""), ("jsonld:datePublished" if match else ""), (self.og_title or self.title).strip()

def fetch(url):
    blank = dict(estado="erro",http="",url_final="",data_site="",prova="",titulo_site="",erro="")
    if urlsplit(url).scheme not in {"https","http"}:
        blank.update(estado="url_invalida",erro="sem protocolo HTTP"); return blank
    try:
        req = request.Request(url,headers={"User-Agent":UA,"Accept":"text/html,application/xhtml+xml"})
        with request.urlopen(req,timeout=12) as res:
            code=res.status; final=res.geturl(); ct=res.headers.get("Content-Type","")
            if "html" not in ct.lower():
                blank.update(estado="nao_html",http=code,url_final=final,erro="tipo "+ct[:50]);return blank
            raw=res.read(170000)
            encoding=res.headers.get_content_charset() or "utf-8"
        parser=Meta()
        parser.feed(raw.decode(encoding,errors="replace"))
        date,proof,title=parser.values()
        return dict(estado="metadados_acessiveis",http=code,url_final=final,data_site=date,prova=proof,titulo_site=title[:250],erro="")
    except error.HTTPError as ex:
        s = "acesso_restrito_ou_bloqueado" if ex.code in (401,403,429,451) else "nao_encontrada_nesta_consulta" if ex.code in (404,410) else "erro_http"
        blank.update(estado=s,http=ex.code,erro="HTTP "+str(ex.code));return blank
    except Exception as ex:
        blank.update(estado="rede_bloqueio_ou_timeout",erro=type(ex).__name__);return blank

def audit_domain(items):
    output=[]
    for row in items:
        f=fetch(row["URL"])
        a=row["Data de publicação"].strip()
        b=f["data_site"]
        date_status="coincide" if a and b and a==b else "diverge" if a and b else "sugerida_pela_pagina" if b else "sem_prova"
        s=SequenceMatcher(None,norm(row["Título"]),norm(f["titulo_site"])).ratio() if f["titulo_site"] else 0
        record={
            "ID":row["ID"],"Fonte":row["Fonte"],"URL":row["URL"],
            "Data_catalogo":a,"Data_detetada_site":b,"Prova_data":f["prova"],
            "Comparacao_data":date_status,"Estado_link":f["estado"],
            "HTTP":f["http"],"URL_final":f["url_final"],"Titulo_site":f["titulo_site"],
            "Comparacao_titulo":"compativel" if s>=.65 else "a_rever" if s>0 else "nao_detetado",
            "Formato_catalogo":row["Tipo/formato"],
            "Relevancia_IA_trabalho":"por_rever_com_leitura",
            "Acesso_texto_integral":"nao_verificado",
            "Direitos_mineracao":"por_confirmar",
            "Elegibilidade_final":"por_validar",
            "Duplicacao_exata":"por_verificar",
            "Erro_tecnico":f["erro"],
        }
        output.append(record)
        time.sleep(.6)
    return output

def main():
    with SOURCE.open(encoding="utf-8-sig",newline="") as fh:
        reader=csv.DictReader(fh); heads=reader.fieldnames or []; rows=list(reader)
    if len(heads)!=9 or len(rows)!=127 or len({r["ID"] for r in rows})!=127:
        raise ValueError("O catálogo deve conter 9 colunas e 127 IDs únicos.")
    by_domain=defaultdict(list)
    for r in rows: by_domain[urlsplit(r["URL"]).hostname or "desconhecido"].append(r)
    results=[]
    with ThreadPoolExecutor(max_workers=7) as pool:
        future=[pool.submit(audit_domain,items) for items in by_domain.values()]
        for x in as_completed(future): results.extend(x.result())
    order={r["ID"]:i for i,r in enumerate(rows)}
    results.sort(key=lambda r:order[r["ID"]])
    seen_url=defaultdict(list); seen_title=defaultdict(list)
    for row in rows:
        seen_url[row["URL"].lower().rstrip("/")].append(row["ID"])
        seen_title[norm(row["Título"])].append(row["ID"])
    for row in results:
        candidates=set(seen_url[row["URL"].lower().rstrip("/")])|set(seen_title[norm(rows[order[row["ID"]]]["Título"])])
        candidates.discard(row["ID"])
        row["Duplicacao_exata"]=";".join(sorted(candidates)) if candidates else "nao_detetada"
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with OUT.open("w",encoding="utf-8-sig",newline="") as fh:
        writer=csv.DictWriter(fh,fieldnames=list(results[0]));writer.writeheader();writer.writerows(results)
    status=Counter(x["Estado_link"] for x in results)
    dates=Counter(x["Comparacao_data"] for x in results)
    title=Counter(x["Comparacao_titulo"] for x in results)
    report=[
        "# Auditoria automática dos 127 candidatos — relatório provisório","",
        "Nesta fase, consultei automaticamente metadados públicos dos URLs do catálogo.",
        "Não armazenei textos integrais e não classifiquei enquadramentos mediáticos.",
        "Esta auditoria **não substitui a leitura editorial nem confirma direitos de mineração**.",
        "Um erro 403, 429 ou timeout pode indicar bloqueio de acesso automático, não inexistência da notícia.","",
        "Data de execução UTC: "+datetime.now(timezone.utc).isoformat(),"",
        "## Estado técnico das ligações","",
        "| Estado | Registos |","|---|---:|",
        *("| "+k+" | "+str(v)+" |" for k,v in sorted(status.items())),
        "","## Comparação de datas detectadas no HTML","",
        "| Estado | Registos |","|---|---:|",
        *("| "+k+" | "+str(v)+" |" for k,v in sorted(dates.items())),
        "","## Comparação de títulos","",
        "| Estado | Registos |","|---|---:|",
        *("| "+k+" | "+str(v)+" |" for k,v in sorted(title.items())),
        "","## Limitações e decisão seguinte","",
        "Conservo os 127 registos como **candidatos** até confirmar manualmente data,",
        "relevância para IA e trabalho, género jornalístico, duplicação de conteúdo,",
        "acesso aos textos e licenças de utilização. As datas encontradas no HTML",
        "são indícios para revisão, não validação humana independente.",
        "O catálogo original mantém exatamente nove colunas; os dados de auditoria são separados.","",
    ]
    SUMMARY.write_text("\n".join(report),encoding="utf-8")
    print(json.dumps({"total":len(results),"estados":dict(status),"datas":dict(dates),"titulos":dict(title)},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
