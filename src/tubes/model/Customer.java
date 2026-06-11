package tubes.model;
import java.util.ArrayList;
import java.util.List;

/**
 * Class Customer merepresentasikan pelanggan yang menggunakan layanan.
 * Turunan (Inheritance) dari class User.
 */
public class Customer extends User {
    private String alamat; // Alamat pelanggan
    private String noTelp; // Nomor telepon
    private List<Order> orders; // Relasi 1 to Many: 1 Customer memiliki banyak Order

    public Customer(int userId, String nama, String email, String password, String alamat, String noTelp) {
        super(userId, nama, email, password, "Customer");
        this.alamat = alamat;
        this.noTelp = noTelp;
        this.orders = new ArrayList<>();
    }

    // Memperbarui data profil pelanggan
    public void updateProfil(String alamat, String noTelp) {
        this.alamat = alamat;
        this.noTelp = noTelp;
    }

    // Menambahkan order baru ke list milik customer
    public void addOrder(Order order) {
        this.orders.add(order);
    }

    public List<Order> getOrders() { return orders; }
    public String getAlamat() { return alamat; }
    public String getNoTelp() { return noTelp; }
}