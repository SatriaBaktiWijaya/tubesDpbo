package tubes.model;
import java.util.Date;

/**
 * Class Order menyimpan data pemesanan awal dari pelanggan.
 */
public class Order {
    private int orderId;
    private Date tanggal;
    private String status;
    private String deskripsi;
    private Customer customer;
    private OrderTracking tracking; // Tracking terikat 1 to 1 dengan order
    private Payment payment;

    public Order(int orderId, Date tanggal, String status, String deskripsi, Customer customer) {
        this.orderId = orderId;
        this.tanggal = tanggal;
        this.status = status;
        this.deskripsi = deskripsi;
        this.customer = customer;
        this.tracking = new OrderTracking(orderId, "Order Dibuat", new Date());
    }

    // Saat status Order diupdate, Tracking otomatis terupdate juga
    public void updateStatus(String status) {
        this.status = status;
        this.tracking.setProgress("Status update: " + status, new Date());
    }

    public void setPayment(Payment payment) { this.payment = payment; }

    public int getOrderId() { return orderId; }
    public Date getTanggal() { return tanggal; }
    public String getStatus() { return status; }
    public String getDeskripsi() { return deskripsi; }
    public Customer getCustomer() { return customer; }
    public OrderTracking getTracking() { return tracking; }
    public Payment getPayment() { return payment; }
}