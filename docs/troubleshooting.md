# Solução de problemas

Use esta ordem: leia a mensagem inteira, identifique em qual sistema ocorreu (Databricks ou GitHub), verifique a etapa anterior e só então repita.

## Não recebi o código de acesso

- Confirme spam/lixo eletrônico e o endereço digitado.
- Aguarde alguns minutos antes de pedir outro código.
- Use o mesmo método escolhido no cadastro.
- Não compartilhe o código OTP.

## Compute não inicia ou está indisponível

- Confirme que selecionou compute **serverless**.
- A Free Edition possui cotas; verifique se apareceu aviso de limite.
- Tente novamente depois do ciclo informado na mensagem.
- Seus dados não são apagados apenas por atingir a cota.

## Não encontro “Repos”

O nome atual é **Git folders**. Abra Workspace, navegue até sua pasta e use **Create → Git folder**.

## GitHub App não vê o repositório

- No GitHub, abra **Settings → Applications → Installed GitHub Apps → Databricks → Configure**.
- Verifique se o proprietário e o repositório correto estão autorizados.
- No Databricks, confirme **Settings → Linked accounts**.
- Reautorize somente depois de validar esses dois pontos.

## Clone falha com permissão

- Use a URL HTTPS correta, terminada opcionalmente em `.git`.
- Confirme que sua credencial é do mesmo usuário que possui acesso ao repositório.
- Para repositório privado, confirme a instalação do App nesse repositório.
- Verifique permissão `CAN MANAGE` na pasta pai.

## Commit & Push está desabilitado

- Confirme que há uma alteração salva.
- Informe uma mensagem de commit.
- Verifique se está em sua branch, não em branch protegida.
- Atualize a credencial se ela estiver expirada/revogada.

## Conflito ao trocar/puxar branch

Não descarte mudanças às cegas. Copie seu texto para local seguro, identifique os arquivos conflitantes e peça revisão. A [documentação oficial de conflitos](https://docs.databricks.com/aws/en/repos/git-operations-with-repos#resolve-merge-conflicts) explica as opções atuais.

## Ainda não resolveu

Ao pedir ajuda, envie: etapa, comportamento esperado, mensagem exata (ocultando identificadores), navegador e ações já tentadas. Nunca envie segredo, OTP ou token.

