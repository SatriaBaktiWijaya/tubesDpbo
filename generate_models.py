import os

src_dir = r"d:\COOLYEAH\Semester 2\DePeBeOw\Code\tubes\src\tubes\model"
os.makedirs(src_dir, exist_ok=True)

models = {
    "User.java": """package tubes.model;

/**
 * Class User adalah Parent Class dari semua aktor dalam sistem.
 * Class ini menyimpan data umum dan method login yang diwarisi ke class lain.
 */
public abstract class User {
    protected int userId; // ID unik pengguna
    protected String nama; // Nama pengguna
    protected String email; // Email untuk login
    protected String password; // Password keamanan
    protected String role; // Peran: Admin, Marketing, atau Customer

    public User(int userId, String nama, String email, String password, String role) {
        this.userId = userId;
        this.nama = nama;
        this.email = email;
        this.password = password;
        this.role = role;
    }

    // Method untuk mengecek kecocokan email dan password
    public boolean login(String email, String password) {
        return this.email.equals(email) && this.password.equals(password);
    }

    public void logout() {
        // Implementasi logout bisa ditaruh di sisi GUI (View) dengan menutup frame
    }

    // Getter untuk atribut encapsulation
    public int getUserId() { return userId; }
    public String getNama() { return nama; }
    public String getEmail() { return email; }
    public String getPassword() { return password; }
    public String getRole() { return role; }
}""",

    "Customer.java": """package tubes.model;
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
}""",

    "Staff.java": """package tubes.model;

/**
 * Class Staff merepresentasikan pegawai.
 * Merupakan perantara dari User untuk Admin dan Marketing.
 */
public class Staff extends User {
    protected String jabatan; // Posisi kerja

    public Staff(int userId, String nama, String email, String password, String role, String jabatan) {
        super(userId, nama, email, password, role);
        this.jabatan = jabatan;
    }

    public void updateData(String jabatan) {
        this.jabatan = jabatan;
    }

    public String getJabatan() { return jabatan; }
}""",

    "Admin.java": """package tubes.model;

/**
 * Class Admin bertugas membuat WorkOrder dan mengelola alur produksi.
 * Turunan dari Staff.
 */
public class Admin extends Staff {
    public Admin(int userId, String nama, String email, String password) {
        super(userId, nama, email, password, "Admin", "Administrator");
    }

    // Mengubah Order yang masuk menjadi WorkOrder
    public WorkOrder createWorkOrder(Order orderData, String detail, String deadline) {
        WorkOrder wo = new WorkOrder(DataStore.generateWoId(), detail, deadline, "Pending", orderData);
        orderData.updateStatus("WorkOrder Created"); // Update status tracking order
        return wo;
    }

    // Mengubah status WorkOrder (misal menjadi Completed)
    public void updateWorkOrder(WorkOrder wo, String status) {
        wo.updateStatus(status);
    }

    public void deleteWorkOrder(WorkOrder wo) {
        wo.updateStatus("Cancelled");
    }

    // Membuat QRCode untuk tracking
    public QRCode generateQRCode(WorkOrder wo) {
        // Membuat string kode berdasarkan ID WorkOrder
        String code = "QR-TRACK-" + wo.getWoId();
        // URL asli generator API dari kode di atas
        String url = "https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=" + code;
        QRCode qr = new QRCode(code, url);
        wo.setQrCode(qr);
        return qr;
    }
}""",

    "Marketing.java": """package tubes.model;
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
}""",

    "DataStore.java": """package tubes.model;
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
}""",

    "Order.java": """package tubes.model;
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
}""",

    "OrderTracking.java": """package tubes.model;
import java.util.Date;

/**
 * Class OrderTracking bertugas mencatat progress dan riwayat pemesanan secara transparan untuk customer.
 */
public class OrderTracking {
    private int trackingId;
    private String progress;
    private Date lastUpdate;

    public OrderTracking(int trackingId, String progress, Date lastUpdate) {
        this.trackingId = trackingId;
        this.progress = progress;
        this.lastUpdate = lastUpdate;
    }

    public void setProgress(String progress, Date lastUpdate) {
        this.progress = progress;
        this.lastUpdate = lastUpdate;
    }

    public String viewProgress() {
        return "Progress: " + progress + " (Diperbarui pada: " + lastUpdate.toString() + ")";
    }

    public String getProgress() { return progress; }
    public Date getLastUpdate() { return lastUpdate; }
}""",

    "WorkOrder.java": """package tubes.model;
import java.util.ArrayList;
import java.util.List;

/**
 * Class WorkOrder adalah bentuk perintah kerja yang dibuat oleh admin 
 * sebagai dasar proses produksi.
 */
public class WorkOrder {
    private int woId;
    private String detail;
    private String deadline;
    private String status;
    private Order order;
    private QRCode qrCode;
    private List<ProductionTask> tasks; // Task dibagi kecil-kecil

    public WorkOrder(int woId, String detail, String deadline, String status, Order order) {
        this.woId = woId;
        this.detail = detail;
        this.deadline = deadline;
        this.status = status;
        this.order = order;
        this.tasks = new ArrayList<>();
    }

    public void updateStatus(String status) {
        this.status = status;
    }

    public void addTask(ProductionTask task) {
        this.tasks.add(task);
    }

    public int getWoId() { return woId; }
    public String getDetail() { return detail; }
    public String getDeadline() { return deadline; }
    public String getStatus() { return status; }
    public Order getOrder() { return order; }
    public QRCode getQrCode() { return qrCode; }
    public void setQrCode(QRCode qrCode) { this.qrCode = qrCode; }
    public List<ProductionTask> getTasks() { return tasks; }
}""",

    "QRCode.java": """package tubes.model;

/**
 * Class QRCode menyimpan kode unik referensi tracking dan URL gambarnya.
 */
public class QRCode {
    private String code; // Contoh: QR-TRACK-1
    private String url;  // URL API eksternal yang merender gambar QR

    public QRCode(String code, String url) {
        this.code = code;
        this.url = url;
    }

    public String getCode() { return code; }
    public String getUrl() { return url; }
}""",

    "ProductionTask.java": """package tubes.model;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;

/**
 * ProductionTask adalah tugas spesifik turunan dari WorkOrder untuk pengerjaan produksi.
 */
public class ProductionTask {
    private int taskId;
    private String namaTask;
    private String status;
    private int progress;
    private Date updatedAt;
    private List<WorkOrderStatusHistory> history; // Relasi riwayat status
    private WorkOrder workOrder;

    public ProductionTask(int taskId, String namaTask, WorkOrder workOrder) {
        this.taskId = taskId;
        this.namaTask = namaTask;
        this.status = "Pending";
        this.progress = 0;
        this.updatedAt = new Date();
        this.history = new ArrayList<>();
        this.workOrder = workOrder;
    }

    public void updateProgress(int progress, String status) {
        this.progress = progress;
        this.status = status;
        this.updatedAt = new Date();
        
        // Simpan log ke WorkOrderStatusHistory otomatis
        WorkOrderStatusHistory newHistory = new WorkOrderStatusHistory(DataStore.generateHistoryId(), status, new Date());
        this.history.add(newHistory);
        
        // Update Order Tracking based on task progress
        this.workOrder.getOrder().getTracking().setProgress("Task " + namaTask + " sekarang: " + status + " (" + progress + "%)", new Date());
    }

    public int getTaskId() { return taskId; }
    public String getNamaTask() { return namaTask; }
    public String getStatus() { return status; }
    public int getProgress() { return progress; }
    public Date getUpdatedAt() { return updatedAt; }
    public List<WorkOrderStatusHistory> getHistory() { return history; }
}""",

    "WorkOrderStatusHistory.java": """package tubes.model;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;

/**
 * Menyimpan riwayat perubahan status WorkOrder dan Attachment pendukungnya.
 */
public class WorkOrderStatusHistory {
    private int historyId;
    private String status;
    private Date changedAt;
    private List<Attachment> attachments;

    public WorkOrderStatusHistory(int historyId, String status, Date changedAt) {
        this.historyId = historyId;
        this.status = status;
        this.changedAt = changedAt;
        this.attachments = new ArrayList<>();
    }

    public void addAttachment(Attachment attachment) {
        this.attachments.add(attachment);
    }

    public String getStatus() { return status; }
    public Date getChangedAt() { return changedAt; }
    public List<Attachment> getAttachments() { return attachments; }
}""",

    "Attachment.java": """package tubes.model;

/**
 * Menyimpan data file lampiran (gambar/dokumen).
 */
public class Attachment {
    private int fileId;
    private String fileName;

    public Attachment(int fileId, String fileName) {
        this.fileId = fileId;
        this.fileName = fileName;
    }

    public void upload() {
        // Dummy upload implementation
    }
    public String getFileName() { return fileName; }
}""",

    "Invoice.java": """package tubes.model;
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
}""",

    "PaymentDetail.java": """package tubes.model;

/**
 * Rincian harga tiap item pada sebuah invoice
 */
public class PaymentDetail {
    private int detailId;
    private String namaItem;
    private double harga;

    public PaymentDetail(int detailId, String namaItem, double harga) {
        this.detailId = detailId;
        this.namaItem = namaItem;
        this.harga = harga;
    }

    public String getNamaItem() { return namaItem; }
    public double getHarga() { return harga; }
}""",

    "Payment.java": """package tubes.model;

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
}"""
}

for filename, content in models.items():
    with open(os.path.join(src_dir, filename), "w", encoding='utf-8') as f:
        f.write(content)

print("Models created successfully with comments.")
