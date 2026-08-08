# Atlas Zero — Engineering Standards for AI Agents

**Status:** obrigatório para todo trabalho novo no repositório.

## 1. Fluxo obrigatório de trabalho

Todo trabalho que altere o projeto deve ser rastreável no GitHub.

1. Criar ou identificar uma **Issue** para a tarefa.
2. Criar uma branch dedicada a partir de `main`, preferencialmente `agent/<descricao-curta>`.
3. Implementar somente o escopo da Issue.
4. Executar as validações relevantes localmente.
5. Commitar com mensagem curta e objetiva.
6. Publicar a branch.
7. Abrir um **Pull Request** para `main`.
8. O PR deve mencionar explicitamente a Issue correspondente, usando `Closes #N` ou `Refs #N` conforme o caso.
9. Revisar CI, testes e diff antes do merge.
10. Fazer merge somente depois das validações necessárias.

Não fazer alterações diretamente em `main` para tarefas normais de desenvolvimento.

## 2. Pull Requests

Cada PR deve explicar:

- o que mudou;
- por que mudou;
- impacto técnico e funcional;
- riscos conhecidos;
- validações executadas;
- Issue relacionada.

Exemplo mínimo:

```md
## Resumo
- ...

## Issue
Closes #123

## Validação
- `pytest`
- `ruff check .`
```

## 3. Qualidade de código

O projeto deve adotar ferramentas adequadas ao stack real. Ferramentas específicas de ecossistemas diferentes não devem ser adicionadas apenas para satisfazer uma lista: elas devem ser habilitadas quando houver código compatível.

Baseline desejado:

- Python: lint/format/type-check apropriados ao projeto;
- JavaScript/TypeScript, quando existir UI: **Biome**, **Knip**, **Commitlint** e verificações de contratos/arquitetura apropriadas;
- mutation testing: **Stryker** para JavaScript/TypeScript ou ferramenta equivalente para Python;
- dependências e scripts devem ser mantidos mínimos e justificáveis.

## 4. Testes

Quando houver código executável relevante:

- testes unitários para regras e componentes isoláveis;
- testes de integração para fronteiras entre módulos, armazenamento e serviços;
- E2E para fluxos críticos de uma aplicação visual/web;
- **Playwright** para E2E web;
- **Codecov** para acompanhar cobertura no CI.

Não mascarar falhas simplesmente reduzindo cobertura ou excluindo código sem justificativa.

## 5. Observabilidade

A arquitetura deve permitir observabilidade sem tornar credenciais obrigatórias no desenvolvimento local.

Preferência:

- **OpenTelemetry** para traces, métricas e contexto de observabilidade agnóstico de fornecedor;
- Sentry, Datadog ou New Relic podem atuar como backends/integrações quando houver necessidade operacional;
- erros devem possuir contexto suficiente para diagnóstico, sem registrar segredos, tokens ou dados pessoais desnecessários.

## 6. UI/UX e Motion

Quando uma interface existir, os componentes devem prever:

- skeleton screens durante carregamentos previsíveis;
- lazy loading para conteúdo pesado, rotas e recursos quando aplicável;
- transições suaves de entrada/saída;
- estados de loading, sucesso, erro e progresso visualmente claros;
- animações com propósito, sem prejudicar acessibilidade ou desempenho;
- respeito a `prefers-reduced-motion`.

A implementação de Motion deve seguir os princípios de design indicados pelo projeto e ser adaptada ao stack real. A referência solicitada é `kylezantos/design-principles`; se a referência estiver indisponível, não inventar API ou copiar conteúdo não verificado.

O repositório atual não possui uma superfície web/UI relevante; portanto esses requisitos são um contrato para a futura camada visual, não motivo para introduzir um framework de frontend prematuramente.

## 7. CI/CD

O CI deve evoluir para executar, conforme o stack:

- lint/format;
- análise estática e contratos;
- testes unitários;
- testes de integração;
- E2E com Playwright quando houver UI;
- relatório de cobertura e Codecov;
- mutation testing em etapas apropriadas, evitando tornar cada PR excessivamente lento.

Deploys devem ocorrer por meio de PRs aprovados e verificações do CI.

## 8. Segurança e segredos

Nunca versionar:

- tokens do Hugging Face;
- chaves de Sentry/Datadog/New Relic;
- credenciais de APIs;
- `.env` com segredos;
- dados pessoais ou dumps de produção.

Variáveis de ambiente e secret stores devem ser usados para credenciais.

## 9. Regra para agentes de IA

Antes de modificar código, o agente deve:

1. entender o estado atual do repositório;
2. identificar a Issue correspondente;
3. verificar o stack e as ferramentas já existentes;
4. evitar introduzir dependências sem necessidade;
5. implementar em branch própria;
6. validar;
7. abrir PR referenciando a Issue;
8. relatar claramente o que foi feito e o que não foi possível validar.

Um agente não deve afirmar que uma ferramenta foi configurada, que um teste passou ou que um deploy ocorreu sem evidência verificável.
