package tubes.model;
import java.util.ArrayList;
import java.util.List;

/**
 * Dokumen tagihan / Invoice pembayaran
 */
public class Invoice {
    private int invoiceId;
    private double total;
    private List<PaymentDetail> details;

    public Invoice(int invoiceId) {
        this.invoiceId = invoiceId;
        this.total = 0.0;
        this.details = new ArrayList<>();
    }

    // Input item akan otomatis menghitung total
    public void inputItem(String namaItem, double harga) {
        PaymentDetail pd = new PaymentDetail(DataStore.generateInvoiceId(), namaItem, harga);
        this.details.add(pd);
        this.total = calculateTotal();
    }

    public double calculateTotal() {
        double sum = 0.0;
        for (PaymentDetail pd : details) { sum += pd.getHarga(); }
        return sum;
    }

    public int getInvoiceId() { return invoiceId; }
    public double getTotal() { return total; }
    public List<PaymentDetail> getDetails() { return details; }
}