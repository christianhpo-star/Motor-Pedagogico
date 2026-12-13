# Conversor local — v0.11 experimental

O adaptador reconhece os cabeçalhos das planilhas v0.2, v0.3, v0.4 e da biblioteca v0.9 ou v0.11. Não altera os originais nem utiliza a rede. A auditoria padrão apenas lê e valida os arquivos, sem gerar pacote. A seleção explícita de v11 preserva a proveniência; v09 é o padrão por compatibilidade. O contrato é específico destas versões, não uma implementação geral de todos os anos do SIMAVE.

## Uso local

Python 3.10+ e openpyxl (versão de teste: 3.1.5). Instale as dependências em ambiente autorizado e execute a partir da raiz:

```sh
python -m unittest discover -s tests -v
python -m tools.migrate --source-dir /caminho/privado/das/fontes --library-version v11
```

Somente com autorização para manter os dados no ambiente local restrito, use `--output /caminho/privado/novo-pacote`. O diretório deve ser novo, fora de um checkout Git. Não existe modo de exportação pública. Não envie o pacote a terceiros nem ao GitHub; os snapshots de origem podem conter gabaritos e fontes restritas. Os testes geram seus próprios XLSX inteiramente fictícios em diretório temporário, sem necessidade de planilhas reais.

## Contrato e limites

- Identificadores de descritor, instrumento e item são específicos da edição de 2026. A referência curricular ainda tem versão não resolvida; rótulos originais de etapa/modalidade são preservados, sem equiparar EJA e ensino regular.
- Um caderno pode conter mais de um componente. Os 15 códigos com ocorrência em outro componente de Ciências da Natureza permanecem associados ao código canônico, com o componente da posição preservado. O grafo registra componente de origem e de alvo; vínculos interdisciplinares não se tornam dependências comprovadas.
- Vínculos lógicos do CRMG e ocorrências nas fontes são tabelas distintas. As referências científicas são vínculos candidatos, separados de aprovação pedagógica e sustentação empírica.
- `source_rows.jsonl` conserva as linhas não vazias das abas, incluindo cabeçalhos, número físico e valores, com fórmulas literais quando presentes. Não reproduz formatação, comentários, objetos incorporados ou resultados de fórmulas; os originais permanecem canônicos. A v0.4 e demais abas auxiliares são preservadas nesse snapshot, ainda sem normalização dedicada.
- JSONL preserva tipos e valores nulos. CSV destina-se a consumo automatizado (nulo e vazio podem coincidir); não abrir como planilha sem tratamento de células textuais. SHA-256, contagens, ordenação determinística e manifesto permitem conferência. Não há mecanismo de aprovação de redistribuição ou anonimização neste adaptador.
- Este código verifica integridade estrutural; não valida a eficácia das intervenções nem a intenção de resposta de um estudante. A exportação pública e o carregamento no BigQuery são etapas distintas, ainda não autorizadas.

A v0.11 inclui evidências candidatas para Arte, Educação Física e Língua Inglesa; aceita fila de expansão vazia e preserva o cabeçalho CSV correspondente. Não permite ativação de intervenções ou publicação de dados.
