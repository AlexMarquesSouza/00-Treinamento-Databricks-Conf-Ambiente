# 02 — Conhecer e organizar o workspace

**Tempo:** 40 min · **Meta:** localizar as áreas essenciais sem medo da interface.

## Aprenda

Pense no workspace como a bancada de trabalho. Os itens mais usados nesta trilha são:

| Área | Para que serve agora |
|---|---|
| Workspace | pastas, notebooks, arquivos e Git folders |
| Catalog | dados governados: catálogos, schemas, tabelas e volumes |
| SQL Editor | consultas SQL e visualizações |
| Compute | capacidade que executa código; aqui será serverless |
| Jobs & Pipelines | automação; será explorada em partes futuras |

Os nomes/posições podem mudar, mas os conceitos permanecem. Consulte a [visão geral do workspace](https://docs.databricks.com/aws/en/workspace/).

## Faça comigo

1. Abra **Workspace** na barra lateral.
2. Localize sua pasta pessoal em **Users → seu e-mail**.
3. Dentro dela, use **Create → Folder** e crie `databricks-estudos`.
4. Abra **Catalog** e observe a hierarquia catálogo → schema → objeto. Não altere permissões.
5. Abra o **SQL Editor** e identifique o seletor de warehouse/compute.
6. Volte para sua pasta pessoal.

```mermaid
flowchart TD
  C["Catálogo"] --> S["Schema"]
  S --> T["Tabela"]
  S --> V["View"]
  S --> O["Volume"]
```

## Agora é com você

Crie dentro de `databricks-estudos` duas subpastas: `rascunhos` e `entregas`. Depois responda: por que uma pasta de Workspace não é a mesma coisa que um schema no Catalog?

## Evidência

Anote os nomes das duas pastas e sua resposta. Capturas são opcionais; se fizer uma, oculte e-mail e URL.

[Próximo: primeiro notebook →](03-primeiro-notebook.md)

