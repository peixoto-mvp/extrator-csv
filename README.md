# 📊 Extrator de Dados Excel

Aplicativo web local que permite fazer upload de planilhas Excel (.xlsx / .xls), selecionar colunas, aplicar filtros e baixar o resultado como CSV — pronto para abrir no Excel em português.

---

## Como funciona

1. Você faz upload de uma planilha Excel
2. Escolhe qual aba processar (se houver mais de uma)
3. Seleciona as colunas que deseja extrair
4. Aplica filtros opcionais (texto ou numérico)
5. Visualiza uma prévia do resultado
6. Baixa o CSV gerado com um clique

O CSV é gerado em UTF-8 com BOM, garantindo que acentos e caracteres especiais apareçam corretamente ao abrir no Microsoft Excel.

---

## Pré-requisitos

- Python **3.10** ou superior
- pip atualizado

Verifique com:
```bash
python --version
```

---

## Instalação

### Windows

```cmd
git clone https://github.com/peixoto-mvp/extrator-csv.git
cd extrator-csv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### macOS / Linux

```bash
git clone https://github.com/peixoto-mvp/extrator-csv.git
cd extrator-csv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Como rodar

### Windows
```cmd
venv\Scripts\activate
streamlit run app.py
```

### macOS / Linux
```bash
source venv/bin/activate
streamlit run app.py
```

O navegador abrirá automaticamente em `http://localhost:8501`.

Para parar o app, pressione `Ctrl + C` no terminal.

---

## Da segunda vez em diante

Só precisa ativar o venv e rodar:

```cmd
venv\Scripts\activate
streamlit run app.py
```

---

## Estrutura do projeto

```
extrator-csv/
├── app.py            # Aplicação Streamlit
├── requirements.txt  # Dependências
├── README.md         # Este arquivo
└── .gitignore        # Arquivos ignorados pelo Git
```

---

## Dependências

| Pacote | Versão mínima | Função |
|---|---|---|
| streamlit | 1.33.0 | Interface web |
| pandas | 2.2.0 | Leitura e manipulação dos dados |
| openpyxl | 3.1.2 | Suporte a arquivos .xlsx |
| xlrd | 2.0.1 | Suporte a arquivos .xls (formato antigo) |
