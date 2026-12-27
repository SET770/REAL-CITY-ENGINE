# Pipeline geográfico

O pipeline será executado em ambiente remoto (por exemplo, Kaggle Notebooks ou Codespaces), respeitando cotas gratuitas e limites das fontes.

Primeiro marco: obter um recorte controlado do Centro de Vitória da Conquista e exportar vias, edifícios, POIs e espaços públicos em camadas GeoJSON.

Requisitos planejados:
- Python 3.11+
- OSMnx
- GeoPandas
- Shapely
- Pyogrio

O script inicial será adicionado após validar a área de recorte e a disponibilidade dos serviços de dados. Execuções devem ser idempotentes, registrar parâmetros e permitir retomada. Não usar Kaggle como servidor permanente.
