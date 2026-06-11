package tubes.model;
import java.util.Date;

/**
 * Class Marketing bertugas berinteraksi dengan Customer dan memasukkan Order.
 */
public class Marketing extends Staff {
    public Marketing(int userId, String nama, String email, String password) {
        super(userId, nama, email, password, "Marketing", "Marketing Staff");
    }

    // Menginput Order pesanan ke dalam sistem
    public Order inputOrder(Customer customer, String deskripsi) {
        Order order = new Order(DataStore.generateOrderId(), new Date(), "Pending", deskripsi, customer);
        DataStore.orders.add(order);
        customer.addOrder(order);
        return order;
    }

    public void followUp(Customer customer) {
        // Logika tambahan jika ingin melakukan chat/followup
    }
}