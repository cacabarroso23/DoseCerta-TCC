# Pacote adicional para a monografia: ajustes depois da qualificação

Texto de apoio para quem consolida a monografia do DoseCerta. Ele reúne o que entrou na apresentação da defesa final e ainda não está no pacote anterior (`DoseCerta_Compilado_Monografia`). Cada seção indica onde pode entrar no texto. A redação segue o guia do projeto: registro impessoal, sem datas de calendário no corpo, e separação entre o que foi planejado, implementado, testado em software e observado na bancada. Os marcadores `[PENDENTE]`, `[DADO]` e `[REF]` seguem a convenção do guia.

## A. Ajustes feitos a partir da banca de qualificação

**Onde entra:** capítulo 3 (metodologia), como subseção do processo incremental (3.3), ou no fim da introdução, como "Organização do trabalho".

Na banca de qualificação, os avaliadores fizeram observações sobre a apresentação, a validação e algumas decisões técnicas. A Tabela A.1 relaciona cada observação ao tratamento que recebeu no trabalho.

Tabela A.1 — Observações da banca de qualificação e tratamento dado.


| Observação                                                                 | Tratamento no trabalho                                                                | Onde está                  |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | -------------------------- |
| Apresentação com muito texto e sem referências                             | Dados de contexto com fonte; figuras do protótipo, do CAD e do aplicativo             | Introdução; capítulo 4     |
| Auditar a segurança                                                        | Segurança do paciente (dispensação) e da informação (acesso); mapa de riscos          | Seção D deste pacote; 2.15 |
| Estruturar melhor o texto                                                  | Ordem do sistema completo para os subsistemas                                         | Capítulos 3 e 4            |
| Definir como validar, sobretudo a integração                               | Validação em três camadas: testes automatizados, bancada integrada e ambientes de uso | Seção F; 3.12 e 3.13       |
| Testes de caixa branca e de caixa preta, com métricas                      | Contagem de testes por suíte; ensaios de bancada; métricas medidas e pendentes        | Seção F; 4.13 e 4.14       |
| Evitar termos fortes como "ingerir" e "inconclusivo"                       | Terminologia revisada                                                                 | Seção G                    |
| Apresentar o produto no começo                                             | Visão geral do produto antes do detalhamento                                          | 4\.1                       |
| Diferenciar diagrama de sequência e de arquitetura; fluxograma de operação | Três diagramas separados                                                              | Seção H (figuras)          |
| Autenticação do usuário                                                    | Login com JWT, credencial própria do aparelho, canal BLE com autenticação mútua       | Seção D; 2.15 e 4.11       |
| Incluir uma porta de console para o operador                               | Porta de serviço na central e atualização das ESP32 pelo barramento                   | Seção C; 4.6               |
| Considerar porta serial no lugar do I²C                                    | Alternativa avaliada; o I²C foi mantido                                               | Seção B; 3.6               |


## B. Meio de comunicação entre os módulos: I²C ou porta serial

**Onde entra:** como nova linha na Tabela 3.6 (decisões de arquitetura) e como subseção "Alternativa avaliada: porta serial" no fim de 2.5 ou em 3.6.

### B.1 A alternativa sugerida

Durante a qualificação, foi sugerido o uso de uma porta serial assíncrona (UART) para a comunicação entre o módulo principal, os intermediários e os submódulos. A alternativa foi avaliada e o I²C foi mantido, pelos motivos da Tabela B.1.

Tabela B.1 — Comparação entre a porta serial e o I²C no contexto do DoseCerta.


| Critério                   | Porta serial (UART)                                                                                                                                            | I²C (adotado)                                                                                                              |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Topologia                  | Ponto a ponto: um par de linhas (TX e RX) para cada ligação                                                                                                    | Barramento: todos os dispositivos nas mesmas duas linhas (SDA e SCL)                                                       |
| Portas no módulo principal | A Raspberry Pi Zero 2 W tem duas UARTs. A PL011 fica ligada ao Bluetooth por padrão, e só a mini UART fica nos pinos GPIO 14 e 15 (RASPBERRY PI LTD, \[s.d.\]) | Um único barramento atende todos os módulos                                                                                |
| Encaixes                   | Cada posição precisaria de linhas próprias ou de um multiplexador                                                                                              | Encaixes idênticos, com os mesmos quatro contatos pogo: +5 V, GND, SDA e SCL                                               |
| Endereçamento              | Inexistente na UART; exigiria um protocolo próprio ou um barramento como o RS-485, com transceptores                                                           | Endereço de 7 bits no início de cada transação (NXP SEMICONDUCTORS, 2021)                                                  |
| Experiência da equipe      | Sem uso anterior no projeto                                                                                                                                    | Já dominado pela equipe; usado com sucesso em comando, leitura do sensor e atualização de firmware                         |
| Limitação principal        | —                                                                                                                                                              | Uma transação por vez; curta distância; capacitância máxima de 400 pF nos modos padrão e rápido (NXP SEMICONDUCTORS, 2021) |


