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

```mermaid
flowchart LR
    A[Extração] --> B[Padronização] --> C[Validação] --> D[Conciliação] --> E[Detecção de inconsistências]
    E --> F[Análise] --> G[Exportação] --> H[Dashboard / KPIs] --> I[Governança / Auditoria]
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

```mermaid
flowchart TD
    S["Fontes de dados<br/>ERP / CSV / Sheets"] --> E["ETL / RPA<br/>extrair, transformar, validar, normalizar"]
    E --> C["Conciliação contábil"]
    C --> IA["IA / detecção de anomalias"]
    C --> G["Governança<br/>logs e controles"]
    IA --> BI["BI / dashboard<br/>Looker Studio"]
    G --> BI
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

```mermaid
flowchart LR
    A[Ingestão] --> B[Limpeza] --> C[Validação de schema] --> D[Normalização] --> E[Consolidação] --> F[Conciliação]
```

---

## ⚙️ Funcionamento — Fluxo de Conciliação

```mermaid
flowchart TD
    ERP[Dados ERP] --> P[Padronização]
    BANCO[Dados bancários] --> P
    P --> V[Validação] --> M[Matching / conciliação] --> D{Divergência?}
    D -->|não| OK[Conciliado]
    D -->|sim| IA[IA / análise] --> CL[Classificação] --> R[Relatório]
```

---

## Fallback Manual

O processo mantém uma alternativa manual para casos que não possam ser resolvidos automaticamente.

```mermaid
flowchart LR
    A[Automação] --> V[Validação] --> R{Resultado}
    R -->|conciliado| F[Finaliza]
    R -->|divergência / exceção| M[Fallback manual]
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

<p align="center"><a href="docs/Captura%20de%20tela%202025-11-13%20155603.jpg"><img src="docs/Captura%20de%20tela%202025-11-13%20155603.jpg" width="100%" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>
<p align="center"><a href="docs/Captura%20de%20tela%202025-11-13%20160625.jpg"><img src="docs/Captura%20de%20tela%202025-11-13%20160625.jpg" width="100%" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>
<p align="center"><a href="docs/Captura%20de%20tela%202025-11-13%20160711.jpg"><img src="docs/Captura%20de%20tela%202025-11-13%20160711.jpg" width="100%" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>
<p align="center"><a href="docs/Captura%20de%20tela%202025-11-13%20160752.jpg"><img src="docs/Captura%20de%20tela%202025-11-13%20160752.jpg" width="100%" alt="Captura de tela do projeto (13/11/2025)"></a><br><sub>Captura de tela do projeto (13/11/2025)</sub></p>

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

```mermaid
flowchart LR
    V1["v1<br/>RPA · ETL · IA · BI · Governança"] --> V2["v2<br/>dashboards em tempo real · BigQuery + Looker<br/>Slack / Teams · Docker · logs centralizados<br/>previsão de inconsistências"]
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

### Requisitos

- Python 3.10;
- Dependências em [`requirements.txt`](requirements.txt) (pandas, numpy, scikit-learn, LightGBM, SHAP) e Jupyter para os notebooks;
- Os dados de entrada (CSV do ERP, extrato bancário e as bases públicas em `fontes_reais/`) **não** são versionados.

### Instalação

```bash
git clone https://github.com/Yuri-Fernando/Projeto-RPA-Contabil_Inteligente.git
cd Projeto-RPA-Contabil_Inteligente
pip install -r requirements.txt jupyter
```

### Dados

Coloque os arquivos em `data/` (fases 1–2) e `data/fontes_reais/` (fases 3–4 e módulos de IA), ou aponte a variável
`RPA_DATA_DIR` para a pasta de dados (ver [`.env.example`](.env.example)).

### Execução

O fluxo é conduzido por notebooks, executados a partir da própria pasta:

```bash
cd scripts
jupyter lab   # fase1_conciliacao_basica → fase2_conciliacao_inteligente → fase3_ia_anomalias → fase4_dadosreais
```

O orquestrador da camada de IA é `scripts/ia/pipeline_runner.ipynb` (abrir a partir de `scripts/ia/`), que usa os módulos
`feature_engineering.py`, `ia_anomalias.py`, `explicabilidade.py`, `reconciliacao.py`, `recomendacao.py` e `insights.py`.

O CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) compila os módulos (`python -m compileall`), roda flake8 para
erros de sintaxe e nomes indefinidos e valida o JSON dos notebooks. O projeto não tem testes automatizados.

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

```text
Projeto-RPA-Contabil_Inteligente/
├── scripts/
│   ├── main.ipynb                          # notebook de entrada
│   ├── fase1_conciliacao_basica.ipynb      # fase 1: conciliação básica
│   ├── fase2_conciliacao_inteligente.ipynb # fase 2: conciliação inteligente
│   ├── fase3_ia_anomalias.ipynb            # fase 3: anomalias com IA
│   ├── fase4_dadosreais.ipynb              # fase 4: dados reais (data/fontes_reais)
│   └── ia/
│       ├── pipeline_runner.ipynb           # orquestra a camada de IA
│       ├── feature_engineering.py
│       ├── ia_anomalias.py
│       ├── explicabilidade.py              # SHAP
│       ├── reconciliacao.py
│       ├── recomendacao.py
│       └── insights.py
├── json/                                   # exportações de planejamento (Notion e Data Studio)
├── docs/                                   # plano de fallback (PDF) e capturas de tela
├── .github/workflows/ci.yml                # CI: compileall + flake8 + validação de notebooks
├── requirements.txt
├── .env.example                            # só nomes de variáveis (RPA_DATA_DIR)
├── LICENSE
└── README.md
```

Os dados (`data/`), os logs de execução e o modelo serializado não são versionados. Diretórios que existiam só como
esqueleto vazio no pacote original (`rpa/`, `utils/`, `governance/`, `dashboard/`, `notebooks/`) não foram incluídos:
o código implementado está em `scripts/`.

---

## Componentes Principais

### Notebooks `scripts/fase*.ipynb`

Etapas de automação do processo: extração, padronização, conciliação, detecção de anomalias e exportação.

### `scripts/ia/`

Camada de inteligência: feature engineering, detecção de anomalias, explicabilidade (SHAP), reconciliação,
recomendações e geração de insights.

---

## 📚 Documentação

| Documento | Conteúdo |
|---|---|
| [`docs/RPA_Documentacao_Plano_Fallback_v1.pdf`](docs/RPA_Documentacao_Plano_Fallback_v1.pdf) | Documentação do plano de fallback manual (v1) |
| [`json/`](json/) | Estrutura do projeto exportada do Notion e do Data Studio |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Pipeline de CI executado pelo GitHub Actions |

---

## ⚠️ Limitações

- Os resultados apresentados estão associados ao cenário em que o projeto foi desenvolvido;
- As fontes de dados dependem da configuração do ambiente;
- Os modelos de detecção de anomalias dependem das características dos dados;
- A cobertura automatizada depende das regras implementadas;
- O projeto não representa uma implantação contábil corporativa real;
- Integrações com sistemas externos podem exigir adaptações;
- Os artefatos de governança (BPMN AS-IS/TO-BE, planilhas de riscos e backlog), o dashboard e os módulos `rpa/` e `utils/`
  existiam apenas como arquivos vazios no pacote original e não estão versionados;
- Não há testes automatizados; o CI verifica compilação, erros de lint graves e a integridade dos notebooks.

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

MIT — ver [LICENSE](LICENSE).
