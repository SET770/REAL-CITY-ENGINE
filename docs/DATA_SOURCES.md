# Fontes de dados, cobertura e licenças

## OpenStreetMap (OSM)

Usar OSM como base inicial para vias, edifícios e pontos de interesse mapeados. A cobertura varia: lojas pequenas, comércio informal, camelôs, feiras e atividades temporárias podem estar ausentes ou desatualizados.

- Consultar a política de uso dos serviços públicos (Nominatim/Overpass) e respeitar limites; não executar consultas massivas repetidas.
- Preservar atribuição: **© OpenStreetMap contributors**.
- Dados OSM são licenciados sob ODbL. Antes de distribuir bases derivadas ou banco geográfico, revisar as obrigações de atribuição e compartilhamento pela mesma licença quando aplicáveis.
- Referência: https://www.openstreetmap.org/copyright

## Fontes públicas municipais

Investigar dados abertos e cadastros geográficos da Prefeitura de Vitória da Conquista, incluindo informações de praças, áreas verdes, equipamentos públicos e cadastro urbano. Confirmar licença, data, precisão e condições de reutilização antes de incorporar.

## Comércio e vida urbana

Para ampliar a cobertura além do OSM:
- cadastros e portais públicos com licença compatível;
- diretórios públicos com termos de reutilização compatíveis;
- levantamento manual documentado de pontos de referência;
- camadas de autoria própria para feiras, ambulantes, camelôs e ocupações temporárias.

Não assumir que um diretório comercial permite copiar seus dados. Não raspar dados de plataformas sem autorização.

## Imagens e mapas

Não usar imagens, modelos ou geometria extraídos de Google Street View/Google Maps como ativos derivados sem autorização/licença adequada. Fotografias de referência devem ter origem e licença registradas; podem orientar modelagem manual sem copiar conteúdo protegido.

## Metadados obrigatórios

Cada conjunto de dados deve registrar:
- fonte e URL;
- licença/termos;
- data de aquisição;
- área geográfica;
- versão/parâmetros da consulta;
- transformações aplicadas;
- limitações conhecidas.

## Regra de qualidade

Ausência de um estabelecimento na fonte não significa que ele não exista. Não gerar nomes, endereços ou coordenadas fictícias para preencher lacunas.
