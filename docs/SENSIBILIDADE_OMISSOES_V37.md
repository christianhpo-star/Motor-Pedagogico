# Sensibilidade e respostas ausentes — v0.36 e v0.37

## Escopo

Continuidade da PR #1 a partir de bcdc873edd4b767a467cd424dec5629918ad19ad. Mantido o ensaio isolado, de dois atributos e quatro itens fictícios, sem alterar o grafo, as relações, a matriz Q, as fichas ou os critérios existentes. Somente pesos latentes são estimados com emissões fixadas por construção. Não são modelos calibrados ou adotados para produção. Sem novos cadernos, pareceres, pesquisa bibliográfica, dados reais, BigQuery, novos serviços ou integração.

## v0.36: sensibilidade

O módulo tools/synthetic_sensitivity.py gera probabilidades de padrões de resposta em oito cenários: especificação correta, item-alvo atribuído à base, conjunção omitida, base mais difícil, alvo com menor discriminação, dependência parcial dentro dos pares (pesos 0,30 e 0,60) e dependência 0,30 conhecida pelo modelo. A mistura de sorteios independentes com um uniforme comum preserva as marginais; os pesos não são coeficientes gerais de correlação. Distribuições do perfil 01 (alvo presente sem base): 0%, 2% e 25%. Três tamanhos (250, 1000, 4000), doze sementes (361–372), amostras separadas de ajuste e avaliação do mesmo tamanho. Sementes reaproveitadas entre cenários para comparação, não independência de todos os experimentos. 72 células, 864 comparações, 1728 ajustes convergentes; 3024000 observações sintéticas contando ajuste e avaliação em todos os cenários.

Medianas de 12 repetições por célula, n=4000 em cada amostra:

| Cenário | 01 estimado, verdade 0 | 01 estimado, verdade 2% | 01 estimado, verdade 25% | Diferença de perda restrito-livre, verdade 0 (nats) |
|---|---:|---:|---:|---:|
| Especificação correta | 0,083% | 2,254% | 25,496% | 0,000000009 |
| Item atribuído ao atributo errado | 0,0002% | 0,301% | 17,842% | aproximadamente 0 |
| Conjunção omitida | 0,083% | 0,453% | 7,045% | aproximadamente 0 |
| Base mais difícil | 8,944% | 11,546% | 37,045% | 0,030736 |
| Alvo com menor discriminação | 3,891% | 5,918% | 22,974% | 0,009693 |
| Dependência 0,30 ignorada | 3,555% | 5,228% | 25,367% | 0,009847 |
| Dependência 0,60 ignorada | 5,993% | 7,519% | 25,671% | 0,033871 |
| Dependência 0,30 conhecida | 0,454% | 2,289% | 25,199% | -0,000006 |

Quando o perfil verdadeiro é raro (2%) e a especificação correta, a menor perda fora da amostra do modelo livre ocorre em 6/12, 6/12 e 12/12 repetições com n=250, 1000 e 4000. Os respectivos intervalos empíricos mínimo–máximo do peso estimado são aproximadamente 0–5,62%, 1,37–4,25% e 1,43–3,00%. Não são intervalos de confiança, poder estatístico ou limiares de decisão. A diferença de perda é pareada no holdout, acompanhada de erro-padrão condicional aos modelos ajustados; não incorpora toda a incerteza de estimação. A convergência numérica não prova validade, identificabilidade ou adequação. Um modelo livre pode parecer superior por erro de especificação, mesmo quando a hierarquia é verdadeira no gerador.

## v0.37: omissões

O módulo tools/synthetic_missingness.py simula a ausência conjunta dos dois itens-base. Em um cenário a probabilidade de omissão é 0,30 para todos os perfis; no outro é 0,70 quando a base está presente e 0,10 quando não está. Esse segundo mecanismo é apenas uma hipótese de estresse, não descrição de comportamento real. Compara recodificação incorreta como zero, marginalização das respostas não observadas sob hipótese de omissão ignorável e modelo oráculo com mecanismo conhecido no simulador. 18 células, 216 amostras de ajuste (378000 observações sintéticas), 648 ajustes dos três métodos, 647 convergentes. Não se compara perda preditiva entre codificações distintas, nem se reivindica holdout nesta etapa. Não convergiu marginalize, informative_base/zero/n=250/semente=372, cap=1200, peso 01 aproximado 0,000308; resultado bruto preservado e excluído das medianas.

