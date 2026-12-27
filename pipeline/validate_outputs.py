#!/usr/bin/env python3
"""Valida o relatório e as camadas GeoJSON produzidas pelo importador OSM."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REPORT = ROOT / "data/processed/reports/osm_import_report.json"

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    args = parser.parse_args()
    report_path = args.report.resolve()
    if not report_path.is_file():
        raise SystemExit(f"ERRO: relatório não encontrado: {report_path}")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    if report.get("source") != "OpenStreetMap":
        raise SystemExit("ERRO: fonte inesperada no relatório.")
    layers = report.get("layers")
    if not isinstance(layers, list) or not layers:
        raise SystemExit("ERRO: relatório sem lista de camadas.")
    errors = []
    total = 0
    for layer in layers:
        name = layer.get("layer", "<sem nome>")
        rel = layer.get("file")
        expected = layer.get("features")
        if not rel:
            if expected not in (0, None):
                errors.append(f"{name}: sem arquivo, mas informa {expected} feições")
            print(f"AVISO {name}: camada vazia ou não exportada")
            continue
        path = (ROOT / rel).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            errors.append(f"{name}: arquivo ausente ou caminho inválido: {rel}")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{name}: GeoJSON inválido ({exc})")
            continue
        if data.get("type") != "FeatureCollection" or not isinstance(data.get("features"), list):
            errors.append(f"{name}: não é uma FeatureCollection GeoJSON")
            continue
        count = len(data["features"])
        if expected is not None and count != expected:
            errors.append(f"{name}: relatório={expected}, arquivo={count}")
        total += count
        print(f"OK {name}: {count} feições")
    if errors:
        for error in errors:
            print(f"ERRO {error}")
        return 1
    print(f"VALIDAÇÃO CONCLUÍDA: {len(layers)} camadas, {total} feições.")
    print("Fonte: © OpenStreetMap contributors — ODbL.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
