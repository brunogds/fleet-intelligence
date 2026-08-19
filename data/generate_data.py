"""
Fleet Intelligence — Gerador de Dados Sintéticos
Empresa fictícia: TransLog
Período: Janeiro 2025 a Junho 2026
"""

import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random
import os

# ─────────────────────────────────────────
# CONFIGURAÇÕES GLOBAIS
# ─────────────────────────────────────────

SEED = 42  # Garante reprodutibilidade — mesma seed = mesmos dados sempre
random.seed(SEED)
np.random.seed(SEED)
fake = Faker('pt_BR')
Faker.seed(SEED)

DATA_INICIO = datetime(2025, 1, 1)
DATA_FIM    = datetime(2026, 6, 30)

N_VEICULOS   = 50
N_MOTORISTAS = 40
N_ROTAS      = 20

# Linha corrigida — sempre relativa ao arquivo, não ao diretório atual
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw')
os.makedirs(OUTPUT_DIR, exist_ok=True)

REGIOES = ['Sul', 'Sudeste', 'Centro-Oeste']

print("Gerador de dados TransLog iniciado.")
print(f"Período: {DATA_INICIO.date()} a {DATA_FIM.date()}")
print(f"Output: {OUTPUT_DIR}")
print("-" * 50)

def gerar_veiculos():
    tipos = ['Caminhão Leve', 'Caminhão Médio', 'Caminhão Pesado', 'Van']
    
    marcas_corretas = ['Volkswagen', 'Mercedes-Benz', 'Scania', 'Volvo', 'Ford', 'Iveco']
    
    # Imperfeição 1 — erros ortográficos em marcas (simula digitação manual)
    marcas_com_erro = {
        'Volkswagen':   ['Volkswagen', 'VolksWagen', 'Volkswagem', 'volkswagen'],
        'Mercedes-Benz':['Mercedes-Benz', 'Mercedes Benz', 'mercedes-benz', 'Mercedez-Benz'],
        'Scania':       ['Scania', 'Skania', 'SCANIA'],
        'Volvo':        ['Volvo', 'VOLVO', 'Volvo '],
        'Ford':         ['Ford', 'FORD', 'ford'],
        'Iveco':        ['Iveco', 'IVECO', 'Iveco '],
    }
    
    modelos = {
        'Volkswagen':    ['Delivery', 'Constellation', 'Worker'],
        'Mercedes-Benz': ['Atego', 'Actros', 'Axor'],
        'Scania':        ['R450', 'G360', 'P320'],
        'Volvo':         ['FH', 'FM', 'FMX'],
        'Ford':          ['Cargo', 'Transit'],
        'Iveco':         ['Daily', 'Tector', 'Stralis'],
    }
    
    # Imperfeição 2 — tipo de combustível com variação de grafia
    combustivel_variants = {
        'Diesel':   ['Diesel', 'diesel', 'DIESEL', 'Diesel S10', 'diesel s10'],
        'Gasolina': ['Gasolina', 'gasolina', 'GASOLINA'],
        'Flex':     ['Flex', 'flex', 'FLEX'],
    }
    
    veiculos = []
    for i in range(1, N_VEICULOS + 1):
        marca_correta = random.choice(marcas_corretas)
        combustivel_correto = random.choice(['Diesel', 'Diesel', 'Diesel', 'Gasolina', 'Flex'])
        ano = random.randint(2010, 2023)
        capacidade_base = random.choice([3500, 5000, 8000, 12000, 15000, 23000])
        
        # Imperfeição 3 — unidade inconsistente na capacidade
        formato_capacidade = random.choices(
            ['numero', 'kg', 'tonelada'],
            weights=[0.6, 0.2, 0.2]
        )[0]
        
        if formato_capacidade == 'numero':
            capacidade = str(capacidade_base)
        elif formato_capacidade == 'kg':
            capacidade = f"{capacidade_base}kg"
        else:
            capacidade = f"{capacidade_base / 1000:.0f}t"
        
        # Imperfeição 4 — ano nulo em ~5% dos registros
        if random.random() < 0.05:
            ano = None
        
        veiculo = {
            'vehicle_id':  f'V{i:03d}',
            'plate':       fake.bothify(text='???-####', letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
            'vehicle_type': random.choice(tipos),
            'brand':       random.choice(marcas_com_erro[marca_correta]),
            'model':       random.choice(modelos[marca_correta]),
            'year':        ano,
            'capacity':    capacidade,
            'fuel_type':   random.choice(combustivel_variants[combustivel_correto]),
            'region':      random.choice(REGIOES),
        }
        veiculos.append(veiculo)
    
    df = pd.DataFrame(veiculos)
    caminho = os.path.join(OUTPUT_DIR, 'vehicles.csv')
    df.to_csv(caminho, index=False)
    print(f"[vehicles] {len(df)} registros gerados → {caminho}")
    return df

def gerar_motoristas():

    # Imperfeição 1 — formatos de data inconsistentes
    def formatar_data(dt):
        formato = random.choices(
            ['iso', 'br', 'slash'],
            weights=[0.6, 0.2, 0.2]
        )[0]
        if formato == 'iso':
            return dt.strftime('%Y-%m-%d')
        elif formato == 'br':
            return dt.strftime('%d/%m/%Y')
        else:
            return dt.strftime('%Y/%m/%d')

    # Imperfeição 2 — variações de nome
    def formatar_nome(nome):
        variacao = random.choices(
            ['normal', 'maiusculo', 'abreviado', 'caractere_estranho'],
            weights=[0.6, 0.2, 0.1, 0.1]
        )[0]
        if variacao == 'normal':
            return nome
        elif variacao == 'maiusculo':
            return nome.upper()
        elif variacao == 'abreviado':
            partes = nome.split()
            return f"{partes[0][0]}. {partes[-1]}" if len(partes) > 1 else nome
        else:
            # Substitui um caractere aleatório por símbolo
            pos = random.randint(1, len(nome) - 2)
            return nome[:pos] + '@' + nome[pos + 1:]

    # Imperfeição 3 — categoria com caixa inconsistente
    categorias_variants = {
        'B': ['B', 'b'],
        'C': ['C', 'c'],
        'D': ['D', 'd'],
        'E': ['E', 'e'],
    }

    motoristas = []
    for i in range(1, N_MOTORISTAS + 1):
        nome_base = fake.name()
        categoria_correta = random.choices(
            ['B', 'C', 'D', 'E'],
            weights=[0.1, 0.3, 0.4, 0.2]
        )[0]

        data_contratacao = fake.date_between(
            start_date=datetime(2010, 1, 1),
            end_date=datetime(2024, 12, 31)
        )

        motorista = {
            'driver_id':        f'D{i:03d}',
            'driver_name':      formatar_nome(nome_base),
            'hire_date':        formatar_data(data_contratacao),
            'license_category': random.choice(categorias_variants[categoria_correta]),
            'region':           random.choice(REGIOES),
        }
        motoristas.append(motorista)

    df = pd.DataFrame(motoristas)
    caminho = os.path.join(OUTPUT_DIR, 'drivers.csv')
    df.to_csv(caminho, index=False)
    print(f"[drivers] {len(df)} registros gerados → {caminho}")
    return df

def gerar_rotas():

    cidades_sul          = ['Curitiba', 'Porto Alegre', 'Florianópolis', 'Caxias do Sul', 'Joinville']
    cidades_sudeste      = ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Campinas', 'Santos']
    cidades_centro_oeste = ['Brasília', 'Goiânia', 'Campo Grande', 'Cuiabá', 'Anápolis']

    cidades_por_regiao = {
        'Sul':          cidades_sul,
        'Sudeste':      cidades_sudeste,
        'Centro-Oeste': cidades_centro_oeste,
    }

    regiao_variants = {
        'Sul':          ['Sul', 'sul', 'SUL'],
        'Sudeste':      ['Sudeste', 'sudeste', 'SUDESTE'],
        'Centro-Oeste': ['Centro-Oeste', 'centro-oeste', 'CENTRO-OESTE'],
    }

    def formatar_distancia(km):
        fmt = random.choices(['numero', 'km', 'KM'], weights=[0.6, 0.2, 0.2])[0]
        if fmt == 'numero':
            return str(km)
        elif fmt == 'km':
            return f"{km}km"
        else:
            return f"{km}KM"

    def formatar_duracao(minutos):
        fmt = random.choices(['minutos', 'horas', 'hhmm'], weights=[0.6, 0.2, 0.2])[0]
        if fmt == 'minutos':
            return str(minutos)
        elif fmt == 'horas':
            return f"{minutos // 60}h"
        else:
            hh = minutos // 60
            mm = minutos % 60
            return f"{hh}:{mm:02d}"

    rotas = []
    for i in range(1, N_ROTAS + 1):
        regiao_correta = random.choice(REGIOES)
        cidades = cidades_por_regiao[regiao_correta]
        origem, destino = random.sample(cidades, 2)
        distancia = random.randint(80, 900)
        duracao   = int(distancia / random.uniform(60, 90) * 60)

        rota = {
            'route_id':          f'R{i:03d}',
            'origin':            origem,
            'destination':       destino,
            'planned_distance':  formatar_distancia(distancia),
            'planned_duration':  formatar_duracao(duracao),
            'region':            random.choice(regiao_variants[regiao_correta]),
        }
        rotas.append(rota)

    df = pd.DataFrame(rotas)
    caminho = os.path.join(OUTPUT_DIR, 'routes.csv')
    df.to_csv(caminho, index=False)
    print(f"[routes] {len(df)} registros gerados → {caminho}")
    return df

def gerar_viagens(df_veiculos, df_motoristas, df_rotas):

    status_variants = {
        'Concluída':   ['Concluída', 'concluída', 'CONCLUIDA', 'Concluida'],
        'Em andamento':['Em andamento', 'em andamento', 'EM ANDAMENTO'],
        'Cancelada':   ['Cancelada', 'cancelada', 'CANCELADA'],
        'Atrasada':    ['Atrasada', 'atrasada', 'ATRASADA'],
    }

    def formatar_datetime(dt):
        fmt = random.choices(['iso', 'br', 'slash'], weights=[0.7, 0.15, 0.15])[0]
        if fmt == 'iso':
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        elif fmt == 'br':
            return dt.strftime('%d/%m/%Y %H:%M:%S')
        else:
            return dt.strftime('%Y/%m/%d %H:%M:%S')

    ids_veiculos   = df_veiculos['vehicle_id'].tolist()
    ids_motoristas = df_motoristas['driver_id'].tolist()
    ids_rotas      = df_rotas['route_id'].tolist()

    viagens = []
    trip_id = 1

    data_atual = DATA_INICIO
    while data_atual <= DATA_FIM:
        n_viagens_dia = random.randint(3, 10)
        for _ in range(n_viagens_dia):
            rota = df_rotas.sample(1).iloc[0]
            distancia_planejada = int(str(rota['planned_distance']).replace('km', '').replace('KM', ''))
            duracao_minutos = random.randint(60, 600)

            hora_saida  = data_atual + timedelta(hours=random.randint(5, 18), minutes=random.randint(0, 59))
            hora_chegada = hora_saida + timedelta(minutes=duracao_minutos * random.uniform(0.9, 1.4))

            status_correto = random.choices(
                ['Concluída', 'Em andamento', 'Cancelada', 'Atrasada'],
                weights=[0.7, 0.1, 0.1, 0.1]
            )[0]

            # Imperfeição 1 — chave estrangeira inválida (~3% dos registros)
            if random.random() < 0.03:
                vehicle_id = f'V{random.randint(900, 999):03d}'
            else:
                vehicle_id = random.choice(ids_veiculos)

            if random.random() < 0.03:
                driver_id = f'D{random.randint(900, 999):03d}'
            else:
                driver_id = random.choice(ids_motoristas)

            if random.random() < 0.03:
                route_id = f'R{random.randint(900, 999):03d}'
            else:
                route_id = rota['route_id']

            # Imperfeição 2 — distância real negativa (~2% dos registros)
            distancia_real = distancia_planejada * random.uniform(0.85, 1.15)
            if random.random() < 0.02:
                distancia_real = -distancia_real

            viagem = {
                'trip_id':           f'T{trip_id:06d}',
                'vehicle_id':        vehicle_id,
                'driver_id':         driver_id,
                'route_id':          route_id,
                'departure_datetime': formatar_datetime(hora_saida),
                'arrival_datetime':   formatar_datetime(hora_chegada),
                'planned_distance':   distancia_planejada,
                'actual_distance':    round(distancia_real, 1),
                'planned_duration':   duracao_minutos,
                'actual_duration':    round(duracao_minutos * random.uniform(0.9, 1.4)),
                'status':             random.choice(status_variants[status_correto]),
            }
            viagens.append(viagem)
            trip_id += 1

        data_atual += timedelta(days=1)

    df = pd.DataFrame(viagens)

    # Imperfeição 3 — duplicar ~1% dos registros
    n_duplicatas = int(len(df) * 0.01)
    duplicatas = df.sample(n_duplicatas)
    df = pd.concat([df, duplicatas], ignore_index=True)

    caminho = os.path.join(OUTPUT_DIR, 'trips.csv')
    df.to_csv(caminho, index=False)
    print(f"[trips] {len(df)} registros gerados → {caminho} ({n_duplicatas} duplicatas injetadas)")
    return df

def gerar_abastecimentos(df_veiculos, df_viagens):

    ids_veiculos = df_veiculos['vehicle_id'].tolist()

    combustivel_variants = {
        'Diesel':   ['Diesel', 'diesel', 'DIESEL', 'Diesel S10', 'diesel s10'],
        'Gasolina': ['Gasolina', 'gasolina', 'GASOLINA'],
        'Flex':     ['Flex', 'flex', 'FLEX'],
    }

    postos = ['Posto Shell', 'Posto BR', 'Posto Ipiranga', 'Auto Posto Central',
              'Posto Estrela', 'Combustíveis Silva', 'Posto Rodoviário']

    def formatar_preco(valor):
        # Imperfeição 1 — vírgula em vez de ponto decimal (~20% dos registros)
        if random.random() < 0.2:
            return str(valor).replace('.', ',')
        return str(valor)

    abastecimentos = []
    fuel_id = 1
    odometro_por_veiculo = {v: random.randint(10000, 150000) for v in ids_veiculos}

    data_atual = DATA_INICIO
    while data_atual <= DATA_FIM:
        n_abastecimentos = random.randint(1, 4)
        for _ in range(n_abastecimentos):
            vehicle_id = random.choice(ids_veiculos)
            litros = round(random.uniform(40, 300), 1)
            preco  = round(random.uniform(5.50, 7.80), 2)

            odometro_por_veiculo[vehicle_id] += random.randint(100, 800)

            combustivel_correto = random.choices(
                ['Diesel', 'Diesel', 'Diesel', 'Gasolina', 'Flex'],
                weights=[0.6, 0.1, 0.1, 0.1, 0.1]
            )[0]

            # Imperfeição 2 — litros negativos (~2% dos registros)
            if random.random() < 0.02:
                litros = -litros

            # Imperfeição 3 — posto em branco (~5% dos registros)
            posto = '' if random.random() < 0.05 else random.choice(postos)

            abastecimento = {
                'fuel_id':         f'F{fuel_id:06d}',
                'vehicle_id':      vehicle_id,
                'datetime':        data_atual.strftime('%Y-%m-%d %H:%M:%S'),
                'fuel_type':       random.choice(combustivel_variants[combustivel_correto]),
                'liters':          litros,
                'price_per_liter': formatar_preco(preco),
                'total_cost':      round(abs(litros) * preco, 2),
                'odometer':        odometro_por_veiculo[vehicle_id],
                'station':         posto,
            }
            abastecimentos.append(abastecimento)
            fuel_id += 1

        data_atual += timedelta(days=1)

    df = pd.DataFrame(abastecimentos)

    # Imperfeição 4 — duplicar ~1% dos registros
    n_duplicatas = int(len(df) * 0.01)
    duplicatas = df.sample(n_duplicatas)
    df = pd.concat([df, duplicatas], ignore_index=True)

    caminho = os.path.join(OUTPUT_DIR, 'fuel.csv')
    df.to_csv(caminho, index=False)
    print(f"[fuel] {len(df)} registros gerados → {caminho} ({n_duplicatas} duplicatas injetadas)")
    return df

def gerar_manutencao(df_veiculos):

    ids_veiculos = df_veiculos['vehicle_id'].tolist()

    tipo_variants = {
        'Preventiva':  ['Preventiva', 'preventiva', 'PREVENTIVA', 'Prev.'],
        'Corretiva':   ['Corretiva', 'corretiva', 'CORRETIVA', 'Corret.'],
        'Preditiva':   ['Preditiva', 'preditiva', 'PREDITIVA'],
    }

    componentes = [
        'Motor', 'Freios', 'Pneus', 'Suspensão', 'Câmbio',
        'Embreagem', 'Filtro de óleo', 'Filtro de ar',
        'Sistema elétrico', 'Bateria', 'Radiador',
    ]

    def formatar_custo(valor):
        if random.random() < 0.2:
            return str(valor).replace('.', ',')
        return str(valor)

    manutencoes = []
    manut_id = 1

    data_atual = DATA_INICIO
    while data_atual <= DATA_FIM:
        # Manutenção não acontece todo dia — ~15% de chance por dia por frota
        if random.random() < 0.15:
            n_manutencoes = random.randint(1, 3)
            for _ in range(n_manutencoes):
                vehicle_id = random.choice(ids_veiculos)
                tipo_correto = random.choices(
                    ['Preventiva', 'Corretiva', 'Preditiva'],
                    weights=[0.5, 0.4, 0.1]
                )[0]
                custo    = round(random.uniform(200, 8000), 2)
                downtime = round(random.uniform(1, 72), 1)

                # Imperfeição 1 — downtime negativo (~2% dos registros)
                if random.random() < 0.02:
                    downtime = -downtime

                # Imperfeição 2 — descrição em branco (~10% dos registros)
                descricao = '' if random.random() < 0.10 else fake.sentence(nb_words=6)

                manutencao = {
                    'maintenance_id':   f'M{manut_id:06d}',
                    'vehicle_id':       vehicle_id,
                    'date':             data_atual.strftime('%Y-%m-%d'),
                    'maintenance_type': random.choice(tipo_variants[tipo_correto]),
                    'component':        random.choice(componentes),
                    'cost':             formatar_custo(custo),
                    'downtime_hours':   downtime,
                    'description':      descricao,
                }
                manutencoes.append(manutencao)
                manut_id += 1

        data_atual += timedelta(days=1)

    df = pd.DataFrame(manutencoes)

    caminho = os.path.join(OUTPUT_DIR, 'maintenance.csv')
    df.to_csv(caminho, index=False)
    print(f"[maintenance] {len(df)} registros gerados → {caminho}")
    return df

def gerar_calendario():
    feriados_nacionais = [
        '2025-01-01', '2025-04-18', '2025-04-21', '2025-05-01',
        '2025-09-07', '2025-10-12', '2025-11-02', '2025-11-15',
        '2025-12-25', '2026-01-01', '2026-04-03', '2026-04-21',
        '2026-05-01', '2026-09-07', '2026-10-12', '2026-11-02',
        '2026-11-15', '2026-12-25',
    ]

    calendario = []
    data_atual = DATA_INICIO
    while data_atual <= DATA_FIM:
        data_str     = data_atual.strftime('%Y-%m-%d')
        dia_semana   = data_atual.strftime('%A')
        eh_feriado   = data_str in feriados_nacionais
        eh_fds       = data_atual.weekday() >= 5
        eh_dia_util  = not eh_feriado and not eh_fds

        calendario.append({
            'date':         data_str,
            'day':          data_atual.day,
            'month':        data_atual.month,
            'year':         data_atual.year,
            'quarter':      (data_atual.month - 1) // 3 + 1,
            'week':         data_atual.isocalendar()[1],
            'day_of_week':  data_atual.weekday() + 1,
            'day_name':     dia_semana,
            'is_holiday':   eh_feriado,
            'is_weekend':   eh_fds,
            'is_workday':   eh_dia_util,
        })
        data_atual += timedelta(days=1)

    df = pd.DataFrame(calendario)
    caminho = os.path.join(OUTPUT_DIR, 'calendar.csv')
    df.to_csv(caminho, index=False)
    print(f"[calendar] {len(df)} registros gerados → {caminho}")
    return df

def gerar_clima():
    import requests

    # Uma cidade representativa por região
    cidades = {
        'Sul':          {'nome': 'Curitiba',  'lat': -25.4284, 'lon': -49.2733},
        'Sudeste':      {'nome': 'São Paulo', 'lat': -23.5505, 'lon': -46.6333},
        'Centro-Oeste': {'nome': 'Brasília',  'lat': -15.7801, 'lon': -47.9292},
    }

    data_inicio_str = DATA_INICIO.strftime('%Y-%m-%d')
    data_fim_str    = DATA_FIM.strftime('%Y-%m-%d')

    registros = []
    for regiao, cidade in cidades.items():
        print(f"  Buscando clima: {cidade['nome']} ({regiao})...")
        url = (
            f"https://archive-api.open-meteo.com/v1/archive"
            f"?latitude={cidade['lat']}&longitude={cidade['lon']}"
            f"&start_date={data_inicio_str}&end_date={data_fim_str}"
            f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max"
            f"&timezone=America%2FSao_Paulo"
        )

        response = requests.get(url, timeout=30)
        if response.status_code != 200:
            print(f"  [ERRO] Falha ao buscar clima para {cidade['nome']}: {response.status_code}")
            continue

        dados = response.json()['daily']
        for idx, data in enumerate(dados['time']):
            registros.append({
                'date':             data,
                'region':           regiao,
                'city':             cidade['nome'],
                'temp_max':         dados['temperature_2m_max'][idx],
                'temp_min':         dados['temperature_2m_min'][idx],
                'precipitation_mm': dados['precipitation_sum'][idx],
                'windspeed_max':    dados['windspeed_10m_max'][idx],
            })

    df = pd.DataFrame(registros)
    caminho = os.path.join(OUTPUT_DIR, 'weather.csv')
    df.to_csv(caminho, index=False)
    print(f"[weather] {len(df)} registros gerados → {caminho}")
    return df

df_veiculos   = gerar_veiculos()
df_motoristas = gerar_motoristas()
df_rotas      = gerar_rotas()
df_viagens    = gerar_viagens(df_veiculos, df_motoristas, df_rotas) 
df_abastecimentos = gerar_abastecimentos(df_veiculos, df_viagens)
df_manutencao     = gerar_manutencao(df_veiculos)
df_calendario     = gerar_calendario()
df_clima          = gerar_clima()