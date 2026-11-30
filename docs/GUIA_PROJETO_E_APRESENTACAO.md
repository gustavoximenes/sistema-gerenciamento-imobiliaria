# Guia do projeto — Sistema de Gerenciamento de Imobiliária

**Aluno:** Gustavo de Matos Ximenes  
**Tema sugerido para aprovação:** Sistema web de gerenciamento de imobiliária com cadastro de imóveis, clientes, proprietários e corretores, solicitação de visitas, autenticação, controle de permissões e relatórios gerenciais.

## 1. Veredito da auditoria

O projeto atende aos requisitos descritos na atividade:

| Critério | Evidência no projeto | Situação |
|---|---|---|
| Complexidade do tema | Clientes, proprietários, corretores, imóveis, horários, visitas, autenticação, favoritos, histórico, leads e relatórios | Atendido |
| Diagrama de Classes UML | `docs/classes.puml` e `docs/classes.svg`, com DTOs, BO, DAO, autenticação, aplicação Java e SPA | Atendido |
| Diagrama Entidade-Relacionamento | `docs/der.puml` e `docs/der.svg`, com tabelas, chaves, relacionamentos e entidades de autenticação | Atendido |
| Persistência BO, DAO e DTO | `ImobiliariaBO.java`, `ImobiliariaDAO.java` e `DTO.java` | Atendido |
| Dados gerados | Ranking, baixa procura, ticket médio, produtividade, bairros, status e picos de dia/horário | Atendido |
| Banco populado | `db/supabase.sql` possui carga inicial; o projeto Supabase utilizado contém imóveis, clientes, corretores, proprietários, horários e visitas históricas | Atendido |
| Aplicação publicada | GitHub Pages e repositório GitHub públicos | Atendido |

Há duas formas de executar a solução: a aplicação Java local, que evidencia a arquitetura da disciplina, e o portal estático publicado, que facilita a demonstração pelo navegador.

## 2. Links de entrega

- **Repositório:** <https://github.com/gustavoximenes/sistema-gerenciamento-imobiliaria>
- **Aplicação publicada:** <https://gustavoximenes.github.io/sistema-gerenciamento-imobiliaria/>
- **Portal administrativo:** depois do login, acesse `#/gestao`.
- **Ranking administrativo:** depois do login, acesse `#/ranking` ou clique em **Ranking** no menu superior.
- **Diagrama de classes:** [`classes.svg`](classes.svg)
- **Diagrama ER:** [`der.svg`](der.svg)

Conta demonstrativa criada para o exercício: `admin@gmail.com` / `admin`. Como é uma conta acadêmica, utilize somente dados fictícios.

## 3. Problema que o sistema resolve

Uma imobiliária precisa controlar muitas informações relacionadas: imóveis disponíveis, proprietários, clientes, corretores, horários e visitas. Quando esses dados ficam espalhados em planilhas ou mensagens, surgem problemas:

- dificuldade para saber quais imóveis estão disponíveis, reservados ou vendidos;
- conflito de horários e falta de histórico das visitas;
- pouca visibilidade sobre a produtividade dos corretores;
- dificuldade para identificar imóveis sem procura;
- ausência de uma visão do ticket médio e dos bairros mais procurados;
- falta de rastreabilidade do que cada cliente consultou;
- necessidade de controlar o que um cliente, corretor ou administrador pode fazer.

O sistema centraliza esses dados, aplica regras de negócio e transforma as visitas registradas em indicadores para apoiar a decisão da equipe.

## 4. Funcionalidades implementadas

### Portal público

- Homepage com imóveis em destaque.
- Catálogo com filtros por texto, bairro, cidade, tipo, quartos, preço e status.
- Página detalhada do imóvel.
- Cadastro e login via Supabase Auth.
- Perfil com edição de nome e telefone.
- Histórico dos últimos imóveis consultados.
- Favoritos sincronizados por usuário.
- Solicitação simbólica de visita, registrada como pendente.
- Formulário de contato salvo como lead no banco.
- Simulador educacional de parcela.
- Layout responsivo para desktop e mobile.

