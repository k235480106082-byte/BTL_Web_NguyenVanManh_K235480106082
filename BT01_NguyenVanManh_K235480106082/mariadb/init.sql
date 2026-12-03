-- Khởi tạo bảng dữ liệu mẫu cho học phần Lập trình Web
-- Sinh viên thực hiện: Nguyễn Văn Mạnh - MSSV: K235480106082 - Lớp: K59KTP

CREATE TABLE IF NOT EXISTS sinh_vien (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mssv VARCHAR(20) NOT NULL UNIQUE,
    ho_ten VARCHAR(100) NOT NULL,
    lop VARCHAR(30) NOT NULL,
    diem_he_10 DECIMAL(4,2) NOT NULL,
    xep_loai VARCHAR(30) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT IGNORE INTO sinh_vien (mssv, ho_ten, lop, diem_he_10, xep_loai) VALUES
('K235480106082', 'Nguyễn Văn Mạnh', 'K59KTP', 9.00, 'Giỏi'),
('K235480106001', 'Nguyễn Văn An', 'K59 KMT.K01', 8.50, 'Giỏi'),
('K235480106002', 'Trần Thị Bình', 'K59 KMT.K01', 7.50, 'Khá'),
('K235480106003', 'Lê Minh David', 'K59 KMT.K02', 6.50, 'Trung bình');
