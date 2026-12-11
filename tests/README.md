# Plano de testes

1. Unicidade e referência: IDs, chaves lógicas, descritores conhecidos, relações sem órfãos e mapeamentos consistentes.
2. Preservação: contagem de registros, versões, vínculos CRMG e ocorrências documentais, atividades e referências.
3. Falha segura: campo desconhecido, origem ausente, conteúdo restrito, ausência de autorização ou ativação prematura bloqueiam a distribuição.
4. Casos analíticos: ausência de dados, duplicatas, caderno incompatível, coorte insuficiente, instabilidade de efeito, comparabilidade, relação não revisada.
5. Uso pedagógico: recomendações não punitivas, agrupamentos temporários e evidência independente de validação.

Fixtures devem ser inteiramente fictícias; nenhum estudante real ou gabarito de aplicação. A auditoria inicial está registrada em docs/STATUS.md. O teste executável do exportador ainda será implementado; não existe CI habilitada nesta etapa.
