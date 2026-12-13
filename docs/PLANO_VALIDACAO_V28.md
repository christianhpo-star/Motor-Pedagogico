# Plano de recuperação documental e revisão independente — v0.28

## Fontes e consistência
Reabertos os JSON v0.13 e v0.27, com hashes conferidos. Reconciliadas as 29 revisões operacionais e as 386 revisões de apoio/progressão com o conjunto exato das 415 relações. Cadastro: 132 cadernos, 1591 itens distintos, 3484 ocorrências; amostra: 16 cadernos, 400 itens, 420 ocorrências. As 420 chaves coincidem exatamente com a projeção do cadastro nos 16 cadernos. Nenhuma nova leitura de item nesta etapa.

A projeção para revisão v0.28 explicita Q nulo e aprovação/ativação falsas. Nos 33 registros históricos de apoio v0.22/v0.23, os campos aprovado e q_candidate não existiam; ausência continua pendência, jamais aprovação. Não alterar os registros de origem.

## Cobertura documental recalculada

| Estado por código de descritor | Relações |
|---|---:|
| Coocorrência nos cadernos da amostra | 68 |
| Coocorrência apenas fora da amostra | 108 |
| Ambos catalogados, sem coocorrência | 182 |
| Um ou ambos sem item no catálogo | 57 |
| Total | 415 |

A coocorrência por código, sem restringir o componente, chega a 176 pares. Quando exigido o componente declarado da relação para os dois itens, são 172, reproduzindo exatamente a triagem v0.13. Quatro pares adicionais exigem conferência de alinhamento disciplinar, especialmente códigos usados em Ciências da Natureza, Física e Biologia; não tratar correspondência de código como equivalência. O cadastro de itens não prova independência, validade de construto, equivalência entre etapas ou necessidade cognitiva. Dos 57 pares com pelo menos um lado ausente, 28 têm base ausente e 38 alvo ausente (há sobreposição).

## Fila proposta de aquisição
1. Recuperar originais autorizados e suportes integrais dos 16 cadernos da amostra, com prioridade para as 103 páginas de questão registradas e respectivas páginas auxiliares. Persistem 121 itens/130 ocorrências parciais.
2. Seleção incremental de 34 cadernos ainda fora da amostra: cobre, segundo metadados, 108 pares adicionais que coocorrem por código (incluindo quatro com alinhamento de componente pendente) e 829 IDs de itens ainda não examinados. Algoritmo guloso determinístico, desempate por pares com dois itens por lado, IDs incrementais e código. A seleção não é ótima comprovada, nem declaração de acesso aos arquivos.
3. Completar a seleção incremental com mais 16 cadernos, total 50, que em conjunto com a amostra cobririam os 1191 IDs restantes. Os demais 66 cadernos ainda podem conter ocorrências ou versões diferentes; não descartá-los quando o contexto exigir. Cobertura de IDs não equivale a revisão das 3484 ocorrências.
4. Para pares sem coocorrência ou sem item no cadastro, manter a hipótese curricular separada e buscar fontes/sondagens adequadas, sem fabricar correspondências.

## Revisão independente
Foi preparado um modelo de registro com campos de fonte/versão, especialidade do revisor, operações base/alvo, condição, alternativas, alinhamento curricular, suporte/acessibilidade, alertas, justificativa, limites e discordâncias. Trata-se de proposta de instrumento de revisão, não parecer preenchido ou regra de aprovação. Especialistas devem revisar itens e sondagens; manter autenticação, parecer e calibração como estados distintos. Não atribuir intenção de chute, descontar notas ou inferir domínio a partir de coocorrência ou resposta isolada.

## Bloqueio externo
A página pública do Portal das Avaliações confirma o link de download dos cadernos de 2026 no Painel de Monitoramento:
https://avaliacoes.educacao.mg.gov.br/avalia%C3%A7%C3%B5es-estaduais/diagn%C3%B3stica
O destino não apresentou conteúdo legível nesta consulta. Busca por nomes de cadernos diagnósticos no Drive institucional não localizou os instrumentos necessários. Não contornar autenticação, não pedir credenciais, não tratar gabaritos como cadernos. Para prosseguir na revisão documental, o responsável precisa indicar/disponibilizar originais por fluxo institucional autorizado, sem dados de estudantes e sem ampliação de acesso. Manter direitos de uso e redistribuição como decisão própria.

## Auditoria
MG_Plano_Validacao_v28.json, 922167 bytes, SHA-256 12d2ff80cbf7587a2218a64f2eb84d6843e6b9eeaa9c69b35ddc53cfaf8165c8, upload e tamanho verificados no Drive institucional, sem alteração de permissões. Auditoria local concluiu integridade das fontes, chaves, contagens, estados, cobertura por código/componente e seleção incremental. Não houve nova execução de SQL; 158/158 cenários históricos permanecem, sem reexecução. Nenhuma ativação, dado real, Q aprovado, parecer especializado, merge, release ou criação de recursos permanentes.

Planejamento original: cinco de onze marcos concluídos; revisão científica ainda em curso (a etapa conceitual inicial de 415 pares foi concluída), cinco outros marcos pendentes, inclusive integração adiada por orientação expressa. A contagem não ponderada não mede prontidão. Foco exclusivo no Motor Pedagógico.
