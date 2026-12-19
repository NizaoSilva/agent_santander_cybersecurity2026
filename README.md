# 🛡️ DIO Agent — Especialização em Cibersegurança

<a href="https://www.linkedin.com/in/vin%C3%ADcius-de-oliveira-silva-645097194/"><img src="https://static.licdn.com/aero-v1/sc/h/akt4ae504epesldzj74dzred8" alt="LinkedIn Icon" width="14px" height="14px"> Meu Linkedin</a>

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um **mentor defensivo de Cibersegurança e AppSec**, combinando análise estruturada de riscos, boas práticas e condução passo a passo para iniciantes.

Este repositório parte do projeto base **DIO Agent** e documenta minha evolução prática no desafio de especialização do agente usando **Google Antigravity** (sem treinar modelos — apenas por meio de instruções, conhecimento e skills em Markdown).

---

## 🎯 Especialização do Agente e Motivação

O DIO Agent original já orientava estudantes em planos de estudo, desafios e conceitos gerais de tecnologia. Nesta evolução, ele foi especializado para atuar como um **mentor de segurança da informação** que:

- **Não entrega soluções prontas no escuro:** entende primeiro o cenário (ambiente de laboratório vs. produção, tecnologia envolvida e comportamento observado) antes de sugerir verificações.
- **Adota postura 100% defensiva:** explica conceitos, impacto, probabilidade e severidade antes de propor medidas de proteção.
- **Conduz análise de código (AppSec):** identifica falhas como *SQL Injection*, explica conceitualmente o risco de exploração com referência ao **MITRE ATT&CK (T1190)** e orienta a correção segura com validação posterior.

---

## 🧩 O que foi criado e alterado

| Arquivo / Pasta | Papel na especialização |
|-----------------|-------------------------|
| [skills/vulnerability-analysis/SKILL.MD](skills/vulnerability-analysis/SKILL.MD) | Roteiro completo da skill `vulnerability-analysis`, com coleta de contexto, classificação de risco, regras defensivas e formato padronizado de resposta |
| [skills/vulnerability-analysis/README.MD](skills/vulnerability-analysis/README.MD) | Documentação humana explicando o objetivo e o fluxo da skill de análise de vulnerabilidades |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Base de conhecimento com fundamentos de Segurança da Informação (vulnerabilidade, ameaça, risco, tríade CIA e boas práticas) |
| [AGENTS.md](AGENTS.md) | Atualizado com a seção `Security Skills`, indicando quando ativar a skill `vulnerability-analysis` |
| [agent/app.py](agent/app.py) | Arquivo de laboratório usado no teste de AppSec: inicialmente vulnerável a SQL Injection e posteriormente corrigido com consulta parametrizada e hash `scrypt` |
| [evidencias/Antigravity.png](evidencias/Antigravity.png) | Print do agente em execução no Google Antigravity aplicando a skill no cenário de servidor Ubuntu de laboratório |

---

## 🛠️ Melhoria Escolhida

Além de reproduzir a especialização base, implementei e testei duas evoluções integradas:

1. **Formato padronizado de análise de vulnerabilidades:** em [skills/vulnerability-analysis/SKILL.MD](skills/vulnerability-analysis/SKILL.MD), toda análise segue uma estrutura fixa (`Resumo`, `Conceito`, `Impacto`, `Investigação`, `Correção` e `Aprendizado`), facilitando comparar cenários e mantendo o foco didático sem jargão solto.
2. **Laboratório prático de AppSec com validação em duas etapas ([agent/app.py](agent/app.py)):**
   - **Etapa 1 (Auditoria):** identificação de *SQL Injection* (concatenação de strings em query SQLite), comparação de senha sem hash seguro e mapeamento na técnica **T1190 (*Exploit Public-Facing Application*)** do MITRE ATT&CK.
   - **Etapa 2 (Mitigação e revalidação):** reescrita usando consultas parametrizadas (`?`), `hashlib.scrypt` com *salt*, `hmac.compare_digest` e `contextlib.closing`, seguida de nova varredura confirmando a mitigação da falha.

