import os

view_dir = r"d:\COOLYEAH\Semester 2\DePeBeOw\Code\tubes\src\tubes\view"
main_dir = r"d:\COOLYEAH\Semester 2\DePeBeOw\Code\tubes\src\tubes"
os.makedirs(view_dir, exist_ok=True)
os.makedirs(main_dir, exist_ok=True)

views = {
    "LoginFrame.java": """package tubes.view;
import javax.swing.*;
import java.awt.*;
import tubes.model.*;

/**
 * LoginFrame adalah layar utama untuk Autentikasi User.
 * Menghubungkan user dengan dashboard masing-masing.
 */
public class LoginFrame extends JFrame {
    public LoginFrame() {
        setTitle("Login - PT. Alexander Cipta Karya");
        setSize(300, 200);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null); // Menaruh window di tengah layar

        JPanel panel = new JPanel(new GridLayout(3, 2, 10, 10));
        panel.setBorder(BorderFactory.createEmptyBorder(20, 20, 20, 20));

        panel.add(new JLabel("Email:"));
        JTextField emailField = new JTextField();
        panel.add(emailField);

        panel.add(new JLabel("Password:"));
        JPasswordField passField = new JPasswordField();
        panel.add(passField);

        JButton loginBtn = new JButton("Login");
        loginBtn.addActionListener(e -> {
            String email = emailField.getText();
            String pass = new String(passField.getPassword());
            boolean found = false;

            // Mengecek apakah ada user di DataStore yang cocok
            for (User u : DataStore.users) {
                if (u.login(email, pass)) {
                    found = true;
                    dispose(); // Menutup layar login
                    
                    // Membuka dashboard sesuai Role (Polymorphism & Inheritance)
                    if (u instanceof Admin) new AdminDashboard((Admin) u).setVisible(true);
                    else if (u instanceof Marketing) new MarketingDashboard((Marketing) u).setVisible(true);
                    else if (u instanceof Customer) new CustomerDashboard((Customer) u).setVisible(true);
                    break;
                }
            }
            if (!found) JOptionPane.showMessageDialog(this, "Login Gagal! Email/Pass salah.");
        });

        panel.add(new JLabel());
        panel.add(loginBtn);
        add(panel);
    }
}""",

    "AdminDashboard.java": """package tubes.view;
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
                area.append("Order #" + o.getOrderId() + " - " + o.getDeskripsi() + " [" + o.getStatus() + "]\\n");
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
                            "WorkOrder Berhasil Dibuat!\\nSimpan Kode ini: " + wo.getQrCode().getCode(), 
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
                area.append("WO #" + wo.getWoId() + " - " + wo.getDetail() + " [" + wo.getStatus() + "] (Code: " + wo.getQrCode().getCode() + ")\\n");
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
}""",

    "MarketingDashboard.java": """package tubes.view;
import javax.swing.*;
import java.awt.*;
import tubes.model.*;

/**
 * MarketingDashboard digunakan oleh staff Marketing 
 * untuk memasukkan Order pesanan dari pelanggan.
 */
public class MarketingDashboard extends JFrame {
    private Marketing marketing;

    public MarketingDashboard(Marketing marketing) {
        this.marketing = marketing;
        setTitle("Marketing Dashboard - " + marketing.getNama());
        setSize(500, 300);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        JPanel panel = new JPanel(new GridLayout(4, 2, 10, 10));
        panel.setBorder(BorderFactory.createEmptyBorder(20, 20, 20, 20));

        panel.add(new JLabel("Customer ID (Contoh: 3):"));
        JTextField cidField = new JTextField();
        panel.add(cidField);

        panel.add(new JLabel("Deskripsi Pesanan:"));
        JTextArea descArea = new JTextArea();
        panel.add(new JScrollPane(descArea));

        JButton inputBtn = new JButton("Input Order");
        inputBtn.addActionListener(e -> {
            try {
                int cid = Integer.parseInt(cidField.getText());
                Customer target = null;
                
                // Mencari apakah customer ID terdaftar
                for (User u : DataStore.users) {
                    if (u instanceof Customer && u.getUserId() == cid) target = (Customer) u;
                }
                
                if (target != null) {
                    Order o = marketing.inputOrder(target, descArea.getText());
                    JOptionPane.showMessageDialog(this, "Order Berhasil Dimasukkan! Order ID: " + o.getOrderId());
                } else {
                    JOptionPane.showMessageDialog(this, "Customer tidak ditemukan!");
                }
            } catch(Exception ex) { JOptionPane.showMessageDialog(this, "Error input data"); }
        });

        panel.add(new JLabel());
        panel.add(inputBtn);
        add(panel);
        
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
}""",

    "CustomerDashboard.java": """package tubes.view;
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
                area.append("Order #" + o.getOrderId() + " - " + o.getDeskripsi() + " [" + o.getStatus() + "]\\n");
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
                    area.setText("=== TRACKING ORDER #" + wo.getOrder().getOrderId() + " ===\\n");
                    area.append(wo.getOrder().getTracking().viewProgress() + "\\n\\n");
                    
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
}"""
}

for filename, content in views.items():
    with open(os.path.join(view_dir, filename), "w", encoding='utf-8') as f:
        f.write(content)

with open(os.path.join(main_dir, "Main.java"), "w", encoding='utf-8') as f:
    f.write("""package tubes;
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
}""")

print("Views and Main created successfully with comments and actual QR.")
