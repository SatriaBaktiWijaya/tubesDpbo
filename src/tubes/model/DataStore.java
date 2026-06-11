package tubes.model;
import java.util.ArrayList;
import java.util.List;

/**
 * Class DataStore bertindak sebagai In-Memory Database / List penyimpanan sementara.
 * Karena kita belum menggunakan DB asli (seperti SQLite), data akan disimpan dalam bentuk ArrayList
 * dan akan kereset ketika aplikasi dimatikan.
 */
public class DataStore {
    // Koleksi tabel data
    public static List<User> users = new ArrayList<>();
    public static List<Order> orders = new ArrayList<>();
    public static List<WorkOrder> workOrders = new ArrayList<>();
    public static List<Payment> payments = new ArrayList<>();

    // Counter untuk ID Otomatis (Auto Increment)
    private static int orderIdCounter = 1;
    private static int woIdCounter = 1;
    private static int taskIdCounter = 1;
    private static int historyIdCounter = 1;
    private static int invoiceIdCounter = 1;
    private static int paymentIdCounter = 1;

    // Generator ID
    public static int generateOrderId() { return orderIdCounter++; }
    public static int generateWoId() { return woIdCounter++; }
    public static int generateTaskId() { return taskIdCounter++; }
    public static int generateHistoryId() { return historyIdCounter++; }
    public static int generateInvoiceId() { return invoiceIdCounter++; }
    public static int generatePaymentId() { return paymentIdCounter++; }

    // Memasukkan data awal (Mock Data) saat aplikasi pertama dijalankan
    public static void initData() {
        users.add(new Admin(1, "Bapak Admin", "admin@gmail.com", "admin123"));
        users.add(new Marketing(2, "Bapak Marketing", "marketing@gmail.com", "marketing123"));
        users.add(new Customer(3, "Budi Pelanggan", "budi@gmail.com", "budi123", "Jl. Mawar No 1", "08123456789"));
    }
}