O Bluetooth da Raspberry é usado no cadastro do aparelho (provisionamento BLE), por isso a UART PL011 não estaria livre sem abrir mão dele. Um barramento serial multiponto, como o RS-485, resolveria a topologia, mas acrescentaria um transceptor por módulo e um protocolo de endereçamento a ser escrito pela equipe. Já o CAN, que aparece num documento antigo de arquitetura, exigiria controladores e transceptores dedicados. O I²C atende ao número de módulos previsto no protótipo com dois fios de sinal e sem componentes extras, o que reduz custo, contatos e pontos de falha no encaixe.

### B.2 Como a limitação de uma transação por vez foi contornada

No I²C, só o mestre inicia transações, e o escravo não consegue avisar quando termina uma tarefa (seção 2.5.3). O protocolo DC1 foi desenhado para que essa limitação não prenda o barramento durante um giro:

1. a Raspberry Pi, único mestre, escreve um único quadro de 32 bytes com o comando, um número de comando único e CRC-8. A 100 kHz, essa escrita ocupa o barramento por cerca de 3 ms (valor teórico) \[DADO: medir com analisador lógico\];
2. a ESP32 do submódulo executa o giro sozinha: gera os passos do motor, lê o sensor óptico e para no bolso;
3. a Raspberry lê o estado a cada 20 ms, sem manter a trava do barramento, até receber a conclusão (DONE) ou um estado de falha;
4. entre essas leituras, o barramento fica livre para outros dispositivos.

Esse padrão de "escrever e consultar" não equivale a uma notificação assíncrona (como um webhook), porque quem consulta é sempre o mestre. A diferença prática é que o barramento não fica ocupado durante os segundos do giro. (Fonte do projeto: `03_Codigo/Correcao_varredura/trabalho/services/device/runtime/src/dosecerta_control/controller.py`; `03_Codigo/servidor_2026-11-02/services/device/firmware/DoseCertaSubmodule/DoseCertaSubmodule.ino`)

O intermediário não repassa comandos ao submódulo. Ele é um escravo independente no mesmo barramento, responsável pelas luzes que indicam cada encaixe; o motor e o sensor de cada submódulo são controlados pela ESP32 do próprio submódulo.

### B.3 Um giro por vez: decisão de segurança

O runtime recusa um novo giro enquanto outro estiver pendente no barramento, e só uma sessão de dispensação fica ativa por vez. Na versão atual, o runtime e a API estão configurados para um submódulo (SUB-01, endereço 0x30). A limitação é deliberada:

* **energia:** motores girando ao mesmo tempo somariam correntes de pico, e já foi observada uma queda de tensão (brownout) no submódulo com um único motor (seção 4.14);
* **rastreabilidade:** cada evento de dose fica associado a um único giro, a uma leitura do sensor e a uma confirmação humana.

Liberar giros simultâneos em submódulos diferentes é uma mudança de política do runtime, não do barramento. Ela fica como trabalho futuro, depois da medição de energia no submódulo. \[PENDENTE: medir o 5 V no submódulo durante o giro e instalar os capacitores de 470 µF + 100 nF previstos\]

## C. Porta de serviço e manutenção sem abrir os módulos

**Onde entra:** nova subseção em 4.6 ("Acesso de manutenção") ou em 4.12.

A banca sugeriu uma porta de console para o operador, que permita intervenções rápidas. O projeto trata o acesso de manutenção em três níveis.

1. **Porta física no módulo principal.** Um cabo de serviço ligado diretamente à Raspberry Pi Zero 2 W dá acesso local ao console, sem depender de rede. \[PENDENTE: descrever a porta efetivamente montada (tipo de conector, se USB ou UART, e posição na carcaça) depois da montagem\]
2. **Acesso remoto autenticado.** A Raspberry mantém um túnel SSH reverso até o servidor do projeto, com autenticação por chave. (Fonte do projeto: `03_Codigo/servidor_2026-11-02/infra/raspberry/dosecerta-vps-tunnel.service.example`)
3. **Módulos sem porta externa.** Os intermediários e os submódulos não precisam de conector de programação: o firmware das ESP32 é atualizado pelo próprio barramento I²C, com a ferramenta `dosecerta_ota` (seção 4.6). As ESP32 mantêm um console USB usado só na bancada, para movimentos de teste, configuração e reinício.

Resumo da atualização pelo I²C (detalhes na seção 4.6):

* a imagem é enviada em quadros de 32 bytes, com blocos de 23 bytes e janela de 4 blocos;
* um manifesto de 96 bytes vincula a imagem ao papel da placa, ao MAC, ao local e ao boot;
* a placa grava a imagem na partição inativa (esquema A/B) e confere o SHA-256;
* depois do reinício, a nova versão precisa se confirmar em 45 s; sem a confirmação, a placa volta sozinha à versão anterior.

