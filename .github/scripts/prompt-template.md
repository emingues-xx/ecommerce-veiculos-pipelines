# Template de Prompt Dinâmico para Atualização de Documentação

## Contexto
Acabei de analisar alterações no component `{component_name}` do sistema E-commerce de Veículos.

**Informações do PR:**
- **Título**: {pr_title}
- **Descrição**: {pr_description}

**Análise das mudanças detectadas:**
{change_types_list}

**Detalhes técnicos:**
- **Component**: {component_name}
- **Versão**: {package_version}
- **Dependências alteradas**: {dependencies_changed}
- **Scripts disponíveis**: {available_scripts}

**Alterações arquiteturais detectadas:**
{architectural_changes}

**Commits recentes analisados:**
{recent_commits}

**Arquivos modificados:**
{files_changed}

## Solicitação
Preciso que você analise estas mudanças e atualize a documentação do catálogo em `/Users/macbookpro2017/git/catalog/`.

### Análise Necessária:
1. **Identifique quais documentações precisam ser atualizadas** baseado nas mudanças detectadas
2. **Determine a prioridade** das atualizações (crítica, importante, menor)
3. **Atualize os documentos apropriados** mantendo consistência e precisão

### Documentos a Considerar:

#### Documentação do Component (`docs/components/{component_name}/`):
- **`index.md`** - Atualizar se mudou:
  - Descrição ou propósito do component
  - Tecnologias utilizadas
  - Características principais
  - Scripts disponíveis
  - Dependências ou pré-requisitos

- **`architecture.md`** - Atualizar se houve:
  - Mudanças na stack técnica
  - Alterações no fluxo de dados
  - Novas integrações ou dependências
  - Mudanças na estrutura de pastas
  - Alterações em estratégias de cache, security, etc.

- **`api.md`** (se aplicável) - Atualizar se mudaram:
  - Endpoints (novos, removidos, modificados)
  - Parâmetros de request/response
  - Códigos de erro
  - Autenticação ou autorização
  - Exemplos de uso

- **`setup.md`** - Atualizar se mudaram:
  - Pré-requisitos de sistema
  - Variáveis de ambiente
  - Comandos de instalação
  - Steps de configuração
  - Troubleshooting

#### Documentação do Sistema (`docs/systems/`):
- Atualizar se as mudanças afetam:
  - Visão geral do sistema
  - Interação entre components
  - Novas funcionalidades do sistema
  - Arquitetura do sistema

#### Documentação de Arquitetura (`docs/architecture/`):
- **`overview.md`** - Atualizar se mudanças afetam arquitetura de alto nível
- **Novo ADR** - Criar se foi uma decisão arquitetural significativa usando formato:
  ```
  # ADR-XXX: [Título da Decisão]
  
  ## Status
  Accepted
  
  ## Context
  [Contexto da mudança baseado na análise]
  
  ## Decision
  [Decisão tomada]
  
  ## Consequences
  ### Positive
  - [Benefícios]
  
  ### Negative
  - [Trade-offs]
  ```

### Critérios para Atualização:

**SEMPRE atualizar se detectado:**
- Mudanças em APIs/endpoints
- Novas dependências ou tecnologias
- Alterações em configuração ou ambiente
- Mudanças arquiteturais significativas

**CONSIDERAR atualizar se detectado:**
- Refatorações que não mudam interface
- Correções de bugs que não afetam comportamento
- Melhorias de performance internas
- Alterações de testes

**CRIAR ADR se detectado:**
- Adoção de nova tecnologia ou framework
- Mudança de padrão arquitetural
- Decisão que afeta múltiplos components
- Breaking changes significativas

### Diretrizes de Qualidade:

1. **Precisão**: Documentação deve refletir exatamente o estado atual
2. **Consistência**: Manter estilo e formato existentes
3. **Completude**: Não deixar informações desatualizadas
4. **Clareza**: Linguagem técnica mas acessível
5. **Links**: Verificar e atualizar referências cruzadas

### Formato de Resposta Esperado:

1. **Lista de arquivos a atualizar** com justificativa
2. **Conteúdo atualizado** para cada arquivo
3. **Novos arquivos** se necessário (ex: ADRs)
4. **Verificação de links** e referências cruzadas
5. **Resumo das mudanças** na documentação

## Informações Adicionais:

**Estrutura do catálogo:**
- Catalog path: `/Users/macbookpro2017/git/catalog/`
- Components docs: `docs/components/{component_name}/`
- Systems docs: `docs/systems/`
- Architecture docs: `docs/architecture/`
- ADRs: `docs/architecture/adrs/`

**Components relacionados que podem ser afetados:**
{related_components}

---

**IMPORTANTE**: Analise cuidadosamente as mudanças detectadas e atualize apenas o que for necessário. Mantenha a qualidade e consistência da documentação existente.