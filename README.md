# Sistema de Gerenciamento de Imobiliária

**Aluno: Gustavo de Matos Ximenes**

Aplicação acadêmica em Java 17, HTML e CSS para administrar uma imobiliária. O sistema usa o **Supabase Auth** para registro e login e o **PostgreSQL do Supabase** para todos os dados da aplicação.

## Versão web sem localhost

A pasta [`web-publico`](web-publico) contém uma SPA em HTML, CSS e JavaScript que conversa diretamente com o mesmo Supabase. Ela não precisa do servidor Java nem de nenhum programa aberto no computador.

Link público pelo GitHub Pages:

**https://gustavoximenes.github.io/sistema-gerenciamento-imobiliaria/**

Essa versão oferece catálogo com filtros, detalhes dos imóveis, favoritos, simulador educacional, formulário de contato, autenticação, perfil, histórico, visitas e painel administrativo. O workflow [`.github/workflows/pages.yml`](.github/workflows/pages.yml) publica automaticamente alterações da pasta `web-publico/dist`.

A aplicação Java continua no repositório para atender aos requisitos de Java, BO, DAO e DTO da disciplina.

## Funcionalidades

- Homepage institucional, catálogo, detalhes do imóvel, sobre e contato.
- Registro e login com e-mail e senha pelo Supabase Auth.
- Perfil com edição de nome e telefone.
- Histórico privado dos últimos imóveis consultados, salvo no Supabase.
- Cadastro de clientes, corretores, proprietários, imóveis e horários.
- Informações completas do imóvel, incluindo tipo, descrição, cidade, quartos, banheiros, vagas, área, preço, destaque e status.
- Solicitação simbólica de visita, registrada como pendente com a data desejada.
- Administração com CRUD completo de imóveis no portal web: cadastro, consulta, edição e exclusão protegidos por RLS.
- Administração de contas com redefinição de senha e remoção das sessões persistidas.
- Agenda, histórico por cliente e produtividade por corretor.
- Ranking, baixa procura, ticket médio e gráficos por bairro, dia, horário e status.
- Portal público responsivo, com navegação e tabelas administrativas adaptadas para celular.
- Busca por nome, bairro, tipo, quartos, preço e status.
- Favoritos sincronizados por usuário e formulário de contato para a equipe.
- Simulador educacional de parcelas e painel administrativo web.

## Executar em localhost

Para entender a divisão das classes, o fluxo de dados e as seções comentadas, consulte o guia local [`COMENTARIOS_DO_CODIGO.md`](COMENTARIOS_DO_CODIGO.md).

Instale um **JDK 17 ou superior**. O script baixa somente o Gson 2.13.2 do Maven Central na primeira execução.

No PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\iniciar.ps1
```

No Linux ou macOS:

```sh
sh scripts/iniciar.sh
```

Abra [http://localhost:8080](http://localhost:8080).

### Passo a passo no Windows

1. Instale o JDK 17 ou uma versão mais recente.
2. Abra a pasta do projeto no Explorador de Arquivos.
3. Clique na barra de endereço da pasta, digite `powershell` e pressione Enter.
4. Confira se o Java está instalado:

```powershell
java -version
javac -version
```

5. Inicie o sistema:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\iniciar.ps1
```

