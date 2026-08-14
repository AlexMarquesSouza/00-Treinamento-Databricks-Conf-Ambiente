# 04 — Conectar GitHub ao Databricks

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
7. Selecione apenas `databricks-estudos-SEU-USUARIO`, criado a partir do template, e conclua.

![Tela oficial para vincular a conta GitHub no Databricks](https://docs.databricks.com/aws/en/assets/images/link-github-account-in-databricks-84d9bb46388cb43b8283939751b4edd8.png)

*Imagem da [documentação oficial Databricks](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider). A interface pode mudar.*

## Faça comigo: clonar como Git folder

1. Abra **sua cópia** no GitHub e copie a URL HTTPS, no formato `https://github.com/USUARIO/databricks-estudos-USUARIO.git`. Não copie a URL do repositório do professor.
2. No Databricks, abra sua pasta pessoal em **Workspace**.
3. Clique em **Create → Git folder**.
4. Cole a URL, selecione GitHub e mantenha um nome que identifique sua cópia.
5. Clique em **Create Git folder**.
6. Confirme que README, `.gitignore`, `docs`, `notebooks` e `diario/parte-00.md` aparecem.

A sequência segue a documentação oficial de [conexão do provedor Git](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider) e de [criação de Git folders](https://docs.databricks.com/aws/en/repos/git-operations-with-repos).

## Crie sua branch antes de editar

1. Dentro do Git folder, clique no indicador de branch/Git.
2. Clique em **Create branch**.
3. Use `aluno/SEU-USUARIO/parte-00`, sem espaços ou acentos.
4. Escolha `main` como branch de origem e confirme.
5. Verifique se o nome da nova branch aparece no indicador Git.

Daqui em diante, todas as alterações práticas desta parte devem acontecer nessa branch, nunca diretamente em `main`.

## Plano B: PAT

Use PAT somente se o GitHub App não for suportado no seu tipo de conta. Prefira token **fine-grained**, expiração curta, acesso apenas ao repositório necessário e permissão `Contents: Read and write`. Nunca cole o token em notebook, chat, issue ou commit. Veja o procedimento atualizado na [documentação oficial](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider#fine-grained-personal-access-token).

## Agora é com você

Já em sua branch:

1. Abra `diario/parte-00.md` e acrescente uma linha sobre a integração.
2. Abra `entregas/passaporte-parte-00.md` e preencha a linha do módulo 04.
3. Ainda não faça commit: essas mudanças serão versionadas junto com o primeiro notebook no módulo de fluxo Git.

## Evidência

Anote: método usado (`GitHub App` ou `PAT`), nome do Git folder, nome da branch e confirmação de que o conteúdo do template foi clonado. Nunca registre o token.

[Próximo: primeiro notebook →](05-primeiro-notebook.md)
