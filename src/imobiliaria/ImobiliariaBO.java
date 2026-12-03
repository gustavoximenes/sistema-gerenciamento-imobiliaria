package imobiliaria;

import java.math.BigDecimal;
import java.sql.SQLException;
import java.time.*;
import java.util.Locale;
import java.util.Map;
import java.util.UUID;

/**
 * Business Object da aplicação. Concentra validações e regras de negócio
 * antes de permitir que o DAO grave qualquer informação.
 */
public final class ImobiliariaBO {
    // Fuso horário oficial usado para datas de visitas e relatórios.
    private static final ZoneId FUSO = ZoneId.of("America/Sao_Paulo");
    // Referência para a camada que persiste e consulta os dados.
    private final ImobiliariaDAO dao;

    // Recebe o DAO que será usado pelas regras de negócio.
    public ImobiliariaBO(ImobiliariaDAO dao) { this.dao = dao; }

    // Obtém a data e a hora atual usando o fuso de São Paulo.
    public LocalDateTime agora() { return LocalDateTime.now(FUSO); }

    // Decide o tipo de cadastro, valida os campos e envia o DTO ao DAO.
    public void cadastrar(String tipo, Map<String,String> f) throws SQLException, Falha {
        switch (tipo) {
            case "clientes" -> dao.salvar(new DTO.Cliente(0,campo(f,"nome",100),email(f),opcional(f,"telefone",25),null));
            case "corretores" -> dao.salvar(new DTO.Corretor(0,campo(f,"nome",100),email(f),campo(f,"creci",30)));
            case "proprietarios" -> dao.salvar(new DTO.Proprietario(0,campo(f,"nome",100),email(f),opcional(f,"telefone",25)));
            case "imoveis" -> {
                dao.salvar(imovel(f,0,DTO.StatusImovel.DISPONIVEL));
            }
            case "horarios" -> {
                var inicio = LocalDateTime.parse(campo(f,"inicio",25));
                if (!inicio.isAfter(agora()) || inicio.getMinute()!=0 || inicio.getSecond()!=0 || inicio.getNano()!=0)
                    throw new Falha(400,"Selecione uma hora cheia no futuro.");
                dao.salvar(new DTO.Horario(0,id(f,"corretor"),null,inicio));
            }
            default -> throw new Falha(404,"Cadastro desconhecido.");
        }
    }

    // Valida a data futura e registra uma visita pendente para o cliente.
    public void agendar(Map<String,String> f, Long cliente) throws SQLException, Falha {
        var inicio=LocalDateTime.parse(campo(f,"inicio",25));
        if(!inicio.isAfter(agora())||inicio.isAfter(agora().plusYears(1)))
            throw new Falha(400,"Escolha uma data futura para a visita.");
        dao.registrarVisita(cliente!=null ? cliente : id(f,"cliente"),id(f,"imovel"),inicio);
    }

    // Identifica o tipo de registro e atualiza seus dados após a validação.
    public void editar(String tipo, Map<String,String> f) throws SQLException, Falha {
        long registro=id(f,"id");
        switch(tipo){
            case "clientes" -> dao.atualizar(new DTO.Cliente(registro,campo(f,"nome",100),email(f),opcional(f,"telefone",25),null));
            case "corretores" -> dao.atualizar(new DTO.Corretor(registro,campo(f,"nome",100),email(f),campo(f,"creci",30)));
            case "proprietarios" -> dao.atualizar(new DTO.Proprietario(registro,campo(f,"nome",100),email(f),opcional(f,"telefone",25)));
            case "imoveis" -> dao.atualizar(imovel(f,registro,DTO.StatusImovel.valueOf(campo(f,"status",12))));
            default -> throw new Falha(404,"Edição desconhecida.");
        }
    }

    // Valida a nova senha e solicita ao DAO a alteração da conta administrativa.
    public void alterarSenha(Map<String,String> f) throws SQLException, Falha {
        String nova=campo(f,"nova_senha",256);
        if(nova.length()<8) throw new Falha(400,"A nova senha deve ter pelo menos 8 caracteres.");
        UUID usuario=UUID.fromString(campo(f,"usuario",36));
        dao.alterarSenha(usuario,nova);
    }

