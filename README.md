# ecommerce-veiculos-pipelines

![Build Status](https://img.shields.io/github/actions/workflow/status/emingues-xx/ecommerce-veiculos-pipelines/ci.yml?branch=main)
![Version](https://img.shields.io/github/v/release/emingues-xx/ecommerce-veiculos-pipelines)
![License](https://img.shields.io/github/license/emingues-xx/ecommerce-veiculos-pipelines)

Workflows de CI/CD e automação inteligente de documentação para todo o domínio E-commerce de Veículos.

## Características Principais

- 🚀 **CI/CD Workflows**: Workflows reutilizáveis para todos os components
- 🤖 **Smart Documentation**: Automação de documentação usando Claude API
- 🔍 **Change Detection**: Monitora mudanças em todos os repositórios
- 📝 **Auto-PR Creation**: Cria PRs automáticos no catálogo

## Automação de Documentação

### Como Funciona
1. **PR Detection**: Monitora merges em todos os repos de components
2. **Change Analysis**: Analisa código, commits e metadados
3. **AI Processing**: Claude API gera atualizações contextuais
4. **Auto-Update**: Aplica mudanças na documentação técnica

### Configuração Necessária
```bash
# GitHub Repository Secrets
ANTHROPIC_API_KEY=sk-ant-...           # Claude API key
GITHUB_TOKEN=${{ secrets.GITHUB_TOKEN }} # GitHub access (automático)
```

## Workflows Disponíveis

### Reusable Workflows
- `reusable-nodejs-ci.yml`: CI para projetos Node.js
- `reusable-security-scan.yml`: Security scanning
- `reusable-deploy.yml`: Deploy para ambientes
- `update-docs.yml`: Automação de documentação

## Scripts Disponíveis

```bash
# Quality Assurance
npm run lint:workflows      # Linting dos workflows
npm run lint:yaml          # Linting YAML
npm run test:scripts        # Validação scripts Python

# Documentation
npm run docs:serve          # Servidor local docs
npm run docs:build          # Build documentação

# Automation
npm run validate:automation # Validar sistema de automação
```

## Links

- 📚 [Catálogo Backstage](https://github.com/emingues-xx/catalog)
- 📋 [Documentação Completa](https://github.com/emingues-xx/catalog/tree/main/docs/components/ecommerce-veiculos-pipelines)
