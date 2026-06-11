package tubes.model;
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
}