# Automação de Documentação - GitHub Actions

Este diretório contém a automação para atualização automática da documentação do catálogo usando Claude API.

## 🚀 Como Funciona

### Fluxo Automatizado

1. **Trigger**: PR merged para `main` em qualquer repositório de component
2. **Detecção**: Identifica qual component foi alterado pelo nome da branch
3. **Análise**: Baixa código do component e analisa mudanças via git diff
4. **IA Processing**: Envia prompt estruturado para Claude API
5. **Update**: Aplica atualizações na documentação do catálogo
6. **PR Creation**: Cria PR automaticamente com as mudanças

### Componentes da Automação

```
.github/
├── workflows/
│   └── update-docs.yml        # Workflow principal
└── scripts/
    ├── analyze-changes.py     # Análise de mudanças no código
    ├── update-docs.py         # Integração com Claude API
    ├── prompt-template.md     # Template do prompt dinâmico
    └── README.md             # Esta documentação
```

## ⚙️ Configuração

### 1. Secrets Necessários

Configure os seguintes secrets no repositório do catálogo:

```bash
# No GitHub > Settings > Secrets and variables > Actions
ANTHROPIC_API_KEY=sk-ant-...   # Sua API key da Anthropic
```

### 2. Permissões

O workflow precisa das seguintes permissões:
- ✅ **Read** access ao código dos repositories
- ✅ **Write** access para criar PRs no catálogo  
- ✅ **Actions** permission para executar workflows

### 3. Branch Pattern

O workflow detecta components baseado no nome da branch do PR:

**Padrões suportados:**
```
feat/vitrine-veiculos-web-nova-feature
fix/backoffice-veiculos-api-bug-auth  
refactor/ecommerce-veiculos-shared-utils
```

**Componentes reconhecidos:**
- `vitrine-veiculos-web`
- `vitrine-veiculos-api`
- `vitrine-veiculos-bff`
- `backoffice-veiculos-web`
- `backoffice-veiculos-api`
- `backoffice-veiculos-bff`
- `ecommerce-veiculos-shared`
- `ecommerce-veiculos-ui-components`
- `ecommerce-veiculos-pipelines`

## 📊 Análise de Mudanças

### O que é Detectado

#### Tipos de Mudança (via PR title)
- 🆕 **Nova feature** (`feat:`)
- 🐛 **Correção de bugs** (`fix:`)
- ♻️ **Refatoração** (`refactor:`)
- ⚡ **Performance** (`perf:`)

#### Análise de Arquivos
- 📱 **API changes**: Alterações em rotas/endpoints
- 🔧 **Config changes**: Mudanças em configuração
- 📦 **Dependencies**: Alterações no package.json
- 🏗️ **Architecture**: Mudanças em Dockerfile, configs
- 🧪 **Tests**: Alterações em testes

#### Git Analysis
- 📝 **Recent commits**: Últimos 5 commits
- 📈 **File statistics**: Arquivos alterados
- 🔍 **Diff summary**: Resumo detalhado das mudanças

## 🤖 Integração Claude API

### Prompt Dinâmico

O sistema gera um prompt estruturado baseado na análise:

```markdown
# Template de Prompt
## Contexto
Component: {component_name}
PR: {pr_title}
Mudanças: {change_types}

## Análise Técnica  
Versão: {package_version}
Dependências: {dependencies_changed}
Arquivos: {files_changed}

## Solicitação
Analise e atualize a documentação...
```

### Documentos Atualizados

O Claude pode atualizar:
- **Component docs**: `docs/components/{component}/`
  - `index.md` - Overview e características
  - `architecture.md` - Arquitetura técnica
  - `api.md` - Endpoints e APIs
  - `setup.md` - Configuração e setup
- **System docs**: `docs/systems/`
- **Architecture docs**: `docs/architecture/`
- **ADRs**: Novos Architecture Decision Records

## 📋 Logs e Debug

### Workflow Logs

No GitHub Actions você pode acompanhar:
- ✅ **Component detection**: Qual component foi identificado
- 📊 **Change analysis**: Tipos de mudanças detectadas
- 🤖 **Claude API call**: Status da chamada da API
- 📝 **Documentation updates**: Arquivos atualizados

### Artifacts Gerados

O workflow salva artifacts para debug:
- `changes-analysis.json` - Análise completa das mudanças
- `claude-response.md` - Resposta completa do Claude

## 🔧 Customização

### Modificar Detecção de Components

Edite `update-docs.yml`:
```yaml
# Adicionar novos patterns de component
if [[ $COMPONENT_NAME =~ (novo-component|outro-component) ]]; then
```

### Personalizar Análise

Edite `analyze-changes.py`:
```python
def detect_change_types(repo_path, pr_title, pr_body):
    # Adicionar nova lógica de detecção
    if 'database' in pr_title.lower():
        change_types.append("Mudança de banco de dados")
```

### Customizar Prompt

Edite `prompt-template.md`:
```markdown
## Nova Seção
Analise especificamente:
- {nova_variavel}
```

## 🚨 Troubleshooting

### Component Não Detectado
- ✅ Verifique se branch segue padrão: `tipo/component-name-descricao`
- ✅ Confirme se component está na lista de reconhecidos
- ✅ Check workflow logs para ver regex matching

### Claude API Errors
- ✅ Verifique se `ANTHROPIC_API_KEY` está configurado
- ✅ Confirme se tem créditos na conta Anthropic
- ✅ Check rate limits da API

### PR Não Criado
- ✅ Verifique permissões do GitHub token
- ✅ Confirme se há mudanças na documentação
- ✅ Check se branch `docs/auto-update-*` já existe

### Documentação Incorreta
- ✅ Review o prompt template
- ✅ Verifique análise de mudanças no artifact
- ✅ Ajuste temperatura da API (atualmente 0.1)

## 📈 Métricas

### Tracking de Uso
- PRs automaticamente criados
- Tipos de mudanças mais comuns
- Components mais atualizados
- Taxa de aprovação dos PRs gerados

### Qualidade
- Review manual das atualizações geradas
- Feedback dos desenvolvedores
- Precisão das detecções de mudança

## 🔄 Manutenção

### Updates Regulares
- [ ] Atualizar versão do Claude API
- [ ] Review e melhoria dos prompts
- [ ] Adicionar novos tipos de detecção
- [ ] Otimizar performance do workflow

### Monitoramento
- [ ] GitHub Actions usage quota
- [ ] Anthropic API usage
- [ ] Qualidade das documentações geradas