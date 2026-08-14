# 05 — Primeiro notebook com Python e SQL

**Tempo:** 55 min · **Meta:** executar células em compute serverless dentro do Git folder e criar uma tabela temporária.

## Aprenda

Um notebook combina código, texto e resultados. A linguagem padrão pode ser Python, mas uma célula pode usar outra linguagem com um *magic command*, como `%sql`. No Free Edition, a execução usa compute serverless sujeito a cotas.

## Faça comigo

1. Em **Workspace**, abra o Git folder criado no módulo anterior. Confirme que ele pertence à sua cópia do repositório.
2. Dentro do Git folder, abra a pasta `notebooks` e clique em **Create → Notebook**.
3. Nomeie `meu_primeiro_notebook` e escolha Python.
4. No seletor de compute, escolha **Serverless** se ainda não estiver selecionado.
5. Confirme no indicador Git que você está em `aluno/SEU-USUARIO/parte-00`. Se aparecer `main`, volte ao módulo anterior e crie sua branch antes de editar.
6. Execute cada célula com `Shift + Enter`.

```python
nome = "Estudante Databricks"
print(f"Olá, {nome}!")
```

```python
dados = [(1, "Ana", 9.0), (2, "Bruno", 7.5), (3, "Carla", 8.5)]
df = spark.createDataFrame(dados, ["id", "nome", "nota"])
display(df)
df.createOrReplaceTempView("notas_turma")
```

Em uma nova célula:

```sql
%sql
SELECT
  COUNT(*) AS estudantes,
  ROUND(AVG(nota), 2) AS media
FROM notas_turma
```

O DataFrame e a view temporária existem apenas na sessão atual. Ainda não criamos uma tabela persistente.

## Agora é com você

1. Acrescente dois estudantes ao conjunto.
2. Escreva uma consulta SQL que mostre apenas notas maiores ou iguais a 8.
3. Ordene da maior para a menor nota.
4. Crie uma visualização simples usando a interface de resultado.
5. Acrescente uma célula Markdown explicando o resultado em suas palavras.

## Evidência

Em `entregas/passaporte-parte-00.md`, registre na linha do módulo 05: quantidade final de estudantes, média encontrada e nome de quem teve a maior nota.

!!! success "Código versionável desde o início"
    Como o notebook foi criado dentro do Git folder e na branch do aluno, ele aparecerá como alteração pendente. No próximo módulo você versionará o notebook junto com o diário.

## Teste rápido

- Por que `display(df)` é útil em um notebook?
- Para que serve `%sql`?
- A view `notas_turma` continuará existindo em uma nova sessão? Por quê?

Referências: [notebooks Databricks](https://docs.databricks.com/aws/en/notebooks/) e [tutorial oficial de consulta e visualização](https://docs.databricks.com/aws/en/getting-started/quick-start).

[Próximo: fluxo Git →](06-fluxo-git.md)
