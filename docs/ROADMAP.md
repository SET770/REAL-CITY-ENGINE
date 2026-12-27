# Roteiro de desenvolvimento

## M0 — Fundação
- [x] Criar repositório e documentar objetivo.
- [x] Definir cidade, primeiro setor e prioridades.
- [ ] Configurar ambiente remoto gratuito (Codespaces/Kaggle, conforme cotas disponíveis).
- [ ] Definir formato de intercâmbio geográfico e convenções de coordenadas.

## M1 — Base geográfica do Centro
- [ ] Obter limite/recorte de trabalho para o Centro.
- [ ] Importar vias e cruzamentos.
- [ ] Importar edifícios e áreas públicas disponíveis.
- [ ] Importar POIs: comércio, serviços, mercados, galerias, praças e turismo.
- [ ] Gerar relatório de cobertura e lacunas.
- [ ] Salvar dados brutos e processados fora do Git.

## M2 — Gerador urbano
- [ ] Construir grafo viário e superfícies de ruas.
- [ ] Gerar calçadas e quarteirões.
- [ ] Associar edifícios a lotes/quadras.
- [ ] Criar tipologias procedurais de fachadas e comércio.
- [ ] Criar objetos de referência para mercados, galerias e praças.

## M3 — Primeira região jogável
- [ ] Exportar primeiro setor para Godot.
- [ ] Criar colisões e navegação básica.
- [ ] Adicionar materiais urbanos leves e iluminação baked.
- [ ] Testar escala, orientação e continuidade das ruas.

## M4 — Desempenho
- [ ] Dividir a cidade em setores carregáveis.
- [ ] Implementar LOD e instancing.
- [ ] Reduzir draw calls, polígonos e tamanho de texturas.
- [ ] Medir uso de memória e FPS em hardware fraco.

## M5 — Expansão
- [ ] Expandir para bairros vizinhos.
- [ ] Completar comércio e equipamentos públicos com fontes adicionais.
- [ ] Preparar pontos de interesse para sistemas futuros de personagens e veículos.

## Critérios para considerar o primeiro setor pronto
- Ruas e cruzamentos têm posição e conectividade coerentes com a base geográfica.
- Praças e pontos públicos mapeados aparecem em posições corretas.
- Cada POI importado mantém categoria, nome e fonte.
- Dados ausentes ou duvidosos são identificados, não inventados.
- O setor abre no motor sem exigir os dados brutos durante o jogo.
- Há medição de desempenho documentada.
