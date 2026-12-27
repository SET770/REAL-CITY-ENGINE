#!/usr/bin/env python3
"""Empacota os GeoJSONs e o relatório em ZIP para baixar no Kaggle."""
from __future__ import annotations
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "data/processed"
DEFAULT_OUTPUT = ROOT / "data/REAL-CITY-ENGINE-centro-osm.zip"

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    source = args.source.resolve()
    output = args.output.resolve()
    if not source.is_dir():
        raise SystemExit(f"Diretório de dados não encontrado: {source}")
    files = sorted(p for p in source.rglob("*") if p.is_file())
    if not files:
        raise SystemExit("Nenhum dado processado encontrado; execute a importação primeiro.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(source))
    print(f"Pacote criado: {output}")
    print(f"Arquivos incluídos: {len(files)}")
    print("Inclui dados OSM; preserve atribuição © OpenStreetMap contributors e observe a ODbL.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
