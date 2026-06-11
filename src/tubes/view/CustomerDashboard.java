package tubes.view;
import javax.swing.*;
import java.awt.*;
import java.net.URL;
import tubes.model.*;

/**
 * CustomerDashboard digunakan pelanggan untuk melihat order
 * dan memonitor / tracking progress menggunakan QR Code.
 */
public class CustomerDashboard extends JFrame {
    private Customer customer;

    public CustomerDashboard(Customer customer) {
        this.customer = customer;
        setTitle("Customer Dashboard - " + customer.getNama());
        setSize(500, 400);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        JTabbedPane tabs = new JTabbedPane();
        tabs.addTab("My Orders", createOrdersPanel());
        tabs.addTab("Track Order (QR)", createTrackPanel());
        add(tabs);
        
        // Menu bar untuk logout
        JMenuBar mb = new JMenuBar();
        JMenu menu = new JMenu("Account");
        JMenuItem logout = new JMenuItem("Logout");
        logout.addActionListener(e -> {
            dispose();
            new LoginFrame().setVisible(true);
        });
        menu.add(logout);
        mb.add(menu);
        setJMenuBar(mb);
    }

    private JPanel createOrdersPanel() {
        JPanel panel = new JPanel(new BorderLayout());
        JTextArea area = new JTextArea();
        area.setEditable(false);

        JButton refreshBtn = new JButton("Refresh");
        refreshBtn.addActionListener(e -> {
            area.setText("");
            for (Order o : customer.getOrders()) {
                area.append("Order #" + o.getOrderId() + " - " + o.getDeskripsi() + " [" + o.getStatus() + "]\n");
            }
        });

        panel.add(new JScrollPane(area), BorderLayout.CENTER);
        panel.add(refreshBtn, BorderLayout.NORTH);
        return panel;
    }

    private JPanel createTrackPanel() {
        JPanel panel = new JPanel(new BorderLayout());
        
        JPanel top = new JPanel();
        JTextField qrField = new JTextField(15);
        top.add(new JLabel("Ketik Kode QR (Misal: QR-TRACK-1):"));
        top.add(qrField);
        
        JButton trackBtn = new JButton("Track");
        top.add(trackBtn);
        
        JTextArea area = new JTextArea();
        area.setEditable(false);
        
        trackBtn.addActionListener(e -> {
            String qr = qrField.getText();
            boolean found = false;
            
            // Mencocokkan inputan kode dengan kode dari API QR Code WorkOrder
            for (WorkOrder wo : DataStore.workOrders) {
                if (wo.getQrCode() != null && wo.getQrCode().getCode().equals(qr)) {
                    area.setText("=== TRACKING ORDER #" + wo.getOrder().getOrderId() + " ===\n");
                    area.append(wo.getOrder().getTracking().viewProgress() + "\n\n");
                    
                    // Menampilkan QR Code image ulang untuk customer
                    try {
                        ImageIcon icon = new ImageIcon(new URL(wo.getQrCode().getUrl()));
                        JOptionPane.showMessageDialog(this, 
                            "Kode ini asli. Berikut preview gambarnya.", 
                            "QR Valid", JOptionPane.INFORMATION_MESSAGE, icon);
                    } catch (Exception ex) {}

                    found = true;
                    break;
                }
            }
            if (!found) area.setText("QR Code tidak valid atau tidak ditemukan di sistem!");
        });

        panel.add(top, BorderLayout.NORTH);
        panel.add(new JScrollPane(area), BorderLayout.CENTER);
        return panel;
    }
}