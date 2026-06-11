package tubes.model;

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
}