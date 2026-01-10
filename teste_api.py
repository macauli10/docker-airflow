import requests
import pandas as pd
from datetime import datetime
import time

def test_pipeline():
    """Testa a API e salva em CSV local"""
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    
    for i in range(3):  # Testa 3 vezes
        try:
            response = requests.get(url)
            data = response.json()
            data['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"Teste {i+1}: {data}")
            
            # Salva em CSV local
            df = pd.DataFrame([data])
            if i == 0:
                df.to_csv('test_btc.csv', index=False)
            else:
                df.to_csv('test_btc.csv', mode='a', header=False, index=False)
            
            time.sleep(10)  # Espera 10 segundos
            
        except Exception as e:
            print(f"Erro: {e}")

if __name__ == "__main__":
    test_pipeline()
    print("✅ Teste concluído! Verifique test_btc.csv")