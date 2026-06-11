package tubes;
import tubes.model.DataStore;
import tubes.view.LoginFrame;
import javax.swing.SwingUtilities;

/**
 * Main Class (Entry Point) Aplikasi Sistem Informasi PT. Alexander Cipta Karya
 */
public class Main {
    public static void main(String[] args) {
        // 1. Inisialisasi Mock Database (Data Sementara)
        DataStore.initData();
        
        // 2. Memulai thread Java Swing GUI
        SwingUtilities.invokeLater(() -> {
            // Membuka Frame Layar Login pertama kali
            new LoginFrame().setVisible(true);
        });
    }
}