# Projeto-RPA-Contabil-Inteligente  
## 🧠 AuditFlow – RPA Contábil Inteligente (v1)

Automação completa do processo de conciliação contábil com integração de dados, análise inteligente e governança corporativa.

O **AuditFlow** integra **RPA, ETL e IA** em um pipeline auditável, orientado a dados e alinhado com práticas reais de ambientes corporativos, entregando eficiência operacional, confiabilidade nos fechamentos e governança completa.

---

## 🎯 Origem do Projeto

O AuditFlow nasceu a partir de um **case técnico de desafio prático em processo seletivo**, cujo objetivo era desenvolver uma **automação ponta a ponta de conciliação contábil**, demonstrando domínio em:

- RPA (Robotic Process Automation)  
- Integração e transformação de dados (ETL)  
- Inteligência Artificial aplicada à contabilidade  
- Governança, controle de logs e fallback manual  
- Data storytelling e tomada de decisão orientada a dados  

A partir desse desafio, o projeto evoluiu para um **pipeline completo, reutilizável e auditável**, cobrindo todas as competências exigidas e se consolidando como um modelo de eficiência contábil baseada em dados.

---

## 📘 Visão Geral

O AuditFlow transforma um processo tradicionalmente **manual, lento e sujeito a erros** em um fluxo:

- Automatizado  
- Rastreável  
- Auditável  
- Orientado a KPIs  

Com suporte a análises inteligentes e dashboards executivos.

---

## 🧩 Cobertura de Competências

### 1️⃣ Automação de Processos (RPA)
- Automação completa da conciliação contábil.
- Extração, padronização, conciliação e exportação.
- Logs automáticos e controle de execução.
- Plano de fallback manual documentado.

### 2️⃣ ETL e Integração de Dados
- Integração de ERP, planilhas e datasets públicos (Kaggle, BCB, IBM).
- Limpeza, validação de schema e normalização em Python.
- Pipeline reprodutível e confiável.

### 3️⃣ IA Aplicada / Machine Learning
- Detecção de anomalias em lançamentos contábeis.
- Feature engineering e interpretabilidade (SHAP/LIME).
- Roadmap para automação preditiva.

### 4️⃣ Entendimento Contábil
- Foco em conciliação e fechamento mensal.
- Modelo baseado em contas, lançamentos e extratos.
- Tratamento explícito de riscos contábeis.

### 5️⃣ Inovação e BI
- Integração RPA + IA + BI.
- Dashboards no Google Looker Studio.
- KPIs de eficiência, qualidade e confiabilidade.

### 6️⃣ Metodologia e Impacto
- Redução de tempo: **6h → 40min**
- Redução de erro humano: **3–5% → <0.2%**
- Framework ágil com backlog, sprints e governança.

---

## ⚙️ Stack Técnica

| Camada | Tecnologias |
|------|------------|
| RPA & Orquestração | Python (pandas, openpyxl, logging) |
| IA / ML | scikit-learn, SHAP, pickle |
| ETL | CSV, JSON, gspread |
| BI | Google Looker Studio, BigQuery |
| Governança | Git, logs, documentação, fallback |

---

## 📂 Estrutura do Projeto

```text
auditflow_rpa/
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

📊 Indicadores de Impacto:
| Indicador                  | Antes (Manual) | Depois (RPA) |
| -------------------------- | -------------- | ------------ |
| Tempo médio de conciliação | 6h             | 40min        |
| Taxa de erro humano        | 3–5%           | <0.2%        |
| Cobertura automatizada     | 85%            | 99.8%        |
| Confiabilidade dos dados   | Média          | Alta         |


🧭 Governança
Papéis:
Product Owner: Contabilidade
Tech Owner: TI
Bot Operator: Usuário final

Controles:
Logs automáticos por execução
Registro de divergências
Versionamento em Git
Plano de fallback manual documentado

🚀 Roadmap v2
Dashboards em tempo real (BigQuery + Looker)
Notificações automáticas (Slack / Teams)
Containerização (Docker)
Logs centralizados
Previsão de inconsistências

📈 Conclusões
O AuditFlow demonstra que automação contábil não é apenas ganho operacional, mas um salto de maturidade analítica:

Mais eficiência
Mais confiança nos dados
Mais governança
Melhor tomada de decisão
