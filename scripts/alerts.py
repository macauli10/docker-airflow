import pandas as pd
from datetime import datetime
import os

def check_alerts():
    csv_path = "../dados/btc_prices.csv"
    
    if not os.path.exists(csv_path):
        print("CSV não encontrado")
        return
    
    df = pd.read_csv(csv_path)
    
    if len(df) < 2:
        print("Dados insuficientes")
        return
    
    ultimo = df['price'].iloc[-1]
    penultimo = df['price'].iloc[-2]
    variacao = ((ultimo - penultimo) / penultimo) * 100
    
    print(f"BTC: ${ultimo:,.2f} | Variacao: {variacao:.2f}%")
    
    # Alertas simples
    if abs(variacao) > 3:
        print(f"ALERTA: BTC variou {variacao:+.2f}%")
    elif abs(variacao) > 1:
        print(f"Atencao: BTC variou {variacao:+.2f}%")

if __name__ == "__main__":
    check_alerts()