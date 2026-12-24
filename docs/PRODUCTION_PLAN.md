# TruckFood — Plano de execução até produção

**Estado do documento:** proposta de execução acordada para revisão e acompanhamento  
**Âmbito:** MVP v1, primeira geografia sujeita a decisão do André  
**Base documental:** fundação de providers existente na cadeia empilhada; estado conhecido em 24/12/2026  
**Regra central:** não confundir fundação técnica, protótipo, beta e produto de produção.

---

## 1. Objetivo e definição de pronto

O TruckFood pretende ajudar um camionista a **chegar, parar, comer, descansar e continuar** com informação útil, transparente quanto à sua origem e atualidade.

O MVP v1 deve permitir que um camionista:
1. Explore o mapa e os locais disponíveis sem criar conta.
2. Pesquise estacionamento e comida numa geografia inicial controlada.
3. Consulte características úteis para veículos pesados, quando existam dados sustentados.
4. Distinga informação oficial, importada, comunitária, confirmada, antiga, contestada e desconhecida.
5. Veja quando os dados foram recolhidos ou confirmados e qual a sua proveniência.
6. Crie conta apenas quando pretender contribuir, guardar veículo/favoritos ou sincronizar preferências.
7. Envie observações, fotografias e correções, sujeitas a controlos e moderação.

O produto só estará **pronto para lançamento** quando os fluxos essenciais funcionarem com dados reais e legalmente utilizáveis, os riscos críticos de privacidade/segurança estiverem tratados, a operação tiver monitorização e recuperação testadas, e o beta tiver demonstrado utilidade no terreno.

### 1.1. Princípios não negociáveis

- Qualidade, proveniência e atualidade acima da quantidade de locais.
- Não inventar disponibilidade, capacidade, segurança, legalidade ou acessibilidade.
- Ausência de informação significa **desconhecido**, não significa aprovação.
- A app destina-se a ser utilizada quando o veículo está parado. Não desenhar fluxos que incentivem interação durante a condução.
- Conectividade fraca e telemóveis Android modestos são condições normais de utilização.
- Sem localização contínua guardada por defeito e sem analítica invasiva.
- Sem providers pagos, compromissos financeiros ou publicação sem autorização explícita do André.
- Não utilizar planos gratuitos fora dos seus termos, nem tratar serviços públicos de demonstração como infraestrutura de produção.
- Manter portabilidade razoável e evitar aprisionamento tecnológico.
- Nenhuma funcionalidade é considerada pronta apenas por compilar: exige critérios de saída e evidência.

### 1.2. Âmbito fechado do MVP v1

**Incluído:** conta opcional para explorar; perfil de veículo; mapa e pesquisa; filtros; estacionamento; comida; detalhe do local; confiança/proveniência/frescura; favoritos e sincronização para utilizadores autenticados; observações, fotografias e correções comunitárias; moderação mínima; administração operacional.

**Fora do MVP:** routing autónomo garantido para pesados, planeamento avançado de rotas, gestão de frotas, reservas de estacionamento, pagamentos, marketplace, monetização complexa, programa de fidelização, integrações ERP/transportadoras e expansão internacional imediata.

O âmbito só muda por decisão explícita registada. A arquitetura pode permitir evolução futura, mas não justifica implementar antecipadamente funcionalidades excluídas.

---

## 2. Estado inicial e pressupostos

Em 24/12/2026, segundo o estado comunicado e a cadeia consultada no GitHub:
- Existe uma fundação de registo, seleção, despacho e resiliência de providers, incluindo quota, circuit breaker, idempotência e testes sintéticos.
- A cadeia de integração está empilhada e ainda não integrada na `main`; as PRs #1–#13 continuam abertas e a base acumulada inclui as fatias posteriores #23–#29.
- Foram reportados pelo Muse 114 testes aprovados e exemplos válidos em máquina própria a 17/12/2026. Este plano não transforma esse resultado histórico numa nova execução local.
- Ainda não existe aplicação utilizável, backend de produto, base de dados de produto, mapa integrado ou provider real ligado.
- Não existe decisão final sobre fontes, licenças, provider cartográfico, custos ou geografia de lançamento.

Estes pressupostos devem ser revalidados no início da Fase 0. Não se presume que a fundação de providers seja já um backend de produto nem que a existência de contratos de provider represente integração real.

---

## 3. Fases de execução

As fases podem ter trabalho paralelo quando isso reduzir espera sem criar dependências falsas. Os critérios de saída são gates: uma fase não é declarada concluída por calendário ou por quantidade de commits.

### Fase 0 — Consolidar a fundação e fechar o MVP

**Objetivo**  
Integrar de forma controlada a cadeia de providers e deixar uma base principal coerente, testada e documentada.

