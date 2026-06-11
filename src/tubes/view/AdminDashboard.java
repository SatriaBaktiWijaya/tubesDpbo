package tubes.view;
import javax.swing.*;
import java.awt.*;
import java.net.URL;
import tubes.model.*;

/**
 * AdminDashboard menangani Order masuk menjadi WorkOrder,
 * serta melihat dan menggenerate QR Code asli.
 */
public class AdminDashboard extends JFrame {
    private Admin admin;

    public AdminDashboard(Admin admin) {
        this.admin = admin;
        setTitle("Admin Dashboard - " + admin.getNama());
        setSize(600, 400);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        JTabbedPane tabs = new JTabbedPane();
        tabs.addTab("Manage Orders", createOrderPanel());
        tabs.addTab("WorkOrders", createWOPanel());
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

    private JPanel createOrderPanel() {
        JPanel panel = new JPanel(new BorderLayout());
        JTextArea area = new JTextArea();
        area.setEditable(false);

        JButton refreshBtn = new JButton("Refresh");
        refreshBtn.addActionListener(e -> {
            area.setText("");
            for (Order o : DataStore.orders) {
                area.append("Order #" + o.getOrderId() + " - " + o.getDeskripsi() + " [" + o.getStatus() + "]\n");
            }
        });

        JPanel bottom = new JPanel();
        JTextField orderIdField = new JTextField(5);
        bottom.add(new JLabel("Order ID:"));
        bottom.add(orderIdField);

        JButton createWoBtn = new JButton("Create WorkOrder");
        createWoBtn.addActionListener(e -> {
            try {
                int oid = Integer.parseInt(orderIdField.getText());
                Order target = null;
                for (Order o : DataStore.orders) {
                    if (o.getOrderId() == oid) target = o;
                }
                if (target != null) {
                    // Admin membuat WorkOrder dari Order
                    WorkOrder wo = admin.createWorkOrder(target, target.getDeskripsi(), "2026-12-31");
                    DataStore.workOrders.add(wo);
                    
                    // Generate QR Code untuk tracking
                    admin.generateQRCode(wo);
                    
                    // Menampilkan Pop-Up QR Code asli menggunakan URL
                    try {
                        URL qrUrl = new URL(wo.getQrCode().getUrl());
                        ImageIcon icon = new ImageIcon(qrUrl);
                        JOptionPane.showMessageDialog(this, 
                            "WorkOrder Berhasil Dibuat!\nSimpan Kode ini: " + wo.getQrCode().getCode(), 
                            "QR Code Tracking", 
                            JOptionPane.INFORMATION_MESSAGE, icon);
                    } catch (Exception ex) {
                        JOptionPane.showMessageDialog(this, "Berhasil dibuat! Gagal meload gambar QR dari internet.");
                    }
                }
            } catch(Exception ex) { JOptionPane.showMessageDialog(this, "Error input ID"); }
        });
        bottom.add(createWoBtn);

        panel.add(new JScrollPane(area), BorderLayout.CENTER);
        panel.add(refreshBtn, BorderLayout.NORTH);
        panel.add(bottom, BorderLayout.SOUTH);
        return panel;
    }

    private JPanel createWOPanel() {
        JPanel panel = new JPanel(new BorderLayout());
        JTextArea area = new JTextArea();
        area.setEditable(false);

        JButton refreshBtn = new JButton("Refresh");
        refreshBtn.addActionListener(e -> {
            area.setText("");
            for (WorkOrder wo : DataStore.workOrders) {
                area.append("WO #" + wo.getWoId() + " - " + wo.getDetail() + " [" + wo.getStatus() + "] (Code: " + wo.getQrCode().getCode() + ")\n");
            }
        });

        JPanel bottom = new JPanel();
        JTextField woIdField = new JTextField(5);
        bottom.add(new JLabel("WO ID:"));
        bottom.add(woIdField);

        JButton finishBtn = new JButton("Mark Completed");
        finishBtn.addActionListener(e -> {
            try {
                int wid = Integer.parseInt(woIdField.getText());
                for (WorkOrder wo : DataStore.workOrders) {
                    if (wo.getWoId() == wid) {
                        admin.updateWorkOrder(wo, "Completed");
                        wo.getOrder().updateStatus("Selesai (Siap Dikirim)");
                        JOptionPane.showMessageDialog(this, "WO Selesai diproduksi!");
                        break;
                    }
                }
            } catch(Exception ex) {}
        });
        bottom.add(finishBtn);

        panel.add(new JScrollPane(area), BorderLayout.CENTER);
        panel.add(refreshBtn, BorderLayout.NORTH);
        panel.add(bottom, BorderLayout.SOUTH);
        return panel;
    }
}