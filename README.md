# 🧾 Projeto-RPA-Contabil-Inteligente (AuditFlow) — conciliação contábil automatizada com RPA, ETL, Machine Learning e BI

### AuditFlow — RPA Contábil Inteligente v1 · Python · RPA · ETL · Machine Learning (SHAP / LIME) · BI (Looker Studio, Streamlit) · BPMN · Governança

![vers%C3%A3o](https://img.shields.io/badge/vers%C3%A3o-v1-4a5563) ![dom%C3%ADnio](https://img.shields.io/badge/dom%C3%ADnio-concilia%C3%A7%C3%A3o%20cont%C3%A1bil-2a78d6) ![licen%C3%A7a](https://img.shields.io/badge/licen%C3%A7a-n%C3%A3o%20definida-4a5563)

## Status

🟢 **Concluído — Projeto de portfólio / Automação Contábil Inteligente**

O **AuditFlow** é uma solução de automação para o processo de **conciliação contábil**, integrando RPA, ETL, Machine Learning, análise de dados, Business Intelligence e governança em um pipeline estruturado e auditável.

O projeto nasceu a partir de um **case técnico de desafio prático em processo seletivo** e evoluiu para uma implementação mais completa, organizada para demonstrar como automação de processos, inteligência aplicada e governança podem ser combinadas em um fluxo contábil orientado a dados.

---

## Descrição / Contexto

O AuditFlow transforma um processo tradicionalmente manual em um fluxo estruturado de:

```text
Extração
   ↓
Padronização
   ↓
Validação
   ↓
Conciliação
   ↓
Detecção de Inconsistências
   ↓
Análise
   ↓
Exportação
   ↓
Dashboard / KPIs
   ↓
Governança / Auditoria
```

A proposta combina automação operacional com mecanismos de controle, rastreabilidade e análise inteligente.

---

## 🧭 Origem do Projeto

O AuditFlow surgiu a partir de um **case técnico de processo seletivo**, cujo desafio envolvia a construção de uma automação ponta a ponta para conciliação contábil.

O projeto foi posteriormente ampliado para incorporar:

- RPA;
- ETL;
- IA aplicada;
- BI;
- Governança;
- Data storytelling;
- Controle de execução;
- Estrutura reutilizável.

Essa evolução permitiu transformar o case inicial em um projeto mais abrangente de automação financeira orientada a dados.

---

## 🎯 Objetivo

O projeto foi desenvolvido para demonstrar uma abordagem end-to-end para automação de conciliação contábil, contemplando:

- Automação de tarefas repetitivas;
- Integração de múltiplas fontes de dados;
- Padronização e validação;
- Conciliação de lançamentos;
- Detecção de anomalias;
- Geração de indicadores;
- Registro de logs;
- Controle de execução;
- Fallback manual;
- Governança;
- Visualização executiva.

---

## 🏗️ Arquitetura

```text
                ┌─────────────────────┐
                │   Fontes de Dados   │
                │ ERP / CSV / Sheets  │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │    ETL / RPA Layer  │
                │ Extract / Transform │
                │ Validate / Normalize│
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Conciliação       │
                │ Contábil            │
                └──────────┬──────────┘
                           │
                 ┌─────────┴─────────┐
                 ▼                   ▼
       ┌──────────────────┐  ┌──────────────────┐
       │ IA / Anomaly     │  │ Governance       │
       │ Detection        │  │ Logs / Controls  │
       └────────┬─────────┘  └────────┬─────────┘
                │                     │
                └─────────┬───────────┘
                          ▼
                 ┌──────────────────┐
                 │ BI / Dashboard   │
                 │ Looker Studio    │
                 └──────────────────┘
```

---

## ✨ Funcionalidades

### Automação Contábil

- Extração de dados;
- Padronização de informações;
- Conciliação automática;
- Validação de registros;
- Exportação dos resultados;
- Geração de logs de execução.

### ETL

O pipeline trabalha com diferentes fontes de dados, incluindo:

- ERP;
- Planilhas;
- Extratos;
- Datasets públicos.

Processos envolvidos:

```text
Ingestão
   ↓
Limpeza
   ↓
Validação de Schema
   ↓
Normalização
   ↓
Consolidação
   ↓
Conciliação
```

---

## ⚙️ Funcionamento — Fluxo de Conciliação

```text
Dados ERP
   +
Dados Bancários
   ↓
Padronização
   ↓
Validação
   ↓
Matching / Conciliação
   ↓
Divergências
   ├── Conciliado
   └── Inconsistente
             ↓
        IA / Análise
             ↓
        Classificação
             ↓
        Relatório
```

---

## Fallback Manual

O processo mantém uma alternativa manual para casos que não possam ser resolvidos automaticamente.

```text
Automação
   ↓
Validação
   ↓
Resultado
   ├── Conciliado → Finaliza
   └── Divergência / Exceção
             ↓
        Fallback Manual
```

Esse mecanismo aumenta a capacidade de controle em situações não previstas pelo fluxo automatizado.

---

## 🧠 Inteligência / Modelos — IA e Machine Learning

A camada de inteligência é utilizada para apoiar a identificação de inconsistências e anomalias contábeis.

#### Recursos

- Feature Engineering;
- Detecção de anomalias;
- Interpretabilidade;
- SHAP;
- LIME;
- Estrutura preparada para evolução de modelos preditivos.

---

## Business Intelligence

O projeto utiliza **Google Looker Studio** para disponibilizar indicadores e visualizações relacionadas ao processo.

#### Indicadores

- Eficiência operacional;
- Qualidade dos dados;
- Confiabilidade;
- Divergências;
- Cobertura da automação.

---

## Governança

A solução possui mecanismos para aumentar a rastreabilidade e o controle do processo.

#### Papéis

| Papel | Responsabilidade |
|---|---|
| **Product Owner** | Contabilidade |
| **Tech Owner** | TI |
| **Bot Operator** | Usuário final |

#### Controles

- Logs automáticos;
- Registro de divergências;
- Versionamento em Git;
- Documentação;
- Fallback manual;
- Registro das execuções.

---

## 🗂️ Modelagem do Processo

O projeto documenta o processo em duas visões:

```text
AS-IS
```

Representação do processo original e manual.

```text
TO-BE
```

Representação do processo automatizado com RPA, validações e governança.

Essa modelagem permite visualizar as mudanças introduzidas pela automação.

---

## 🛠️ Tecnologias

| Camada | Tecnologias |
|---|---|
| RPA / Orquestração | Python |
| Manipulação de dados | pandas |
| Arquivos | openpyxl |
| Logging | Python logging |
| Machine Learning | scikit-learn |
| Explainable AI | SHAP · LIME |
| ETL | CSV · JSON · gspread |
| BI | Google Looker Studio |
| Analytics | BigQuery |
| Governança | Git · Logs · Documentação |
| Model Persistence | pickle |

---

## 📊 Resultados — Indicadores de Impacto

Resultados documentados no projeto:

| Indicador | Antes (Manual) | Depois (RPA) |
|---|---:|---:|
| Tempo médio de conciliação | **6h** | **40 min** |
| Taxa de erro humano | **3–5%** | **<0,2%** |
| Cobertura automatizada | **85%** | **99,8%** |
| Confiabilidade dos dados | Média | Alta |

Esses valores correspondem aos resultados apresentados no escopo do projeto/case e devem ser interpretados dentro do cenário experimental em que a solução foi desenvolvida.

---

## 📈 BI e Data Storytelling

A camada de BI foi pensada para transformar os resultados operacionais em informações de acompanhamento.

O dashboard pode apresentar:

- Tempo de processamento;
- Quantidade de registros;
- Quantidade de divergências;
- Cobertura da automação;
- Indicadores de qualidade;
- Indicadores de confiabilidade.

---

## 🖼️ Evidências

<p align="center"><a href="Captura%20de%20tela%202025-11-13%20155603.jpg"><img src="Captura%20de%20tela%202025-11-13%20155603.jpg" width="640" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>
<p align="center"><a href="Captura%20de%20tela%202025-11-13%20160625.jpg"><img src="Captura%20de%20tela%202025-11-13%20160625.jpg" width="640" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>
<p align="center"><a href="Captura%20de%20tela%202025-11-13%20160711.jpg"><img src="Captura%20de%20tela%202025-11-13%20160711.jpg" width="640" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>
<p align="center"><a href="Captura%20de%20tela%202025-11-13%20160752.jpg"><img src="Captura%20de%20tela%202025-11-13%20160752.jpg" width="640" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>

---

## 🎓 O que este projeto demonstra

- Automação de processos financeiros;
- RPA;
- ETL;
- Data Engineering;
- Machine Learning;
- Anomaly Detection;
- Explainable AI;
- BI;
- Data Storytelling;
- Governança;
- Audit Trail;
- Logging;
- Fallback manual;
- Modelagem de processos;
- Integração de múltiplas fontes;
- Automação orientada a dados.

---

## 🚀 Aplicações — Casos de Uso

#### Conciliação Contábil

Automação da comparação entre lançamentos e fontes financeiras.

#### Fechamento Financeiro

Apoio à redução do esforço operacional no fechamento.

#### Detecção de Inconsistências

Identificação de padrões anômalos e divergências.

#### Governança

Rastreabilidade das execuções e controle das exceções.

#### BI Financeiro

Transformação dos resultados da automação em indicadores para acompanhamento.

---

## 🗺️ Roadmap v2

```text
v1
├── RPA
├── ETL
├── IA
├── BI
└── Governança

        ↓

v2
├── Dashboards em tempo real
├── BigQuery + Looker
├── Slack / Teams
├── Docker
├── Logs centralizados
└── Previsão de inconsistências
```

---

## 🔮 Próximos Passos — Melhorias Futuras

#### Dashboard

- Dashboards em tempo real;
- Integração ampliada com BigQuery;
- Evolução dos painéis no Looker Studio.

#### Notificações

- Slack;
- Microsoft Teams;
- Alertas automáticos de divergências.

#### Infraestrutura

- Containerização com Docker;
- Logs centralizados;
- Monitoramento das execuções.

#### IA

- Previsão de inconsistências;
- Modelos mais avançados;
- Detecção de padrões temporais;
- Priorização automática de divergências.

#### Governança

- Auditoria centralizada;
- Métricas históricas;
- Monitoramento contínuo;
- Versionamento ampliado dos modelos.

---

## ▶️ Como rodar localmente

> Nesta revisão o código está em `RPA.rar` e o layout real usa `scripts/` (não `src/`), sem `requirements.txt` versionado; os notebooks `scripts/main.ipynb` e `scripts/fase1..fase5_*.ipynb` conduzem as etapas. Os comandos abaixo seguem a estrutura de referência e não foram verificados nesta revisão.

### Requisitos

- Python;
- Dependências definidas no projeto;
- Acesso às fontes de dados necessárias;
- Configuração das integrações utilizadas.

### Instalação

```bash
git clone https://github.com/Yuri-Fernando/Projeto-RPA-Contabil_Inteligente.git
cd Projeto-RPA-Contabil_Inteligente
pip install -r requirements.txt
```

### Execução

Execute o pipeline principal:

```bash
python src/pipeline_main.py
```

A estrutura do projeto também disponibiliza notebooks e componentes específicos para exploração das etapas.

---

## 📦 Dados e Integrações

O pipeline pode trabalhar com fontes como:

- CSV;
- Planilhas;
- ERP;
- Google Sheets;
- Datasets públicos.

Integrações mencionadas no projeto:

- Kaggle;
- BCB;
- IBM;
- Google Sheets;
- BigQuery;
- Looker Studio.

---

## 📁 Estrutura do repositório

Árvore atual do repositório — o código e os artefatos estão compactados em `RPA.rar`:

```text
Projeto-RPA-Contabil_Inteligente/
├── RPA.rar                                  # código e artefatos (ver conteúdo abaixo)
├── RPA_Documentacao_Plano_Fallback_v1.pdf   # plano de fallback manual
├── ci.yml                                   # definição de CI (na raiz)
├── Captura de tela 2025-11-13 *.jpg         # capturas (4)
└── README.md
```

Conteúdo de `RPA.rar` (resumo):

```text
docs/        arquitetura.md · governanca.md · backlog_sprint.md · case_final.pdf · pitch_90s.txt
governance/  mapeamento_processo_AS_IS.bpmn · mapeamento_processo_TO_BE.bpmn · riscos_controles.xlsx · dicionario_dados.xlsx · backlogs
json/        exportações Notion e Data Studio
logs/        exec_rpa_log.txt · exec_ia_log.txt · pipeline_master_log.txt · exec_log.txt
notebooks/   data_prep.ipynb · ia_treinamento.ipynb · bi_pipeline.ipynb
scripts/     rpa/ (rpa_conciliacao, extrator_banco, integrador_erp, reconciliador) · ia/ (ia_anomalias, feature_engineering, explicabilidade, insights, recomendacao, bi/) · fase1..fase5 + main.ipynb
utils/       logger.py · data_validation.py · helpers.py
dashboard/   dashboard_overview.md · dashboard_metrics.csv · link do Looker Studio
```

Estrutura de referência do projeto (organização descrita no case):

```text
auditflow_rpa/
│
├── data/
│   ├── fontes_reais/
│   ├── contabilidade_erp.csv
│   ├── planilha_banco.csv
│   ├── relatorio_conciliacao.csv
│   └── anomalias.csv
│
├── src/
│   ├── rpa/
│   ├── ia/
│   ├── bi/
│   ├── utils/
│   └── pipeline_main.py
│
├── governance/
│   ├── processos_AS_IS.bpmn
│   ├── processos_TO_BE.bpmn
│   └── riscos_controles.xlsx
│
├── dashboard/
├── notebooks/
├── docs/
├── logs/
└── README.md
```

---

## Componentes Principais

### `src/rpa/`

Responsável pelas etapas de automação do processo:

- Extração;
- Padronização;
- Conciliação;
- Exportação.

### `src/ia/`

Responsável pela camada de inteligência:

- Feature Engineering;
- Análise;
- Detecção de anomalias;
- Explicabilidade.

### `src/bi/`

Responsável pela preparação dos dados e indicadores destinados ao dashboard.

### `src/utils/`

Funções auxiliares e componentes de suporte.

### `pipeline_main.py`

Orquestração do fluxo principal.

---

## 📚 Documentação

| Documento | Conteúdo |
|---|---|
| [`RPA_Documentacao_Plano_Fallback_v1.pdf`](RPA_Documentacao_Plano_Fallback_v1.pdf) | Documentação do plano de fallback manual (v1) |
| [`RPA.rar`](RPA.rar) → `docs/arquitetura.md`, `docs/governanca.md`, `docs/backlog_sprint.md`, `docs/case_final.pdf` | Arquitetura, governança, backlog e case final |
| [`RPA.rar`](RPA.rar) → `governance/` | BPMN AS-IS / TO-BE, riscos e controles, dicionário de dados, backlogs e board das sprints |
| [`RPA.rar`](RPA.rar) → `logs/` | Logs de execução do RPA, da IA e do pipeline |
| [`ci.yml`](ci.yml) | Definição de CI versionada na raiz (fora de `.github/workflows/`, portanto não é executada pelo GitHub Actions) |

---

## ⚠️ Limitações

- Os resultados apresentados estão associados ao cenário em que o projeto foi desenvolvido;
- As fontes de dados dependem da configuração do ambiente;
- Os modelos de detecção de anomalias dependem das características dos dados;
- A cobertura automatizada depende das regras implementadas;
- O projeto não representa uma implantação contábil corporativa real;
- Integrações com sistemas externos podem exigir adaptações.

---

## 🧾 Conclusões

O AuditFlow demonstra como a integração entre **RPA, ETL, IA, BI e governança** pode transformar um processo contábil em um fluxo mais estruturado, rastreável e orientado a dados.

Principais dimensões demonstradas:

- Mais eficiência operacional;
- Maior controle sobre os dados;
- Redução de tarefas manuais;
- Maior rastreabilidade;
- Detecção de inconsistências;
- Suporte à tomada de decisão.

---

## Status

🟢 **Concluído — AuditFlow RPA Contábil Inteligente v1**

A versão atual contempla:

- ✅ Automação da conciliação contábil;
- ✅ Integração de múltiplas fontes;
- ✅ ETL;
- ✅ Validação e normalização;
- ✅ Detecção de anomalias;
- ✅ SHAP / LIME;
- ✅ Dashboards;
- ✅ KPIs;
- ✅ Logs de execução;
- ✅ Governança;
- ✅ Fallback manual;
- ✅ Processos AS-IS / TO-BE;
- ✅ Estrutura modular;
- ✅ Documentação.

As funcionalidades listadas no roadmap representam a evolução planejada para versões futuras.

---

## 🤖 Autor

**Yuri Fernando Dubbern**

Engenharia Elétrica · Ciência da Computação · Inteligência Artificial ·
Sistemas Embarcados · Projeto de Hardware · Pesquisa e Desenvolvimento

[LinkedIn](https://www.linkedin.com/in/yuridubbern) · [GitHub](https://github.com/Yuri-Fernando) · [Lattes](http://lattes.cnpq.br/7151392692642166) · [Linktree](https://linktr.ee/yuri.f.dubbern)

---

## Licença

Sem licença definida no repositório; todos os direitos reservados ao autor.