**Entregáveis**
- Auditoria da cadeia #1–#13, incluindo dependências, diffs acumulados, histórico de checks e conteúdo das alterações posteriores #23–#29.
- Confirmação da ordem de integração e dos commits-base de cada PR.
- Integração sequencial, PR a PR, na ordem das dependências, com validação após cada unidade.
- Proteção e regras de integração da `main` verificadas.
- Âmbito MVP v1 congelado e limitações conhecidas registadas.
- `docs/PROJECT_STATE.md` atualizado com realidade verificável.

**Critério de saída verificável**
- Auditoria documentada e ordem de integração aprovada.
- Cada PR integrada apenas quando a respetiva base, diff e validações forem coerentes.
- Testes da fundação e validações de contratos passam no estado acumulado.
- Nenhuma regressão conhecida fica escondida ou tratada como aprovada.
- `main` contém a fundação aprovada; estado final comparado com a branch de integração.
- Âmbito v1 registado.

**Dependências**  
Estado atual do GitHub e acesso às PRs encadeadas.

**Riscos principais**  
Conflitos entre branches, dependências mal ordenadas, regressões, diferenças entre o estado da branch empilhada e o estado esperado.

**Fora de âmbito**  
Aplicação, backend de produto, providers reais, credenciais, deploy e alterações de infraestrutura.

**Esforço indicativo**  
3–6 fatias. Parte relevante pode ser auditoria e documentação curta.

**Regra de paragem**  
A auditoria prévia do Muse é obrigatória. Se houver risco material de quebrar a `main`, divergência inexplicada ou validação insuficiente, não se força o merge: interrompe-se a integração e reporta-se ao André em linguagem simples.

### Fase 1 — Produto, geografia, dados e custos

**Objetivo**  
Determinar onde o MVP começa, quais dados podem ser usados legal e operacionalmente e qual a combinação mínima de serviços que sustenta o produto.

**Entregáveis**
- Proposta de Portugal como primeira geografia, com cobertura inicial controlada por zonas/corredores onde exista densidade e qualidade de dados.
- Mapa de categorias e campos mínimos para estacionamento, comida, serviços e restrições.
- Inventário de fontes portuguesas candidatas, com proprietário, cobertura, atualização, licença, atribuição, direito de armazenamento, uso comercial, condições de API e limitações.
- Comparação curta de providers de mapas, tiles, geocoding e, se necessário, routing.
- Modelo de proveniência, confiança, frescura e histórico de afirmações.
- Estimativa de custo mensal por cenário e limites de utilização.
- Decisões pendentes do André apresentadas com opções e consequências.

**Fontes portuguesas concretas a avaliar — sem presumir disponibilidade ou licença**
- **Infraestruturas de Portugal (IP):** informação pública sobre rede rodoviária, obras, condicionamentos e dados que possam ser publicados; confirmar formatos, cobertura, atualização e reutilização.
- **Concessionárias e operadores de autoestradas**, incluindo **Brisa**, **Ascendi** e **Globalvia**: páginas e informação oficial sobre áreas de serviço, parques, instalações e condicionamentos; pedir/confirmar autorização antes de reutilizar ou automatizar recolha.
- **Municípios e respetivos portais de dados abertos**: parques, zonas de estacionamento, regulamentos, equipamentos e conjuntos geográficos publicados; avaliar município a município.
- **Portal dados.gov.pt**: descobrir conjuntos de dados relevantes e respetivas licenças/metadados; o portal é um catálogo, não uma garantia de qualidade ou de direitos uniformes.
- **IMT** e **ANSR**: avaliar informação oficial sobre regras, restrições e segurança rodoviária que possa contextualizar o produto; não presumir que fornecem inventário de parques ou dados operacionais de lugares.
- **Autoridades portuárias e entidades gestoras de plataformas logísticas/industriais**: avaliar informação oficial sobre acessos e estacionamento em zonas específicas, sujeita a autorização e regras locais.
- **Turismo de Portugal e registos públicos aplicáveis**: avaliar apenas categorias e estabelecimentos efetivamente abrangidos pelos registos publicados; não assumir que constituem um diretório completo de restaurantes.
- **Páginas oficiais dos próprios restaurantes e operadores de áreas de serviço**: fonte possível para horário, serviços e contactos, sujeita a permissão de reutilização e atualização.
- **OpenStreetMap**: avaliar como fonte comunitária sob ODbL, com atribuição, obrigações de partilha aplicáveis e análise jurídica da utilização pretendida. Dados OSM e serviços públicos de tiles/geocoding são coisas distintas; não assumir que os servidores públicos são um serviço gratuito de produção.
- **Conhecimento de terreno e contributos de camionistas**: recolha manual com origem, data, método e evidência. Conhecimento informal não se transforma automaticamente em facto confirmado.

