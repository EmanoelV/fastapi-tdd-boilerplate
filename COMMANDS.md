# Comandos Úteis - SaaS Idea Validator Backend

## 🚀 Setup Inicial

```bash
# Criar e ativar ambiente virtual
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Instalar dependências
pip install -r requirements-dev.txt
```

## 🧪 Testes

```bash
# Todos os testes
pytest -v

# Por tipo
pytest -m unit -v
pytest -m integration -v
pytest -m e2e -v

# Com cobertura
pytest --cov=app --cov-report=term
pytest --cov=app --cov-report=html  # Gera relatório em htmlcov/

# Teste específico
pytest tests/unit/test_config.py -v
pytest tests/unit/test_config.py::test_settings_default_values -v
```

## 🎨 Formatação e Qualidade

```bash
# Formatar código (aplica mudanças)
black app/ tests/

# Verificar formatação (apenas verifica)
black --check app/ tests/

# Organizar imports
isort app/ tests/

# Verificar com isort (apenas verifica)
isort --check-only app/ tests/

# Linter (verifica erros)
flake8 app/ tests/

# Type checking
mypy app/

# TUDO DE UMA VEZ (formatação completa + testes)
black app/ tests/ && isort app/ tests/ && flake8 app/ tests/ && pytest --cov=app --cov-report=html
```

## 🏃 Executar Servidor

```bash
# Desenvolvimento (com auto-reload)
uvicorn app.main:app --reload

# Com host/porta customizados
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Com logs detalhados
uvicorn app.main:app --reload --log-level debug

# Produção (sem reload)
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 📖 Documentação

```bash
# Abrir no navegador após iniciar servidor
# Swagger UI
open http://localhost:8000/docs

# ReDoc
open http://localhost:8000/redoc

# OpenAPI Schema JSON
open http://localhost:8000/openapi.json
```

## 🔍 Testar Endpoints (curl)

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Health check formatado (com jq)
curl http://localhost:8000/api/v1/health | jq

# OpenAPI schema
curl http://localhost:8000/openapi.json | jq
```

## 📦 Gerenciamento de Dependências

```bash
# Instalar nova dependência (produção)
pip install <package>
pip freeze | grep <package> >> requirements.txt

# Instalar nova dependência (dev)
pip install <package>
pip freeze | grep <package> >> requirements-dev.txt

# Atualizar todas as dependências
pip install --upgrade -r requirements-dev.txt

# Verificar dependências instaladas
pip list
pip show <package>
```

## 🗂️ TODO Management

```bash
# Criar TODO para nova tarefa
mkdir -p .todos/in-progress
touch .todos/in-progress/minha-tarefa.md

# Concluir tarefa
mv .todos/in-progress/minha-tarefa.md .todos/completed/2025-11-12_minha-tarefa.md

# Listar TODOs
ls -la .todos/in-progress/
ls -la .todos/completed/

# Limpar TODOs antigos (mais de 30 dias)
find .todos/completed/ -name "*.md" -mtime +30 -delete
```

## 🧹 Limpeza

```bash
# Limpar cache Python
find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Limpar cache de testes
rm -rf .pytest_cache
rm -rf .mypy_cache
rm -rf htmlcov
rm -f .coverage

# Limpar tudo
find . -type d -name "__pycache__" -exec rm -rf {} + && \
rm -rf .pytest_cache .mypy_cache htmlcov .coverage
```

## 🔄 Git

```bash
# Verificar status
git status

# Stage e commit
git add .
git commit -m "feat: add new feature"

# Ver mudanças
git diff
git diff --staged

# Ver histórico
git log --oneline
```

## 🛠️ Troubleshooting

```bash
# Verificar versão Python
python --version
python3 --version

# Verificar se venv está ativo
which python  # Deve mostrar caminho para venv/bin/python

# Recriar ambiente virtual
deactivate
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt

# Verificar instalação de pacotes
pip check

# Ver erros detalhados nos testes
pytest -vv --tb=long
```

## 📊 Relatórios

```bash
# Gerar relatório de cobertura HTML
pytest --cov=app --cov-report=html
# Abrir: open htmlcov/index.html

# Gerar relatório de cobertura XML (para CI)
pytest --cov=app --cov-report=xml

# Relatório de complexidade (se tiver radon instalado)
# pip install radon
radon cc app/ -a -nb
radon mi app/ -nb
```

## 🔐 Segurança

```bash
# Verificar vulnerabilidades (se tiver safety instalado)
# pip install safety
safety check

# Verificar dependências desatualizadas
pip list --outdated
```

---

**Dica**: Adicione os comandos mais usados como aliases no seu `.bashrc` ou `.zshrc`:

```bash
# Adicionar ao ~/.zshrc ou ~/.bashrc
alias venv-activate='source venv/bin/activate'
alias run-dev='uvicorn app.main:app --reload'
alias test-all='pytest -v'
alias test-cov='pytest --cov=app --cov-report=html'
alias format-all='black app/ tests/ && isort app/ tests/'
alias check-all='black --check app/ tests/ && isort --check-only app/ tests/ && flake8 app/ tests/'
```
