from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import requests
import pandas as pd
import os
import logging

# Configura logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract_btc_price():
    """
    Extrai preço atual do Bitcoin da API da Binance
    """
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Levanta exceção para erros HTTP
        
        data = response.json()
        data['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        logger.info(f"✅ BTC extraído: {data['symbol']} = ${data['price']}")
        return data
        
    except requests.exceptions.RequestException as e:
        logger.error(f"❌ Erro na requisição: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ Erro inesperado: {e}")
        raise

def save_to_csv(**context):
    """
    Salva dados em CSV na pasta /opt/airflow/dados
    """
    try:
        # Pega dados da tarefa anterior
        data = context['ti'].xcom_pull(task_ids='extract_btc')
        
        # Cria DataFrame
        df = pd.DataFrame([{
            'symbol': data['symbol'],
            'price': float(data['price']),
            'timestamp': data['timestamp'],
            'extraction_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }])
        
        # Define caminhos
        dados_dir = '/opt/airflow/dados'
        os.makedirs(dados_dir, exist_ok=True)
        
        csv_path = f'{dados_dir}/btc_prices.csv'
        
        # Salva no CSV
        if os.path.exists(csv_path):
            # Adiciona ao arquivo existente (sem cabeçalho)
            df.to_csv(csv_path, mode='a', header=False, index=False)
            logger.info(f"📝 Dados adicionados ao CSV existente")
        else:
            # Cria novo arquivo
            df.to_csv(csv_path, index=False)
            logger.info(f"🆕 Novo CSV criado")
        
        # Estatísticas
        if os.path.exists(csv_path):
            df_total = pd.read_csv(csv_path)
            logger.info(f"📊 Total de registros no CSV: {len(df_total)}")
        
        return f"Dados salvos em: {csv_path}"
        
    except Exception as e:
        logger.error(f"❌ Erro ao salvar CSV: {e}")
        raise

def generate_daily_report():
    """
    Gera relatório diário (opcional)
    """
    try:
        csv_path = '/opt/airflow/dados/btc_prices.csv'
        
        if not os.path.exists(csv_path):
            logger.warning("Arquivo CSV não encontrado")
            return "Sem dados para relatório"
        
        # Lê dados do dia
        df = pd.read_csv(csv_path)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        hoje = datetime.now().date()
        df_hoje = df[df['timestamp'].dt.date == hoje]
        
        if len(df_hoje) > 0:
            report = {
                'data': hoje.strftime('%Y-%m-%d'),
                'total_registros': len(df_hoje),
                'preco_min': df_hoje['price'].min(),
                'preco_max': df_hoje['price'].max(),
                'preco_medio': df_hoje['price'].mean(),
                'ultimo_preco': df_hoje.iloc[-1]['price']
            }
            
            logger.info(f"📈 Relatório diário: {report}")
            return report
        else:
            return "Nenhum dado coletado hoje"
            
    except Exception as e:
        logger.error(f"❌ Erro no relatório: {e}")
        return f"Erro: {e}"

# Configuração da DAG
default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=1),
    'start_date': datetime(2024, 1, 1),
}

with DAG(
    'btc_price_monitor',
    default_args=default_args,
    description='Monitora preço do BTC e salva em CSV',
    schedule_interval='*/1 * * * *',  # A CADA 1 MINUTO
    catchup=False,
    tags=['bitcoin', 'crypto', 'monitoring'],
) as dag:
    
    # Tarefa 1: Extrair dados da API
    extract_task = PythonOperator(
        task_id='extract_btc',
        python_callable=extract_btc_price,
        retries=2,
    )
    
    # Tarefa 2: Salvar em CSV
    save_task = PythonOperator(
        task_id='save_to_csv',
        python_callable=save_to_csv,
        retries=2,
    )
    
    # Tarefa 3: Relatório diário (roda à meia-noite)
    report_task = PythonOperator(
        task_id='daily_report',
        python_callable=generate_daily_report,
        retries=1,
    )
    
    # Ordem de execução
    extract_task >> save_task
    
    # Relatório diário não depende das outras tarefas
    # Mas podemos definir um schedule diferente se quiser