A primeira semente de dados será **curadoria manual e verificável** dos primeiros locais, a partir de fontes oficiais portuguesas e validação no terreno quando possível. Não haverá importação massiva cega.

**Providers a comparar**
- OSM e fornecedores compatíveis, distinguindo dados, tiles, geocoding e routing.
- HERE.
- TomTom.
- Outras alternativas apenas se trouxerem vantagem concreta.

A comparação deve cobrir licença, atribuição, armazenamento/cache, cobertura, qualidade para pesados, limites gratuitos, preço após limites, quotas, SLA, disponibilidade regional, dependência técnica e condições de saída. Nenhum provider é escolhido só por ter plano gratuito.

**Critério de saída verificável**
- A geografia e a dimensão da primeira cobertura estão propostas, com decisão final do André pendente.
- Existe matriz de fontes com licença/termos analisados ou estado explicitamente desconhecido.
- Nenhuma fonte entra em produção sem direitos de utilização comercial e armazenamento confirmados.
- Provider escolhido ou decisão fundamentada de prototipar sem compromisso.
- Estimativa de custos e limites documentada.
- Modelo de confiança/proveniência aprovado.
- Lista explícita de lacunas de dados, sobretudo estacionamento para pesados.

**Dependências**  
Fase 0; decisões do André sobre geografia e orçamento.

**Riscos principais**  
Dados de estacionamento insuficientes, licenças incompatíveis, restrições de scraping/armazenamento, cobertura irregular, custos de geocoding/mapas e dados que envelhecem rapidamente.

**Fora de âmbito**  
Contratar serviços, pagar planos, aceitar termos em nome do André ou ativar providers pagos.

**Esforço indicativo**  
4–7 fatias, muitas de investigação e decisão. O caminho crítico real é conseguir dados de estacionamento utilizáveis e sustentáveis, não escrever código.

### Fase 2 — Validação de tarefas e experiência com camionistas

**Objetivo**  
Validar necessidades, vocabulário e tarefas reais antes de cristalizar o modelo de dados e a experiência móvel.

**Entregáveis**
- Fluxos e protótipo navegável para explorar como convidado, pesquisar, consultar detalhe e contribuir com conta.
- Tarefas de teste: encontrar estacionamento, avaliar informação de altura/acesso, localizar comida, perceber frescura e reportar erro.
- Sessões com camionistas e registo de observações sem recolher dados pessoais desnecessários.
- Priorização de problemas e ajustes aos campos e filtros.
- Validação explícita da regra “usar parado, nunca durante a condução”.

**Critério de saída verificável**
- Pelo menos cinco camionistas reais experimentam os fluxos essenciais.
- Utilizadores conseguem explorar sem conta e compreendem quando a conta é necessária.
- Problemas críticos de compreensão/usabilidade são resolvidos ou registados como bloqueadores.
- Campos e filtros principais são validados ou revistos.
- Feedback qualitativo não é apresentado como prova estatística de mercado.

**Dependências**  
Fases 0 e 1; protótipo com dados claramente identificados como exemplo.

**Riscos principais**  
Amostra pouco representativa, validar dados fictícios como se fossem reais, viés de conveniência e testar apenas em condições ideais.

**Fora de âmbito**  
Campanhas de aquisição, monetização e beta público.

**Esforço indicativo**  
3–5 fatias.

### Fase 3 — Backend e plataforma de dados

**Objetivo**  
Construir autenticação opcional, API, persistência e pesquisa geográfica com segurança e portabilidade.

**Arquitetura candidata**
- Supabase como opção preferencial, condicionado a custos, limites do plano gratuito, segurança/RLS e portabilidade.
- PostgreSQL/PostGIS standard; migrações versionadas no repositório.
- API e regras de negócio com validação explícita, autorização e limites.
- Storage para fotografias apenas após definição de política de privacidade, retenção e acesso.
- Adaptadores para serviços externos isolados por contratos, sem acoplamento da lógica de produto ao fornecedor.

A comparação formal com alternativas deve ser curta e baseada em alternativas reais. Não se transforma em estudo infinito. A portabilidade exige que esquema, migrações e lógica crítica não dependam desnecessariamente de funcionalidades proprietárias.

**Modelo de dados inicial**
- Utilizador e preferências.
- Veículo e características relevantes.
- Local e categorias.
- Afirmações/características de local (por exemplo altura, capacidade, serviços, horários).
- Fonte e condições de reutilização.
- Evidência, data e método de recolha/confirmação.
- Observação comunitária e anexos.
- Reporte, moderação e histórico de alterações.
- Favoritos e preferências sincronizadas.

