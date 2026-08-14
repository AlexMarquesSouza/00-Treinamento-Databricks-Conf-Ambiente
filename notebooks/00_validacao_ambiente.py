# Databricks notebook source
# MAGIC %md
# MAGIC # Checkpoint da Parte 00
# MAGIC Execute todas as células em compute serverless. Não adicione tokens, senhas ou dados pessoais.

# COMMAND ----------

from datetime import datetime, timezone

print("Python: OK")
print(f"Execução UTC: {datetime.now(timezone.utc).isoformat(timespec='seconds')}")

# COMMAND ----------

dados = [
    (1, "conta_free", True),
    (2, "compute_serverless", True),
    (3, "github_conectado", True),
    (4, "git_folder_clonado", True),
]

validacao_df = spark.createDataFrame(dados, ["ordem", "item", "concluido"])
display(validacao_df.orderBy("ordem"))
validacao_df.createOrReplaceTempView("validacao_parte_00")

assert validacao_df.count() == 4
assert validacao_df.filter("concluido = true").count() == 4
print("Spark DataFrame: OK")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC   COUNT(*) AS total_itens,
# MAGIC   SUM(CASE WHEN concluido THEN 1 ELSE 0 END) AS itens_concluidos,
# MAGIC   CASE
# MAGIC     WHEN COUNT(*) = SUM(CASE WHEN concluido THEN 1 ELSE 0 END)
# MAGIC       THEN 'PRONTO PARA A PARTE 01'
# MAGIC     ELSE 'REVISE A PARTE 00'
# MAGIC   END AS resultado
# MAGIC FROM validacao_parte_00

# COMMAND ----------

# MAGIC %md
# MAGIC ## Desafio do aluno
# MAGIC 1. Troque para `false` qualquer item que ainda não concluiu.
# MAGIC 2. Acrescente uma coluna `evidencia` sem inserir dados sensíveis.
# MAGIC 3. Execute novamente e registre o resultado no passaporte.

