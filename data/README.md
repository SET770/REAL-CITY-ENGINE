# Dados geográficos

Os dados brutos e exportações grandes não devem ser commitados neste repositório.

Estrutura recomendada no armazenamento remoto:
- `raw/osm/`: respostas originais da fonte.
- `processed/geojson/`: camadas normalizadas.
- `processed/reports/`: estatísticas, lacunas e validação.
- `exports/sectors/`: setores prontos para o motor.

Formato inicial: GeoJSON UTF-8, um arquivo por camada. Registrar CRS, origem, data e licença em metadados JSON ao lado dos arquivos. Não colocar chaves, tokens ou dados pessoais no repositório.
