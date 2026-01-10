import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def gerar_relatorio():
    """Gera relatório de análise dos dados"""
    
    csv_path = "../dados/btc_prices.csv"
    
    if not os.path.exists(csv_path):
        return "Arquivo de dados não encontrado."
    
    df = pd.read_csv(csv_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Análises
    relatorio = f"""
# 📊 RELATÓRIO DE ANÁLISE - BTC
**Gerado em:** {datetime.now().strftime('%d/%m/%Y %H:%M')}
**Período dos dados:** {df['timestamp'].min().strftime('%d/%m %H:%M')} a {df['timestamp'].max().strftime('%d/%m %H:%M')}

## 📈 ESTATÍSTICAS DESCRITIVAS
- **Total de registros:** {len(df):,}
- **Preço médio:** ${df['price'].mean():,.2f}
- **Preço mínimo:** ${df['price'].min():,.2f} (registrado às {df.loc[df['price'].idxmin(), 'timestamp'].strftime('%H:%M')})
- **Preço máximo:** ${df['price'].max():,.2f} (registrado às {df.loc[df['price'].idxmax(), 'timestamp'].strftime('%H:%M')})
- **Volatilidade (desvio padrão):** ${df['price'].std():,.2f}
- **Coeficiente de variação:** {(df['price'].std() / df['price'].mean()) * 100:.2f}%

## 📅 ANÁLISE TEMPORAL
- **Variação total no período:** {((df['price'].iloc[-1] - df['price'].iloc[0]) / df['price'].iloc[0]) * 100:.2f}%
- **Maior alta em 1 minuto:** {df['price'].diff().max():.2f}
- **Maior queda em 1 minuto:** {df['price'].diff().min():.2f}
- **Hora com maior preço médio:** {df.groupby(df['timestamp'].dt.hour)['price'].mean().idxmax():02d}:00h
- **Hora com menor preço médio:** {df.groupby(df['timestamp'].dt.hour)['price'].mean().idxmin():02d}:00h

## 🎯 RECOMENDAÇÕES BASEADAS EM DADOS
1. **Tendência atual:** {'📈 Alta' if df['price'].iloc[-1] > df['price'].mean() else '📉 Baixa'}
2. **Momento de compra:** {'🟢 Favorável' if df['price'].iloc[-1] < df['price'].mean() else '🔴 Aguardar'}
3. **Risco:** {'🟡 Moderado' if df['price'].std() < 100 else '🔴 Alto'}

## 🔍 DETALHES TÉCNICOS
- **Fonte dos dados:** API Binance
- **Frequência:** 1 minuto
- **Pipeline:** Docker + Airflow + Python
- **Armazenamento:** CSV local (pronto para migração para banco de dados)

---
*Relatório gerado automaticamente pelo pipeline de Engenharia de Dados*
"""
    
    # Salva relatório
    os.makedirs("../relatorios", exist_ok=True)
    report_path = f"../relatorios/relatorio_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(relatorio)
    
    # Também salva em formato mais simples
    with open("../dados/ultimo_relatorio.txt", "w", encoding="utf-8") as f:
        f.write(relatorio)
    
    print(f"✅ Relatório gerado: {report_path}")
    return relatorio

if __name__ == "__main__":
    print(gerar_relatorio())