Um local pode ter várias afirmações e fontes contraditórias. Não sobrescrever evidência anterior silenciosamente. A origem, autor, data, método, estado e histórico devem ser preservados.

**Entregáveis**
- Ambientes de desenvolvimento, teste e produção definidos, sem criar produção antes de autorização.
- Migrações e esquema PostgreSQL/PostGIS.
- Autenticação e políticas de autorização.
- RLS testada quando Supabase for adotado.
- API de pesquisa, detalhe, perfil, favoritos e contribuições.
- Importação manual repetível e auditável.
- Seed curada, com proveniência por registo e sem dados cuja licença esteja por confirmar.
- Testes de integridade, autorização, duplicados, migrações e falhas.
- Estratégia de backup e exportação.

**Critério de saída verificável**
- Exploração pública não exige autenticação.
- Escrita/contribuição exige identidade e autorização adequadas.
- Utilizador não consegue ler/alterar dados privados de outro.
- Pesquisa geográfica e filtros têm resultados reproduzíveis.
- Proveniência e histórico sobrevivem a importações e correções.
- Migrações podem ser aplicadas e a base exportada sem depender de operação manual não documentada.
- Custos e limites do ambiente de teste são conhecidos.
- RLS e regras de acesso têm testes negativos.

**Dependências**  
Fases 1 e 2; aprovação do André para qualquer serviço pago ou criação de conta/ambiente externo.

**Riscos principais**  
Configuração RLS incorreta, exposição de dados, custo de consultas, dependência proprietária, importações duplicadas e confusão entre observação e facto verificado.

**Fora de âmbito**  
Routing avançado, pagamentos, integrações de frota e produção pública não autorizada.

**Esforço indicativo**  
8–12 fatias.

### Fase 4 — Aplicação móvel TruckFood

**Objetivo**  
Entregar a experiência principal em React Native/Expo, preparada para Android e iOS sem reescrita, mas com beta e primeira publicação em Android.

**Estratégia de plataforma**
- Desenvolver com Expo para Android e iOS.
- Priorizar testes, beta e lançamento inicial em Android.
- Preparar compatibilidade iOS desde a arquitetura e componentes, mas adiar beta/publicação iOS até o beta Android provar utilidade.
- Custos e titularidade das contas Google Play e Apple são decisão do André.

**Fluxos e entregáveis**
1. Exploração como convidado, sem barreira de conta.
2. Mapa, localização sob controlo do utilizador, pesquisa e filtros.
3. Detalhe de estacionamento/comida, serviços, horários e restrições conhecidas.
4. Indicadores claros de fonte, confirmação, frescura, incerteza e contestação.
5. Conta para contribuir, guardar veículo/favoritos e sincronizar.
6. Perfil de veículo e preferências.
7. Observações, fotografias e correções com submissão moderada.
8. Cache dos locais da zona e dados recentemente consultados, respeitando licenças.
9. Estados offline honestos, incluindo idade dos dados e indicação de que não há atualização disponível.
10. Estados de erro, vazio, carregamento, permissões e falha de provider.
11. Aviso claro de utilização apenas com o veículo parado.

**Regras de experiência**
- Ecrãs legíveis, contraste adequado e alvos tácteis grandes.
- Evitar tarefas longas, texto denso e interações que incentivem uso durante a condução.
- Não sugerir que a aplicação é ferramenta de navegação segura.
- Cache não pode ocultar que os dados estão antigos; apresentar data/idade e estado offline.
- Não guardar localização contínua por defeito.
- Permissões de localização solicitadas apenas quando necessárias e explicadas.

**Critério de saída verificável**
- Convidado consegue abrir mapa, pesquisar e consultar locais sem conta.
- Conta é exigida apenas para contribuir, guardar veículo/favoritos e sincronizar.
- Fluxo de contribuição termina com confirmação de receção e estado pendente.
- Cache e modo offline mostram claramente a idade dos dados.
- Testes em dispositivos Android modestos demonstram desempenho aceitável segundo limites definidos e registados antes do beta.
- Testes de acessibilidade/usabilidade confirmam legibilidade e alvos grandes.
- Os fluxos não incentivam interação durante a condução.
- O percurso principal funciona com dados reais e licenças verificadas, não apenas fixtures.

**Dependências**  
Fases 1–3 e validação da Fase 2.

**Riscos principais**  
Desempenho em dispositivos modestos, conectividade irregular, custos/limites de mapas, permissões, cache incompatível com licenças e experiência confusa.

**Fora de âmbito**  
Navegação autónoma, instruções de condução, planeamento avançado e publicação iOS no primeiro lançamento.

**Esforço indicativo**  
10–16 fatias.