Atualizações concluídas no hardware real: SUB 0.5.1, 0.6.0 e 0.6.1, e INT 0.3.1. A volta automática à versão anterior não foi provocada em ensaio \[PENDENTE: ensaio de reversão\]. A imagem das ESP32 é conferida por hash, mas os bytes de assinatura do manifesto ainda estão reservados e zerados; a assinatura criptográfica da imagem é trabalho futuro. As releases da Raspberry já são verificadas por assinatura (`ssh-keygen -Y verify`), com volta automática se a verificação de saúde falhar. (Fonte do projeto: `03_Codigo/servidor_2026-11-02/services/device/firmware/common/OtaCore.h`; `03_Codigo/Regras_dispositivo/trabalho/infra/raspberry/remote-update/runtime_update.py`)

## D. Segurança: auditoria e mapa de riscos

**Onde entra:** síntese em 2.15 (segurança) e no capítulo 5 (discussão); a Tabela D.3 pode ir para o capítulo 6, como trabalhos futuros.

### D.1 Segurança do paciente na dispensação

Tabela D.1 — Proteções contra dose dupla ou errada.


| Proteção                 | Como funciona                                                                                                                                                          | Estado                                   |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| Um giro por vez          | Trava por aparelho; nenhum giro começa com outro pendente                                                                                                              | Implementado e testado em software       |
| Saída sem resposta       | Enquanto a pessoa não responde quantos comprimidos saíram, nenhum giro é liberado; testes sem motor continuam disponíveis                                              | Implementado; usado na bancada           |
| Contagem humana          | A pergunta "Quantos saíram?" aceita 0 a 3 ou "Não vi"; só essa resposta baixa o estoque, e o sensor e a câmera não alteram o estoque                                   | Implementado                             |
| Comando com número único | O número é reservado antes da escrita; um quadro repetido devolve o mesmo resultado, um número antigo é recusado, e um comando com resultado incerto nunca é reenviado | Implementado e testado em software       |
| Queda no meio do giro    | O submódulo registra o giro como interrompido (INTERRUPTED), e a liberação exige revisão humana                                                                        | Implementado                             |
| Parar e comprimido preso | O botão Parar interrompe o giro; um comprimido retido gera até duas novas tentativas, conferidas pelo sensor                                                           | Implementado; Parar observado na bancada |
| Prazos                   | 30 s para o comando, 31 s de limite no firmware e 180 s por sessão de dispensação                                                                                      | Implementado                             |


O que ainda não é garantido: que caia exatamente um comprimido por bolso. A geometria do disco e o sensor reduzem esse risco, mas a taxa só será conhecida na campanha de dispensação (seção F). \[DADO: campanha de 1, 2 e 3 unidades\]

### D.2 Segurança da informação e autenticação

Tabela D.2 — Controles de acesso e de integridade.


| Controle                 | Como funciona                                                                                                                    | Estado                                                         |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| Login obrigatório        | A API exige JWT do Supabase, com verificação de audiência, emissor e validade; sem token, responde 401                           | Implementado; 401 observado no servidor                        |
| Credencial do aparelho   | Cada aparelho tem credencial própria, guardada no servidor só como hash; a Raspberry nunca acessa o banco diretamente            | Implementado                                                   |
| Wi-Fi pelo Bluetooth     | Canal cifrado com ECDH P-256, HKDF e AES-GCM; autenticação mútua por tíquete no modo de rede; confiança no primeiro uso          | Implementado e testado em software; sem teste com celular real |
| Atualização da Raspberry | Pacote verificado por assinatura antes da instalação                                                                             | Implementado e usado                                           |
| Atualização das ESP32    | Manifesto ligado ao MAC e SHA-256 da imagem                                                                                      | Implementado; sem assinatura criptográfica                     |
| Ambientes separados      | O ambiente de apresentação tem banco, login e API próprios; a demonstração pública usa dados fictícios e não controla o aparelho | Implementado                                                   |


### D.3 Mapa de riscos

Tabela D.3 — Riscos mapeados, mitigação atual e próximo passo.


| Risco                                     | Mitigação atual                                        | Próximo passo                                  |
| ----------------------------------------- | ------------------------------------------------------ | ---------------------------------------------- |
| Sair mais de um comprimido                | Bolso sob medida, sensor e contagem humana             | Campanha de 1 a 3 unidades; ajuste do disco    |
| Comprimido preso no disco                 | Até duas tentativas com conferência e aviso            | Medir por formato de comprimido                |
| Queda de tensão no submódulo              | Giro interrompido vira revisão humana                  | Capacitores de 470 µF + 100 nF; medição do 5 V |
| Umidade e luz no armazenamento            | Proposta de vedação, sílica e prazo de carga (seção E) | Ensaio de umidade com farmacêutico             |
| Erro da visão (iluminação, enquadramento) | Na dúvida, pede confirmação; não altera o estoque      | Campanha com precisão, recall e F1             |
| Falta de internet                         | Agenda local em SQLite e relógio RTC                   | Ensaio de partida sem rede                     |
| Firmware adulterado                       | Manifesto ligado ao MAC e SHA-256                      | Assinatura criptográfica da imagem             |
| Encaixe com o sistema ligado              | Quadro de tamanho fixo, CRC-8 e identificador de boot  | Medir SDA e SCL com osciloscópio na inserção   |


