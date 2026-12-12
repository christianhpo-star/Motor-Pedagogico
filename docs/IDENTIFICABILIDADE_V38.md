# Identificabilidade e cobertura documental — v0.38

## Escopo e continuidade

Lote posterior a v0.37, commit b7c07bdd81107ed2cec8e1081ccd81e04805e45b. Contraexemplo matemático inteiramente sintético, sem alterar o grafo, matriz Q, critérios operacionais ou dados reais. Usa o módulo de sensibilidade já versionado. Não estima parâmetros reais nem valida um modelo.

## Construção

Dois atributos latentes binários independentes; dois itens fictícios por atributo; respostas condicionalmente independentes e probabilidades condicionais iguais dentro de cada bloco. Para prevalência p, média m e covariância c entre os dois itens do mesmo atributo, tome d=sqrt(c/(p*(1-p))), low=m-p*d e high=low+d. Para p viável, isso preserva média e covariância, portanto a distribuição binária conjunta de dois itens. Fixamos m=0,5 e c=0,09. Os blocos são independentes no gerador.

| Prevalência base | Prevalência alvo | Peso do perfil 01 | Distância de variação total frente ao cenário central, 4 itens | Distância, 6 itens |
|---:|---:|---:|---:|---:|
| 40% | 60% | 36% | menor que 2e-16 | 0,0572103 |
| 50% | 50% | 25% | 0 | 0 |
| 60% | 40% | 16% | menor que 2e-16 | 0,0572103 |

As três distribuições de 16 padrões observáveis de quatro itens são iguais analiticamente, com diferença numérica de arredondamento. Logo, aumentar a amostra dessa construção não distingue os três conjuntos de parâmetros e prevalências. Um terceiro item por atributo, com as hipóteses específicas do exemplo, separa esses três exemplos; isso não demonstra identificabilidade geral, nem estabelece três itens como requisito suficiente ou universal. A igualdade de distribuição não significa igualdade de trajetórias de aprendizagem. Não confundir este caso (emissões desconhecidas) com a v0.36, que fixa as emissões para ajustar pesos.

## Cruzamento descritivo com o piloto

Reaberto localmente o índice v0.34; SHA-256 7fd07bdc3d3f1e4c87add296a6d6cd652b24209a8c94bdb9c0746b714ba6ed6e. Contagem por contexto, deduplicando códigos de item em cada lado e mantendo separadas ocorrências, relações e contextos. Para o segundo filtro, só foram contados os itens participantes de pelo menos uma combinação com registro de grupos distintos, distinção visual em cópia ou distinção textual em cópia. O filtro não confirma autenticidade, ausência de dependência entre todos os itens ou independência estatística.

| Critério exploratório | Contextos | Relações |
|---|---:|---:|
| Pelo menos dois itens de cada lado, no catálogo dos contextos | 8/90 | 7/68 |
| Pelo menos dois de cada lado, participantes de combinações com distinção registrada | 4/90 | 4/68 |
| Pelo menos três itens de cada lado no mesmo contexto | 0/90 | 0/68 |

Não unir automaticamente cadernos, etapas ou itens repetidos para inflar cobertura. Não excluir relações ou promover estados por estas contagens. Nenhuma das 68 fichas tem autenticação concluída ou ativação. Os resultados indicam necessidade de estudar o desenho das sondagens, não uma regra para homologação.

## Evidência e reprodução

Python 3.13.5, biblioteca padrão. Seis testes focais passaram, incluindo preservação dos momentos, normalização das distribuições, rejeição de parâmetros inviáveis, contraexemplo, terceiro item e flags falsas. Comandos:
- python -m unittest discover -s tests -p 'test_synthetic_identifiability.py' -v
- python -m tools.synthetic_identifiability

SHA-256: tools/synthetic_identifiability.py b07c75439a9c98a328659e77a720515e809bf65d5235647b14bb9ab80b72239e; tests/test_synthetic_identifiability.py c08f66506184797f8a2cc1a1fa35bf8c764909a0c8212579cac11efccc037810. Saída JSON local: 1519 bytes, SHA-256 cef462a36c22aa588cd1bf09f53040e618b9a7bdea7d1b2aefa60379b1c86311. Sem execução de BigQuery ou suíte histórica.

## Encaminhamento

Antes de ajustar parâmetros desconhecidos em dados reais: autenticar instrumentos e versões; consolidar tarefas e atributos por parecer independente; analisar completude/identificabilidade sob o modelo proposto; definir desenho de aplicação, representatividade, omissões, dependência e equidade; preparar amostra de validação independente e autorizações de acesso. Avaliar novas sondagens por qualidade, caminhos alternativos e transferência, não apenas pelo número de questões. A escolha do modelo, a amostra e os critérios de decisão dependem de aprovação e evidência, não de uma constante da fixture. Não inferir domínio individual ou intenção de chute a partir de um padrão.

Mantidos 415 pares desativados, 68 no piloto, 347 fora, zero Q aprovados. Cinco dos onze marcos originais concluídos, contagem não ponderada. Nenhum original novo, parecer, importação real, mudança de permissão, custo, merge, publicação de dados ou integração. As evidências internas v0.29–v0.34 permanecem intactas.
