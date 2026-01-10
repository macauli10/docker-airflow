# 📊 **Pipeline de Dados BTC em Tempo Real**

## 🚀 **Visão Geral**
Pipeline ETL completo para coleta, processamento e visualização do preço do Bitcoin em tempo real, utilizando Docker, Airflow e Python.

## 🏗️ **Arquitetura**
```
API Binance → Airflow (ETL) → CSV → Dashboard Streamlit
      ↓               ↓           ↓
   Coleta        Processamento  Visualização
   (1 min)         (DAG)        (Tempo Real)
```

## 📁 **Estrutura do Projeto**
```
docker-airflow/
├── docker-compose.yaml      # Orquestração Docker
├── dags/
│   └── btc_monitor.py       # Pipeline principal (Airflow)
├── scripts/
│   ├── dashboard.py         # Dashboard Streamlit
│   ├── alerts.py           # Sistema de alertas
│   └── analise.py          # Análise automática
├── dados/                   # Dados coletados (CSV)
├── logs/                   # Logs do Airflow
└── plugins/                # Plugins do Airflow
```

## 🛠️ **Tecnologias**
- **Docker** & **Docker Compose** - Containerização
- **Apache Airflow** - Orquestração de pipelines
- **Python** - ETL e scripts
- **Streamlit** - Dashboard em tempo real
- **Pandas** - Processamento de dados
- **Plotly** - Visualizações gráficas

## ⚡ **Funcionalidades**
1. **Coleta automática**: Preço do BTC a cada 1 minuto (API Binance)
2. **Orquestração**: Pipeline gerenciado pelo Airflow
3. **Armazenamento**: Dados persistidos em CSV
4. **Dashboard**: Visualização em tempo real
5. **Monitoramento**: Alertas de variação significativa
6. **Análise**: Relatórios automáticos

## 🚀 **Como Executar**
```bash
# 1. Clone o projeto
git clone <repo>

# 2. Inicie os containers
docker-compose up

# 3. Acesse o Airflow
#    URL: http://localhost:8080
#    Login: admin / admin

# 4. Ative a DAG 'btc_price_monitor'

# 5. Dashboard Streamlit
#    URL: http://localhost:8501
```

## 📊 **Resultados Esperados**
- Pipeline rodando 24/7
- Dados históricos em `dados/btc_prices.csv`
- Dashboard atualizado em tempo real
- Alertas no terminal

## 🎯 **Habilidades Demonstradas**
- Containerização com Docker
- Orquestração com Airflow
- Desenvolvimento de pipelines ETL
- APIs REST e consumo de dados
- Visualização de dados
- Monitoramento e alertas

## 🔧 **Comandos Úteis**
```bash
# Verificar containers
docker-compose ps

# Logs do Airflow
docker-compose logs -f webserver

# Executar DAG manualmente
docker-compose exec webserver airflow dags trigger btc_price_monitor

# Acessar banco de dados
docker-compose exec postgres psql -U airflow -d airflow
```

## 📈 **Próximos Passos**
1. Adicionar mais criptomoedas
2. Implementar banco de dados (PostgreSQL)
3. Criar API para servir os dados
4. Deploy na nuvem (AWS/GCP)

## 📝 **Notas**
- Projeto desenvolvido para demonstração de habilidades em Engenharia de Dados
- Foco em simplicidade e funcionalidade
- Código modular e fácil de expandir

---
**✨ Pipeline funcionando: Dados coletados → Processados → Visualizados ✨**