## E. Armazenamento do medicamento fora do blister

**Onde entra:** fundamentação em 2.1 (dispensação automatizada e polifarmácia), como subseção "Estabilidade do medicamento fora da embalagem original"; proposta em 3.4 (desenvolvimento mecânico) ou num apêndice; trabalho futuro no capítulo 6.

### E.1 O problema

No DoseCerta, os comprimidos são retirados do blister e colocados no silo do submódulo, onde ficam até serem liberados, um por vez. Durante esse período, o medicamento deixa a embalagem primária aprovada no registro. Essa foi a pergunta mais frequente dos visitantes numa feira de tecnologia em que o projeto foi apresentado: por quanto tempo o comprimido pode ficar fora da cartela sem perder qualidade?

### E.2 O que dizem as normas brasileiras

* **Estabilidade e prazo de validade.** A RDC nº 318/2019 da Anvisa estabelece os estudos de estabilidade de medicamentos. Para sólidos orais em temperatura ambiente, a condição de longa duração é 30 °C ± 2 °C e 75% ± 5% de umidade relativa, e a acelerada é 40 °C e 75% UR. O prazo de validade vale para o medicamento mantido nas condições de armazenamento e na embalagem estudadas (BRASIL, 2019). A OMS classifica o Brasil na zona climática IVb, de 30 °C e 75% UR (WORLD HEALTH ORGANIZATION, 2018). A ICH Q1A(R2) define as condições gerais, mas não traz a condição de 30 °C e 75% UR, que vem da OMS e da Anvisa (INTERNATIONAL CONFERENCE ON HARMONISATION, 2003).
* **Fracionamento.** A RDC nº 80/2006 permite o fracionamento em farmácias apenas "sem rompimento da embalagem primária", a partir de embalagens próprias para isso (BRASIL, 2006). Retirar o comprimido do blister, portanto, não é fracionamento regulado. \[PENDENTE: confirmar a vigência atual da RDC 80/2006\]
* **Unitarização em serviços de saúde.** O Anexo VI da RDC nº 67/2007 trata da unitarização de doses em farmácias hospitalares. Ele limita a validade a 25% do tempo remanescente quando a embalagem primária é rompida e não há recomendação do fabricante, e fixa em 60 dias o prazo máximo de estoque das doses unitarizadas. Também exige que a nova embalagem preserve as características do medicamento (BRASIL, 2007). É a referência brasileira mais próxima, embora se aplique a hospitais e não ao uso doméstico.
* **Farmácias.** A RDC nº 44/2009 proíbe armazenar na farmácia medicamentos com embalagem primária violada (BRASIL, 2009).
* **Orientação profissional.** O Conselho Federal de Farmácia orienta manter os medicamentos no organizador "pelo menor tempo possível", entre 15 °C e 30 °C, longe do sol, do banheiro e da cozinha. Também orienta não colocar líquidos nem refrigerados e consultar o farmacêutico. A orientação não fixa prazo numérico e não é norma (PALHANO et al., 2023).
* **Enquadramento do aparelho.** A RDC nº 751/2022 define dispositivo médico pela finalidade declarada pelo fabricante (BRASIL, 2022). Não foi encontrada manifestação da Anvisa sobre dispensadores automáticos domésticos. A lista oficial de produtos não regularizados como dispositivos médicos cita fracionadores e dosadores de medicamentos e dispensários eletrônicos hospitalares, mas não dispensadores domésticos (AGÊNCIA NACIONAL DE VIGILÂNCIA SANITÁRIA, 2024). Se o DoseCerta virar produto, o enquadramento exige consulta formal. \[PENDENTE: consulta à Anvisa, se houver continuidade\]

Não existe, na regulação brasileira consultada, um prazo para comprimidos fora do blister em organizadores ou dispensadores de uso doméstico.

### E.3 Referências internacionais de prática

Tabela E.1 — Prazos usados como referência fora do Brasil.


| Fonte                                     | Prazo                                                                                                                     | Observação                                                                                                   |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Specialist Pharmacy Service, NHS (2026)   | Até 5 semanas em organizador não hermético; até 8 semanas se selado                                                       | Ferramenta que classifica cada medicamento como compatível, usar com cautela, incompatível ou sem informação |
| Royal Pharmaceutical Society (2013)       | No máximo 8 semanas em organizador selado; 7 dias nos não selados, pela prática                                           | A própria RPS diz que as 8 semanas são uma decisão prática, "sem base científica"                            |
| USP `<681>`                               | Kit por paciente com dois ou mais sólidos orais: no máximo 60 dias, e cada compartimento com barreira de umidade classe B | Analogia mais próxima de um organizador                                                                      |
| USP `<1178>` e FDA (2020)                 | Reembalagem em dose unitária: o menor entre 6 meses, a validade original e 25% do prazo restante                          | Exige recipiente de classe A ou B na USP `<671>`                                                             |
| Austrália (PSA, via HAYWOOD et al., 2011) | Organizadores com suprimento de 4 semanas                                                                                 | Remover do blister imediatamente antes de embalar e selar logo depois                                        |
| OMS (2018)                                | 30 dias de uso, em geral, para frascos multidose depois de abertos                                                        | Ordem de grandeza; não trata de organizador                                                                  |