    // Atualiza status e dados de conclusão de uma visita.
    public void mudarVisita(Map<String,String> f, Long cliente) throws SQLException, Falha {
        var status = DTO.StatusVisita.valueOf(campo(f,"status",12));
        if (status==DTO.StatusVisita.PENDENTE || (cliente!=null && status!=DTO.StatusVisita.CANCELADA))
            throw new Falha(403,"Você não pode aplicar esse status.");
        dao.mudarVisita(id(f,"id"),cliente,status,agora());
    }

    // Renderiza métricas, tabelas e gráficos administrativos.
    public DTO.Relatorios relatorios() throws SQLException {
        return new DTO.Relatorios(dao.ticketMedio(),dao.ranking(),dao.baixaProcura(),dao.produtividade(),
            dao.bairros(),dao.statusDasVisitas(),dao.picosPorDia(),dao.picosPorHora());
    }

    // Altera somente o status de um imóvel existente.
    public void mudarImovel(Map<String,String> f) throws SQLException, Falha {
        dao.mudarImovel(id(f,"id"),DTO.StatusImovel.valueOf(campo(f,"status",12)));
    }

    // Atualiza os campos editáveis do perfil no Supabase.
    public void atualizarPerfil(Map<String,String> f, DTO.Identidade identidade) throws SQLException, Falha {
        dao.atualizarPerfil(campo(f,"nome",100),opcional(f,"telefone",25),identidade.id());
    }

    // Converte campos do formulário em DTO de imóvel e valida preço, área e números.
    private DTO.Imovel imovel(Map<String,String> f,long registro,DTO.StatusImovel status)throws Falha{
        var preco=new BigDecimal(campo(f,"preco",15).replace(',','.'));
        if(preco.signum()<=0||preco.scale()>2||preco.precision()-preco.scale()>12)
            throw new Falha(400,"Informe um preço positivo com até duas casas decimais.");
        var area=new BigDecimal(campo(f,"area",12).replace(',','.'));
        if(area.signum()<=0) throw new Falha(400,"Informe uma área válida.");
        return new DTO.Imovel(registro,id(f,"proprietario"),campo(f,"titulo",100),
            campo(f,"descricao",1200),campo(f,"tipo",30),campo(f,"bairro",70),
            campo(f,"cidade",70),campo(f,"endereco",180),inteiro(f,"quartos",0,30),
            inteiro(f,"banheiros",0,30),inteiro(f,"vagas",0,30),area,preco,
            "on".equals(f.get("destaque")),status);
    }

    // Obtém e valida o nome de uma pessoa.
    public static String nome(Map<String,String> f) throws Falha {
        return campo(f,"nome",100);
    }

    // Normaliza o e-mail para minúsculas e verifica seu formato.
    public static String email(Map<String,String> f) throws Falha {
        String email = campo(f,"email",254).toLowerCase(Locale.ROOT);
        if (!email.matches("[^\\s@]+@[^\\s@]+\\.[^\\s@]+")) throw new Falha(400,"Informe um e-mail válido.");
        return email;
    }

    // Converte um identificador textual em número positivo.
    public static long id(Map<String,String> f, String chave) throws Falha {
        long id = Long.parseLong(campo(f,chave,19));
        if (id<=0) throw new Falha(400,"Selecione um registro válido.");
        return id;
    }

    // Lê um campo JSON como inteiro.
    private static int inteiro(Map<String,String> f,String chave,int minimo,int maximo) throws Falha {
        int valor=Integer.parseInt(campo(f,chave,3));
        if(valor<minimo||valor>maximo) throw new Falha(400,"Revise o campo "+chave+".");
        return valor;
    }

    // Lê um campo que pode ficar vazio, respeitando o limite de caracteres.
    private static String opcional(Map<String,String> f,String chave,int max) throws Falha {
        String valor=f.getOrDefault(chave,"").strip();
        if(valor.length()>max) throw new Falha(400,"Revise o campo "+chave+".");
        return valor.isEmpty()?null:valor;
    }

    // Lê um campo obrigatório e rejeita vazio ou texto acima do limite.
    private static String campo(Map<String,String> f, String chave, int max) throws Falha {
        String v = f.getOrDefault(chave,"").strip();
        if (v.isEmpty() || v.length()>max) throw new Falha(400,"Revise o campo "+chave+".");
        return v;
    }
}
