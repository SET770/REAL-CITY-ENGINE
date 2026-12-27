#!/usr/bin/env python3
"""Importa camadas OSM do Centro de Vitória da Conquista para GeoJSON."""
from __future__ import annotations
import argparse, json, logging
from datetime import datetime, timezone
from pathlib import Path
import geopandas as gpd
import osmnx as ox
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PLACE = "Centro, Vitória da Conquista, Bahia, Brazil"
OUTPUT = ROOT / "data" / "processed" / "geojson"
REPORTS = ROOT / "data" / "processed" / "reports"
TAGS = {
    "building": True,
    "highway": ["motorway", "trunk", "primary", "secondary", "tertiary",
                "unclassified", "residential", "living_street", "pedestrian",
                "service", "footway", "path", "steps"],
    "amenity": True, "shop": True, "office": True, "tourism": True,
    "leisure": True, "historic": True, "public_transport": True,
    "railway": ["station", "halt", "tram_stop"],
    "landuse": ["commercial", "retail", "recreation_ground", "grass", "forest", "park"],
    "place": ["square", "neighbourhood", "suburb"],
}

def save_layer(gdf, name):
    if gdf.empty:
        logging.warning("Camada %s sem feições.", name)
        return {"layer": name, "features": 0, "file": None}
    gdf = gdf.to_crs("EPSG:4326")
    path = OUTPUT / f"{name}.geojson"
    gdf.to_file(path, driver="GeoJSON", index=False)
    return {"layer": name, "features": int(len(gdf)), "file": str(path.relative_to(ROOT))}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--place", default=DEFAULT_PLACE)
    parser.add_argument("--network-type", default="drive",
                        choices=["drive", "walk", "bike", "all", "all_public"])
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    ox.settings.use_cache = True
    ox.settings.log_console = True
    ox.settings.requests_timeout = 180
    OUTPUT.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)

    logging.info("Localizando limite: %s", args.place)
    boundary = ox.geocode_to_gdf(args.place)
    if boundary.empty:
        raise RuntimeError("Limite não encontrado no Nominatim/OSM. Não será inventado um recorte.")
    polygon = boundary.geometry.union_all()
    if polygon.geom_type not in ("Polygon", "MultiPolygon"):
        polygon = polygon.convex_hull

    logging.info("Consultando elementos OSM...")
    features = ox.features_from_polygon(polygon, TAGS)
    if features.empty:
        raise RuntimeError("A consulta retornou zero elementos.")
    def selected(columns):
        present = [c for c in columns if c in features.columns]
        return features[features[present].notna().any(axis=1)].copy() if present else features.iloc[0:0].copy()

    buildings = selected(["building"])
    roads = selected(["highway"])
    pois = selected(["amenity", "shop", "office", "tourism", "historic",
                     "public_transport", "railway"])
    public_spaces = selected(["leisure", "landuse", "place"])

    results = [
        save_layer(boundary, "area_boundary"),
        save_layer(roads, "roads"),
        save_layer(buildings, "buildings"),
        save_layer(pois, "places"),
        save_layer(public_spaces, "public_spaces"),
    ]
    logging.info("Baixando grafo viário...")
    graph = ox.graph_from_polygon(polygon, network_type=args.network_type, simplify=True)
    nodes, edges = ox.graph_to_gdfs(graph)
    results.extend([save_layer(nodes, "road_nodes"), save_layer(edges, "road_edges")])

    report = {
        "project": "REAL-CITY-ENGINE",
        "area_query": args.place,
        "source": "OpenStreetMap",
        "attribution": "© OpenStreetMap contributors",
        "license": "Open Database License (ODbL)",
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "crs_exchange": "EPSG:4326",
        "layers": results,
        "limitations": [
            "OSM pode não conter todos os estabelecimentos e atividades informais.",
            "Cobertura e atributos dependem das contribuições e atualizações do OSM.",
            "Revisar licença e atribuição antes de redistribuir os dados."
        ]
    }
    report_path = REPORTS / "osm_import_report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    for item in results:
        logging.info("%-16s %s feições", item["layer"], item["features"])
    logging.info("Relatório: %s", report_path)

if __name__ == "__main__":
    main()