### E.4 O que os estudos mostram

* Num levantamento com 392 produtos de 50 fabricantes, nenhum tinha teste de estabilidade feito dentro de um organizador. O registro cobre só a embalagem original, e os organizadores não são herméticos (CHURCH; SMITH, 2006).
* Em geral, o teor químico se mantém, mas a umidade altera propriedades físicas como dureza, desintegração e dissolução:
  
  * o valproato de sódio ganhou 12% de massa e passou a reprovar na dissolução em condição acelerada (LLEWELYN; MANGAN; GLASS, 2010);
  * o revestimento gastrorresistente do valproato foi comprometido em 8 dias (REDMAYNE et al., 2015);
  * a clozapina falhou na desintegração (PERKS et al., 2012);
  * o metoprolol perdeu dureza mesmo num blister unitário de classe A (YANG et al., 2010).
* Um estudo testou dois organizadores comerciais, um deles um dispensador automático circular de 28 compartimentos, análogo ao DoseCerta. Em 8 semanas a 20 °C e 40% UR, a aspirina absorveu água, a desintegração do atenolol ficou mais rápida e o lansoprazol mudou o perfil de liberação. Os resultados continuaram dentro da farmacopeia britânica, mas com mudanças mensuráveis (RAIMI-ABRAHAM et al., 2017). A condição brasileira, de 30 °C e 75% UR, é mais severa.
* Uma revisão sistemática com 29 estudos aponta falta de dados (LIM et al., 2022). Um estudo de 2026 recomenda remodelar os dispositivos para proteger melhor os medicamentos do ambiente (BARKER; TAYLOR; GLASS, 2026). Essa recomendação justifica tratar a vedação como requisito de projeto do DoseCerta.
* Ensaios de permeação mostram que embalagens comuns de reembalagem não são boas barreiras à umidade (REAMER et al., 1977).
* No Brasil, um trabalho de conclusão de curso em Farmácia avaliou, por cromatografia (CLAE), comprimidos guardados num porta-comprimidos semanal comum. Foram testados losartana 50 mg, metformina 500 mg e sinvastatina 20 mg, os mesmos fármacos do cenário de demonstração do DoseCerta. Em 7 dias, nenhum dos três teve variação significativa. A sinvastatina ficou estável por 28 dias, mas a losartana e a metformina caíram abaixo do limite farmacopeico depois de 7 dias (SILVA, 2025). O estudo não passou por revisão por pares e usou um lote de cada produto; serve como indicação, não como prova.

### E.5 Medicamentos que não devem sair do blister

As fontes coincidem em excluir:

* efervescentes, dispersíveis e solúveis;
* bucais e sublinguais, por exemplo a nitroglicerina, que deve ficar no frasco de vidro original (PFIZER, 2017) e é absorvida por polímeros (PIKAL; BIBLER; RUTHERFORD, 1977);
* os significativamente higroscópicos, por exemplo o valproato de sódio e a dabigatrana (MEDSAFE, 2014);
* os sensíveis à luz sem proteção, por exemplo a nifedipina;
* os que precisam de refrigeração;
* os de manuseio perigoso, como os citotóxicos.

Também ficam de fora os de uso "se necessário" e os de dose ajustada por exame, como a varfarina (ROYAL PHARMACEUTICAL SOCIETY, 2013; CHURCH; SMITH, 2006).

### E.6 Proposta de metodologia para o submódulo

Tabela E.2 — O que o protótipo já tem e o que falta para o armazenamento.


| Item                                                       | Estado no protótipo                                             |
| ---------------------------------------------------------- | --------------------------------------------------------------- |
| Um medicamento por silo                                    | Implementado (arquitetura modular)                              |
| Silo com tampa, dentro da carcaça fechada (sem luz direta) | Implementado, em PLA branco                                     |
| Disco sob medida: o comprimido não é tocado ao dispensar   | Implementado                                                    |
| Carga direta do blister para o silo                        | Possível pelo desenho; falta descrever o procedimento no manual |
| Estoque por posição no aplicativo                          | Implementado                                                    |
| Junta de EVA na tampa e no encaixe                         | Não implementado                                                |
| Cartucho de sílica com indicador                           | Não implementado                                                |
| Silo em PETG ou PP                                         | Não implementado (hoje PLA)                                     |
| Prazo de carga e aviso no app; lista de não elegíveis      | Não implementado                                                |
| Ensaio de umidade e estudo com farmacêutico                | Não realizado                                                   |


Prazo de carga por configuração, com as referências da seção E.3:

* **hoje**, com o silo fechado e sem vedação: 7 dias;
* **meta**, com EVA e sílica, se o silo passar no ensaio de classe B: 28 dias;
* **teto**: 8 semanas, só com vedação comprovada e estudo de estabilidade.

A proposta abaixo é de projeto e não foi implementada nem ensaiada. Ela não amplia a validade do medicamento; o objetivo é aproximar o submódulo das condições de referência e controlar o tempo de permanência.

