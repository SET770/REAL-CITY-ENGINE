# REAL-CITY-ENGINE

**Cidade 3D baseada em Vitória da Conquista (BA), começando pelo Centro.**

O objetivo é construir uma cidade explorável com malha urbana geograficamente fiel, comércio e equipamentos urbanos reconhecíveis, mas com geometria otimizada para computadores modestos. Casas podem ser genéricas; ruas, quarteirões, praças, mercados, galerias e pontos conhecidos são prioridade.

## Direção do projeto

- **Cidade inicial:** Vitória da Conquista, Bahia, Brasil.
- **Primeiro setor:** Centro comercial e histórico.
- **Motor-alvo:** Godot 4 (a confirmar na primeira prova técnica).
- **Pipeline:** dados abertos → limpeza e classificação → geração procedural → setores 3D → exportação.
- **Execução:** desenvolvimento e processamento em nuvem, sem exigir compilação no computador do usuário.
- **Meta visual:** cidade brasileira reconhecível, estilo realista simplificado, com baixo custo de CPU/GPU.

## O que vem primeiro

1. Ruas, cruzamentos, calçadas e quarteirões.
2. Praças e áreas públicas.
3. Mercados, galerias, comércio e serviços mapeados.
4. Edificações genéricas adaptadas aos lotes.
5. Detalhamento visual, iluminação e otimização.
6. Expansão por setores e integração com gameplay.

## Estrutura

- `docs/`: visão técnica, roteiro e fontes/licenças.
- `pipeline/`: ferramentas de aquisição e preparação de dados.
- `data/`: instruções e convenções para dados geográficos; arquivos pesados ficam fora do Git.
- `game/`: projeto Godot, quando a primeira cena-base estiver pronta.

## Começar

Leia [o roteiro](docs/ROADMAP.md), [a arquitetura](docs/ARCHITECTURE.md) e [as fontes de dados](docs/DATA_SOURCES.md).

## Regras importantes

- Não tratar ausência de um ponto no OpenStreetMap como prova de que ele não existe.
- Não inventar coordenadas ou estabelecimentos: dados incompletos ficam marcados para revisão.
- Não copiar imagens ou geometria protegida de serviços de mapas sem licença.
- Preservar atribuição e obrigações da licença dos dados usados.
- Não versionar arquivos brutos grandes, tiles ou exportações 3D no Git.
- Cada etapa deve ser retomável e gerar artefatos verificáveis.

## Status

**Fase atual: fundação do projeto e pipeline geográfico inicial.**
