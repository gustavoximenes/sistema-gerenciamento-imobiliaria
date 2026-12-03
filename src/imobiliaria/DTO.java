package imobiliaria;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;
import java.util.UUID;

/**
 * Centraliza os objetos de transferência usados entre a View, o BO e o DAO.
 * Records deixam os dados imutáveis e reduzem código repetitivo de getters.
 */
public final class DTO {
    // Status permitidos para o ciclo de vida de um imóvel.
    public enum StatusImovel { DISPONIVEL, RESERVADO, VENDIDO }

    // Status usados para acompanhar uma solicitação de visita.
    public enum StatusVisita { PENDENTE, REALIZADA, CANCELADA }

    // Representa o cliente ligado opcionalmente a uma conta autenticada.
    public record Cliente(long id, String nome, String email, String telefone, UUID authId) {}
    // Representa o corretor e seu registro profissional CRECI.
    public record Corretor(long id, String nome, String email, String creci) {}
    // Representa o proprietário responsável por um ou mais imóveis.
    public record Proprietario(long id, String nome, String email, String telefone) {}
    // Transporta os dados completos de um imóvel do catálogo.
    public record Imovel(long id, long proprietarioId, String titulo, String descricao,
                         String tipo, String bairro, String cidade, String endereco,
                         int quartos, int banheiros, int vagas, BigDecimal areaM2,
                         BigDecimal preco, boolean destaque, StatusImovel status) {}
    // Representa um horário disponibilizado por um corretor.
    public record Horario(long id, long corretorId, String corretor, LocalDateTime inicio) {}
    // Transporta cliente, imóvel, data, preço registrado e status da visita.
    public record Visita(long id, long clienteId, long imovelId, long horarioId,
                         LocalDateTime inicio, BigDecimal precoRegistrado, StatusVisita status) {}
    // Representa um imóvel consultado recentemente pelo usuário.
    public record Historico(long id, long imovelId, String titulo, String bairro,
                            BigDecimal preco, StatusImovel status, LocalDateTime consultadoEm) {}
    // Agrega todas as consultas exibidas no painel administrativo.
    public record Relatorios(Object ticketMedio, List<List<Object>> ranking,
                            List<List<Object>> baixaProcura,
                            List<List<Object>> produtividade,
                            List<List<Object>> bairros,
                            List<List<Object>> statusDasVisitas,
                            List<List<Object>> picosPorDia,
                            List<List<Object>> picosPorHora) {}
    // Representa o usuário autenticado devolvido pelo Supabase Auth.
    public record Identidade(UUID id, String email) {}
    // Impede a criação direta da classe utilitária de records.
    private DTO() {}
}