São exigência de norma, por analogia com a reembalagem, a barreira à umidade e à luz pelo menos igual à da embalagem original e o prazo limitado (U.S. FOOD AND DRUG ADMINISTRATION, 2020; USP `<1178>`; BRASIL, 2007). Os demais itens vêm de entidades profissionais e da literatura, porque não há norma brasileira para uso doméstico.

1. **Carga sem toque.** O alvéolo é destacado diretamente sobre o funil do silo, só no momento de abastecer, e a tampa é fechada em seguida. Não há contato com a mão, e o blister não é recortado. A carga é de um medicamento por vez, com o silo limpo e seco, como na prática australiana (HAYWOOD et al., 2011) e na RDC 67/2007 (BRASIL, 2007).
2. **Um medicamento por silo.** É o que o projeto já faz. Assim, formas diferentes não se misturam no mesmo compartimento, o que a literatura aponta como causa de alteração (DONYAI, 2010; ROYAL PHARMACEUTICAL SOCIETY, 2013).
3. **Vedação e material.** Juntas de EVA na tampa e no encaixe do silo reduzem a troca de ar úmido. Silo e tampa em PETG ou PP, porque o PLA é mais permeável ao vapor d'água que o PET (AURAS; HARTE; SELKE, 2004). Não foi encontrado dado publicado sobre a permeação de peças impressas em 3D com juntas de EVA: é uma hipótese a medir.
4. **Sílica com indicador.** Um cartucho trocável de sílica gel, com indicador de cor e de preferência sem cobalto, fica no submódulo sem tocar os comprimidos. Ele é trocado a cada recarga. A massa de sílica deve ser dimensionada pelo balanço de umidade: massa ≥ (taxa de entrada de umidade medida × dias de carga × fator de segurança) ÷ capacidade de adsorção na umidade-alvo (WATERMAN; MACDONALD, 2010). A sílica não torna elegível um medicamento da seção E.5.
5. **Material opaco.** Silo e tampa opacos, sem visor transparente, por causa dos medicamentos sensíveis à luz. A proteção pode ser conferida com a exposição de fotoestabilidade da RDC 318/2019: 1,2 milhão de lux·h e 200 W·h/m² de ultravioleta próximo (BRASIL, 2019).
6. **Prazo de carga controlado pelo app, em duas etapas.**
   
   * Até 7 dias por carga enquanto a vedação do silo não for medida, conforme a prática para organizadores não selados (ROYAL PHARMACEUTICAL SOCIETY, 2013) e o resultado com losartana e metformina (SILVA, 2025).
   * Até 28 dias depois que o ensaio da seção E.7 demonstrar barreira pelo menos de classe B, com sílica e indicador. O valor fica abaixo das 5 semanas do NHS para organizador não hermético e coincide com a prática australiana de 4 semanas.
   * Em qualquer caso, o prazo é limitado pela validade do fabricante, por 25% do prazo restante e por 8 semanas (BRASIL, 2007; USP `<1178>`). Acima de 28 dias, só com estudo de estabilidade a 30 °C e 75% UR.
   * O app registra nome, concentração, lote, validade e data de cada carga, calcula o prazo e avisa antes do vencimento.
7. **Lista de não elegíveis.** O cadastro do medicamento bloqueia as categorias da seção E.5. Os fotossensíveis, os de liberação modificada ou gastrorresistentes e as cápsulas passam a exigir o aval do farmacêutico.
8. **Local de uso.** O manual orienta deixar o aparelho entre 15 °C e 30 °C, fora do banheiro, da cozinha e do carro (PALHANO et al., 2023). Como sugestão de engenharia, sem respaldo de norma, um sensor de temperatura e umidade no barramento I²C da central permitiria registrar as condições reais de cada carga.

### E.7 Como validar (trabalho futuro)

* **Estanqueidade do submódulo.** Ensaio de permeação adaptado da USP `<671>`:
  
  * pastilhas dessecantes indicadoras de cerca de 400 mg no silo vedado;
  * câmara a 75% UR, com solução saturada de cloreto de sódio, a 23 °C e a 30 °C;
  * pelo menos 10 unidades e 10 controles;
  * ganho de massa medido em balança analítica, em mg/dia.
  
  Comparar o silo com e sem EVA e sílica, o blister original e um porta-comprimidos comercial. Na edição de 2012 da USP, a classe A admite até 0,5 mg/dia e a classe B até 5 mg/dia. \[DADO: ensaio pendente\]
* **Umidade em uso real.** Registrar a umidade dentro do silo durante 28 dias numa casa. \[DADO: ensaio pendente\]
* **Estabilidade com farmacêutico e laboratório.**
  
  * Três fármacos-modelo: um sensível à umidade, um à luz e um robusto.
  * Condições: ambiente, 30 °C e 75% UR, e 40 °C e 75% UR.
  * Tempos: 0, 7, 14, 28 e 42 dias.
  * Ensaios: massa, dureza, desintegração, dissolução e teor por CLAE, com controle no blister original.
  
  \[PENDENTE: parceria com farmácia ou laboratório\]