### Fase 5 — Administração, moderação e manutenção dos dados

**Objetivo**  
Permitir manter locais, fontes e contribuições sem editar diretamente a base de dados.

**Entregáveis**
- Painel web mínimo, candidato Next.js, para operações internas.
- Pesquisa e edição controlada de locais.
- Gestão de fontes e importações.
- Fila de observações e reportes.
- Estados pendente, em análise, aceite e rejeitado.
- Histórico de quem alterou o quê, quando e porquê.
- Deteção/gestão de duplicados e informação desatualizada.
- Gestão básica de utilizadores e medidas contra abuso.
- Ferramenta para marcar informação contestada ou temporariamente inválida.

O site público institucional é separado e mínimo; não se constrói uma segunda aplicação de produto.

**Critério de saída verificável**
- Administrador autorizado consegue rever e moderar uma contribuição.
- Uma aprovação atualiza a informação sem apagar a evidência anterior.
- Rejeições têm motivo registado.
- É possível identificar alterações e respetivos autores.
- Acesso administrativo é restrito e testado.
- Informação contestada pode ser sinalizada sem ser silenciosamente apagada.

**Dependências**  
Fases 3 e 4.

**Riscos principais**  
Abuso, moderação insuficiente, permissões excessivas, dados falsos e custo operacional humano.

**Fora de âmbito**  
CRM, gestão empresarial, suporte omnicanal e ferramentas de frota.

**Esforço indicativo**  
5–8 fatias.

### Fase 6 — Confiança, legal, segurança e preparação operacional

**Objetivo**  
Garantir que o produto trata dados pessoais e dados de terceiros de forma responsável e pode operar com riscos controlados.

**Entregáveis de privacidade e legal**
- Revisão RGPD e mapa de dados pessoais.
- Política de privacidade e termos de utilização.
- Base legal e consentimentos quando aplicáveis.
- Minimização, retenção, exportação, retificação e apagamento.
- Política de fotografias, metadados e conteúdo de utilizadores.
- Processo de denúncia, remoção e contestação.
- Revisão das licenças e atribuições de todas as fontes.
- Revisão legal especializada quando necessária; não substituir aconselhamento jurídico por suposições técnicas.

**Entregáveis de segurança**
- Segredos fora do código e rotação documentada.
- Ambientes e permissões separados.
- RLS/autorização testada.
- Proteção contra abuso, spam e pedidos excessivos.
- Logs sem dados sensíveis desnecessários.
- Dependências verificadas e processo de atualização.
- Processo de incidente e contacto responsável.

**Entregáveis de fiabilidade**
- Backups automáticos e teste de restauro.
- Monitorização de disponibilidade e erros.
- Alertas de consumo/custos.
- Limites técnicos por provider e por utilizador.
- Comportamento degradado quando um provider falha.
- Procedimento de recuperação e continuidade.
- Suporte e canal para reportar dados incorretos.

**Modelo de confiança visível**
- Confirmado: método e data de confirmação apresentados.
- Fonte oficial/importado: origem identificada; não equivale automaticamente a confirmação atual.
- Reportado pela comunidade: atribuição e estado explícitos.
- Desconhecido: não existe evidência suficiente.
- Desatualizado: ultrapassou o período de frescura definido para aquele tipo de dado.
- Contestado: existe conflito ou reporte pendente.

A frescura deve ser definida por categoria; horário de restaurante e restrição física não têm necessariamente a mesma validade temporal.

**Critério de saída verificável**
- Revisão legal/licenças concluída para a geografia e fontes do lançamento.
- Fluxos de direitos dos titulares testados.
- Acesso indevido bloqueado por testes.
- Backups restaurados com sucesso num exercício documentado.
- Monitorização, alertas e limites ativos.
- Falhas de providers não produzem falsa indicação de atualização.
- Processo de incidentes, moderação e suporte testado.
- Zero riscos críticos conhecidos sem mitigação aceite pelo André.

**Dependências**  
Começa em paralelo desde as Fases 1 e 3; gate obrigatório antes do lançamento.

**Riscos principais**  
RGPD, licenças, exposição de localização, abuso, vulnerabilidades, perda de dados e custos imprevistos.

**Fora de âmbito**  
Certificações empresariais não exigidas pelo MVP e recolha contínua de localização.

**Esforço indicativo**  
6–10 fatias, parcialmente paralelas com as Fases 3–5.

### Fase 7 — Beta fechado Android e validação no terreno

**Objetivo**  
Verificar utilidade, qualidade dos dados e robustez em utilização real antes da publicação aberta.

