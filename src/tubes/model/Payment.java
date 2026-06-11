package tubes.model;

/**
 * Kelas yang memproses pembayaran pesanan berdasarkan Invoice.
 */
public class Payment {
    private int paymentId;
    private double total;
    private String metode;
    private Invoice invoice;
    private Order order;

    public Payment(int paymentId, Invoice invoice, String metode, Order order) {
        this.paymentId = paymentId;
        this.invoice = invoice;
        this.total = invoice.getTotal();
        this.metode = metode;
        this.order = order;
    }

    public void process() {
        order.updateStatus("Lunas (Dibayar via " + metode + ")");
    }

    public int getPaymentId() { return paymentId; }
    public double getTotal() { return total; }
    public String getMetode() { return metode; }
    public Invoice getInvoice() { return invoice; }
}