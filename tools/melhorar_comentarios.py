from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

METHODS = {
    "main": "Lê as configurações, cria as camadas da aplicação e inicia o servidor HTTP local.",
    "atender": "Processa uma requisição, valida sessão/CSRF, escolhe a rota e devolve HTML ou erro.",
    "tipo": "Extrai e valida o tipo de cadastro permitido na área administrativa.",
    "senha": "Valida o tamanho da senha recebida em um formulário administrativo.",
    "senhaLogin": "Valida a senha informada no formulário de login.",
    "parametros": "Converte query string ou formulário URL-encoded em um mapa de campos.",
    "cookie": "Lê um cookie recebido ou grava um cookie seguro na resposta, conforme a sobrecarga.",
    "redirecionar": "Envia resposta HTTP 303 para levar o navegador à próxima página.",
    "erro": "Monta uma página de erro escapando a mensagem para evitar HTML inseguro.",
    "enviar": "Escreve o corpo, o tipo e o status da resposta HTTP em UTF-8.",
    "agora": "Obtém a data e a hora atual usando o fuso de São Paulo.",
    "cadastrar": "Escolhe o cadastro solicitado, valida os campos e chama o DAO para inserir o registro.",
    "agendar": "Valida uma data futura e cria uma visita pendente para o cliente e o imóvel.",
    "editar": "Identifica o tipo de registro e atualiza seus dados após a validação.",
    "alterarSenha": "Valida a nova senha e solicita ao DAO a alteração da conta administrativa.",
    "mudarVisita": "Impede alterações indevidas de status e atualiza uma visita autorizada.",
    "relatorios": "Consulta todas as métricas necessárias para montar o painel administrativo.",
    "mudarImovel": "Atualiza o status de disponibilidade de um imóvel.",
    "atualizarPerfil": "Salva nome e telefone do cliente autenticado.",
    "imovel": "Converte campos do formulário em DTO de imóvel e valida preço, área e números.",
    "nome": "Obtém e valida o nome de uma pessoa.",
    "email": "Normaliza o e-mail para minúsculas e verifica seu formato.",
    "id": "Converte um identificador textual em número positivo.",
    "inteiro": "Lê um número inteiro e garante que ele esteja dentro dos limites do campo.",
    "opcional": "Lê um campo que pode ficar vazio, respeitando o limite de caracteres.",
    "campo": "Lê um campo obrigatório e rejeita vazio ou texto acima do limite.",
    "usarToken": "Associa o token atual do usuário às chamadas REST seguintes do DAO.",
    "limparToken": "Remove o token da thread depois de terminar a requisição.",
    "equipeAtual": "Consulta no Supabase se a conta autenticada pertence à equipe.",
    "clienteDaConta": "Localiza o registro de cliente ligado ao usuário autenticado.",
    "perfil": "Busca os dados completos do perfil de uma conta.",
    "atualizarPerfil": "Atualiza os campos editáveis do perfil no Supabase.",
    "registrarConsulta": "Grava no histórico que o usuário abriu determinado imóvel.",
    "historico": "Consulta os últimos imóveis visualizados pelo usuário.",
    "limparHistorico": "Exclui o histórico de navegação do usuário autenticado.",
    "salvar": "Insere a entidade recebida na tabela correspondente do Supabase.",
    "atualizar": "Atualiza a entidade recebida usando seu identificador.",
    "mudarImovel": "Altera somente o status de um imóvel existente.",
    "registrarVisita": "Cria a visita com cliente, imóvel, data, preço registrado e status pendente.",
    "mudarVisita": "Atualiza status e dados de conclusão de uma visita.",
    "clientes": "Lista clientes para tabelas administrativas e seletores de agenda.",
    "cliente": "Busca um cliente específico pelo identificador.",
    "corretores": "Lista corretores cadastrados.",
    "corretor": "Busca um corretor específico pelo identificador.",
    "proprietarios": "Lista proprietários cadastrados.",
    "proprietario": "Busca um proprietário específico pelo identificador.",
    "usuarios": "Consulta contas administrativas por meio de uma função protegida.",
    "imoveis": "Lista imóveis e aplica filtro opcional de disponibilidade.",
    "horarios": "Consulta horários livres, respeitando imóvel, cliente e data atual.",
    "visitas": "Lista visitas com filtros de cliente e corretor.",
    "ranking": "Consulta os imóveis ordenados pela quantidade de visitas realizadas.",
    "baixaProcura": "Consulta imóveis sem visita recente para identificar baixa procura.",
    "produtividade": "Consulta visitas agrupadas por corretor e status.",
    "ticketMedio": "Calcula o preço médio dos imóveis em visitas realizadas.",
    "bairros": "Consulta o volume de visitas agrupado por bairro.",
    "picosPorDia": "Consulta os dias da semana com maior volume de agendamentos.",
    "picosPorHora": "Consulta os horários do dia com maior volume de agendamentos.",
    "statusDasVisitas": "Consulta a distribuição de visitas por status.",
    "imovelJson": "Converte DTO de imóvel para o objeto JSON enviado à API.",
    "get": "Executa uma consulta GET e devolve o array JSON retornado.",
    "requisitar": "Monta headers, token, corpo e executa uma chamada REST ao Supabase.",
    "codificar": "Codifica valores para que possam ser usados com segurança na URL.",
    "numero": "Lê um campo JSON como número longo.",
    "inteiro": "Lê um campo JSON como inteiro.",
    "texto": "Lê um campo JSON como texto obrigatório.",
    "textoNulo": "Lê um texto JSON permitindo valor nulo.",
    "decimal": "Lê um valor monetário JSON como BigDecimal.",
    "dataHora": "Converte texto ISO em data e hora local.",
    "linhas": "Converte objetos JSON em listas simples para tabelas.",
    "linhasConvertidas": "Converte objetos JSON tratando nulos e tipos para exibição.",
    "entrar": "Envia e-mail e senha ao Supabase Auth e retorna o token de sessão.",
    "cadastrar": "Cria uma nova conta no Supabase Auth com o nome como metadado.",
    "verificar": "Valida o token e transforma a resposta em uma identidade DTO.",
    "sair": "Encerra a sessão remota do usuário autenticado.",
    "chamar": "Centraliza requisições HTTP aos endpoints de autenticação.",
    "pagina": "Aplica o template comum de HTML, navegação, conteúdo e rodapé.",
    "home": "Renderiza a homepage com hero, números e imóveis em destaque.",
    "catalogo": "Renderiza o catálogo público de imóveis.",
    "cards": "Transforma uma lista de imóveis em cartões HTML.",
    "detalhe": "Renderiza os detalhes e a ação de agendar visita de um imóvel.",
    "sobre": "Renderiza a apresentação institucional da imobiliária.",
    "contato": "Renderiza os canais de contato da equipe.",
    "login": "Renderiza o formulário de entrada ou criação de conta.",
    "perfil": "Renderiza dados do cliente e seu histórico de imóveis consultados.",
    "agendar": "Renderiza o formulário de solicitação de visita.",
    "visitas": "Renderiza a agenda do cliente ou da equipe administrativa.",
    "gestao": "Renderiza telas CRUD de imóveis, pessoas, horários e usuários.",
    "editarImovel": "Renderiza o formulário de edição completa de um imóvel.",
    "editarCliente": "Renderiza o formulário de edição de cliente.",
    "editarCorretor": "Renderiza o formulário de edição de corretor.",
    "editarProprietario": "Renderiza o formulário de edição de proprietário.",
    "editarPessoa": "Monta o formulário reutilizável para cliente, corretor ou proprietário.",
    "relatorios": "Renderiza métricas, tabelas e gráficos administrativos.",
    "abasGestao": "Cria a navegação entre as telas da gestão.",
    "barras": "Transforma métricas em barras HTML proporcionais ao maior valor.",
    "tabela": "Adapta linhas de objetos para a tabela HTML.",
    "grade": "Monta uma tabela HTML com cabeçalho e linhas escapadas.",
    "form": "Cria formulário POST com token CSRF oculto.",
    "hidden": "Cria um campo HTML oculto.",
    "input": "Cria um campo HTML obrigatório vazio ou preenchido.",
    "inputValor": "Cria campo HTML com valor inicial e opção de desabilitar.",
    "selecao": "Cria select HTML preenchido com registros do banco.",
    "selecaoSimples": "Cria select HTML a partir de uma lista fixa de opções.",
    "option": "Monta uma opção HTML e marca a opção selecionada.",
    "ok": "Retorna aviso visual quando uma alteração foi concluída.",
    "Falha": "Cria erro de negócio com status HTTP e mensagem para a camada de apresentação.",
    "App": "Inicializa as dependências do servidor e guarda configurações da aplicação.",
    "ImobiliariaBO": "Recebe o DAO que será usado pelas regras de negócio.",
    "ImobiliariaDAO": "Inicializa cliente HTTP, endpoint REST e chave publicável.",
    "SupabaseAuth": "Inicializa os dados necessários para acessar o Supabase Auth.",
    "DTO": "Impede a criação direta da classe utilitária de records.",
}