* **Fotoestabilidade do silo**, com a exposição da RDC 318/2019.
* **Regulação.** Consulta formal à Anvisa sobre o enquadramento do aparelho, se houver continuidade como produto.

### E.8 Referências da seção E

As referências completas estão em `04_Referencias_armazenamento.md` (formato próximo da ABNT, com URL). A pesquisa detalhada, com o que foi confirmado em cada fonte e o que não foi, está em `05_Pesquisa_armazenamento_completa.md`.

## F. Plano de validação e testes

**Onde entra:** complementa 3.12 (estratégia de testes), 3.13 (plano de validação física) e 4.13 (resultados dos testes).

### F.1 Três camadas

1. **Caixa branca (testes automatizados).** São testes unitários e de integração que conhecem a estrutura interna do código e usam dublês no lugar do hardware. Rodam antes de cada release, e o critério de aceite é não haver regressão em relação à linha de base. Na rodada mais recente, as suítes somaram 1.611 testes, conforme a Tabela F.1.
2. **Caixa preta (bancada integrada).** O desenvolvimento foi dividido em frentes. Depois, o sistema completo (central, intermediário e submódulo) passou por um período de testes integrados na bancada, observando só as entradas e as saídas: partida e parada, conexão e encaixe, calibração e localização do disco, dispensação, botão Parar, reconexão do submódulo e atualização de firmware. \[PENDENTE: confirmar com a equipe a duração do período integrado; na apresentação foram citadas duas semanas\]
3. **Ambientes de uso.** O mesmo aplicativo é compilado em três perfis a partir do mesmo código:
   
   * **Oficial:** todas as travas de segurança;
   * **Simulado:** usado na banca e em feiras, ligado ao protótipo, sem as paradas de validação que travavam a demonstração; mantém um giro por vez, o botão Parar e os limites de giro;
   * **Demonstração:** pública, pelo QR, com o aparelho simulado no navegador.
   
   A separação existe porque as travas que protegem o paciente no uso real (seção D.1) impediam a demonstração contínua em eventos.

Tabela F.1 — Testes automatizados na rodada mais recente.


| Suíte                      | Testes                                | Observação                                       |
| -------------------------- | ------------------------------------- | ------------------------------------------------ |
| Runtime da Raspberry       | 803                                   | 1 erro antigo de importação do código CAN legado |
| API                        | 288                                   | 2 erros antigos de ambiente                      |
| Provisionamento            | 227                                   | todos aprovados                                  |
| Aplicativo                 | 293                                   | 14 falhas antigas conhecidas, sem regressão      |
| **Total**                  | **1\.611**                            | &nbsp;                                           |
| Firmware (rodada anterior) | 20 cenários de OTA e 72 testes em C++ | sem rodada recente                               |


(Fonte do projeto: `04_Evidencias/Entrega_ambientes_20261114/testes`; `04_Evidencias/Entrega_setor_teste_20261107/LEIA-ME.md`)

### F.2 Métricas

Tabela F.2 — Métricas do plano de validação.


| Métrica                            | Método                                                                        | Estado                             |
| ---------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------- |
| Testes automatizados sem regressão | Todas as suítes, por release                                                  | Medido: 1.611 testes               |
| Paradas corretas no furo           | Ciclo com 5 posições, confirmação do operador                                 | Medido: 5 de 5                     |
| Parada dirigida (Parar)            | Comando durante o giro                                                        | Observado: interrompeu na fase 281 |
| Atualizações pelo I²C              | Versões aplicadas no hardware                                                 | Medido: 4 concluídas               |
| Exatidão da dispensação            | Pedidos de 1, 2 e 3 unidades × comprimidos que saíram, por tipo de comprimido | \[DADO: campanha pendente\]        |
| Desempenho da visão                | Precisão, recall e F1 em gravações rotuladas (o script de avaliação existe)   | \[DADO: campanha pendente\]        |
| Operação sem internet              | Partida sem rede, agenda pelo RTC                                             | \[DADO: ensaio pendente\]          |
| Estanqueidade do submódulo         | Ganho de massa de pastilhas dessecantes a 75% UR (seção E)                    | \[DADO: ensaio pendente\]          |


### F.3 Campanha de caixa preta (planejada)

As observações de bancada da Tabela F.2 são amostras pequenas. Para obter as métricas pendentes, foi planejada uma campanha autônoma no ambiente Simulado. Um executor envia os comandos pela API, como um usuário, e lê a telemetria da central só por leitura. A campanha tem sete blocos:

* **A.** Posicionamento com o disco vazio.
* **B.** Dispensação carregada, com pedidos de 1, 2 e 3 unidades.
* **C.** Comunicação e energia: erros de I²C, reinícios, subtensão e temperatura.
* **D.** Botão Parar, queda de rede e comando expirado.
* **E.** Atualizações de firmware e uma volta automática provocada.
* **F.** Visão, com 60 gravações rotuladas.
* **G.** Ponta a ponta, do app ao aviso.

