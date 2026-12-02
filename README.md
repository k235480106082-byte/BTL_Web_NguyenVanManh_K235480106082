# BÀI TẬP LỚN — HỌC PHẦN: LẬP TRÌNH WEB

## THÔNG TIN SINH VIÊN THỰC HIỆN

| Thông tin | Nội dung |
|---|---|
| **Họ và tên sinh viên** | Nguyễn Văn Mạnh |
| **Mã sinh viên (MSSV)** | K235480106082 |
| **Lớp** | 59KMT |
| **Tên học phần** | Lập trình Web |
| **Giảng viên hướng dẫn** | Đỗ Duy Cốp |
| **Tên dự án (Project Name)** | `BTL_Web_NguyenVanManh_K235480106082` |
| **Tên miền triển khai thực tế** | `https://web1.nguyenmanh05.id.vn` · `https://web2.nguyenmanh05.id.vn` · `https://web1.nguyenmanh05.id.vn/bt2/` |
| **Kho lưu trữ GitHub (Public)** | https://github.com/k235480106082-byte/BTL_Web_NguyenVanManh_K235480106082 |

---

## MỤC LỤC

1. [Tổng quan dự án và cấu trúc thư mục](#1-tổng-quan-dự-án-và-cấu-trúc-thư-mục)
2. [Bài tập 1: Xây dựng hạ tầng máy chủ và triển khai đa tên miền (Multi-domain Hosting)](#2-bài-tập-1-xây-dựng-hạ-tầng-máy-chủ-và-triển-khai-đa-tên-miền-multi-domain-hosting)
   - [2.1. Thiết lập môi trường hệ điều hành Linux (WSL2)](#21-thiết-lập-môi-trường-hệ-điều-hành-linux-wsl2)
   - [2.2. Cài đặt Docker và Docker Compose](#22-cài-đặt-docker-và-docker-compose)
   - [2.3. Triển khai hệ thống Microservices với `docker-compose.yml`](#23-triển-khai-hệ-thống-microservices-với-docker-composeyml)
   - [2.4. Cấu hình Nginx Reverse Proxy & Virtual Host (02 website / 02 domain)](#24-cấu-hình-nginx-reverse-proxy--virtual-host-02-website--02-domain)
   - [2.5. Triển khai tên miền thật công khai ra Internet qua Cloudflare Tunnel](#25-triển-khai-tên-miền-thật-công-khai-ra-internet-qua-cloudflare-tunnel)
   - [2.6. Minh chứng kiểm thử vận hành thực tế Bài tập 1](#26-minh-chứng-kiểm-thử-vận-hành-thực-tế-bài-tập-1)
   - [2.7. Tổng kết và bài học kinh nghiệm (Bài tập 1)](#27-tổng-kết-và-bài-học-kinh-nghiệm-bài-tập-1)
3. [Bài tập 2: Xây dựng và tích hợp dịch vụ RESTful API (Kế thừa hạ tầng Bài tập 1)](#3-bài-tập-2-xây-dựng-và-tích-hợp-dịch-vụ-restful-api-kế-thừa-hạ-tầng-bài-tập-1)
   - [3.1. Kiến trúc tổng thể kế thừa hạ tầng Bài tập 1](#31-kiến-trúc-tổng-thể-kế-thừa-hạ-tầng-bài-tập-1)
   - [3.2. Phát triển Backend RESTful API bằng Node-RED](#32-phát-triển-backend-restful-api-bằng-node-red)
   - [3.3. Định tuyến API qua Nginx Reverse Proxy (Xử lý CORS & Mixed Content)](#33-định-tuyến-api-qua-nginx-reverse-proxy-xử-lý-cors--mixed-content)
   - [3.4. Tích hợp Frontend HTML/JavaScript (`fetch` API)](#34-tích-hợp-frontend-htmljavascript-fetch-api)
   - [3.5. Minh chứng kiểm thử vận hành thực tế Bài tập 2 qua tên miền thật](#35-minh-chứng-kiểm-thử-vận-hành-thực-tế-bài-tập-2-qua-tên-miền-thật)
   - [3.6. Tổng kết và bài học kinh nghiệm (Bài tập 2)](#36-tổng-kết-và-bài-học-kinh-nghiệm-bài-tập-2)
4. [Hướng dẫn triển khai và tái lập hệ thống](#4-hướng-dẫn-triển-khai-và-tái-lập-hệ-thống)

---

## 1. Tổng quan dự án và cấu trúc thư mục

Dự án thực hiện đầy đủ 02 bài tập của học phần **Lập trình Web**, trong đó Bài tập 2 kế thừa trực tiếp hạ tầng container, mạng nội bộ, Reverse Proxy Nginx và Cloudflare Tunnel của Bài tập 1. Toàn bộ tên dự án, thư mục làm việc, tên container và giao diện các website đều chứa đầy đủ thông tin định danh sinh viên **Nguyễn Văn Mạnh — MSSV: K235480106082 — Lớp: 59KMT**.

```text
BTL_Web_NguyenVanManh_K235480106082/
├── README.md                                       # Báo cáo Bài tập lớn (Markdown)
├── .gitignore                                      # Loại trừ .env và các file nhạy cảm
├── images/                                         # Toàn bộ ảnh chụp màn hình minh chứng (Full-screen)
│   ├── 01_wsl_docker_version.png
│   ├── 02_docker_compose_ps.png
│   ├── 03_cloudflare_tunnel_status.png
│   ├── 04_web1_domain_browser.png
│   ├── 05_web2_domain_browser.png
│   ├── 06_phpmyadmin_mariadb.png
│   ├── 07_nodered_api_flows.png
│   ├── 08_api_json_endpoint.png
│   ├── 09_bt2_frontend_students_rank.png
│   └── 10_bt2_api_validation_error.png
├── BT01_NguyenVanManh_K235480106082/               # Hạ tầng Microservices Bài tập 1 (tích hợp chạy Bài 2)
│   ├── docker-compose.yml                          # Điều phối 5 dịch vụ + tunnel
│   ├── .env.example                                # Mẫu biến môi trường (mật khẩu DB, Tunnel Token)
│   ├── .gitignore
│   ├── cloudflared/
│   │   └── config.example.yml                      # Cấu hình ingress mẫu Cloudflare Tunnel
│   ├── mariadb/
│   │   └── init.sql                                # Khởi tạo bảng web_lab.sinh_vien
│   ├── nginx/
│   │   └── conf.d/
│   │       └── default.conf                        # Virtual Host 2 website + Reverse Proxy API/PMA/Node-RED
│   ├── nodered/
│   │   └── flows.json                              # Flow Demo (BT1) + RESTful API Students & Rank (BT2)
│   ├── website1/                                   # Website 1: Student Portal (web1.nguyenmanh05.id.vn)
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   └── website2/                                   # Website 2: Technology Hub (web2.nguyenmanh05.id.vn)
│       ├── index.html
│       ├── style.css
│       └── script.js
├── BT02_NguyenVanManh_K235480106082/               # Mã nguồn giao diện & cấu hình độc lập Bài tập 2
│   ├── docker-compose.yml
│   ├── .env.example
│   ├── nginx/conf.d/default.conf
│   ├── nodered/flows.json
│   └── web/                                        # Frontend gọi RESTful API bằng JavaScript fetch
│       ├── index.html
│       ├── style.css
│       └── script.js
└── tools/
    └── export_pdf.py                               # Công cụ xuất README.md + ảnh sang PDF chuẩn in ấn
```

---

## 2. Bài tập 1: Xây dựng hạ tầng máy chủ và triển khai đa tên miền (Multi-domain Hosting)

### 2.1. Thiết lập môi trường hệ điều hành Linux (WSL2)

Để khởi tạo môi trường ảo hóa Linux OS gọn nhẹ, ổn định và tích hợp tốt với Docker trên Windows 11, hệ thống sử dụng **WSL2 (Windows Subsystem for Linux 2)** cùng bản phân phối **Ubuntu Linux**.

**Các bước thiết lập:**
1. Kích hoạt tính năng Virtual Machine Platform và Windows Subsystem for Linux trên Windows 11.
2. Cài đặt WSL2 với Ubuntu làm bản phân phối mặc định:
   ```powershell
   wsl --install -d Ubuntu
   wsl --set-default-version 2
   ```
3. Kiểm tra trạng thái bản phân phối và phiên bản Linux kernel:
   ```powershell
   wsl -l -v
   wsl uname -a
   ```

### 2.2. Cài đặt Docker và Docker Compose

1. Cài đặt **Docker Desktop** với backend **WSL2**, bật tích hợp WSL Integration cho bản phân phối Ubuntu.
2. Kiểm tra phiên bản Docker Engine và Docker Compose plugin hoạt động ổn định:
   ```bash
   docker --version
   docker compose version
   ```

![Kiểm tra môi trường WSL2, Docker Engine và Docker Compose](images/01_wsl_docker_version.png)
*Hình 1.1: Minh chứng thiết lập môi trường WSL2 Ubuntu và cài đặt Docker Engine / Docker Compose thành công.*

---

### 2.3. Triển khai hệ thống Microservices với `docker-compose.yml`

Toàn bộ 05 nhóm dịch vụ cốt lõi được định nghĩa trong tệp `BT01_NguyenVanManh_K235480106082/docker-compose.yml` dưới tên dự án `btl-web-nguyenvanmanh-k235480106082`, giao tiếp nội bộ qua bridge network `btl-nguyenvanmanh-network` và lưu trữ bền vững bằng Named Volumes.

| STT | Dịch vụ | Image | Container Name | Vai trò | Cổng (Port) |
|---|---|---|---|---|---|
| 1 | `nginx` | `nginx:alpine` | `btl-nguyenvanmanh-nginx` | Reverse Proxy, Virtual Host 2 website & định tuyến `/api/` | `80:80` |
| 2 | `nodered` | `nodered/node-red:latest` | `btl-nguyenvanmanh-nodered` | Flow Engine & Backend RESTful API | `1880:1880` |
| 3 | `mariadb` | `mariadb:11` | `btl-nguyenvanmanh-mariadb` | Hệ quản trị CSDL `web_lab` | Nội bộ (`3306`, không expose) |
| 4 | `phpmyadmin` | `phpmyadmin/phpmyadmin:latest` | `btl-nguyenvanmanh-phpmyadmin` | Giao diện web quản trị MariaDB | Nội bộ (`80`, qua Nginx proxy) |
| 5 | `cloudflared` | `cloudflare/cloudflared:latest` | `btl-nguyenvanmanh-cloudflared` (+ `web2`) | Tạo kết nối Cloudflare Tunnel ra Internet | Outbound QUIC (không cần mở port router) |

**Đoạn mã cấu hình tiêu biểu — `BT01_NguyenVanManh_K235480106082/docker-compose.yml`:**

```yaml
name: btl-web-nguyenvanmanh-k235480106082

services:
  nginx:
    image: nginx:alpine
    container_name: btl-nguyenvanmanh-nginx
    ports:
      - "80:80"
    volumes:
      - ./nginx/conf.d:/etc/nginx/conf.d:ro
      - ./website1:/var/www/website1:ro
      - ./website2:/var/www/website2:ro
      - ../BT02_NguyenVanManh_K235480106082/web:/var/www/bt2:ro
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    depends_on:
      - nodered
      - phpmyadmin

  nodered:
    image: nodered/node-red:latest
    container_name: btl-nguyenvanmanh-nodered
    ports:
      - "1880:1880"
    volumes:
      - nodered_data:/data
      - ./nodered/flows.json:/data/flows.json
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    environment:
      - TZ=${TZ:-Asia/Ho_Chi_Minh}

  mariadb:
    image: mariadb:11
    container_name: btl-nguyenvanmanh-mariadb
    volumes:
      - mariadb_data:/var/lib/mysql
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    environment:
      - MARIADB_DATABASE=web_lab
      - MARIADB_USER=webuser
      - MARIADB_PASSWORD=${MARIADB_PASSWORD}
      - MARIADB_ROOT_PASSWORD=${MARIADB_ROOT_PASSWORD}
      - TZ=${TZ:-Asia/Ho_Chi_Minh}

  phpmyadmin:
    image: phpmyadmin/phpmyadmin:latest
    container_name: btl-nguyenvanmanh-phpmyadmin
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    depends_on:
      - mariadb
    environment:
      - PMA_HOST=mariadb
      - PMA_PORT=3306
      - PMA_USER=webuser
      - PMA_PASSWORD=${MARIADB_PASSWORD}
      - MYSQL_ROOT_PASSWORD=${MARIADB_ROOT_PASSWORD}
      - UPLOAD_LIMIT=100M

  cloudflared:
    image: cloudflare/cloudflared:latest
    container_name: btl-nguyenvanmanh-cloudflared
    command: tunnel --no-autoupdate run --token ${CLOUDFLARE_TUNNEL_TOKEN}
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    profiles:
      - tunnel
    depends_on:
      - nginx

  cloudflared-web2:
    image: cloudflare/cloudflared:latest
    container_name: btl-nguyenvanmanh-cloudflared-web2
    command: tunnel --no-autoupdate run --token ${CLOUDFLARE_TUNNEL_TOKEN_WEB2}
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    profiles:
      - tunnel
    depends_on:
      - nginx

networks:
  btl-nguyenvanmanh-network:
    driver: bridge
    name: btl-nguyenvanmanh-network

volumes:
  mariadb_data:
    name: btl-nguyenvanmanh-mariadb-data
  nodered_data:
    name: btl-nguyenvanmanh-nodered-data
```

**Khởi chạy toàn bộ stack (bao gồm Cloudflare Tunnel):**
```bash
cd BT01_NguyenVanManh_K235480106082
docker compose --profile tunnel up -d
docker compose --profile tunnel ps
```

![Trạng thái các container Docker Compose đang hoạt động](images/02_docker_compose_ps.png)
*Hình 1.2: Kết quả lệnh `docker compose --profile tunnel ps` xác nhận toàn bộ các dịch vụ mang định danh sinh viên đang hoạt động ổn định.*

---

### 2.4. Cấu hình Nginx Reverse Proxy & Virtual Host (02 website / 02 domain)

Nginx sử dụng kỹ thuật **Name-based Virtual Hosting** đọc HTTP `Host` header để phân luồng độc lập yêu cầu tới từng thư mục website hoặc dịch vụ nội bộ:

- **`web1.nguyenmanh05.id.vn`** → Phục vụ Website 1 (**Student Portal**, thư mục `/var/www/website1`), đồng thời định tuyến `/bt2/` và `/api/` phục vụ Bài tập 2 kế thừa.
- **`web2.nguyenmanh05.id.vn`** → Phục vụ Website 2 (**Technology Hub**, thư mục `/var/www/website2`).
- **`api.nguyenmanh05.id.vn`** → Subdomain chuyên biệt cho giao diện & API Bài tập 2 (`/var/www/bt2` + `/api/`).
- **`phpmyadmin.local` / `pma.nguyenmanh05.id.vn`** → Reverse proxy tới `http://phpmyadmin:80`.
- **`nodered.local` / `nodered.nguyenmanh05.id.vn`** → Reverse proxy tới `http://nodered:1880` có hỗ trợ nâng cấp WebSocket (`Upgrade`, `Connection "upgrade"`).

Cả 02 website đều hiển thị rõ thông tin cá nhân sinh viên thực hiện (**Nguyễn Văn Mạnh — MSSV: K235480106082 — Lớp: 59KMT — Học phần: Lập trình Web — Giảng viên: Đỗ Duy Cốp**) ngay vùng đầu trang (Hero) và cuối trang (Footer).

**Đoạn mã cấu hình tiêu biểu — `BT01_NguyenVanManh_K235480106082/nginx/conf.d/default.conf`:**

```nginx
# Website 1: web1.nguyenmanh05.id.vn (Student Portal + tích hợp Bài tập 2)
server {
    listen 80;
    server_name web1.nguyenmanh05.id.vn;
    root /var/www/website1;
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }

    location = /bt2 {
        return 301 /bt2/;
    }

    location /bt2/ {
        alias /var/www/bt2/;
        index index.html;
        try_files $uri $uri/ /bt2/index.html;
    }

    location /api/ {
        proxy_pass http://nodered:1880;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
}

# Website 2: web2.nguyenmanh05.id.vn (Technology Hub)
server {
    listen 80;
    server_name web2.nguyenmanh05.id.vn;
    root /var/www/website2;
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }

    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
}
```

Kiểm tra cú pháp cấu hình Nginx trước khi nạp lại:
```bash
docker compose exec nginx nginx -t
```

---

### 2.5. Triển khai tên miền thật công khai ra Internet qua Cloudflare Tunnel

Hệ thống sử dụng tên miền thật **`nguyenmanh05.id.vn`** được quản lý DNS trực tiếp trên **Cloudflare**. Do máy chủ chạy trên máy cá nhân sau NAT/router gia đình, giải pháp **Cloudflare Tunnel (`cloudflared`)** được áp dụng để công khai dịch vụ an toàn mà không cần mở port (Port Forwarding) hay lộ IP WAN:

1. Trên **Cloudflare Zero Trust Dashboard → Networks → Tunnels**, khởi tạo Tunnel và cấu hình các **Public Hostname**:
   - `web1.nguyenmanh05.id.vn` → Service `http://nginx:80`
   - `web2.nguyenmanh05.id.vn` → Service `http://nginx:80`
   - (Tùy chọn bổ sung) `api.nguyenmanh05.id.vn` → Service `http://nginx:80`
2. Lưu Tunnel Token vào tệp `.env` (đã loại trừ trong `.gitignore`, không đưa lên GitHub).
3. Container `cloudflared` chủ động thiết lập kết nối mã hóa QUIC/TLS ra Cloudflare Edge, tự động cấp chứng chỉ HTTPS (SSL/TLS) cho toàn bộ tên miền phụ.

```text
Người dùng (Internet HTTPS)
        │
        ▼
Cloudflare Edge (DNS + SSL/TLS tự động)
        │  Encrypted Tunnel (QUIC)
        ▼
Container cloudflared (Docker Network)
        │  HTTP nội bộ
        ▼
Container nginx:80 (Virtual Host theo Host header)
   ├── web1.nguyenmanh05.id.vn       → /var/www/website1 (Student Portal)
   ├── web2.nguyenmanh05.id.vn       → /var/www/website2 (Technology Hub)
   ├── web1.nguyenmanh05.id.vn/bt2/  → /var/www/bt2 (Frontend API Bài tập 2)
   └── web1.nguyenmanh05.id.vn/api/  → http://nodered:1880 (RESTful API Bài tập 2)
```

![Trạng thái Cloudflare Tunnel Healthy trên Dashboard](images/03_cloudflare_tunnel_status.png)
*Hình 1.3: Bảng điều khiển Cloudflare Zero Trust xác nhận Tunnel hoạt động (Healthy) và định tuyến các tên miền phụ thật tới `http://nginx:80`.*

---

### 2.6. Minh chứng kiểm thử vận hành thực tế Bài tập 1

1. **Truy cập Website 1 (`https://web1.nguyenmanh05.id.vn`)** qua trình duyệt với HTTPS hợp lệ, hiển thị đầy đủ giao diện Student Portal và thông tin sinh viên Nguyễn Văn Mạnh (K235480106082 — 59KMT):

![Website 1 chạy thực tế trên domain web1.nguyenmanh05.id.vn](images/04_web1_domain_browser.png)
*Hình 1.4: Minh chứng Website 1 (`https://web1.nguyenmanh05.id.vn`) hoạt động thực tế trên trình duyệt (Full-screen kèm URL, Taskbar và ngày giờ hệ thống).*

2. **Truy cập Website 2 (`https://web2.nguyenmanh05.id.vn`)** độc lập với giao diện Technology Hub (dark mode) và thông tin cá nhân sinh viên:

![Website 2 chạy thực tế trên domain web2.nguyenmanh05.id.vn](images/05_web2_domain_browser.png)
*Hình 1.5: Minh chứng Website 2 (`https://web2.nguyenmanh05.id.vn`) hoạt động độc lập trên trình duyệt qua tên miền phụ thứ hai.*

3. **Kiểm thử dịch vụ MariaDB & phpMyAdmin**: Đăng nhập phpMyAdmin kết nối thành công tới container `mariadb` và cơ sở dữ liệu `web_lab`:

![phpMyAdmin kết nối thành công cơ sở dữ liệu MariaDB](images/06_phpmyadmin_mariadb.png)
*Hình 1.6: Minh chứng phpMyAdmin quản lý thành công cơ sở dữ liệu `web_lab` trên MariaDB.*

---

### 2.7. Tổng kết và bài học kinh nghiệm (Bài tập 1)

#### Các lỗi kỹ thuật đã gặp phải và phương pháp khắc phục

| STT | Lỗi kỹ thuật gặp phải | Nguyên nhân gốc rễ | Phương pháp khắc phục |
|---|---|---|---|
| 1 | Container `mariadb` liên tục restart (`Restarting`) ngay khi khởi động | Thiếu tệp `.env` hoặc chưa khai báo `MARIADB_ROOT_PASSWORD` khiến entrypoint của MariaDB từ chối khởi tạo DB. | Tạo `.env` từ `.env.example`, gán mật khẩu mạnh và khởi chạy lại bằng `docker compose up -d --force-recreate mariadb`. |
| 2 | `phpMyAdmin` báo lỗi *Connection refused* khi nối tới `localhost:3306` | Bên trong container, `localhost` trỏ về chính container phpMyAdmin chứ không phải container MariaDB. | Cấu hình biến môi trường `PMA_HOST=mariadb` (tên service trong cùng Docker bridge network `btl-nguyenvanmanh-network`) để tận dụng DNS nội bộ của Docker. |
| 3 | Truy cập 2 domain khác nhau nhưng đều trả về nội dung Website 1 | Thiếu block `server_name` khớp đúng tên miền phụ thật (chỉ cấu hình `student.local`) nên Nginx rơi về `default_server`. | Bổ sung tường minh các block `server_name web1.nguyenmanh05.id.vn;` và `server_name web2.nguyenmanh05.id.vn;`, kiểm tra bằng `nginx -t` và test qua `curl -H "Host: ..." http://localhost`. |
| 4 | Nginx không thể bind cổng `80` trên máy Windows | Một dịch vụ hệ thống (IIS / World Wide Web Publishing Service) đang chiếm cổng 80. | Kiểm tra bằng `netstat -ano \| findstr :80`, dừng dịch vụ chiếm cổng và khởi động lại container Nginx. |
| 5 | Nguy cơ lộ mật khẩu DB và Cloudflare Tunnel Token khi push lên GitHub Public | Nếu ghi trực tiếp mật khẩu/token vào `docker-compose.yml` sẽ bị công khai trên repository. | Tách toàn bộ thông tin nhạy cảm ra file `.env`, khai báo `.env` trong `.gitignore` và chỉ commit `.env.example` chứa placeholder. |

#### Kiến thức rút ra
- Hiểu rõ cơ chế điều phối đa container bằng **Docker Compose**: cô lập mạng bằng bridge network, phân giải tên dịch vụ nội bộ, duy trì dữ liệu bền vững với Named Volumes và nguyên tắc bảo mật hạn chế mở port không cần thiết (không expose MariaDB 3306 ra host).
- Nắm vững cách hoạt động của **Nginx Name-based Virtual Host** (dựa trên HTTP `Host` header) và vai trò của **Reverse Proxy**.
- Hiểu cách vận hành **Cloudflare Tunnel** để đưa hệ thống máy chủ nội bộ ra Internet với HTTPS hoàn chỉnh mà không phụ thuộc IP tĩnh hay cấu hình NAT trên router.

---

## 3. Bài tập 2: Xây dựng và tích hợp dịch vụ RESTful API (Kế thừa hạ tầng Bài tập 1)

### 3.1. Kiến trúc tổng thể kế thừa hạ tầng Bài tập 1

Bài tập 2 kế thừa hoàn toàn cụm container **Nginx + Node-RED + Cloudflare Tunnel** đã triển khai ở Bài tập 1:
- **Node-RED (`btl-nguyenvanmanh-nodered:1880`)** đóng vai trò Backend API Server xử lý logic bằng các node `http in` → `function` → `http response`.
- **Nginx (`btl-nguyenvanmanh-nginx:80`)** đóng vai trò Reverse Proxy: phục vụ giao diện Web Frontend (`/bt2/` trên `web1.nguyenmanh05.id.vn` hoặc `/` trên `api.nguyenmanh05.id.vn`) và chuyển tiếp mọi yêu cầu bắt đầu bằng `/api/` sang `http://nodered:1880`.
- **Trình duyệt (Frontend JS)** gọi API bằng `fetch('/api/...')` trên **cùng origin HTTPS** (`https://web1.nguyenmanh05.id.vn`), hoàn toàn không gặp lỗi **CORS** hay **Mixed Content**.

```text
Trình duyệt người dùng (HTTPS: https://web1.nguyenmanh05.id.vn/bt2/)
        │
        │  fetch("/api/students") & fetch("/api/rank?score=8.5")
        ▼
Cloudflare Tunnel (HTTPS → HTTP)
        │
        ▼
Nginx Reverse Proxy (:80)
   ├── location /bt2/  ──►  Static Frontend (index.html, style.css, script.js)
   └── location /api/  ──►  proxy_pass http://nodered:1880
                                      │
                                      ▼
                            Node-RED Flow Engine (:1880)
                            [http in] → [function] → [http response (JSON)]
```

---

### 3.2. Phát triển Backend RESTful API bằng Node-RED

Trong tab **`BT2 - API Students & Rank`** của tệp `nodered/flows.json`, xây dựng 02 RESTful API hoàn chỉnh:

#### API 1 — `GET /api/students`
- **Endpoint thực tế:** `https://web1.nguyenmanh05.id.vn/api/students`
- **Chức năng:** Trả về danh sách sinh viên dạng JSON chuẩn UTF-8 kèm thông tin định danh tác giả.
- **Định dạng JSON phản hồi (HTTP 200):**
```json
{
  "ok": 1,
  "msg": "Thành công",
  "author": "Nguyễn Văn Mạnh - K235480106082 - 59KMT",
  "students": [
    { "id": 1, "name": "Nguyễn Văn Mạnh", "class": "59KMT", "score": 9.0 },
    { "id": 2, "name": "Nguyễn Văn An", "class": "K59 KMT.K01", "score": 8.5 },
    { "id": 3, "name": "Trần Thị Bình", "class": "K59 KMT.K01", "score": 7.5 },
    { "id": 4, "name": "David", "class": "K59 KMT.K02", "score": 6.5 }
  ]
}
```

#### API 2 — `GET /api/rank?score=X` (Thuật toán xếp loại & quy đổi điểm hệ 4 tự thiết kế)
- **Endpoint thực tế:** `https://web1.nguyenmanh05.id.vn/api/rank?score=8.5`
- **Thuật toán xếp loại học lực & quy đổi thang điểm tín chỉ Đại học (hệ 10 → điểm chữ → hệ 4):**
  - `score ≥ 8.5` → **Giỏi** (`A`, GPA `4.0`)
  - `8.0 ≤ score < 8.5` → **Khá** (`B+`, GPA `3.5`)
  - `7.0 ≤ score < 8.0` → **Khá** (`B`, GPA `3.0`)
  - `6.5 ≤ score < 7.0` → **Trung bình** (`C+`, GPA `2.5`)
  - `5.5 ≤ score < 6.5` → **Trung bình** (`C`, GPA `2.0`)
  - `5.0 ≤ score < 5.5` → **Trung bình** (`D+`, GPA `1.5`)
  - `4.0 ≤ score < 5.0` → **Yếu** (`D`, GPA `1.0`)
  - `0 ≤ score < 4.0` → **Yếu** (`F`, GPA `0.0`)
- **Kiểm tra hợp lệ đầu vào (Validation — HTTP 400):**
  - Thiếu tham số `score` → `MISSING_SCORE`
  - Không phải số hợp lệ (ví dụ `abc`, `8a`) → `INVALID_SCORE`
  - `score < 0` → `SCORE_TOO_LOW`
  - `score > 10` → `SCORE_TOO_HIGH`

**Đoạn mã xử lý trong node `function` (`Validate & Rank Score`):**

```javascript
const scoreParam = msg.req.query.score;

if (scoreParam === undefined || scoreParam === '') {
    msg.statusCode = 400;
    msg.payload = { ok: 0, msg: "Thiếu tham số score", error: "MISSING_SCORE" };
    msg.headers = { "Content-Type": "application/json; charset=utf-8" };
    return msg;
}

const score = Number(scoreParam);
if (isNaN(score)) {
    msg.statusCode = 400;
    msg.payload = { ok: 0, msg: "Score phải là một số hợp lệ", error: "INVALID_SCORE" };
    msg.headers = { "Content-Type": "application/json; charset=utf-8" };
    return msg;
}

if (score < 0) {
    msg.statusCode = 400;
    msg.payload = { ok: 0, msg: "Score không được nhỏ hơn 0", error: "SCORE_TOO_LOW" };
    msg.headers = { "Content-Type": "application/json; charset=utf-8" };
    return msg;
}

if (score > 10) {
    msg.statusCode = 400;
    msg.payload = { ok: 0, msg: "Score không được lớn hơn 10", error: "SCORE_TOO_HIGH" };
    msg.headers = { "Content-Type": "application/json; charset=utf-8" };
    return msg;
}

let rank, grade, gpa4;
if (score >= 8.5)      { rank = "Giỏi";       grade = "A";  gpa4 = 4.0; }
else if (score >= 8.0) { rank = "Khá";        grade = "B+"; gpa4 = 3.5; }
else if (score >= 7.0) { rank = "Khá";        grade = "B";  gpa4 = 3.0; }
else if (score >= 6.5) { rank = "Trung bình"; grade = "C+"; gpa4 = 2.5; }
else if (score >= 5.5) { rank = "Trung bình"; grade = "C";  gpa4 = 2.0; }
else if (score >= 5.0) { rank = "Trung bình"; grade = "D+"; gpa4 = 1.5; }
else if (score >= 4.0) { rank = "Yếu";        grade = "D";  gpa4 = 1.0; }
else                   { rank = "Yếu";        grade = "F";  gpa4 = 0.0; }

msg.statusCode = 200;
msg.headers = { "Content-Type": "application/json; charset=utf-8" };
msg.payload = {
    ok: 1,
    msg: "Thành công",
    author: "Nguyễn Văn Mạnh - K235480106082 - 59KMT",
    score: score,
    rank: rank,
    grade: grade,
    gpa4: gpa4
};
return msg;
```

![Giao diện Node-RED Editor với 2 flow RESTful API](images/07_nodered_api_flows.png)
*Hình 2.1: Kiến trúc 2 flow RESTful API (`http in` → `function` → `http response`) trong Node-RED Editor.*

---

### 3.3. Định tuyến API qua Nginx Reverse Proxy (Xử lý CORS & Mixed Content)

Cấu hình `location /api/` trong `nginx/conf.d/default.conf` chuyển tiếp trực tiếp đường dẫn gốc (không có dấu `/` cuối ở `proxy_pass http://nodered:1880;`) giúp giữ nguyên tiền tố `/api/students` và `/api/rank` khi đi tới Node-RED:

```nginx
location /api/ {
    proxy_pass http://nodered:1880;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

**Lợi ích bảo mật đạt được:**
1. **Loại bỏ lỗi CORS (Cross-Origin Resource Sharing):** Frontend và API nằm trên cùng một origin (`https://web1.nguyenmanh05.id.vn`), trình duyệt cho phép `fetch()` mà không bị chặn bởi Same-Origin Policy.
2. **Loại bỏ lỗi Mixed Content:** Trình duyệt tải trang qua HTTPS và gọi API cũng qua HTTPS (`/api/...`), không gọi trực tiếp HTTP thuần tới cổng `1880`.
3. **Ẩn cấu trúc dịch vụ Backend:** Client không cần biết cổng nội bộ `1880` của Node-RED.

---

### 3.4. Tích hợp Frontend HTML/JavaScript (`fetch` API)

Giao diện Frontend nằm trong thư mục `BT02_NguyenVanManh_K235480106082/web/` (được mount vào Nginx tại `/var/www/bt2`), hiển thị đầy đủ thông tin sinh viên thực hiện và sử dụng `fetch API` bất đồng bộ (`async/await`) để giao tiếp với backend Node-RED.

**Đoạn mã HTML tiêu biểu — `BT02_NguyenVanManh_K235480106082/web/index.html`:**

```html
<header class="header">
    <div class="container">
        <div class="logo"><span>Student API Demo</span></div>
        <p class="subtitle">Bài Tập 2 — Node-RED RESTful API + Nginx Reverse Proxy</p>
        <div class="student-info-bar">
            <span><strong>Sinh viên:</strong> Nguyễn Văn Mạnh</span>
            <span><strong>MSSV:</strong> K235480106082</span>
            <span><strong>Lớp:</strong> 59KMT</span>
            <span><strong>Học phần:</strong> Lập trình Web</span>
        </div>
    </div>
</header>

<section id="students-section">
    <button class="btn btn-primary" id="btn-fetch-students">Gọi API</button>
    <pre class="json-output" id="students-json"></pre>
    <table class="data-table">
        <thead><tr><th>ID</th><th>Tên</th><th>Lớp</th><th>Điểm</th></tr></thead>
        <tbody id="students-tbody"></tbody>
    </table>
</section>

<section id="rank-section">
    <input type="number" id="score-input" min="0" max="10" step="0.1" value="8.5">
    <button class="btn btn-primary" id="btn-fetch-rank">Xếp loại</button>
    <div class="result-rank" id="result-rank">—</div>
</section>
<script src="script.js"></script>
```

**Đoạn mã JavaScript tiêu biểu — `BT02_NguyenVanManh_K235480106082/web/script.js`:**

```javascript
const API_BASE = '/api';

// Gọi API danh sách sinh viên và render bảng + JSON
async function fetchStudents() {
    const response = await fetch(`${API_BASE}/students`);
    const data = await response.json();

    if (!response.ok || data.ok !== 1) {
        throw new Error(data.msg || 'Lỗi không xác định');
    }

    studentsJson.textContent = JSON.stringify(data, null, 2);
    studentsTbody.innerHTML = '';
    data.students.forEach(student => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${student.id}</td>
            <td>${escapeHtml(student.name)}</td>
            <td>${escapeHtml(student.class)}</td>
            <td>${student.score}</td>
        `;
        studentsTbody.appendChild(tr);
    });
}

// Gọi API xếp loại điểm theo tham số người dùng nhập
async function fetchRank() {
    const scoreValue = scoreInput.value.trim();
    const response = await fetch(`${API_BASE}/rank?score=${encodeURIComponent(scoreValue)}`);
    const data = await response.json();

    if (!response.ok || data.ok !== 1) {
        throw new Error(data.msg || 'Lỗi không xác định');
    }

    resultRank.textContent = data.rank;
    resultScore.textContent = `Điểm: ${data.score}`;
    rankJson.textContent = JSON.stringify(data, null, 2);
}
```

---

### 3.5. Minh chứng kiểm thử vận hành thực tế Bài tập 2 qua tên miền thật

1. **Kiểm thử trực tiếp Endpoint JSON trên trình duyệt qua tên miền thật (`https://web1.nguyenmanh05.id.vn/api/students`):**

![Kết quả JSON trực tiếp từ Endpoint API qua tên miền thật](images/08_api_json_endpoint.png)
*Hình 2.2: Endpoint `https://web1.nguyenmanh05.id.vn/api/students` trả về dữ liệu JSON chuẩn UTF-8 qua giao thức HTTPS.*

2. **Kiểm thử giao diện Web Frontend gọi API (`https://web1.nguyenmanh05.id.vn/bt2/`):** Hiển thị thông tin sinh viên thực hiện, trạng thái thành công (HTTP 200, cùng origin HTTPS, không lỗi CORS / Mixed Content), dữ liệu JSON phản hồi và bảng danh sách 4 sinh viên:

![Giao diện Frontend gọi API thành công qua tên miền thật](images/09_bt2_frontend_students_rank.png)
*Hình 2.3: Giao diện Web Bài tập 2 tại `https://web1.nguyenmanh05.id.vn/bt2/` gọi thành công API `/api/students` qua HTTPS cùng origin (không lỗi CORS / Mixed Content), hiển thị đầy đủ JSON và bảng 4 sinh viên.*

3. **Kiểm thử xử lý lỗi Validation (nhập điểm ngoài phạm vi `[0, 10]`):**

![Kiểm thử trả về HTTP 400 và hiển thị thông báo lỗi Validation](images/10_bt2_api_validation_error.png)
*Hình 2.4: Minh chứng kiểm thử trường hợp nhập dữ liệu không hợp lệ — API trả mã HTTP 400 và giao diện hiển thị thông báo lỗi rõ ràng.*

---

### 3.6. Tổng kết và bài học kinh nghiệm (Bài tập 2)

#### Các lỗi kỹ thuật đã gặp phải và phương pháp khắc phục

| STT | Lỗi kỹ thuật gặp phải | Nguyên nhân gốc rễ | Phương pháp khắc phục |
|---|---|---|---|
| 1 | Trình duyệt chặn request bằng lỗi **CORS** và **Mixed Content** | Gọi trực tiếp `http://localhost:1880/api/...` từ trang web đang chạy trên `https://web1.nguyenmanh05.id.vn` (khác scheme và khác origin). | Định tuyến `location /api/` qua Nginx Reverse Proxy tới `http://nodered:1880` và đổi frontend dùng đường dẫn tương đối cùng origin `const API_BASE = '/api'`. |
| 2 | API trả về lỗi `404 Not Found` khi gọi qua Nginx | Viết nhầm `proxy_pass http://nodered:1880/;` (có dấu `/` ở cuối) khiến Nginx cắt mất tiền tố `/api/`, gửi sang Node-RED thành `/students` thay vì `/api/students`. | Bỏ dấu `/` ở cuối thành `proxy_pass http://nodered:1880;` để Nginx giữ nguyên toàn bộ URI `/api/...`. |
| 3 | Chuỗi sai định dạng như `8.5abc` vẫn được chấp nhận là hợp lệ | Hàm `parseFloat("8.5abc")` chỉ đọc phần số ở đầu chuỗi và trả về `8.5` thay vì báo lỗi. | Chuyển sang dùng `Number(scoreParam)` kết hợp kiểm tra `isNaN(score)` và rỗng `''` để từ chối chính xác mọi chuỗi chứa ký tự không hợp lệ. |
| 4 | API trả về mã HTTP `200` dù rơi vào nhánh lỗi Validation | Node `http response` bị gán cứng `statusCode = "200"` trong cấu hình node, ghi đè lên `msg.statusCode = 400` thiết lập từ node `function`. | Để trống trường `Status code` trên node `HTTP Response Rank` để Node-RED lấy động từ `msg.statusCode` (`200` hoặc `400`). |
| 5 | Sửa file `flows.json` trên máy host nhưng Node-RED chưa cập nhật | Named volume `nodered_data` giữ bản `flows.json` cũ bên trong `/data`. | Mount trực tiếp `./nodered/flows.json:/data/flows.json` trong `docker-compose.yml` và khởi động lại `docker compose restart nodered`. |

#### Kiến thức rút ra
- Nắm vững kiến trúc **Client – Reverse Proxy – Backend API** trong ứng dụng web thực tế, hiểu rõ bản chất và cách khắc phục triệt để các vấn đề bảo mật trình duyệt (**CORS**, **Mixed Content**, chống **XSS** bằng hàm `escapeHtml`).
- Hiểu cách xây dựng nhanh RESTful API theo tư duy hướng luồng (Flow-based Programming) trên **Node-RED**, thiết kế mã trạng thái HTTP chuẩn (`200 OK`, `400 Bad Request`) và cấu trúc JSON nhất quán.
- Biết cách tích hợp Frontend thuần bằng **Fetch API (`async/await`)** với đầy đủ trải nghiệm người dùng (trạng thái loading, hiển thị bảng trực quan, xử lý lỗi rõ ràng).

---

## 4. Hướng dẫn triển khai và tái lập hệ thống

### Bước 1: Thiết lập tệp biến môi trường `.env`
```bash
cd BT01_NguyenVanManh_K235480106082
cp .env.example .env
# Mở tệp .env và điền mật khẩu MariaDB cùng Cloudflare Tunnel Token thực tế
```

### Bước 2: Khởi chạy toàn bộ hệ thống (Bài 1 + Bài 2 kế thừa)
```bash
docker compose config
docker compose --profile tunnel up -d
docker compose --profile tunnel ps
```

### Bước 3: Kiểm tra hoạt động
- **Website 1 (Student Portal):** `https://web1.nguyenmanh05.id.vn`
- **Website 2 (Technology Hub):** `https://web2.nguyenmanh05.id.vn`
- **Bài tập 2 — Giao diện Frontend API Demo:** `https://web1.nguyenmanh05.id.vn/bt2/` (hoặc `https://api.nguyenmanh05.id.vn`)
- **Bài tập 2 — Endpoint API JSON:**
  - `https://web1.nguyenmanh05.id.vn/api/students`
  - `https://web1.nguyenmanh05.id.vn/api/rank?score=8.5`
- **Node-RED Editor (local):** `http://localhost:1880`

### Bước 4: Xuất báo cáo PDF bản in từ Markdown
Sau khi đã lưu đầy đủ ảnh chụp màn hình thật vào thư mục `images/`, chạy lệnh sau để tự động tạo file PDF chuẩn in ấn (gồm Trang bìa **BÀI TẬP LỚN**, Trang 1 thông tin cá nhân và toàn bộ nội dung + hình ảnh):
```bash
python tools/export_pdf.py
```
File đầu ra: `BaoCao_BTL_LTW_NguyenVanManh_K235480106082.pdf`.
