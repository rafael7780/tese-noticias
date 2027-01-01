"""CLI: python -m pipeline.cli tudo --csv ... --db ... --saida ..."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .core import audit, import_candidates


def main(argv=None):
    parser=argparse.ArgumentParser(description="Auditoria de metadados de notícias IA/trabalho")
    parser.add_argument("comando", choices=["importar","auditar","tudo"])
    parser.add_argument("--csv", type=Path, default=Path("data/raw/catalogo_candidatos_127.csv"))
    parser.add_argument("--db", type=Path, default=Path("data/processed/corpus_ia_trabalho.sqlite"))
    parser.add_argument("--saida", type=Path, default=Path("outputs"))
    args=parser.parse_args(argv)
    if args.comando in ("importar","tudo"):
        print(json.dumps(import_candidates(args.csv,args.db),ensure_ascii=False,indent=2))
    if args.comando in ("auditar","tudo"):
        print(json.dumps(audit(args.db,args.saida),ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