ATTRS = {
    "status": "Código HTTP que será devolvido junto com a falha.",
    "FUSO": "Fuso horário oficial usado para datas de visitas e relatórios.",
    "dao": "Referência para a camada que persiste e consulta os dados.",
    "http": "Cliente HTTP reutilizado nas chamadas externas.",
    "gson": "Conversor entre objetos Java e JSON.",
    "restUrl": "URL base da API REST do Supabase.",
    "url": "URL base usada pelos endpoints de autenticação.",
    "key": "Chave pública usada para autenticar chamadas ao Supabase.",
    "tokenAtual": "Token da sessão associado à thread da requisição atual.",
    "RANDOM": "Gerador seguro usado para o token CSRF.",
    "TIPOS": "Lista de cadastros permitidos na área administrativa.",
    "bo": "Camada de regras de negócio usada pelo servidor.",
    "auth": "Adaptador de autenticação do Supabase.",
    "porta": "Porta TCP onde o servidor HTTP local escuta.",
    "BR": "Localidade brasileira para moeda e textos formatados.",
    "DATA": "Formato usado para exibir data e hora nas páginas.",
    "csrf": "Token que protege formulários contra requisições forjadas.",
    "conta": "Identidade do usuário autenticado na requisição.",
    "staff": "Indica se a conta atual possui permissão de equipe.",
}