### Área administrativa

- Resumo com métricas gerais.
- CRUD de imóveis: cadastrar, consultar, editar e excluir.
- Bloqueio de exclusão quando há registros vinculados, preservando os relatórios.
- Alteração do status dos imóveis.
- Atualização do status das visitas.
- Visualização de contatos recebidos.
- Consulta de contas e redefinição administrativa de senha.
- Página própria de ranking com pódio e tabela completa.

## 5. Tecnologias usadas

### Java 17+

É a implementação exigida pela disciplina. O servidor local usa `com.sun.net.httpserver.HttpServer`, sem framework externo, para receber requisições HTTP, controlar cookies e renderizar HTML.

### HTML e CSS

O Java gera as páginas da versão local por meio de `View.java`. A versão pública possui HTML estático em `web-publico/dist/index.html`, estilos em `styles.css` e ajustes móveis em `responsive.css`.

### JavaScript modular

`web-publico/dist/app.js` implementa a SPA publicada: navegação por hash, filtros, autenticação, favoritos, visitas, perfil, CRUD administrativo e ranking.

### Supabase

O Supabase fornece:

- Supabase Auth para cadastro, login, sessão e logout;
- PostgreSQL para persistência;
- REST Data API usada pelo DAO Java e pelo `supabase-js` no portal;
- funções RPC para equipe, horários, usuários e alteração de senha;
- Row Level Security (RLS) para restringir operações por usuário e equipe;
- views para relatórios.

O navegador utiliza apenas a chave publicável do projeto. A chave `service_role` não está no código público.

### GitHub Pages e GitHub Actions

O workflow `.github/workflows/pages.yml` publica automaticamente `web-publico/dist` a cada `git push` na branch `main`. Assim, o professor pode abrir o projeto sem instalar Java.

### Gson

`gson-2.13.2.jar` é baixado pelos scripts de execução e usado para converter JSON nas chamadas REST do Supabase.

## 6. Arquitetura BO, DAO e DTO

O fluxo principal da versão Java é:

```text
Requisição HTTP
      ↓
App.java — rota, sessão, CSRF e autorização
      ↓
ImobiliariaBO.java — validação e regra de negócio
      ↓
ImobiliariaDAO.java — REST do Supabase
      ↓
PostgreSQL/RLS
      ↑
DTO.java — objetos transportados entre as camadas
      ↑
View.java — HTML de resposta
```

### BO — Business Object

`ImobiliariaBO` concentra as regras que não devem ficar na tela nem na camada de transporte. Exemplos:

- valida nome, e-mail, IDs, preço, área e quantidades;
- exige que horários sejam futuros e em hora cheia;
- limita visitas a até um ano no futuro;
- impede alteração indevida de status de visita;
- controla regras de status de imóveis;
- valida a senha administrativa com pelo menos oito caracteres;
- monta objetos `DTO.Imovel` antes de enviá-los para o DAO.

### DAO — Data Access Object

`ImobiliariaDAO` é a única camada Java responsável por falar com a API REST do Supabase. Ele:

- monta URLs e filtros PostgREST;
- envia `apikey` e, quando necessário, o token Bearer da sessão;
- converte JSON em records Java;
- executa inserts, patches, deletes e consultas;
- consulta views de relatórios;
- registra histórico, favoritos, visitas e alterações de perfil.

### DTO — Data Transfer Object

`DTO.java` usa records Java para representar os dados entre as camadas:

- `Cliente`;
- `Corretor`;
- `Proprietario`;
- `Imovel`;
- `Horario`;
- `Visita`;
- `Historico`;
- `Relatorios`;
- `Identidade`.

Também existem os enums `StatusImovel` e `StatusVisita`, evitando strings livres no núcleo Java.

## 7. Banco de dados e carga inicial

O arquivo `db/supabase.sql` é o script de preparação do banco. Ele cria:

- `cliente`;
- `equipe`;
- `corretor`;
- `proprietario`;
- `imovel`;
- `horario`;
- `visita`;
- `historico_navegacao`;
- `favorito`;
- `contato_lead`.

