# Conversor Excel → TXT Inteligente

Ferramenta que converte Excel para TXT estruturado, detectando colunas e tipos automaticamente.

## Funcionalidades

- Detecta nomes das colunas
- Infere tipo (string, numérico, data)
- Remove caracteres proibidos
- Gera TXT com separador configurável (`;` ou `|`)

## Uso

```bash
pip install -r requirements.txt

# Básico
python converter.py input.xlsx

# Com opções
python converter.py input.xlsx --output saida.txt --sep "|"
```

## Estrutura

```
input.xlsx → parser → normalização → export.txt
```

## Arquivos

- `input/sample_input.xlsx` – exemplo de entrada
- `output/sample_output.txt` – exemplo de saída