**Entregáveis**
- Beta Android para grupo controlado de camionistas.
- Cobertura limitada a zonas/corredores aprovados.
- Conjunto de locais prioritários curados e verificáveis.
- Canal de feedback e processo de triagem.
- Métricas mínimas e relatório de beta.
- Correções de defeitos e dados.
- Revalidação de privacidade, custos e suporte.

**Métricas mínimas, sem analítica invasiva**
- Utilizadores ativos (com definição explícita de período).
- Pesquisas com resultado útil (definição de “útil” validada e sem inferir intenção sensível).
- Observações submetidas e moderadas.
- Locais corrigidos.
- Custo mensal real por serviço.
- Erros/crashes e disponibilidade operacional.

Não guardar localização contínua por defeito. Preferir eventos agregados e minimizados, com transparência e controlos adequados.

**Critérios de saída propostos**
- Grupo de 15–30 participantes, se for viável recrutar esse número.
- Pelo menos 90% de conclusão dos fluxos essenciais observados; definir denominador e método antes do teste.
- Zero defeitos críticos abertos.
- Objetivo de pelo menos 99% de sessões sem crash durante a janela de beta, interpretado com amostra suficiente.
- Amostra de locais prioritários 100% revista segundo o protocolo definido; isto não significa cobertura total da região.
- Submissão, moderação e correção de observações demonstradas de ponta a ponta.
- Utilizadores compreendem que a app é para uso parado e não substitui sinalização/autoridades.
- Custos reais dentro do teto aprovado.
- Relatório com limitações, problemas não resolvidos e recomendação explícita de avançar ou não.

Os números são metas propostas, não resultados existentes nem garantias estatísticas.

**Dependências**  
Fases 3–6 e aprovação do André para distribuição, contas, serviços e orçamento aplicáveis.

**Riscos principais**  
Amostra pequena, pouca utilização, dados desatualizados, conectividade, incidentes e custos que excedam o limite.

**Fora de âmbito**  
Publicidade, monetização, expansão internacional e beta iOS inicial.

**Esforço indicativo**  
5–8 fatias, sem contar espera por participantes ou ciclos de utilização no terreno.

### Fase 8 — Lançamento e operação de produção

**Objetivo**  
Publicar o MVP em Portugal, inicialmente Android, com suporte e operação sustentável.

**Entregáveis**
- Release candidate e checklist de publicação.
- Conta Google Play e titularidade decididas pelo André.
- Materiais de loja, identidade e textos revistos.
- Domínio/site institucional, se aprovados.
- Backend e dados de produção configurados após autorização.
- Políticas legais publicadas.
- Monitorização, backups, alertas e suporte operacionais.
- Plano de atualização e correção de dados.
- Plano de rollback e resposta a incidentes.
- Métricas mínimas de produto e custo.
- Revisão final de licenças, segurança e critérios do beta.
- Decisão separada sobre quando iniciar publicação iOS.

**Critério de saída verificável**
- Aplicação aprovada e publicada na Google Play, após autorização do André.
- Backend de produção operacional e monitorizado.
- Restauro de backup e rollback documentados/testados.
- Suporte e processo de correção de dados ativos.
- Custos dentro do limite mensal aprovado.
- Nenhum defeito crítico conhecido.
- Dados e licenças adequados ao uso comercial.
- Primeira revisão operacional após lançamento concluída.
- iOS só avança após evidência de uso e decisão de prioridade/custo do André.

**Dependências**  
Todas as fases anteriores e decisões do André sobre contas, domínio, orçamento e publicação.

**Riscos principais**  
Rejeição na loja, custos, indisponibilidade, suporte insuficiente, dados fracos e problemas de produção.

**Fora de âmbito**  
Monetização complexa, marketplace, publicidade intrusiva, frota e expansão internacional.

**Esforço indicativo**  
4–7 fatias, excluindo os tempos externos de revisão das lojas.

---

## 4. Decisões e autoridade

### 4.1. Decisões reservadas ao André

| Decisão | Recomendação da equipa | Estado |
|---|---|---|
| Geografia de lançamento | Portugal primeiro, cobertura controlada por zonas/corredores | Pendente do André |
| Orçamento mensal de operação | Proposta de 0 €/mês até ao beta | Pendente do André |
| Provider pago | Só com custo mensal fechado, limites configurados e aprovação | Pendente por serviço |
| Nome, marca e identidade | Preparar opções, não assumir titularidade | Pendente do André |
| Contas Google Play e Apple | André decide titularidade e custos | Pendente do André |
| Publicação e lançamento público | Só com autorização explícita | Pendente do André |
| Domínio e serviços com custo | Recomendar e preparar; não comprar | Pendente do André |
| Monetização | Adiar até existir uso real demonstrado | Pendente do André |
| Parcerias e compromissos externos | Não assumir sem autorização | Pendente do André |
| Alteração material do MVP | Recomendar com impacto; André aprova âmbito | Pendente quando aplicável |

