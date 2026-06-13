# Pipeline de Dados de Commodities (dbt-airflow)

Este projeto implementa um pipeline de engenharia de dados de ponta a ponta, focado na extração, armazenamento, transformação e visualização de dados financeiros de commodities.

## 📋 Arquitetura e Fluxo de Dados

O projeto segue a abordagem **ELT** (Extract, Load, Transform), passando pelas seguintes etapas:

1. **Extração (Extract) e Carga (Load)**:
   - Um script em Python (`src/extract_load.py`) consulta a API do Yahoo Finance (`yfinance`) para capturar cotações históricas de fechamento de três commodities:
     - Petróleo Cru (`CL=F`)
     - Ouro (`GC=F`)
     - Prata (`SI=F`)
   - Os dados brutos são carregados e salvos em um banco de dados **PostgreSQL** na tabela `commodities`.

2. **Transformação (Transform)**:
   - O **dbt (Data Build Tool)** é utilizado na pasta `dw/` para modelar os dados em diferentes camadas:
     - **Staging**: Limpeza e padronização das tabelas de origem (`stg_commodities` e `stg_movimentacao_commodities`).
     - **Datamart**: Cruzamento dos dados de cotação diária com movimentações de compra/venda (`dm_commodities`). Aqui é calculado o valor total movimentado e o lucro/perda (ganho) de acordo com o último dia de cotação disponível.

3. **Visualização (Data App)**:
   - Uma aplicação **Streamlit** (`app/app.py`) conecta-se diretamente ao banco de dados, lê as informações tratadas da tabela `dm_commodities` e as apresenta de forma estruturada para o usuário final.

## 📂 Estrutura do Repositório

- `/app`: Código-fonte da aplicação front-end (Streamlit).
- `/dw`: Projeto do dbt contendo as configurações de profile e os modelos SQL (staging, datamarts).
- `/src`: Scripts em Python responsáveis por realizar o processo de Extração e Carga (EL) para o banco de dados.
- `pyproject.toml` / `uv.lock`: Configurações e gerenciamento de dependências do projeto Python.
- `.env`: Arquivo de variáveis de ambiente com credenciais de banco de dados (não versionado).

## 🛠️ Tecnologias Utilizadas

- **Linguagem**: Python (>= 3.11)
- **Extração de Dados**: `yfinance`, `pandas`
- **Banco de Dados**: PostgreSQL (`psycopg2-binary`, `sqlalchemy`)
- **Transformação de Dados**: dbt (`dbt-postgres`)
- **Visualização**: Streamlit
- **Gerenciador de Dependências**: `uv` / `pip`

## 🚀 Como Executar

1. **Pré-requisitos**:
   - Python 3.11+ instalado.
   - Instância do PostgreSQL rodando.

2. **Configuração de Ambiente**:
   - Crie um arquivo `.env` na raiz do projeto contendo as seguintes variáveis:
     ```env
     DB_HOST=localhost
     DB_PORT=5432
     DB_NAME=seu_banco
     DB_USER=seu_usuario
     DB_PASS=sua_senha
     DB_SCHEMA=public
     ```
   
3. **Instalação das Dependências**:
   - Utilizando o gerenciador de pacotes da sua preferência, instale as libs do `pyproject.toml`.

4. **Execução do Pipeline**:
   - Extraia e carregue os dados das commodities executando:
     ```bash
     python src/extract_load.py
     ```
   - Faça as transformações pelo dbt:
     ```bash
     cd dw
     dbt run
     ```
   - Inicie o dashboard:
     ```bash
     streamlit run app/app.py
     ```
