# 07 — Segurança e higiene do ambiente

**Tempo:** 35 min · **Meta:** reconhecer dados e configurações que não podem ser publicados.

## Aprenda

Segurança começa antes do código. Três controles simples evitam a maioria dos acidentes acadêmicos:

1. **Menor privilégio:** autorize apenas o repositório necessário.
2. **Nenhum segredo no Git:** credenciais ficam fora dos arquivos versionados.
3. **Dados adequados:** use dados públicos, sintéticos ou anonimizados.

## Classifique antes de publicar

| Item | Pode ir para Git público? | Ação |
|---|---:|---|
| código sem credenciais | sim | revisar antes do commit |
| dataset público com licença | depende | citar fonte e licença |
| e-mail/RA/CPF de aluno | não | remover ou anonimizar |
| token/PAT/senha/OTP | nunca | revogar se exposto |
| `.databrickscfg` ou `.env` | nunca | adicionar ao `.gitignore` |
| URL interna e identificadores | geralmente não | ocultar em capturas |

## Faça comigo

1. Confirme que `.env` e `.databrickscfg` estão no `.gitignore`.
2. No GitHub, abra **Settings → Applications** e verifique que o Databricks App acessa somente o repositório escolhido.
3. Revise o histórico do pull request e confirme que nenhum segredo aparece.
4. Crie `SEGURANCA.md` com as regras de dados da disciplina.

## Agora é com você: incidente simulado

Um colega commitou um token e depois apagou a linha em outro commit. Responda:

1. O token ainda pode ser recuperado no histórico?
2. Qual deve ser a primeira ação?
3. Por que apenas tornar o repositório privado não resolve completamente?

## Evidência

Registre as respostas e o hash do commit que adicionou `SEGURANCA.md` na linha do módulo 07 de `entregas/passaporte-parte-00.md`.

!!! danger "Se você expôs um segredo real"
    Revogue-o imediatamente no serviço emissor, gere outro apenas se necessário, informe o professor sem enviar o valor e verifique logs de uso. Trate o segredo como comprometido mesmo que o commit seja apagado.

[Próximo: checkpoint final →](08-checkpoint.md)
