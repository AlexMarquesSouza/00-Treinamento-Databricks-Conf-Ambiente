# 03 — Preparar o GitHub

**Tempo:** 45 min · **Meta:** criar sua cópia do repositório-modelo com configuração segura.

## Aprenda

Git registra versões; GitHub hospeda repositórios e facilita colaboração. No Databricks, um **Git folder** é uma cópia ligada a um repositório remoto.

O repositório do professor é um **template**: ele serve como modelo, mas não é o local onde você fará as entregas. Cada aluno cria um novo repositório em sua própria conta, já contendo o site, os notebooks e os arquivos de apoio.

!!! warning "Não trabalhe no repositório do professor"
    Não use **Fork** e não tente enviar alterações diretamente ao repositório original. Use **Use this template → Create a new repository** para criar uma cópia independente.

## Faça comigo

1. Entre no GitHub com sua conta pessoal.
2. Abra o [repositório-modelo da Parte 00](https://github.com/AlexMarquesSouza/00-Treinamento-Databricks-Conf-Ambiente).
3. Clique em **Use this template → Create a new repository**.
4. Em **Owner**, selecione sua própria conta.
5. Use o padrão `databricks-estudos-SEU-USUARIO`, sem espaços ou acentos.
6. Para a disciplina, escolha **Private**, salvo orientação diferente do professor.
7. Clique em **Create repository**. Não é necessário adicionar README nem `.gitignore`: eles já vêm do template.
8. Confirme que o novo endereço começa com seu usuário, e não com `AlexMarquesSouza`.
9. Verifique se as pastas `docs`, `notebooks` e `diario` aparecem em sua cópia.
10. Em **Settings → Collaborators**, adicione somente o professor ou pessoas autorizadas, conforme a regra da turma.

!!! tip "Atalho direto"
    Se o botão não for encontrado, use [Criar meu repositório a partir do template](https://github.com/new?template_name=00-Treinamento-Databricks-Conf-Ambiente&template_owner=AlexMarquesSouza).

## Segurança essencial

Nunca faça commit de `.env`, `.databrickscfg`, tokens, senhas ou datasets com dados pessoais. O `.gitignore` ajuda, mas não substitui atenção. Se um segredo for publicado, removê-lo do arquivo não basta: revogue-o e gere outro.

## Agora é com você

Abra `diario/parte-00.md` pelo editor web de **sua cópia**. Preencha a seção “O que aprendi” com duas observações e registre uma dúvida. Faça o primeiro commit com a mensagem `docs: inicia diario da parte 00`.

## Evidência

Registre a URL de sua cópia apenas se ela puder ser compartilhada com o professor. Anote também o nome do repositório e o hash curto do primeiro commit.

[Próximo: conectar o GitHub →](05-integracao-git.md)