Portugal primeiro é uma recomendação, não uma decisão já tomada.

### 4.2. Decisões da equipa técnica

A equipa pode decidir autonomamente, respeitando o MVP e os limites acima:
- Estrutura interna do código, módulos e testes.
- Organização de branches, PRs e CI.
- Correções de defeitos e refatorações seguras.
- Modelo técnico de proveniência, histórico e validação.
- Migrações e contratos internos.
- Tratamento de erros, cache e estados offline.
- Testes de autorização, desempenho e recuperação.
- Documentação técnica e critérios de qualidade.

### 4.3. Decisões conjuntas ou dependentes de validação

- Campos de veículo, filtros e linguagem do produto: equipa propõe, camionistas validam e André aprova alterações materiais.
- Provider e arquitetura: equipa avalia; André aprova qualquer custo/contrato.
- Confiança e moderação: equipa desenha; André valida política de produto e responsabilidade.
- Limites de frescura por categoria: equipa propõe com evidência; validação operacional e de produto antes do lançamento.
- iOS: preparar compatibilidade técnica; prioridade de beta/publicação decidida após resultados Android e custos aprovados.

---

## 5. Custos e limites financeiros

**Proposta ao André:** teto de 0 €/mês de operação até ao beta, usando apenas planos gratuitos dentro dos termos e limites dos fornecedores.

Este teto não é uma garantia de que o produto possa operar sem custos; é uma condição a validar. Se um serviço essencial não puder funcionar legalmente e com qualidade nesse limite, o projeto deve:
1. reduzir a área/cobertura ou o volume;
2. procurar alternativa com termos adequados;
3. adiar a funcionalidade;
4. ou apresentar ao André uma proposta paga com custo mensal e limites concretos.

Nenhum provider pago é ativado sem aprovação do André, preço fechado, alertas e limites técnicos configurados. Custos de lojas e domínio são previsíveis, mas também dependem da decisão dele. Não aceitar trials pagos, upgrades automáticos ou compromissos recorrentes sem aprovação.

---

## 6. Estimativa global e caminho crítico

Uma fatia é uma unidade de trabalho delimitada, com objetivo, alteração, validação e evidência. Não equivale necessariamente a um dia. Algumas fatias são curtas e consistem sobretudo em auditoria, decisão, protótipo ou documentação. Os intervalos não são calendário nem promessa.

| Fase | Esforço indicativo |
|---|---:|
| 0 — Fundação | 3–6 fatias |
| 1 — Produto e dados | 4–7 fatias |
| 2 — Validação | 3–5 fatias |
| 3 — Backend | 8–12 fatias |
| 4 — App móvel | 10–16 fatias |
| 5 — Administração | 5–8 fatias |
| 6 — Legal, segurança e operação | 6–10 fatias |
| 7 — Beta | 5–8 fatias |
| 8 — Lançamento | 4–7 fatias |
| **Total indicativo** | **48–79 fatias** |

O total inclui trabalho documental/decisional e admite sobreposição parcial. Não inclui esperas externas, contratação, revisão jurídica, aprovação das lojas ou tempo de recrutamento/testes no terreno.

**Caminho crítico real**
1. Auditar e consolidar a fundação.
2. Confirmar fontes e direitos de dados.
3. Demonstrar disponibilidade de dados de estacionamento para a geografia escolhida.
4. Fechar modelo de proveniência e produto.
5. Backend e ingestão curada.
6. App móvel com pesquisa e confiança.
7. Administração, segurança e operação.
8. Beta com dados e camionistas reais.
9. Decisão de lançamento.

O principal risco de caminho crítico é **dados de estacionamento para pesados**, não a implementação do código. A falta de dados utilizáveis pode obrigar a reduzir a geografia, adiar filtros ou rever o produto. Não compensar essa falta com dados sem licença ou afirmações não verificadas.

---

## 7. Riscos que podem inviabilizar o projeto e resposta