def replace_java(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    out = []
    for i, line in enumerate(lines):
        if line.strip().startswith("// Método "):
            next_line = lines[i + 1] if i + 1 < len(lines) else ""
            import re
            match = re.search(r"\b([A-Za-z_]\w*)\s*\(", next_line)
            name = match.group(1) if match else line.split()[2].rstrip(":")
            desc = METHODS.get(name, "Executa a responsabilidade indicada pelo nome do método nesta camada.")
            out.append("    // " + desc)
        elif line.strip().startswith("// Atributo "):
            name = line.strip().split()[2].rstrip(":")
            out.append("    // " + ATTRS.get(name, "Mantém um valor usado pela classe durante o processamento."))
        else:
            out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


JS = {
    "loadSession": "Recupera a sessão, verifica se o usuário é equipe e carrega favoritos.",
    "loadProperties": "Busca imóveis ordenados por destaque e título.",
    "loadFavorites": "Sincroniza os favoritos do usuário com um Set local.",
    "renderNav": "Atualiza o menu conforme visitante, cliente ou equipe.",
    "card": "Monta o cartão visual de um imóvel.",
    "cards": "Monta a grade de cartões ou a mensagem de lista vazia.",
    "home": "Renderiza a homepage e seus imóveis em destaque.",
    "calculator": "Gera o simulador educacional de parcela sem juros.",
    "catalog": "Renderiza catálogo e filtros de busca.",
    "filterCatalog": "Aplica filtros e atualiza a quantidade e os cartões.",
    "detail": "Busca e exibe os detalhes de um imóvel, registrando histórico.",
    "favoritesPage": "Mostra somente imóveis favoritados pelo usuário.",
    "authRequired": "Cria a tela de aviso para uma rota que exige login.",
    "authPage": "Renderiza login ou cadastro e liga o formulário ao Supabase Auth.",
    "profile": "Carrega e mostra perfil, visitas e histórico de navegação.",
    "contact": "Renderiza o formulário de contato da equipe.",
    "admin": "Carrega dados administrativos e cria as abas de gestão.",
    "renderAdmin": "Desenha o conteúdo da aba administrativa selecionada.",
    "table": "Converte cabeçalhos e linhas em uma tabela responsiva.",
    "toggleFavorite": "Inclui ou remove favorito no banco e atualiza a rota.",
    "visitModal": "Abre formulário modal para solicitar uma visita pendente.",
    "propertyModal": "Abre formulário de criação ou edição de imóvel.",
    "deletePropertyModal": "Pede confirmação antes de excluir um imóvel.",
    "deleteProperty": "Exclui imóvel quando não existem registros vinculados.",
    "route": "Interpreta o hash da URL e chama a tela correspondente.",
    "notFound": "Renderiza a página 404 para rotas inexistentes.",
    "decorateCurrentRanking": "Transforma os três primeiros registros em cards de pódio.",
    "rankingPage": "Busca e exibe o ranking geral de imóveis visitados.",
    "syncRankingNav": "Adiciona ou remove o link Ranking conforme a permissão.",
}

def replace_js(path: Path):
    import re
    lines = path.read_text(encoding="utf-8").splitlines()
    out = []
    for i, line in enumerate(lines):
        match = re.match(r"// Função (\w+): .*", line.strip())
        if match:
            name = match.group(1)
            out.append("// " + JS.get(name, "Executa uma operação da interface web."))
        else:
            out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


for path in (ROOT / "src").rglob("*.java"):
    replace_java(path)
replace_js(ROOT / "web-publico/dist/app.js")
print("Comentários genéricos substituídos por explicações específicas.")
