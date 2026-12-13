# Ensaio sintetico de hierarquias — v0.35

## Escopo
Continuidade da PR #1 a partir de 7aeb92601d0576c5018f9a6b9d27050b6ace69fd. A autenticacao dos cadernos e os pareceres continuam bloqueados. Confirmado o caminho oficial pelo Portal das Avaliacoes (https://avaliacoes.educacao.mg.gov.br/avaliacoes-estaduais/diagn%C3%B3stica; pagina localizada pelo buscador em 11/12/2026). A comunicacao institucional de marco consultada confirma o caminho de materiais de apoio para gabarito, nao acesso aos cadernos integrais. Nao publicar mensagem interna ou localizador restrito. Nenhum original recuperado. Conferidos hashes locais das fontes v0.33 e v0.34 e a selecao de 32 paginas em 12 cadernos; nenhum novo PDF lido.

## Experimento, nao adocao de modelo
Protótipo isolado, inteiramente sintetico, em tools/synthetic_hierarchy.py, sem dependencias externas. Dois atributos ficticios, quatro itens de atributo unico, dois por atributo. Probabilidades fixadas por construcao em 0,15 e 0,85; ajustam-se apenas pesos dos perfis por EM. Comparam-se quatro perfis livres contra tres perfis que excluem (0,1), alvo presente sem base. Gerador com sementes fixas; 8000 observacoes simuladas de ajuste e 4000 independentes para avaliacao preditiva por cenario, agregadas em ate 16 padroes possiveis. Log-loss por observacao em nats; comparar modelos dentro do mesmo cenario, nao entre cenarios com distribuicoes distintas.

| Cenario | Peso verdadeiro 01 | Peso estimado 01 livre | Log-loss livre | Log-loss restrito | Diferenca restrito - livre |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hierarquia gerada | 0 | 0,000691 | 2,392106 | 2,392113 | 0,000007 |
| Perfil alternativo | 0,25 | 0,252400 | 2,504677 | 2,765024 | 0,260347 |
| Perfil alternativo raro | 0,02 | 0,018298 | 2,420090 | 2,424679 | 0,004589 |
| Suporte compartilhado (dependencia perfeita simulada) | 0 | 0,081666 | 1,890301 | 1,962034 | 0,071733 |

No ultimo cenario, repetem-se artificialmente as respostas dentro de cada par de itens. Trata-se de teste de estresse, nao representacao de todos os suportes compartilhados. A concordancia observada excedeu a prevista em 0,255 em ambos os pares. Embora o modelo livre tenha menor perda, a especificacao de independencia local esta incorreta. Nao interpretar melhoria de ajuste como refutacao de hierarquia nem estimativa 01 como chute ou incoerencia individual. O cenario raro tambem exige estudo de incerteza; nao usar diferenca de log-loss como criterio de decisao universal.

## Validacao local focal
Python, biblioteca padrao. Em workspace temporario isolado, executados:
- python -m unittest discover -s tests -p 'test_synthetic_hierarchy.py' -v: 7/7.
- python -m tools.synthetic_hierarchy: quatro cenarios, ambos os ajustes convergiram.
- SHA-256 dos dois arquivos testados: tools/synthetic_hierarchy.py a5d8c9cbdc4e0bb67febc98fc50b6b5fd74d31646b63dd05700cc93d5c752488; tests/test_synthetic_hierarchy.py dbdbdc0516edf609d21e0948d16ac864f5c05ad4cdd65151883520e532f0024f.

Amostras, tolerancias e parametros sao exclusivos da fixture. Nao ha estimativa de parametros de itens, validacao de Q, identificabilidade em geral, inferencia estatistica, dados reais, resultados individuais, aplicacao ou homologacao. Nenhuma alteracao no codigo analitico existente, nenhum novo SQL ou execucao BigQuery, nenhuma infraestrutura. O exemplo complementa o protocolo v0.12 sem substituir os gates existentes. Flags de aprovacao e ativacao sempre falsas.

## Continuidade e decisao pendente
Prioridade tecnica seguinte, se a recuperacao documental continuar indisponivel: sensibilidade a erros de Q, dificuldade/parametros, dependencia local parcial e variacao de amostra/semente, com avaliacao fora da amostra e incerteza, em fixtures pequenas. A calibracao real depende de originais autenticados, atributos e Q revistos, acesso autorizado, pareceres independentes, desenho amostral e escolha de modelo aprovada. Nao escolher DINA ou G-DINA para producao nesta rodada. Preservar os 415 pares desativados, o piloto de 68 e os 347 externos, e os demais projetos. Cinco de onze marcos originais concluidos (contagem nao ponderada). Sem merge ou publicacao de dados.
