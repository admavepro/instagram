@echo off
:: AvePro -- Script de setup Git para Windows
:: Execute este arquivo UMA VEZ dentro de D:\AvePro\AvePro\
:: Duplo clique ou: cd D:\AvePro\AvePro && setup_github.bat

echo.
echo =============================================
echo  AvePro -- Configuracao Git + GitHub
echo =============================================
echo.

:: Verificar se git esta instalado
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Git nao encontrado. Instale em https://git-scm.com
    pause
    exit /b 1
)

cd /d D:\AvePro\AvePro

:: Inicializar repositorio
git init
git branch -M main

:: Configurar identidade
git config user.email "cipolari@odonty.com.br"
git config user.name "AvePro"

:: Adicionar remote
git remote remove origin 2>nul
git remote add origin https://github.com/admavepro/instagram.git

:: Adicionar todos os arquivos
git add .

:: Commit inicial
git commit -m "feat: estrutura inicial AvePro - agentes reais, zero fantasmas

- ContentAgent: gera conteudo via Anthropic SDK (real)
- SocialAgent: publica no Instagram via instagrapi (real)
- AnalyticsAgent: coleta metricas reais via instagrapi
- Memory: SQLite + FTS5 (testado, 4/4 testes passaram)
- Orchestrator: APScheduler 24/7 (real)
- Workflows: posting + reporting (funcionais)
- Skills: 3 skills registradas na memoria procedural
- RULES.md: 8 regras anti-fantasma definidas
- Container: Dockerfile + docker-compose reais
- Obsidian: vault completo com status honesto

REMOVIDO: hermes-agent (nao existe no PyPI)
REMOVIDO: python-sendgrid (nao existe no PyPI)
ZERO NotImplementedError no codigo"

echo.
echo =============================================
echo  Proximo passo: fazer push para o GitHub
echo =============================================
echo.
echo Para fazer o push, execute:
echo   git push -u origin main
echo.
echo Se pedir autenticacao, use um Personal Access Token (PAT):
echo   GitHub.com > Settings > Developer settings > Personal access tokens
echo   Scopes necessarios: repo (full)
echo.
pause
