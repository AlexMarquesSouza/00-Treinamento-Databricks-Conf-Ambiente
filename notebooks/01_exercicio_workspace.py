# Databricks notebook source
# MAGIC %md
# MAGIC # Exercício extra — dados da turma (sintéticos)
# MAGIC Use somente nomes fictícios. Complete os itens TODO e não publique dados reais de estudantes.

# COMMAND ----------

registros = [
    (1, "Aluno A", "Engenharia", 8.5),
    (2, "Aluno B", "Computação", 7.0),
    (3, "Aluno C", "Estatística", 9.2),
]

df = spark.createDataFrame(registros, ["id", "nome_ficticio", "curso", "nota"])
display(df)

# TODO 1: filtre notas maiores ou iguais a 8
# TODO 2: calcule a média por curso
# TODO 3: registre uma temp view chamada desempenho_sintetico

# COMMAND ----------

# MAGIC %sql
# MAGIC -- TODO 4: consulte desempenho_sintetico e ordene por nota decrescente
# MAGIC SELECT 'complete o exercício' AS status