Medianas de 12 repetições, n=4000, perfil verdadeiro 01=0:
- Omissão aleatória (mediana 29,99%): zero 15,586%; marginalização 0,045%; oráculo 0,045%.
- Omissão informativa (mediana 51,875%): zero 30,965%; marginalização 1,601%; oráculo 0,015%.

Quando o perfil verdadeiro é 25%, na omissão informativa os respectivos valores são 48,033%, 39,298% e 25,325%. O oráculo não é um método disponível automaticamente em dados reais. A ausência informativa pode permanecer enviesada mesmo sem recodificar como erro. As estimativas são pesos populacionais de uma mistura fictícia, não diagnósticos de pessoas.

## Testes, reprodução e limites

Python 3.13.5, biblioteca padrão, workspace local isolado. 15/15 testes focais passaram (10 de sensibilidade e 5 de omissão). O cap não foi aumentado para apagar a falha. A generalização do tamanho da tabela de emissões preservou byte a byte a saída da sensibilidade. Comandos:
- python -m unittest discover -s tests -p 'test_synthetic_sensitivity.py' -v
- python -m unittest discover -s tests -p 'test_synthetic_missingness.py' -v
- python -m tools.synthetic_sensitivity > sensitivity.json
- python -m tools.synthetic_missingness > missingness.json

SHA-256 das fontes finais testadas:
- tools/synthetic_sensitivity.py b7407afb71f1e31c61c42540e6e5e87837fd3e270803e96ac1b716b58956afc6
- tests/test_synthetic_sensitivity.py 247ab56648328b7363ef0540392f6337d4869cc291b634a06b7831325d9db0e4
- tools/synthetic_missingness.py a1a71b7417072d850377de7b06a6e3a8ee77b5d425eec20c99cb99ca0da71706
- tests/test_synthetic_missingness.py 326490583c2d1054ff60877bc7b6a0b95e7160122c69c98f81a1b763ddd5c7a8

Saídas locais: sensitivity.json, 588279 bytes, SHA-256 a325eafb877fc5292c584c8ee7e7f040ae85f8136980626b5110dfdfbc6d6379; missingness.json, 162224 bytes, SHA-256 c0cf453eb80219add87abf3eab19ff03db8e221f95e73a3298bbd7713a41e24c. Os arquivos completos são reproduzíveis pelos comandos, não são dados de estudantes. Sem novas execuções de SQL ou da suíte antiga, pois os módulos anteriores não foram alterados.

## Encaminhamentos propostos (não homologados)

- Preservar resposta incorreta, omissão, item não apresentado, resposta inválida e falta de informação como estados separados. Não imputar automaticamente erro.
- Diagnosticar Q, dificuldade/discriminação, dependência, cobertura, comparabilidade e padrões de ausência antes de interpretar melhoria de ajuste. Não transformar resíduos ou diferenças de perda em regra universal.
- Avaliar incerteza, estabilidade, replicação e equidade, inclusive caminhos alternativos. Não inferir intenção de chute ou atribuir rótulo individual.
- Próxima decisão técnica: planejar testes de identificabilidade, parâmetros estimados, mecanismos de ausência, desenho amostral e validação independente em pequena escala. Adoção de modelo, exportação, licenciamento e ambiente real permanecem condicionados às autorizações e evidências necessárias. O protocolo documental v0.34 continua bloqueado pelos originais dos cadernos; não repetir sua triagem.

Os 415 pares permanecem desativados, 68 no piloto e 347 fora. Cinco de onze marcos originais concluídos; os novos experimentos são preparação, não conclusão da calibração empírica. Sem merge, publicação de dados, ativação ou alterações em outros projetos.
