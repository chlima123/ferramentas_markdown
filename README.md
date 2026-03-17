# markdown_conversor

Conversor em lote de arquivos para Markdown usando a biblioteca `markitdown`.

## O que este script faz

O arquivo [markdown_conversor.py](/c:/Users/chlima/OneDrive/Python/MPPE/markdown_conversor/markdown_conversor.py) procura arquivos na pasta `input/`, converte cada item suportado para Markdown e grava o resultado na pasta `output/`.

Formatos atualmente buscados:

- `*.pdf`
- `*.docx`
- `*.xlsx`
- `*.xls`
- `*.png`
- `*.jpg`
- `*.jpeg`
- `*.tif`
- `*.tiff`

## Estrutura da pasta

```text
markdown_conversor/
|-- input/
|-- output/
|-- markdown_conversor.py
|-- markitdown_full_converter.ipynb
|-- README.md
```

## Requisitos

- Python instalado em um ambiente virtual de Windows
- Pacote `markitdown` com extras:

```powershell
python -m pip install "markitdown[all]"
```

## Como executar

Com o ambiente virtual ativado:

```powershell
python .\markdown_conversor\markdown_conversor.py
```

Sem ativar o ambiente virtual, usando o executável diretamente:

```powershell
& 'C:\Users\chlima\OneDrive\Python\MPPE\CGMP\consulta_quadro\.venv\Scripts\python.exe' .\markdown_conversor\markdown_conversor.py
```

## Como usar

1. Coloque os arquivos de entrada em `markdown_conversor\input`.
2. Execute o script.
3. Confira os arquivos `.md` gerados em `markdown_conversor\output`.

O script cria as pastas `input` e `output` automaticamente se elas não existirem.

## Saída esperada

Durante a execução, o script mostra:

- pasta de entrada e saída
- quantidade de arquivos encontrados
- status de cada conversão
- um resumo final com sucesso ou erro por arquivo

## Observações

- O script usa caminhos relativos ao próprio arquivo, então pode ser executado a partir da raiz do projeto sem perder a referência de `input` e `output`.
- Se aparecer erro de importação, normalmente falta instalar `markitdown` no ambiente virtual em uso.
- Se o comando `python` não funcionar no PowerShell, use o caminho completo do `python.exe` do seu ambiente virtual.
