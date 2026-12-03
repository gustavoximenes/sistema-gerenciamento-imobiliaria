package imobiliaria;

/** Erro de negócio com código HTTP que pode ser exibido pela View. */
public final class Falha extends Exception {
    // Código HTTP que será devolvido junto com a falha.
    public final int status;

    // Cria erro de negócio com status HTTP e mensagem para a camada de apresentação.
    public Falha(int status, String mensagem) {
        super(mensagem);
        this.status = status;
    }
}