A carga inicial inclui:

- 3 proprietários fictícios;
- 3 corretores fictícios;
- 7 imóveis de exemplo;
- 5 clientes fictícios;
- horários gerados para os corretores;
- visitas históricas realizadas e canceladas para gerar relatórios.

O script é idempotente nos cadastros iniciais: usa verificações para não duplicar o conjunto principal quando executado novamente. A parte de horários históricos usa `on conflict do nothing`.

## 8. Segurança e permissões

Todas as tabelas do schema público têm RLS habilitado. Exemplos de regras:

- qualquer visitante pode consultar imóveis do catálogo;
- um cliente só lê e altera o próprio perfil;
- histórico e favoritos pertencem ao usuário autenticado;
- cliente pode registrar a própria visita pendente;
- equipe pode administrar cadastros e relatórios;
- contatos podem ser inseridos pelo visitante, mas a leitura fica restrita à equipe;
- alteração de senha é feita por função RPC protegida;
- operações administrativas dependem de `private.is_equipe()`.

O `App.java` também usa cookie de sessão, token CSRF, validação de método HTTP, limite de corpo, cabeçalhos de segurança e `Cache-Control: no-store` na versão local.

## 9. Relatórios, ranking e gráficos

As views do PostgreSQL usadas pelo DAO são:

| View | Finalidade |
|---|---|
| `vw_visitas` | Junta visita, cliente, imóvel e corretor |
| `vw_ranking` | Conta visitas realizadas por imóvel |
| `vw_baixa_procura` | Encontra imóveis sem visita há mais de 30 dias |
| `vw_produtividade` | Compara realizadas, pendentes e canceladas por corretor |
| `vw_bairros` | Total de visitas por bairro |
| `vw_status_visitas` | Distribuição por status |
| `vw_picos_dia` | Volume por dia da semana |
| `vw_picos_hora` | Volume por hora |
| `vw_historico_navegacao` | Histórico do cliente com informações do imóvel |

O ticket médio é calculado no DAO pela média de `preco_registrado` das visitas `REALIZADA`. O projeto também apresenta gráficos horizontais usando elementos HTML `meter`, suficientes para a demonstração sem depender de uma biblioteca de gráficos.

Na auditoria atual do banco, o ranking retornou, entre outros, os seguintes dados:

1. Casa Jardim das Oliveiras — 25 visitas;
2. Sobrado Vista do Vale — 24 visitas;
3. Casa Pátio das Flores — 24 visitas;
4. Casa Bosque Norte — 24 visitas;
5. Casa da Praça — 24 visitas;
6. Apartamento Alameda — 2 visitas.

## 10. Explicação arquivo por arquivo

### Raiz

- `README.md`: visão geral, links, execução, arquitetura, páginas e roteiro de demonstração.
- `.gitignore`: evita versionar artefatos temporários e classes compiladas.
- `.gitattributes`: normaliza o tratamento de arquivos no Git.

### `src/imobiliaria`

- `App.java`: ponto de entrada Java, servidor HTTP, roteamento, cookies, CSRF, autorização, tratamento de erros e ligação entre BO, DAO, Auth e View.
- `DTO.java`: records e enums do domínio.
- `Falha.java`: exceção de negócio com código HTTP associado.
- `ImobiliariaBO.java`: validações, regras de visitas, regras de cadastros, alterações e relatórios.
- `ImobiliariaDAO.java`: acesso ao Supabase REST, conversão JSON, CRUD e relatórios.
- `SupabaseAuth.java`: cadastro, login, validação de token, confirmação de e-mail e logout no Supabase Auth.
- `View.java`: criação das páginas HTML da aplicação Java, incluindo homepage, catálogo, detalhes, perfil, agenda, gestão e relatórios.

### `db`

- `supabase.sql`: schema, constraints, índices, funções RPC, views, RLS, grants, trigger de criação de perfil e dados iniciais.

### `docs`

