package tubes.model;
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
}