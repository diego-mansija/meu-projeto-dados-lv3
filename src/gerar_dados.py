import pandas as pd
import numpy as np

# Criando dados fictícios de logística
data = {
    'PedidoID': range(1001, 1021),
    'Destino': [
        'São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Curitiba', 'Porto Alegre',
        'Salvador', 'Recife', 'Fortaleza', 'Brasília', 'Manaus',
        'Campinas', 'Vitória', 'Goiânia', 'Belém', 'São Luís',
        'Maceió', 'Natal', 'João Pessoa', 'Aracaju', 'Cuiabá'
    ],
    # Coordenadas aproximadas para o st.map funcionar
    'lat': [-23.55, -22.90, -19.91, -25.42, -30.03, -12.97, -8.05, -3.71, -15.79, -3.11,
            -22.90, -20.31, -16.68, -1.45, -2.53, -9.66, -5.79, -7.11, -10.94, -15.60],
    'lon': [-46.63, -43.17, -43.93, -49.27, -51.21, -38.50, -34.88, -38.54, -47.88, -60.02,
            -47.06, -40.31, -49.25, -48.50, -44.30, -35.70, -35.20, -34.86, -37.07, -56.10],
    'Distancia_KM': np.random.randint(100, 2500, size=20),
    'Status': np.random.choice(['Em trânsito', 'Entregue', 'Pendente'], size=20)
}

df = pd.DataFrame(data)
df.to_csv('data/pedidos_logistica.csv', index=False)
print("Arquivo data/pedidos_logistica.csv gerado com sucesso!")