| Risco | Como pode matar o produto | Proteção / decisão |
|---|---|---|
| Licenças de dados incompatíveis | Impedir uso comercial ou armazenamento | Matriz de direitos antes de ingestão; excluir fonte incerta |
| Poucos dados de estacionamento | Mapa sem utilidade para pesados | Cobertura geográfica reduzida; curadoria manual; validar no terreno |
| Provider cartográfico caro | Custos superiores à capacidade do projeto | Limites, cache permitido, orçamento e alternativa; aprovação antes de pagar |
| Dados errados/desatualizados | Perda de confiança e risco para utilizadores | Proveniência, frescura, contestação e linguagem de incerteza |
| Falta de adoção | Produto tecnicamente pronto mas sem utilidade provada | Testes com camionistas antes do beta e métricas mínimas |
| Segurança/privacidade | Exposição de dados e dano reputacional/legal | Minimização, RLS, testes, backups e resposta a incidentes |
| Telemóveis modestos/rede fraca | App lenta ou inutilizável em contexto real | Testes Android modestos, cache e offline honesto |
| Custos gratuitos mudarem | Interrupção ou upgrade inesperado | Não depender de termos frágeis; alertas e plano de degradação |
| Rejeição das lojas | Atrasar publicação | Preparar requisitos e materiais com antecedência |
| Âmbito crescer sem controlo | Nunca chegar ao beta | MVP fechado e alterações aprovadas explicitamente |
| Falta de capacidade de manutenção | Dados e app degradam após lançamento | Painel mínimo, processo de suporte e automação auditável |

**Regra de qualidade:** é preferível lançar com 30 locais úteis, sustentados por evidência e bem mantidos, do que com milhares de registos cuja qualidade, atualidade ou direito de utilização não conseguimos explicar.

---

## 8. Primeira fatia executável após aprovação deste plano

**Fatia 0.1 — Auditoria da cadeia e plano de integração**

Antes de qualquer merge:
- Muse audita no GitHub as PRs #1–#13, respetivas bases, diffs, dependências e validações.
- Confirma que as alterações #23–#29 estão efetivamente na base empilhada e compreende o seu alcance.
- Regista a ordem de integração e os riscos.
- Confirma o estado da `main`, branch de trabalho e regras aplicáveis.
- Não altera código nem faz merge durante a auditoria.

Depois da auditoria:
- Se a cadeia estiver coerente, integrar sequencialmente, uma PR de cada vez, pela ordem das dependências, com validação do estado acumulado.
- Se houver risco material, parar e reportar ao André em linguagem simples, com opções e impacto.
- Atualizar `docs/PROJECT_STATE.md` com resultados reais.

A primeira fatia não é construir o backend: é garantir que a fundação sobre a qual o vamos construir está realmente consolidada.

---

## 9. Regras operacionais de desenvolvimento

1. Trabalho em branches; nunca alterar `main` diretamente.
2. Preferir uma PR de trabalho funcional aberta de cada vez; separar apenas quando houver independência clara.
3. Cada PR tem objetivo, âmbito, testes, documentação e critério de conclusão.
4. Fazer merge quando as validações exigidas estiverem verdes, o diff for coerente, a base estiver correta e não houver regressões conhecidas, conforme autorização permanente do André.
5. Não declarar revisão aprovada quando um bot/revisor tiver sido ignorado ou a revisão tiver sido saltada.
6. Não esperar indefinidamente por verificações não essenciais pendentes; registar o estado e não confundir pendente com sucesso.
7. `docs/PROJECT_STATE.md` regista realidade técnica e evidência; este plano regista sequência e gates de produto.
8. Decisões empresariais permanecem pendentes até confirmação explícita do André.
9. Não usar credenciais, ativar providers reais, contratar, pagar, publicar ou executar passos no PC do André sem autorização específica.
10. Planos gratuitos só são usados dentro dos termos. Não fazer scraping ou cópia de dados sem direitos confirmados.
11. Testes locais só são reportados quando realmente executados; testes GitHub/CI são identificados como tais.
12. Testes ponta a ponta em dispositivo real são preferidos sempre que disponíveis; defeitos simples podem ser corrigidos no ciclo normal e problemas complexos são escalados.
13. Nenhum gate de segurança, licença, privacidade ou qualidade de dados é dispensado para cumprir uma data.
14. Cada release tem rollback, suporte e monitorização proporcionais ao seu risco.

---

## 10. Condição final de lançamento

O TruckFood v1 só pode ser considerado pronto para lançamento quando:
- A fundação necessária está integrada e validada.
- O âmbito v1 está respeitado.
- A geografia e as fontes foram aprovadas.
- Os dados apresentados têm direitos de utilização confirmados e proveniência.
- A aplicação permite explorar sem conta e contribuir com conta.
- Pesquisa, mapa, detalhe, cache e estados offline funcionam com honestidade.
- O uso é claramente orientado a veículo parado.
- Administração e moderação funcionam.
- Privacidade, segurança, backups e recuperação foram testados.
- Beta Android demonstrou utilidade e não tem defeitos críticos abertos.
- Custos reais cabem no limite aprovado.
- O André autorizou contas, publicação e lançamento.

**Princípio de encerramento:** o objetivo não é maximizar funcionalidades nem volume de dados. É entregar uma ferramenta simples, útil e confiável para camionistas, sustentada por dados que conseguimos explicar, atualizar e legalmente utilizar.
