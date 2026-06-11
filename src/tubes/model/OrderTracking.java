package tubes.model;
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
}