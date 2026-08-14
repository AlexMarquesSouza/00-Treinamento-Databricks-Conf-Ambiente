# Parte 00 — Configuração do ambiente Databricks

Trilha introdutória, em português, para preparar estudantes de graduação para a **Parte 01 — Databricks Júnior**. O foco é criar uma conta no Databricks Free Edition, conhecer o workspace, executar o primeiro notebook e configurar um fluxo seguro com GitHub.

> Material educacional independente. Databricks, Apache Spark e GitHub são marcas de seus respectivos proprietários.

## Comece aqui

1. Abra o [site do curso](docs/index.md).
2. Siga os módulos na ordem indicada.
3. Faça os desafios e registre as evidências no [passaporte de conclusão](docs/avaliacao/passaporte.md).
4. Execute o notebook [`00_validacao_ambiente.py`](notebooks/00_validacao_ambiente.py) no Databricks.

**Carga horária sugerida:** 6 a 8 horas.  
**Pré-requisitos:** navegador atualizado, e-mail pessoal e conta gratuita no GitHub.

## Conteúdo

| Etapa | Resultado esperado |
|---|---|
| 00. Boas-vindas | Entender o objetivo, as regras e o mapa da trilha |
| 01. Conta | Criar e acessar o Databricks Free Edition |
| 02. Workspace | Reconhecer a interface e organizar arquivos |
| 03. Preparar GitHub | Criar sua cópia segura a partir do template |
| 04. Integração Git | Conectar GitHub e clonar um Git folder |
| 05. Primeiro notebook | Executar Python e SQL dentro do Git folder |
| 06. Fluxo Git | Criar branch, alterar, commit, push e pull request |
| 07. Segurança | Aplicar práticas mínimas de dados e credenciais |
| 08. Checkpoint | Validar o ambiente e liberar a Parte 01 |

## Publicar como site

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Abra `http://127.0.0.1:8000`. Um workflow de GitHub Pages está em `.github/workflows/docs.yml`.

## Estrutura

```text
docs/                 teoria, laboratórios, avaliação e referências
diario/               anotações de aprendizagem do aluno
entregas/             passaporte preenchido e evidências da conclusão
notebooks/            notebooks importáveis no Databricks
.github/workflows/    publicação automática do site
mkdocs.yml            navegação e identidade visual
```

## Fontes e atualização

As instruções operacionais apontam para documentação oficial e registram uma data de verificação. Como a interface SaaS muda, consulte [fontes oficiais e política de atualização](docs/referencias.md) antes de ministrar uma turma.
