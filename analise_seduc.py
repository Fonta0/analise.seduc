import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

print("Lendo a base de dados (Apenas colunas necessárias Otimizando a Memória)...")
cols = ['NO_REGIAO', 'SG_UF', 'TP_DEPENDENCIA', 'TP_LOCALIZACAO', 
        'IN_INTERNET', 'IN_AGUA_POTAVEL', 'IN_ENERGIA_REDE_PUBLICA',
        'QT_MAT_BAS', 'QT_DOC_BAS']

try:
    # Carregando apenas as colunas disponíveis para evitar KeyError
    df_first = pd.read_csv('microdados_ed_basica_2024.csv', sep=';', encoding='latin1', nrows=0)
    available_cols = df_first.columns.tolist()
    usecols = [c for c in cols if c in available_cols]
    
    df = pd.read_csv('microdados_ed_basica_2024.csv', sep=';', encoding='latin1', usecols=usecols)
except Exception as e:
    print(f"Erro ao ler o arquivo: {e}")
    exit(1)

print("Resumo do Dataset:")
print(df.info())

# 1. Mapear Labels Numéricos para Texto
dict_loc = {1: 'Urbana', 2: 'Rural'}
if 'TP_LOCALIZACAO' in df.columns:
    df['Localização'] = df['TP_LOCALIZACAO'].map(dict_loc)

dict_dep = {1: 'Federal', 2: 'Estadual', 3: 'Municipal', 4: 'Privada'}
if 'TP_DEPENDENCIA' in df.columns:
    df['Dependência'] = df['TP_DEPENDENCIA'].map(dict_dep)

# 2. Tratamento de Nulos
for col in ['QT_MAT_BAS', 'QT_DOC_BAS']:
    if col in df.columns:
        df[col] = df[col].fillna(0)

# 3. Engenharia de Variáveis (Feature Engineering)
if 'QT_MAT_BAS' in df.columns and 'QT_DOC_BAS' in df.columns:
    # Evita divisão por zero
    df['Aluno_Por_Professor'] = np.where(df['QT_DOC_BAS'] > 0, df['QT_MAT_BAS'] / df['QT_DOC_BAS'], np.nan)

os.makedirs('graficos', exist_ok=True)
sns.set_theme(style="whitegrid", palette="muted")

print("Gerando gráficos...")

# Gráfico 1: Escolas por Região e Localização
if 'NO_REGIAO' in df.columns and 'Localização' in df.columns:
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x='NO_REGIAO', hue='Localização', 
                  order=df['NO_REGIAO'].value_counts().index, palette='viridis')
    plt.title('Distribuição de Escolas por Região (Urbana/Rural)', fontsize=14)
    plt.xlabel('Região', fontsize=12)
    plt.ylabel('Quantidade de Escolas', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('graficos/escolas_por_regiao.png', dpi=300)
    plt.close()

# Gráfico 2: Acesso à Internet por Localização
if 'IN_INTERNET' in df.columns and 'Localização' in df.columns:
    internet_pct = df.groupby('Localização')['IN_INTERNET'].mean() * 100
    plt.figure(figsize=(8, 5))
    ax = sns.barplot(x=internet_pct.index, y=internet_pct.values, hue=internet_pct.index, palette='magma', legend=False)
    plt.title('Porcentagem de Escolas com Acesso à Internet por Localização', fontsize=14)
    plt.ylabel('% com Internet', fontsize=12)
    for i, v in enumerate(internet_pct.values):
        ax.text(i, v + 2, f"{v:.1f}%", ha='center', fontweight='bold')
    plt.ylim(0, 115)
    plt.tight_layout()
    plt.savefig('graficos/internet_por_localizacao.png', dpi=300)
    plt.close()

# Gráfico 3: Relação Aluno/Professor por Região
if 'Aluno_Por_Professor' in df.columns and 'NO_REGIAO' in df.columns:
    # Filtrando outliers extremos para melhorar a visualização (ex: > 100 alunos por prof)
    df_filtered = df[df['Aluno_Por_Professor'] <= 60]
    
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df_filtered, x='NO_REGIAO', y='Aluno_Por_Professor', hue='NO_REGIAO', palette='coolwarm', legend=False)
    plt.title('Distribuição de Alunos por Professor por Região', fontsize=14)
    plt.xlabel('Região', fontsize=12)
    plt.ylabel('Qtde. Alunos por Professor', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('graficos/aluno_professor_regiao.png', dpi=300)
    plt.close()

print("Análise concluída! Os gráficos foram salvos na pasta 'graficos/'.")
