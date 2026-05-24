# Primeiro Passo — Colocar no GitHub

## 1. Abra o terminal dentro de D:\AvePro\AvePro\

```
Win + R → cmd → Enter
cd D:\AvePro\AvePro
```

## 2. Execute o setup (uma unica vez)

```cmd
setup_github.bat
```

Ou manualmente:

```cmd
git init
git branch -M main
git config user.email "cipolari@odonty.com.br"
git config user.name "AvePro"
git remote add origin https://github.com/admavepro/instagram.git
git add .
git commit -m "feat: estrutura inicial AvePro - agentes reais"
git push -u origin main
```

## 3. Autenticacao no GitHub

Quando pedir usuario/senha:
- **Usuario:** admavepro
- **Senha:** use um Personal Access Token (NAO a senha da conta)

Criar token: GitHub.com > Settings > Developer settings >
Personal access tokens > Tokens (classic) > Generate new token
- Scopes: marcar `repo` (acesso completo)

## 4. Verificar

Apos o push, acesse:
https://github.com/admavepro/instagram

Deve aparecer toda a estrutura do projeto.

---

## Por que o push nao foi feito automaticamente?

O ambiente sandbox nao consegue:
1. Criar repositorio Git dentro de volumes montados do Windows
2. Autenticar no GitHub (nao tem seu token pessoal)

Isso nao e um bug — e uma limitacao de segurança correta.
Seu token GitHub nunca deve ser compartilhado com ambientes externos.