- `classes.puml`: fonte PlantUML do diagrama de classes.
- `classes.svg`: diagrama de classes já renderizado para inserir na apresentação.
- `der.puml`: fonte PlantUML do diagrama entidade-relacionamento.
- `der.svg`: diagrama ER já renderizado.
- `GUIA_PROJETO_E_APRESENTACAO.md`: este guia de auditoria e preparação da apresentação.

### `config`

- `supabase.properties`: URL e chave publicável do Supabase usadas pela aplicação Java. Não contém `service_role`.

### `scripts`

- `iniciar.ps1`: script Windows; baixa Gson se necessário, compila Java e inicia o servidor na porta 8080.
- `iniciar.sh`: equivalente para Linux/macOS.

### `web`

- `estilo.css`: estilos da aplicação Java local.

### `web-publico`

- `.openai/hosting.json`: identifica o Site estático associado ao projeto.
- `dist/index.html`: estrutura base da SPA e navegação.
- `dist/styles.css`: estilo principal do portal.
- `dist/responsive.css`: ajustes responsivos, CRUD e ranking visual.
- `dist/app.js`: lógica de catálogo, autenticação, perfil, histórico, favoritos, visitas, CRUD, ranking e chamadas Supabase.
- `package.json`: declara o projeto como módulo JavaScript; não exige build complexo.
- `preview.mjs`: servidor estático local na porta 8090 para testar o portal antes da publicação.

### `.github`

- `.github/workflows/pages.yml`: workflow que publica `web-publico/dist` no GitHub Pages.

## 11. Como executar para a apresentação

### Opção recomendada: GitHub Pages

1. Abra <https://gustavoximenes.github.io/sistema-gerenciamento-imobiliaria/>.
2. Mostre a homepage e o catálogo.
3. Entre com `admin@gmail.com` / `admin`.
4. Abra **Gestão → Resumo** para mostrar métricas e ranking.
5. Clique em **Ranking** no canto superior direito para mostrar a página dedicada.
6. Abra **Gestão → Imóveis** e mostre o CRUD.
7. Abra um imóvel, registre uma visita e mostre o status pendente.

### Opção local Java

No Windows, na raiz do repositório:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\iniciar.ps1
```

Depois, abra `http://localhost:8080`. É necessário manter o PowerShell aberto durante a execução local.

## 12. Roteiro de apresentação em 7 minutos

| Tempo | O que apresentar |
|---|---|
| 0:00–0:35 | Tema, aluno e objetivo do sistema |
| 0:35–1:20 | Problema da imobiliária e usuários envolvidos |
| 1:20–2:20 | Diagrama de Classes: DTO, BO, DAO, Auth, View e relacionamentos |
| 2:20–3:10 | DER: tabelas, chaves, visita, horário, histórico e favorito |
| 3:10–4:20 | Persistência BO/DAO/DTO e fluxo de uma visita |
| 4:20–5:35 | Demonstração: homepage, login, imóvel, perfil, visita e CRUD |
| 5:35–6:35 | Ranking, baixa procura, ticket médio, produtividade e gráficos |
| 6:35–7:00 | Considerações finais e tecnologias usadas |

### Fala sugerida para a persistência

“A View recebe a requisição e entrega o HTML. O BO valida os dados e aplica regras como datas futuras, preço positivo e status permitidos. O DAO converte os DTOs em JSON e chama a API REST do Supabase. O PostgreSQL persiste os dados e o RLS confirma se o usuário possui permissão. Na volta, o DAO transforma o JSON em DTO e a View apresenta o resultado.”

## 13. Considerações finais

O projeto cumpre a proposta acadêmica porque combina uma aplicação Java organizada em camadas com um portal web moderno e uma base PostgreSQL populada. O domínio tem complexidade suficiente para demonstrar relacionamentos, regras, autenticação, autorização e relatórios. A versão do GitHub Pages simplifica a avaliação, enquanto a versão Java preserva a evidência técnica exigida de BO, DAO e DTO.

Para uma evolução futura, seria possível separar o front-end em um framework, adicionar upload de imagens no Storage, incluir testes automatizados e substituir a senha demonstrativa por uma política de autenticação mais forte. Essas melhorias não são necessárias para a entrega acadêmica atual.
