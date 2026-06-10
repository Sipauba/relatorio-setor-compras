# Relatório Follow Up - Setor de Compras

Aplicação desktop em Python/Tkinter para acompanhar pedidos de compras do ERP WinThor. O objetivo é centralizar os filtros mais usados pelo setor de compras, consultar os pedidos diretamente no banco Oracle e exportar o resultado para uma planilha Excel já formatada.

## Visão Geral

O Follow Up de Compras ajuda a acompanhar pedidos por filial, fornecedor, comprador, período, tipo do pedido e situação de entrega. A consulta reúne dados de pedidos, fornecedores, notas fiscais e movimentações de entrada, classificando cada pedido em uma das situações abaixo:

- `TOTAL`
- `PARCIAL`
- `AGUARDANDO FATURAMENTO`
- `AGUARDANDO ENTREGA`

## Processo Anterior

Antes da aplicação, a equipe consultava os pedidos pela rotina 211 do WinThor e preenchia a planilha de acompanhamento manualmente, linha por linha.

![Rotina 211 do WinThor](imagens/211_demonstracao.png)

![Planilha preenchida manualmente](imagens/demonstracao_planilha.png)

## Aplicação Atual

A versão atual possui uma interface reorganizada, com filtros agrupados, seleção auxiliar por janelas secundárias, destaque visual por status do pedido e exportação para Excel.

![Tela principal sem consulta](imagens/app_principal_vazio.png)

Após a pesquisa, os pedidos são exibidos na tabela principal. As linhas recebem cores por situação, facilitando a leitura dos pedidos concluídos e pendentes.

![Resultado da consulta](imagens/app_resultado_consulta.png)

## Janelas de Apoio

A aplicação permite preencher filial, fornecedor e comprador diretamente nos campos de texto ou usar janelas auxiliares para pesquisar e selecionar os códigos.

### Filiais

![Seleção de filiais](imagens/modal_filiais.png)

### Fornecedores

A busca de fornecedores aceita pesquisa por código ou por parte do nome, evitando carregar milhares de registros de uma vez.

![Pesquisa de fornecedores](imagens/modal_fornecedores.png)

### Compradores

![Seleção de compradores](imagens/modal_compradores.png)

## Exportação para Excel

Depois da consulta, o botão `Exportar Excel` gera uma planilha `.xlsx` com os dados retornados, aplicando formatação de datas, valores e cores de status.

![Planilha gerada](imagens/resultado_excell2.png)

## Estrutura do Projeto

- `main.py`: cria a janela principal e monta as abas da aplicação.
- `conecta_banco.py`: centraliza a conexão com o banco Oracle.
- `credenciais_oracle.py`: guarda as credenciais locais do banco. Este arquivo fica no `.gitignore`.
- `variaveis.py`: valida filtros, monta a consulta SQL e executa a pesquisa.
- `treeview.py`: configura a tabela de resultados e a formatação visual por status.
- `botao_pesquisar.py`: aciona a consulta.
- `botao_exportar.py` e `exporta_excell.py`: geram o arquivo Excel.
- `toplevel_filial.py`, `toplevel_fornecedor.py` e `toplevel_comprador.py`: janelas auxiliares de seleção.
- `ui_theme.py`: concentra a paleta, fontes e estilos da interface.

## Requisitos

- Python 3.14 ou superior.
- Oracle Instant Client acessível na máquina.
- Acesso à rede/VPN onde o banco Oracle do WinThor está disponível.
- Dependências Python instaladas.

Instale as dependências com:

```powershell
py -m pip install -r requirements.txt
```

## Configuração das Credenciais

Crie localmente o arquivo `credenciais_oracle.py` na raiz do projeto:

```python
host = ""
servico = ""
usuario = ""
senha = ""
```

Esse arquivo não deve ser enviado para o Git. Ele está listado no `.gitignore` para evitar publicação acidental de credenciais.

## Conexão com Oracle

A aplicação usa `python-oracledb`, sucessor do `cx_Oracle`, mantendo compatibilidade com ambientes antigos que ainda tenham `cx_Oracle` instalado.

O caminho padrão do Oracle Instant Client é:

```text
P://instantclient_21_10
```

Se o Instant Client estiver em outro local, defina a variável de ambiente `ORACLE_CLIENT_DIR` antes de executar a aplicação.

Exemplo:

```powershell
$env:ORACLE_CLIENT_DIR="C:\oracle\instantclient_21_10"
python main.py
```

## Executando

```powershell
python main.py
```

ou:

```powershell
python -u main.py
```

## Gerando Executável

O executável pode ser gerado com PyInstaller usando o módulo Python, que funciona mesmo quando o comando `pyinstaller` não está no `PATH`:

```powershell
py -m PyInstaller --onefile --noconsole --name relatorio-setor-compras main.py
```

O arquivo final será criado em:

```text
dist/relatorio-setor-compras.exe
```

As pastas `build/`, `dist/`, arquivos `*.spec`, `__pycache__/` e as credenciais locais são ignorados pelo Git.

## Consulta SQL

A consulta principal fica em `variaveis.py`. Ela combina informações das tabelas de pedidos, fornecedores, pré-entrada e notas fiscais para montar o relatório.

Pontos principais da regra:

- `TOTAL`: pedido com valor entregue equivalente ao valor total.
- `AGUARDANDO ENTREGA`: pedido sem valor entregue, mas com pré-entrada/nota vinculada.
- `AGUARDANDO FATURAMENTO`: pedido sem valor entregue e sem pré-entrada vinculada.
- `PARCIAL`: pedido entregue parcialmente.
- `VENDA` e `BONIFICADO`: definidos pelo tipo de bonificação do pedido.

Os filtros informados na interface são tratados antes de entrar na SQL para respeitar o formato esperado pelo Oracle.

## Observação de Segurança

Como `credenciais_oracle.py` já existia no projeto antes de entrar no `.gitignore`, é importante conferir se credenciais reais já foram enviadas ao GitHub em commits anteriores. Se isso aconteceu, o recomendado é trocar a senha no banco e, se necessário, limpar o histórico do repositório.

## Resultado

A aplicação reduz o trabalho manual do setor de compras, evita digitação repetitiva em planilhas e entrega um relatório mais rápido, padronizado e menos sujeito a erro operacional.
