📘 Projeto: Miniguia de Estudos — Engenharia de Dados

## Teste com dados públicos

O exercício prático lê o arquivo oficial de carga do ONS, verifica sua integridade e agrupa **96 observações horárias** de 1º de junho de 2024 por subsistema. Para o código SE, as 24 horas resultaram em **37.005,71 MWmed** de carga média. [Curva de carga do ONS](https://dados.ons.org.br/dataset/curva-carga)

O script demonstra extração de um CSV, validação da chave subsistema/hora, conferência de cobertura e agregação com precisão decimal. O resultado inclui os quatro subsistemas e pode ser recalculado sem conta no NotebookLM. [Resultado da execução](validacao/resultado.json) · [Verificação no GitHub Actions](https://github.com/danielgermano-data/miniguia-engenharia-de-dados/actions/workflows/dados-publicos.yml)

<details>
<summary>Reproduzir com Python 3.12</summary>

Baixe o [arquivo de entrada](https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/curva-carga-ho/CURVA_CARGA_2024.csv) como `CURVA_CARGA_2024.csv`. Na raiz do repositório, execute `python validacao/executar.py CURVA_CARGA_2024.csv`.

</details>

## 📌 Contexto e Objetivos

Este projeto tem como objetivo explorar e consolidar conhecimentos sobre **o papel do Engenheiro de Dados**, utilizando Inteligência Artificial como ferramenta de aprendizagem ativa através do NotebookLM.

O foco principal é entender:

* O que faz um engenheiro de dados no dia a dia
* Quais ferramentas e tecnologias são utilizadas
* Como funcionam pipelines de dados
* Diferença entre Engenheiro de Dados, Analista e Cientista de Dados

Além disso, o projeto busca desenvolver habilidades de:

* Curadoria de conteúdo técnico
* Engenharia de prompts
* Organização do conhecimento

---

## 📚 Curadoria de Fontes

As seguintes fontes foram selecionadas e utilizadas no NotebookLM:

1. 📄 [https://aws.amazon.com/what-is/data-engineering/](https://aws.amazon.com/what-is/data-engineering/)
2. 📄 [https://www.ibm.com/topics/data-engineering](https://www.ibm.com/topics/data-engineering)
3. 📄 [https://www.databricks.com/glossary/data-engineering](https://www.databricks.com/glossary/data-engineering)
4. 📄 [https://cloud.google.com/learn/what-is-a-data-engineer](https://cloud.google.com/learn/what-is-a-data-engineer)
5. 📄 [https://www.alura.com.br/artigos/o-que-faz-um-engenheiro-de-dados](https://www.alura.com.br/artigos/o-que-faz-um-engenheiro-de-dados)

---

## 🤖 Engenharia de Prompts e "Cicatrizes"

### 🔹 Prompt 1:

> "Explique o que faz um engenheiro de dados de forma simples"

📌 Resultado:
Resposta básica, pouco aprofundada.

📌 Problema:
Faltou detalhamento técnico.

---

### 🔹 Prompt 2 (melhorado):

> "Explique o papel de um engenheiro de dados incluindo ferramentas, responsabilidades e exemplos práticos"

📌 Resultado:
Resposta mais completa, incluindo ferramentas como Spark, SQL e pipelines.

📌 Aprendizado:
Prompts mais específicos geram respostas mais ricas.

---

### 🔹 Prompt 3 (estratégico):

> "Explique passo a passo como funciona um pipeline de dados desde a coleta até a análise"

📌 Resultado:
Resposta estruturada em etapas (ETL), muito útil.

---

### 🔹 Dificuldades encontradas:

* Respostas genéricas quando o prompt era vago
* Necessidade de refinar perguntas para obter exemplos reais
* Algumas respostas não citavam fontes diretamente

---

## 📘 Miniguia de Estudo

### 🧠 O que faz um Engenheiro de Dados?

O Engenheiro de Dados é responsável por:

* Coletar dados de diferentes fontes
* Organizar e transformar esses dados
* Criar pipelines de dados (ETL/ELT)
* Garantir qualidade e disponibilidade dos dados

---

### ⚙️ Principais Ferramentas

* SQL
* Python
* Apache Spark
* Hadoop
* Airflow
* Cloud (AWS, Azure, Google Cloud)

---

### 🔄 Pipeline de Dados (Resumo)

1. Coleta de dados (APIs, bancos, arquivos)
2. Transformação (limpeza e organização)
3. Armazenamento (Data Lake ou Data Warehouse)
4. Consumo (análise, dashboards, IA)

---

### 📖 Glossário

* **ETL**: Extração, Transformação e Carga de dados
* **Data Lake**: Armazena dados brutos
* **Data Warehouse**: Dados estruturados para análise
* **Pipeline de Dados**: Fluxo automatizado de dados
* **Big Data**: Grandes volumes de dados

---

### 🧩 Prompts Reutilizáveis

* "Explique [conceito] de forma simples e com exemplo prático"
* "Liste ferramentas usadas em [área]"
* "Explique passo a passo como funciona [processo]"
* "Qual a diferença entre [conceito A] e [conceito B]?"

---

## 🚀 Conclusão

Este projeto permitiu compreender melhor o papel do Engenheiro de Dados e como a IA pode ser usada como aliada no aprendizado.

Além disso, reforçou a importância de:

* Fazer boas perguntas
* Validar informações
* Organizar o conhecimento de forma clara
