#!/usr/bin/env python3
"""Gera um primeiro cenário urbano GLB a partir dos GeoJSONs OSM."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
import geopandas as gpd
import trimesh
from shapely.geometry import Polygon, MultiPolygon, LineString, MultiLineString, GeometryCollection
from shapely.ops import triangulate

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/processed/geojson"
OUT = ROOT / "data/processed/scene/centro_blockout.glb"

def polygons(geom):
    if geom is None or geom.is_empty: return
    if isinstance(geom, Polygon):
        yield geom
    elif isinstance(geom, (MultiPolygon, GeometryCollection)):
        for part in geom.geoms:
            yield from polygons(part)

def lines(geom):
    if geom is None or geom.is_empty: return
    if isinstance(geom, (LineString, MultiLineString)):
        if isinstance(geom, LineString): yield geom
        else:
            for part in geom.geoms: yield part
    elif isinstance(geom, GeometryCollection):
        for part in geom.geoms: yield from lines(part)

def flat_mesh(poly, z, color):
    verts, faces = [], []
    for tri in triangulate(poly):
        if not poly.covers(tri.representative_point()): continue
        coords = list(tri.exterior.coords)[:3]
        start = len(verts)
        verts.extend([(x,y,z) for x,y in coords])
        faces.append((start,start+1,start+2))
    if not faces: return None
    mesh=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
    mesh.visual.face_colors=color
    return mesh

def building_mesh(poly, height, color):
    verts, faces = [], []
    ring=list(poly.exterior.coords)[:-1]
    if len(ring)<3: return None
    base=len(verts)
    verts.extend([(x,y,0.0) for x,y in ring])
    verts.extend([(x,y,height) for x,y in ring])
    n=len(ring)
    for i in range(n):
        j=(i+1)%n
        faces.extend([(base+i,base+j,base+n+j),(base+i,base+n+j,base+n+i)])
    roof_index={(round(x,5),round(y,5)):base+n+i for i,(x,y) in enumerate(ring)}
    for tri in triangulate(poly):
        if not poly.covers(tri.representative_point()): continue
        coords=list(tri.exterior.coords)[:3]
        if all((round(x,5),round(y,5)) in roof_index for x,y in coords):
            faces.append(tuple(roof_index[(round(x,5),round(y,5))] for x,y in coords))
    if not faces: return None
    mesh=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
    mesh.visual.face_colors=color
    return mesh

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--data",type=Path,default=DATA)
    parser.add_argument("--output",type=Path,default=OUT)
    args=parser.parse_args()
    files={name:args.data/f"{name}.geojson" for name in ("buildings","roads","public_spaces")}
    missing=[str(p) for p in files.values() if not p.is_file()]
    if missing: raise SystemExit("Camadas ausentes; execute import_center.py primeiro: "+", ".join(missing))
    layers={name:gpd.read_file(path).to_crs("EPSG:31984") for name,path in files.items()}
    all_bounds=[g.total_bounds for g in layers.values() if not g.empty]
    if not all_bounds: raise SystemExit("Nenhuma geometria disponível.")
    minx=min(b[0] for b in all_bounds); miny=min(b[1] for b in all_bounds)
    maxx=max(b[2] for b in all_bounds); maxy=max(b[3] for b in all_bounds)
    ox=(minx+maxx)/2; oy=(miny+maxy)/2
    scene=trimesh.Scene()
    counts={"buildings":0,"roads":0,"public_spaces":0}
    for _,row in layers["buildings"].iterrows():
        kind=str(row.get("building","yes"))
        try: levels=float(row.get("building:levels",0) or 0)
        except (TypeError,ValueError): levels=0
        height=max(3.2,min(45.0,levels*3.1 if levels>0 else (12.0 if kind in ("commercial","retail","office") else 7.0)))
        for poly in polygons(row.geometry):
            shifted=Polygon([(x-ox,y-oy) for x,y in poly.exterior.coords])
            mesh=building_mesh(shifted,height,[174,166,151,255])
            if mesh is not None:
                scene.add_geometry(mesh,node_name=f"building_{counts['buildings']}")
                counts["buildings"]+=1
    width_by_type={"motorway":8.0,"trunk":7.0,"primary":6.5,"secondary":5.5,"tertiary":4.5,"residential":3.5,"service":2.8,"pedestrian":2.5,"footway":1.4,"path":1.2}
    for _,row in layers["roads"].iterrows():
        kind=str(row.get("highway","residential"))
        width=width_by_type.get(kind,3.0)
        for line in lines(row.geometry):
            buffered=line.buffer(width/2,cap_style="flat",join_style="mitre")
            for poly in polygons(buffered):
                shifted=Polygon([(x-ox,y-oy) for x,y in poly.exterior.coords])
                mesh=flat_mesh(shifted,0.035,[65,67,70,255])
                if mesh is not None:
                    scene.add_geometry(mesh,node_name=f"road_{counts['roads']}")
                    counts["roads"]+=1
    for _,row in layers["public_spaces"].iterrows():
        for poly in polygons(row.geometry):
            shifted=Polygon([(x-ox,y-oy) for x,y in poly.exterior.coords])
            mesh=flat_mesh(shifted,0.02,[105,133,91,255])
            if mesh is not None:
                scene.add_geometry(mesh,node_name=f"space_{counts['public_spaces']}")
                counts["public_spaces"]+=1
    args.output.parent.mkdir(parents=True,exist_ok=True)
    scene.export(args.output,file_type="glb")
    report={"format":"glb","crs_source":"EPSG:31984","origin_utm_m":[ox,oy],"local_origin":"scene center at (0,0)","objects":counts,"output":str(args.output)}
    args.output.with_suffix(".json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))
    print("BLOCKOUT 3D gerado. Edifícios são volumes genéricos; não representam fachadas reais.")

if __name__=="__main__": main()
