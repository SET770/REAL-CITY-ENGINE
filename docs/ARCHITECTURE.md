# Arquitetura técnica

## Fluxo de dados

```
OpenStreetMap + fontes públicas
          |
          v
Aquisição geográfica (nuvem)
          |
          v
Normalização / validação / classificação
          |
          v
GeoJSON por camada + metadados
          |
          v
Geração procedural de malha urbana
          |
          v
Setores 3D otimizados
          |
          v
Godot: exploração e gameplay futuro
```

## Camadas geográficas

- **roads:** vias, caminhos, cruzamentos e classes de via.
- **buildings:** contornos de edifícios e atributos disponíveis.
- **places:** lojas, serviços, mercados, galerias, oficinas e demais POIs.
- **public_spaces:** praças, parques, áreas verdes e equipamentos públicos.
- **transport:** pontos e estruturas de transporte quando mapeados.
- **water:** rios, córregos e corpos d'água relevantes.

Cada feição deve preservar, quando disponível: identificador da fonte, nome, categoria/tags, geometria, licença/fonte e data de aquisição.

## Sistema de coordenadas

Dados de origem podem vir em WGS84 (EPSG:4326). Para operações métricas, reprojetar para um CRS projetado adequado à região. O jogo usa coordenadas locais por setor, com origem documentada e conversão reproduzível.

## Setorização e desempenho

- Gerar setores independentes com margem de continuidade nas bordas.
- Usar instancing para elementos repetidos.
- Preferir geometria simples, atlas de textura e materiais compartilhados.
- Criar LOD para edifícios e objetos distantes.
- Fazer bake de iluminação quando viável.
- Evitar carregar a cidade inteira de uma vez.

## Princípio de fidelidade

A fidelidade principal é geográfica e urbana: alinhamento das ruas, formato dos quarteirões, posição dos espaços públicos e identidade dos pontos comerciais conhecidos. Edificações comuns podem ser procedurais e genéricas, sem alegar reprodução exata.