6. Aguarde a mensagem `Imobiliária disponível em http://localhost:8080`.
7. Abra o navegador e acesse [http://localhost:8080](http://localhost:8080).
8. Mantenha a janela do PowerShell aberta enquanto usar o sistema.
9. Para desligar o localhost, volte ao PowerShell e pressione `Ctrl+C`.

Se aparecer a mensagem de que `java` ou `javac` não foi reconhecido, feche e abra o PowerShell depois de instalar o JDK. Se a porta 8080 estiver ocupada, execute antes do passo 5:

```powershell
$env:IMOB_PORTA = '8081'
```

Nesse caso, abra `http://localhost:8081`.

A URL e a chave publicável do projeto acadêmico estão em `config/supabase.properties`. Para usar outro projeto, defina `SUPABASE_URL` e `SUPABASE_PUBLISHABLE_KEY` antes de iniciar. A chave administrativa `service_role` não é usada pela aplicação.

## Preparar o Supabase

O arquivo [`db/supabase.sql`](db/supabase.sql) cria as tabelas, relacionamentos, índices, views, carga inicial, trigger de perfil e políticas de segurança. Ele já foi aplicado ao projeto **Imobiliaria POO**.

Para preparar outro projeto, execute o arquivo no SQL Editor do Supabase. O banco será preenchido com proprietários, corretores, clientes fictícios, imóveis, horários e visitas históricas.

Todas as tabelas públicas têm Row Level Security. Um visitante acessa apenas o catálogo. Um cliente autenticado acessa o próprio perfil, histórico e visitas. A equipe acessa os cadastros e relatórios.

### Cadastro de contas para o exercício

O frontend aceita qualquer endereço no formato `qualquercoisa@gmail.com`; a caixa postal não precisa existir. Para evitar o erro `email rate limit exceeded` e não depender de uma mensagem real, abra no Supabase **Authentication → Providers → Email** e desative **Confirm email**. Essa configuração é do projeto Supabase, não do navegador. Depois de desativá-la, aguarde alguns minutos se o limite de envio já tiver sido atingido e tente com outro endereço de teste.

## Autorizar a primeira conta da equipe

1. Crie uma conta pelo site e confirme o e-mail.
2. No SQL Editor do Supabase, execute o comando abaixo com o e-mail confirmado:

```sql
insert into public.equipe(auth_id, nome)
select id, 'Gustavo de Matos Ximenes'
from auth.users
where email = 'SEU_EMAIL_CONFIRMADO'
on conflict (auth_id) do update set ativo = true;
```

Na próxima requisição, a conta verá **Gestão**, **Agenda** e **Relatórios**. A autorização é consultada no banco em cada acesso protegido.

## Arquitetura BO, DAO e DTO

| Camada | Responsabilidade |
| --- | --- |
| `Main` e `View` | Rotas HTTP, cookies, autorização e HTML |
| `ImobiliariaBO` | Validações e regras de negócio |
| `ImobiliariaDAO` | API REST do Supabase, consultas, cadastros e relatórios |
| `DTO` | Records Java usados entre as camadas |
| `SupabaseAuth` | Cadastro, login, validação de token e logout |
| PostgreSQL | Persistência, relacionamentos, índices, views e RLS |

O DAO envia a chave publicável e o token do usuário autenticado. O PostgreSQL aplica as políticas RLS mesmo se alguém tentar chamar a API de dados fora do site.

## Páginas

| Rota | Conteúdo |
| --- | --- |
| `/` | Homepage e imóveis em destaque |
| `/imoveis` | Catálogo completo |
| `/imovel?id=1` | Informações detalhadas e acesso ao agendamento |
| `/sobre` | Apresentação do projeto |
| `/contato` | Canais de contato demonstrativos |
| `/perfil` | Dados pessoais e últimas consultas |
| `/visitas` | Histórico do cliente ou agenda da equipe |
| `/gestao/relatorios` | Indicadores e gráficos |
| `/gestao/imoveis` | Cadastro completo de imóveis no Supabase |
| `/gestao/usuarios` | Contas cadastradas e redefinição administrativa de senha |

## Estrutura dos arquivos e lógica do projeto

### Backend Java

- `src/imobiliaria/Main.java`: ponto de entrada. Inicializa o servidor HTTP, define a porta e encaminha cada requisição para a `View`.
- `src/imobiliaria/View.java`: camada de apresentação do backend. Lê cookies e parâmetros, verifica a sessão, monta as páginas HTML e chama as operações da regra de negócio.
- `src/imobiliaria/DTO.java`: records usados como objetos de transferência. Eles transportam imóveis, usuários, visitas e filtros sem misturar dados da tela com a persistência.
- `src/imobiliaria/ImobiliariaBO.java`: Business Object. Valida campos, normaliza valores, aplica regras de acesso e decide se uma operação pode ser executada.
- `src/imobiliaria/ImobiliariaDAO.java`: Data Access Object. Faz as chamadas REST ao Supabase, envia filtros, cria, altera e exclui registros e consulta os relatórios.
- `src/imobiliaria/SupabaseAuth.java`: integra o login e o cadastro com o Supabase Auth, mantém o token da sessão e executa logout.
- `src/imobiliaria/Falha.java`: exceção própria para devolver erros de negócio e de integração de forma controlada.

O fluxo do backend é: `Main` recebe a requisição → `View` interpreta a rota → `BO` valida a ação → `DAO` acessa o Supabase → `View` devolve HTML ou mensagem de erro.

### Aplicação web publicada

- `web-publico/dist/index.html`: estrutura inicial da SPA e pontos onde as telas são renderizadas.
- `web-publico/dist/app.js`: controla as rotas com hash, autenticação, catálogo, detalhes, favoritos, perfil, visitas, CRUD administrativo e relatórios. As funções de leitura e gravação usam a API REST do Supabase.
- `web-publico/dist/styles.css`: estilos principais da aplicação publicada, com layout, cores, cartões, formulários, tabelas e dashboard.
- `web-publico/dist/responsive.css`: ajustes adicionais de navegação, administração e visualização em telas menores.
- `web-publico/package.json`: metadados e comandos auxiliares da versão web.
- `web-publico/preview.mjs`: servidor estático simples para testar a pasta `dist` localmente.

Na SPA, a função de roteamento identifica o trecho depois de `#/` e chama a página correspondente. As funções de serviço consultam o Supabase; depois o JavaScript atualiza o HTML e registra eventos de botões e formulários. A tela de gestão só aparece quando o usuário autenticado está autorizado na tabela `equipe`.

### Banco e execução

- `db/supabase.sql`: cria tabelas, relacionamentos, índices, views, dados iniciais, trigger de perfil e políticas RLS.
- `config/supabase.properties`: configura a URL e a chave publicável do Supabase para a aplicação Java.
- `scripts/iniciar.ps1`: compila os fontes Java, baixa o Gson quando necessário e inicia o servidor no Windows.
- `scripts/iniciar.sh`: faz o mesmo processo em Linux e macOS.

### Como os dados circulam

1. O visitante abre o catálogo e os imóveis são carregados pela API do Supabase.
2. Ao criar uma conta, o Supabase Auth gera a identidade; o banco cria o perfil correspondente.
3. Ao consultar um imóvel, o JavaScript registra o histórico do usuário autenticado.
4. Ao agendar uma visita, um registro é criado com cliente, imóvel, data desejada e status pendente.
5. A área administrativa consulta agregações e views para montar ranking, ticket médio, baixa procura e gráficos.
6. As políticas RLS verificam no banco se o usuário pode ler ou alterar cada registro.

## Roteiro de demonstração

1. Abra a homepage e o catálogo.
2. Entre em um imóvel e mostre suas informações completas.
3. Crie uma conta, entre e abra **Meu perfil**.
4. Volte ao perfil depois de consultar imóveis e mostre o histórico.
5. Edite nome e telefone.
6. Com uma conta da equipe, cadastre um imóvel em **Gestão → Imóveis**.
7. Agende uma visita e mostre a agenda.
8. Abra os relatórios e interprete ranking, baixa procura e ticket médio.
