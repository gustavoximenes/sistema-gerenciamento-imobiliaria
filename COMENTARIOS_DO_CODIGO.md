# Guia comentado do código

Este arquivo explica a organização do projeto local e o caminho percorrido por uma requisição. Os comentários adicionados aos fontes destacam as mesmas seções sem alterar a lógica original.

## 1. Inicialização

`src/imobiliaria/Main.java` é o ponto de entrada. Ele lê as configurações, cria o DAO, a camada de negócio e o cliente de autenticação. Depois abre o `HttpServer` do próprio JDK na porta 8080.

## 2. Roteamento no backend

O método `atender` recebe cada requisição HTTP. Ele:

1. Aplica cabeçalhos de segurança.
2. Lê cookies de sessão e CSRF.
3. Converte parâmetros do formulário em um mapa.
4. Verifica login e se a conta pertence à equipe.
5. Encaminha requisições POST para cadastro, edição, visita ou perfil.
6. Escolhe a página correspondente à rota GET.
7. Converte erros em respostas HTML compreensíveis.

## 3. DTOs

`DTO.java` contém records imutáveis para cliente, corretor, proprietário, imóvel, horário, visita, histórico e relatórios. O DTO é o formato comum entre a tela, o BO e o DAO; ele evita espalhar mapas sem tipo por todas as classes.

## 4. Regras de negócio

`ImobiliariaBO.java` valida e normaliza dados antes de persistir. Ele confere e-mail, senha, números, preço, área, datas futuras, status e permissões de alteração. Depois de validar, chama somente métodos do DAO.

## 5. Persistência e Supabase

`ImobiliariaDAO.java` monta chamadas HTTP para a API REST do Supabase. Os métodos públicos representam operações do domínio; os métodos privados fazem a requisição, convertem JSON do Gson e transformam linhas em listas para as tabelas e gráficos.

`SupabaseAuth.java` fica separado porque autenticação é responsabilidade diferente da leitura e gravação das tabelas. Ele usa os endpoints de Auth para entrar, cadastrar, validar token e sair.

## 6. HTML gerado pelo Java

`View.java` produz as páginas HTML do servidor local. Os métodos de apoio escapam texto, formatam moeda e data, geram formulários, tabelas e cartões. Os métodos de página combinam esses blocos para montar homepage, catálogo, perfil, visitas e gestão.

## 7. Site público

`web-publico/dist/index.html` fornece a estrutura fixa da SPA.

`web-publico/dist/app.js` controla o site no navegador:

- cria o cliente Supabase;
- mantém a sessão no objeto `state`;
- carrega imóveis e favoritos;
- renderiza cada rota após `#/`;
- registra histórico, visitas e contatos;
- executa o CRUD administrativo;
- atualiza o ranking e os indicadores;
- usa delegação de eventos para formulários e botões.

`styles.css` contém o estilo geral. `responsive.css` complementa os ajustes para celular, tabelas, menu, ranking e modais.

## 8. Banco de dados

`db/supabase.sql` é organizado nesta ordem:

1. Tabelas e relacionamentos.
2. Índices para melhorar consultas.
3. Funções de autenticação e administração.
4. Row Level Security e políticas de acesso.
5. Views usadas nos relatórios.
6. Dados iniciais para demonstração.

## 9. Execução

`scripts/iniciar.ps1` e `scripts/iniciar.sh` preparam as pastas de compilação, baixam o Gson se necessário, compilam os fontes e iniciam `imobiliaria.Main`.

O fluxo completo é:

```text
Navegador -> Main/View -> ImobiliariaBO -> ImobiliariaDAO -> API REST do Supabase -> PostgreSQL
```

O arquivo `README.md` continua sendo a documentação de instalação e este guia concentra a leitura do código.
