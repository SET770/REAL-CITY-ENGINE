# Cena 3D procedural — primeiro blockout

O script `pipeline/scene/build_scene.py` gera uma cena GLB inicial a partir das camadas GeoJSON.

## Executar

```bash
python pipeline/osm_import/import_center.py
python pipeline/validate_outputs.py
python pipeline/scene/build_scene.py
python pipeline/package_outputs.py
```

## Elementos incluídos

- Edifícios OSM: volumes extrudados com altura estimada por número de pavimentos quando disponível; sem esse dado, usa tipologia genérica.
- Ruas OSM: superfícies obtidas pelo buffer das linhas viárias, com larguras aproximadas por classe.
- Espaços públicos: polígonos OSM representados como superfícies verdes.
- Origem local: coordenadas projetadas em SIRGAS 2000 / UTM 24S (EPSG:31984), com origem da cena centralizada.

## Limitações conhecidas

- É um blockout técnico, não uma reprodução visual final.
- Não gera fachadas detalhadas, telhados, mobiliário urbano, calçadas independentes ou interiores.
- Geometrias com buracos internos e relações complexas podem precisar de tratamento adicional.
- Alturas são estimativas, não medições de campo.
- A cobertura OSM pode omitir lojas, camelôs, hippies, barracas e outros comércios informais.
- Validar escala, orientação e alinhamento visual no Godot antes de considerar o setor pronto.

Atribuição dos dados: © OpenStreetMap contributors — ODbL.
