# Pipeline geográfico

O pipeline é executado em ambiente remoto (Kaggle Notebooks ou Codespaces), respeitando cotas gratuitas e limites das fontes. Não é um servidor permanente.

## Importar o Centro

Na raiz do repositório:

```bash
python -m pip install -r requirements.txt
python pipeline/osm_import/import_center.py
python pipeline/validate_outputs.py
python pipeline/package_outputs.py
```

O importador consulta o limite reconhecido pelo Nominatim/OSM para "Centro, Vitória da Conquista, Bahia, Brazil" e exporta camadas GeoJSON em `data/processed/`. Se o serviço não reconhecer o limite, a execução falha; não cria um recorte geográfico fictício.

## Arquivos gerados

- `geojson/`: limite, vias, edifícios, POIs, espaços públicos e grafo viário.
- `reports/osm_import_report.json`: parâmetros, fonte, data e contagem por camada.
- `data/REAL-CITY-ENGINE-centro-osm.zip`: pacote pronto para baixar no Kaggle.

Os dados processados não devem ser enviados ao Git. OSM pode não conter todos os comércios, camelôs, hippies, feiras ou ambulantes. Esses elementos exigirão fontes públicas adicionais e levantamento próprio/licenciado.

## Licença e atribuição

Exibir atribuição © OpenStreetMap contributors e revisar as obrigações da ODbL antes de compartilhar bases derivadas.
