# 04 — Preparar o GitHub

**Tempo:** 45 min · **Meta:** criar um repositório de estudos com configuração segura.

## Aprenda

Git registra versões; GitHub hospeda repositórios e facilita colaboração. No Databricks, um **Git folder** é uma cópia ligada a um repositório remoto. Cada aluno deve trabalhar em sua própria branch.

## Faça comigo

1. Entre no GitHub e clique em **New repository**.
2. Use o nome `databricks-estudos`.
3. Para a disciplina, escolha **Private** salvo orientação diferente do professor.
4. Marque **Add a README file**.
5. Escolha `.gitignore` para Python.
6. Crie o repositório.
7. Em **Settings → Collaborators**, só adicione pessoas autorizadas.

Crie pelo editor web o arquivo `diario/parte-00.md`:

```markdown
# Diário — Parte 00

## O que aprendi

- 

## Dúvidas

- 
```

Faça um commit com a mensagem `docs: inicia diario da parte 00`.

## Segurança essencial

Nunca faça commit de `.env`, `.databrickscfg`, tokens, senhas ou datasets com dados pessoais. O `.gitignore` ajuda, mas não substitui atenção. Se um segredo for publicado, removê-lo do arquivo não basta: revogue-o e gere outro.

## Agora é com você

No README do seu repositório, acrescente objetivo, estrutura inicial e uma regra de segurança. Use uma mensagem de commit que explique a mudança.

## Evidência

Registre a URL do repositório apenas se ele puder ser compartilhado com o professor; caso contrário, anote nome e hash curto do commit.

[Próximo: conectar o GitHub →](05-integracao-git.md)

