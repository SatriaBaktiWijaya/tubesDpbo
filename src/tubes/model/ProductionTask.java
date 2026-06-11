package tubes.model;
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
}