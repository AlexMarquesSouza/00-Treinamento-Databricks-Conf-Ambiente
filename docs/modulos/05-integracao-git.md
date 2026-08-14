# 05 — Conectar GitHub ao Databricks

**Tempo:** 50 min · **Meta:** autenticar pelo GitHub App e criar um Git folder.

## Aprenda

A Databricks recomenda o **Databricks GitHub App** para contas hospedadas no GitHub. Ele usa OAuth, permite limitar o acesso a repositórios específicos e evita que o aluno copie um token manualmente. PAT é alternativa para casos incompatíveis, não o caminho principal desta trilha.

## Faça comigo: vincular a conta

1. No Databricks, clique no ícone do usuário e abra **Settings**.
2. Selecione **Linked accounts**.
3. Clique em **Add Git credential**.
4. Selecione **GitHub**, marque **Link Git account** e clique em **Link**.
5. No GitHub, autorize o aplicativo Databricks.
6. Instale o aplicativo em sua conta e prefira **Only select repositories**.
7. Selecione apenas `databricks-estudos` e conclua.

![Tela oficial para vincular a conta GitHub no Databricks](https://docs.databricks.com/aws/en/assets/images/link-github-account-in-databricks-84d9bb46388cb43b8283939751b4edd8.png)

*Imagem da [documentação oficial Databricks](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider). A interface pode mudar.*

## Faça comigo: clonar como Git folder

1. Copie no GitHub a URL HTTPS do repositório, no formato `https://github.com/USUARIO/databricks-estudos.git`.
2. No Databricks, abra sua pasta pessoal em **Workspace**.
3. Clique em **Create → Git folder**.
4. Cole a URL, selecione GitHub e use `databricks-estudos` como nome.
5. Clique em **Create Git folder**.
6. Confirme que README, `.gitignore` e `diario/parte-00.md` aparecem.

A sequência segue a documentação oficial de [conexão do provedor Git](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider) e de [criação de Git folders](https://docs.databricks.com/aws/en/repos/git-operations-with-repos).

## Plano B: PAT

Use PAT somente se o GitHub App não for suportado no seu tipo de conta. Prefira token **fine-grained**, expiração curta, acesso apenas ao repositório necessário e permissão `Contents: Read and write`. Nunca cole o token em notebook, chat, issue ou commit. Veja o procedimento atualizado na [documentação oficial](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider#fine-grained-personal-access-token).

## Agora é com você

Abra `diario/parte-00.md` dentro do Git folder e acrescente uma linha sobre a integração. Ainda não faça commit: essa mudança será usada no próximo módulo.

## Evidência

Anote: método usado (`GitHub App` ou `PAT`), nome do Git folder e confirmação de que os três arquivos foram clonados. Nunca registre o token.

[Próximo: fluxo Git →](06-fluxo-git.md)