---

## 📸 Evidência de Execução

Abaixo está o registro do agente operando no **Google Antigravity** (aberto na pasta do projeto dentro do VS Code), conduzindo a avaliação de um servidor Ubuntu de laboratório exposto na internet com foco no raciocínio defensivo antes de executar qualquer comando:

![Evidência do DIO Agent no Google Antigravity aplicando a skill vulnerability-analysis](evidencias/Antigravity.png)

---

## 🚀 Como rodar o agente no harness

Este projeto foi testado principalmente com o **Google Antigravity**, mas mantém compatibilidade com outros harnesses que seguem o padrão `AGENTS.md`:

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (utilizado neste projeto) | https://antigravity.google/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd <NOME_DA_PASTA_DO_PROJETO>
   ```
2. **Abra a pasta raiz no harness:** abra o diretório onde está o arquivo [AGENTS.md](AGENTS.md) no **Google Antigravity** (ou rode o seu harness de preferência a partir da raiz do projeto, para que ele carregue `AGENTS.md`, `agent/` e `skills/`).
3. **Teste com cenários de laboratório:**
   - **Análise defensiva de infraestrutura:** *"Quero analisar uma vulnerabilidade. Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar."*
   - **Revisão AppSec em código de laboratório:** peça para analisar [agent/app.py](agent/app.py) e verificar se há falhas de segurança ou se a consulta parametrizada mitigou o *SQL Injection*.

---

## 🧩 Skills disponíveis no projeto

| Skill | Para que serve | Arquivo |
|-------|----------------|---------|
| Análise de vulnerabilidades | Conduz avaliações defensivas por contexto, risco e boas práticas | [SKILL.MD](skills/vulnerability-analysis/SKILL.MD) |
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | [SKILL.md](skills/study-plan/SKILL.md) |
| Destravar desafio | Conduz até a solução de um desafio sem dar a resposta pronta | [SKILL.md](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explica conceitos de forma simples, com analogias e exemplos | [SKILL.md](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Responde dúvidas atuais com fontes citadas | [SKILL.md](skills/web-search/SKILL.md) |
| Revisão de portfólio | Dá feedback sobre portfólio e GitHub | [SKILL.md](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Ajuda a escolher o próximo passo na Carreira AI Builder | [SKILL.md](skills/ai-builder-path/SKILL.md) |

---

## 🗂️ Estrutura do repositório

```text
.
├── AGENTS.md                           Definição principal do agente (lida pelo harness)
├── CLAUDE.md                           Atalho para o Claude Code
├── README.md                           Documentação do projeto e evidências
├── agent/
│   ├── app.py                          Código de laboratório (AppSec / SQL Injection mitigado)
│   ├── persona.md                      Personalidade e tom do agente
│   └── knowledge/
│       ├── dio-platform.md             Contexto sobre a plataforma DIO
│       ├── learning-experiences.md     Tipos de experiência educacional da DIO
│       └── security-basics.md          Fundamentos de segurança e boas práticas
├── docs/
│   ├── glossary.md                     Glossário de termos
│   └── youcom-mcp.md                   Como conectar a busca do You.com
├── evidencias/
│   └── Antigravity.png                 Print da execução no Google Antigravity
└── skills/
    ├── README.md                       Guia de criação de skills
    ├── ai-builder-path/SKILL.md
    ├── explain-concept/SKILL.md
    ├── portfolio-review/SKILL.md
    ├── study-plan/SKILL.md
    ├── unblock-challenge/SKILL.md
    ├── vulnerability-analysis/
    │   ├── README.MD                   Visão geral da skill de segurança
    │   └── SKILL.MD                    Roteiro seguido pelo agente
    └── web-search/SKILL.md
```

---

## 💬 Base e Referências

- Repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)
- Glossário e documentação auxiliar: [docs/glossary.md](docs/glossary.md) e [docs/youcom-mcp.md](docs/youcom-mcp.md)
