# 06 — Branch, commit, push e pull request

**Tempo:** 60 min · **Meta:** completar um ciclo de colaboração sem editar diretamente a branch principal.

## Aprenda

```mermaid
flowchart LR
  M["main atualizada"] --> B["criar branch"]
  B --> E["editar"]
  E --> C["commit"]
  C --> P["push"]
  P --> R["pull request"]
  R --> V["revisão/merge"]
```

Uma branch isola seu trabalho. Commit registra uma unidade coerente de mudança. Push envia os commits ao GitHub. Pull request propõe integrar a branch e permite revisão.

## Faça comigo

1. Abra o Git folder no Databricks e clique no indicador de branch/Git.
2. Confirme que está em `aluno/SEU-USUARIO/parte-00`, criada antes das edições. Não continue se aparecer `main`.
3. Confirme que a alteração do diário e o notebook `meu_primeiro_notebook` aparecem como não commitados.
4. Use a mensagem `feat: adiciona primeiro notebook e registra integracao`.
5. Clique em **Commit & Push**.
6. No GitHub, abra o repositório e crie um pull request da sua branch para `main`.
7. Escreva título claro, resumo e como verificou a mudança.
8. Se estiver trabalhando sozinho, revise os arquivos alterados antes do merge. Siga a regra definida pelo professor para integrar.

![Diálogo Git oficial do Databricks com alterações para commit e push](https://docs.databricks.com/aws/en/assets/images/git-commit-push-3e3acc438be0b1b47c7a4540f5cca854.png)

*A imagem é da [documentação oficial de operações Git](https://docs.databricks.com/aws/en/repos/git-operations-with-repos); se não carregar, use a própria página como referência visual.*

## Agora é com você

Crie no Git folder um notebook `notebooks/saudacao.py` com uma célula que imprima seu primeiro nome e a data. Faça commit e push na mesma branch, usando uma mensagem diferente e específica. Verifique se os dois notebooks aparecem no pull request.

## Evidência

Atualize a linha do módulo 06 em `entregas/passaporte-parte-00.md` com o nome da branch, hashes curtos dos dois commits e URL/número do pull request. Inclua essa atualização em um commit antes de concluir a entrega.

## Regras de equipe

- Faça pull antes de começar.
- Uma tarefa por branch.
- Commits pequenos e mensagens explicativas.
- Não compartilhe o mesmo Git folder entre vários alunos; cada um clona o seu.
- Não use force push nesta trilha.

[Próximo: segurança →](07-seguranca.md)