São de 14 a 20 h de testes, com cerca de 1 h 30 de intervenção humana, para recarregar o silo, contar o copinho e gravar a visão. O executor para sozinho diante de reinício de placa, falhas seguidas, execução incerta, disco obstruído, subtensão ou temperatura alta. Ele gera um relatório com os eventos brutos, as métricas, os gráficos e as paradas. As metas propostas e o detalhamento estão em `06_Plano_campanha_caixa_preta.md`. \[DADO: resultados da campanha\]

## G. Terminologia

**Onde entra:** em todo o texto, sobretudo nas seções de visão computacional, requisitos e conclusão.

A banca pediu para evitar termos fortes que sugerem uma certeza que o sistema não tem. A recomendação:


| Evitar                         | Usar                                    |
| ------------------------------ | --------------------------------------- |
| verificar/confirmar a ingestão | acompanhar a tomada; observar a tomada  |
| ingeriu / não ingeriu          | tomada observada / tomada não observada |
| inconclusivo                   | requer confirmação (de quem cuida)      |
| ingestão (como evento)         | tomada do medicamento                   |


Onde o texto diferencia os eventos ("captura no disco, saída do comprimido, confirmação humana e tomada são eventos diferentes"), basta trocar "ingestão" por "tomada". O arquivo `03_Ocorrencias_terminologia.md` lista cada ocorrência nas seções do rascunho.

## H. Figuras prontas

A pasta `02_Figuras` traz, em alta resolução, os diagramas da versão 2 da apresentação:

* `fig_fluxograma_operacao.png`: fluxograma de operação, com a configuração e o ciclo de cada dose;
* `fig_arquitetura.png`: arquitetura em camadas (pessoas, servidor, módulo principal e módulos);
* `fig_sequencia_dose.png`: diagrama de sequência de uma dose;
* `fig_i2c_e_porta_servico.png`: decisão sobre a porta serial e a porta de console;
* `fig_i2c_x_serial.png`: comparação completa entre I²C e UART;
* `fig_seguranca.png` e `fig_riscos.png`: segurança e mapa de riscos;
* `fig_armazenamento.png`: prazos de armazenamento e o que já existe;
* `fig_validacao_medida.png` e `fig_campanha.png`: o que já foi medido e a campanha planejada.

Elas são imagens dos slides. Para a monografia, convém usá-las como base e redesenhar no padrão das demais figuras, se for preciso.

## I. Atualizações das outras frentes (conferir com os responsáveis)

Para a apresentação, o código das frentes de aplicativo, agente e visão foi conferido sem alterações. Elas não são frentes do Rafael, então estes fatos devem ser confirmados com quem as desenvolveu antes de entrar no texto:

* **Leitura da receita pelo assistente.** No app oficial, desde a versão publicada em 18/11, o chat do assistente aceita foto ou PDF da receita, com até 4 páginas e 6 MB. O app converte tudo em imagem. O modelo do agente lê e lista remédio, dose, horário e duração. Nada é guardado no servidor, e o pedido padrão diz "não altere nada no sistema sem eu confirmar". O ambiente Simulado, de 14/11, ainda não tem essa função. O agente não grava dados: o cadastro continua sendo feito no app. (Fonte: código do servidor, `services/api/app/voicelive/attachments.py`.)
* **Agente e MCP.** A primeira versão usava Copilot Studio e um servidor MCP (FastMCP) na VPS. O servidor MCP foi desligado na migração para o Azure AI Foundry com o Azure Voice Live. A conversa passa por um relay WebSocket dentro da API, autenticado com o login do usuário.
  
  * Ficaram na API 24 operações em `/v1/ops`, cada chamada registrada com o nome da ferramenta e o ator.
  * Ficou também um catálogo de 28 contratos de ferramenta.
  * Religar ferramentas ao agente é trabalho futuro.
  * Desempenho medido no chat: a resposta completa caiu de 94,47 s para 10,97 s (8,6 vezes mais rápida), e a primeira letra, de 5,67 s para 2,69 s.
* **Visão computacional.** MediaPipe, com 21 pontos por mão. O rosto é detectado pelo BlazeFace, de 6 pontos, na central. A decisão usa 16 medidas numa regressão logística com pesos definidos pela equipe, e os limiares são 0,90 para "tomada observada" e 0,15 para "não observada". A imagem tem 320 × 240 a 5 quadros por segundo, com cerca de 1,3 quadro processado por segundo na central, numa janela de 30 s. Só o resultado e a confiança vão para a API; a gravação de evidência fica desligada por padrão. São 66 testes automatizados. O script de avaliação (precisão, recall e varredura de limiar) existe, sem campanha registrada.
* **Aplicativo.** Quatro áreas (Painel, Rotinas, Notas e Manual), três visões da mesma conta (cuidador, familiar e paciente) e um manual 3D com 16 passos. O app consulta a API a cada 30 s, ou a cada 5 s com a janela do aparelho aberta. São 293 testes automatizados. Também é publicado em três ambientes: oficial, simulado e demonstração.

