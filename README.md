# BÀI TẬP LỚN — HỌC PHẦN: LẬP TRÌNH WEB

## THÔNG TIN SINH VIÊN THỰC HIỆN

| Thông tin | Nội dung |
|---|---|
| **Họ và tên sinh viên** | Nguyễn Văn Mạnh |
| **Mã sinh viên (MSSV)** | K235480106082 |
| **Lớp** | K59KTP |
| **Tên học phần** | Lập trình Web |
| **Giảng viên hướng dẫn** | ThS. Đỗ Duy Cốp |
| **Tên dự án (Project Name)** | `BTL_Web_NguyenVanManh_K235480106082` |
| **Tên miền triển khai thực tế** | `https://web1.nguyenmanh05.id.vn` · `https://web2.nguyenmanh05.id.vn` · `https://web1.nguyenmanh05.id.vn/bt2/` |
| **Kho lưu trữ GitHub (Public)** | https://github.com/k235480106082-byte/BTL_Web_NguyenVanManh_K235480106082 |

---

## MỤC LỤC

1. [Tổng quan dự án và cấu trúc thư mục](#1-tổng-quan-dự-án-và-cấu-trúc-thư-mục)
2. [Bài tập 1: Xây dựng hạ tầng máy chủ và triển khai đa tên miền (Multi-domain Hosting)](#2-bài-tập-1-xây-dựng-hạ-tầng-máy-chủ-và-triển-khai-đa-tên-miền-multi-domain-hosting)
   - [2.1. Thiết lập môi trường hệ điều hành Linux (WSL2) & So sánh nền tảng ảo hóa](#21-thiết-lập-môi-trường-hệ-điều-hành-linux-wsl2--so-sánh-nền-tảng-ảo-hóa)
   - [2.2. Cài đặt Docker và Docker Compose](#22-cài-đặt-docker-và-docker-compose)
   - [2.3. Triển khai hệ thống Microservices với `docker-compose.yml`](#23-triển-khai-hệ-thống-microservices-với-docker-composeyml)
   - [2.4. Cấu hình Nginx Reverse Proxy & Virtual Host (02 website / 02 domain)](#24-cấu-hình-nginx-reverse-proxy--virtual-host-02-website--02-domain)
   - [2.5. Triển khai tên miền thật công khai ra Internet qua Cloudflare Tunnel](#25-triển-khai-tên-miền-thật-công-khai-ra-internet-qua-cloudflare-tunnel)
   - [2.6. Minh chứng kiểm thử vận hành thực tế Bài tập 1](#26-minh-chứng-kiểm-thử-vận-hành-thực-tế-bài-tập-1)
   - [2.7. Tổng kết và bài học kinh nghiệm (Bài tập 1)](#27-tổng-kết-và-bài-học-kinh-nghiệm-bài-tập-1)
3. [Bài tập 2: Xây dựng hệ thống Full-Stack RESTful API kết nối trực tiếp MariaDB (Kế thừa hạ tầng Bài tập 1)](#3-bài-tập-2-xây-dựng-hệ-thống-full-stack-restful-api-kết-nối-trực-tiếp-mariadb-kế-thừa-hạ-tầng-bài-tập-1)
   - [3.1. Kiến trúc Full-Stack tích hợp trọn vẹn 05 dịch vụ](#31-kiến-trúc-full-stack-tích-hợp-trọn-vẹn-05-dịch-vụ)
   - [3.2. Kết nối bảo mật Node-RED ↔ MariaDB & Phát triển 04 RESTful API (CRUD + Thống kê + Xếp loại)](#32-kết-nối-bảo-mật-node-red--mariadb--phát-triển-04-restful-api-crud--thống-kê--xếp-loại)
   - [3.3. Định tuyến API qua Nginx Reverse Proxy & Phân tích bảo mật ứng dụng Web](#33-định-tuyến-api-qua-nginx-reverse-proxy--phân-tích-bảo-mật-ứng-dụng-web)
   - [3.4. Tích hợp Frontend HTML/JavaScript (`fetch` API — CRUD, Tìm kiếm, Lọc & Dashboard Thống kê)](#34-tích-hợp-frontend-htmljavascript-fetch-api--crud-tìm-kiếm-lọc--dashboard-thống-kê)
   - [3.5. Minh chứng kiểm thử vận hành thực tế & Ma trận Kịch bản Kiểm thử (Test Cases)](#35-minh-chứng-kiểm-thử-vận-hành-thực-tế--ma-trận-kịch-bản-kiểm-thử-test-cases)
   - [3.6. Tổng kết và bài học kinh nghiệm (Bài tập 2)](#36-tổng-kết-và-bài-học-kinh-nghiệm-bài-tập-2)
4. [Hướng dẫn triển khai, tái lập hệ thống và hướng phát triển](#4-hướng-dẫn-triển-khai-tái-lập-hệ-thống-và-hướng-phát-triển)

---

## 1. Tổng quan dự án và cấu trúc thư mục

Dự án hoàn thiện trọn vẹn 02 bài tập lớn học phần **Lập trình Web** theo kiến trúc **Full-Stack Microservices**: không chỉ khởi chạy độc lập 05 dịch vụ (`nginx`, `nodered`, `mariadb`, `phpmyadmin`, `cloudflared`), hệ thống còn **liên kết xuyên suốt cả 05 dịch vụ thành một vòng khép kín hoàn chỉnh** — giao diện Web công khai qua HTTPS (Cloudflare Tunnel) gọi 04 RESTful API qua Nginx Reverse Proxy tới Node-RED, và Node-RED truy vấn/ghi dữ liệu trực tiếp xuống cơ sở dữ liệu MariaDB (`web_lab.sinh_vien`) có thể quản trị đồng thời qua phpMyAdmin.

Toàn bộ tên dự án, kho lưu trữ GitHub, thư mục làm việc, tên container/network/volume và giao diện các website đều chứa đầy đủ thông tin định danh sinh viên **Nguyễn Văn Mạnh — MSSV: K235480106082 — Lớp: K59KTP**.

```text
BTL_Web_NguyenVanManh_K235480106082/
├── README.md                                       # Báo cáo Bài tập lớn chi tiết (Markdown)
├── BaoCao_BTL_LTW_NguyenVanManh_K235480106082.pdf  # Báo cáo PDF bản in (Trang bìa + Trang 1 + 10 ảnh)
├── .gitignore                                      # Loại trừ .env và các tệp nhạy cảm
├── images/                                         # Toàn bộ 10 ảnh chụp màn hình minh chứng Full-screen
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
│   ├── docker-compose.yml                          # Điều phối 5 nhóm dịch vụ + healthcheck + tunnel
│   ├── .env.example                                # Mẫu biến môi trường (mật khẩu DB, Tunnel Token)
│   ├── .gitignore
│   ├── cloudflared/
│   │   └── config.example.yml                      # Cấu hình ingress mẫu Cloudflare Tunnel
│   ├── mariadb/
│   │   └── init.sql                                # Khởi tạo schema & dữ liệu mẫu web_lab.sinh_vien
│   ├── nginx/
│   │   └── conf.d/
│   │       └── default.conf                        # Virtual Host 2 website + Reverse Proxy API/PMA/Node-RED
│   ├── nodered/
│   │   ├── Dockerfile                              # Custom Node-RED tích hợp driver mysql2
│   │   ├── settings.js                             # Cấu hình Connection Pool MariaDB từ biến môi trường
│   │   └── flows.json                              # Flow Demo (BT1) + 04 API CRUD & Rank (BT2)
│   ├── website1/                                   # Website 1: Student Portal (web1.nguyenmanh05.id.vn)
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   └── website2/                                   # Website 2: Technology Hub (web2.nguyenmanh05.id.vn)
│       ├── index.html
│       ├── style.css
│       └── script.js
└── BT02_NguyenVanManh_K235480106082/               # Mã nguồn giao diện Full-Stack & cấu hình độc lập BT2
    ├── docker-compose.yml
    ├── .env.example
    ├── nginx/conf.d/default.conf
    ├── nodered/flows.json
    └── web/                                        # Frontend Dashboard Thống kê + CRUD + Rank (fetch API)
        ├── index.html
        ├── style.css
        └── script.js
```

---

## 2. Bài tập 1: Xây dựng hạ tầng máy chủ và triển khai đa tên miền (Multi-domain Hosting)

### 2.1. Thiết lập môi trường hệ điều hành Linux (WSL2) & So sánh nền tảng ảo hóa

Trước khi lựa chọn nền tảng ảo hóa Linux OS trên máy chủ Windows 11, tiến hành đánh giá 04 giải pháp đề bài gợi ý:

| Tiêu chí | WSL2 (Ubuntu 26.04 LTS) | VirtualBox | VMware Workstation | Hyper-V VM |
|---|---|---|---|---|
| **Kiến trúc ảo hóa** | Lightweight Hyper-V VM + nhân Linux thật (`6.18-WSL2`) | Type-2 Hypervisor | Type-2 Hypervisor | Type-1 Hypervisor |
| **Tài nguyên RAM / Ổ đĩa** | Tự co giãn động (~0.5–1.5 GB RAM) | Cố định RAM (2–4 GB+) & đĩa 20 GB+ | Cố định RAM (2–4 GB+) & đĩa 20 GB+ | Cấp phát tĩnh/động, cần cấu hình vSwitch |
| **Tích hợp Docker Desktop** | Tích hợp gốc (native WSL2 backend) | Phải cài Docker thủ công trong VM | Phải cài Docker thủ công trong VM | Cần cấu hình mạng NAT/Bridge riêng |
| **Tốc độ khởi động** | ~2 giây | 30–60 giây | 25–45 giây | 20–40 giây |

Từ phân tích trên, lựa chọn **WSL2 kết hợp bản phân phối Ubuntu 26.04.1 LTS** là tối ưu nhất về hiệu năng, tốc độ khởi động và khả năng tích hợp trực tiếp với Docker Engine.

**Các bước thiết lập:**
1. Kích hoạt tính năng *Virtual Machine Platform* và *Windows Subsystem for Linux* trên Windows 11.
2. Cài đặt WSL2 với Ubuntu:
   ```powershell
   wsl --install -d Ubuntu
   wsl --set-default-version 2
   ```
3. Kiểm tra danh sách bản phân phối và phiên bản Linux kernel thực tế:
   ```powershell
   wsl -l -v
   wsl -d Ubuntu -u root -- uname -a
   wsl -d Ubuntu -u root -- lsb_release -a
   ```

### 2.2. Cài đặt Docker và Docker Compose

1. Cài đặt **Docker Desktop** với backend **WSL2**, kích hoạt tích hợp WSL Integration.
2. Kiểm tra phiên bản hoạt động thực tế (**Docker Engine 29.8.0**, **Docker Compose v5.5.1**):
   ```bash
   docker --version
   docker compose version
   ```

![Kiểm tra môi trường WSL2, Docker Engine và Docker Compose](images/01_wsl_docker_version.png)
*Hình 1.1: Minh chứng thiết lập môi trường WSL2 Ubuntu 26.04.1 LTS và cài đặt Docker Engine 29.8.0 / Docker Compose v5.5.1 thành công.*

---

### 2.3. Triển khai hệ thống Microservices với `docker-compose.yml`

Toàn bộ 05 nhóm dịch vụ cốt lõi được định nghĩa trong tệp `BT01_NguyenVanManh_K235480106082/docker-compose.yml` dưới tên dự án `btl-web-nguyenvanmanh-k235480106082`:

- **Mạng cô lập (Bridge Network & Internal DNS):** Tất cả container tham gia mạng riêng `btl-nguyenvanmanh-network`. Docker Embedded DNS tự động phân giải tên dịch vụ (`mariadb`, `nodered`, `phpmyadmin`, `nginx`) thành địa chỉ IP nội bộ, loại bỏ hoàn toàn sự phụ thuộc vào IP tĩnh.
- **Lưu trữ bền vững (Named Volumes):** Dữ liệu MariaDB (`btl-nguyenvanmanh-mariadb-data`) và cấu hình Node-RED (`btl-nguyenvanmanh-nodered-data`) được bảo toàn ngay cả khi khởi động lại hoặc tái tạo container.
- **Kiểm tra sức khỏe (Healthcheck & `depends_on`):** MariaDB sử dụng `healthcheck.sh --connect --innodb_initialized`; Node-RED chỉ khởi chạy sau khi MariaDB đạt trạng thái `healthy` để đảm bảo pool kết nối CSDL sẵn sàng.

| STT | Dịch vụ | Image / Build | Container Name | Vai trò | Cổng (Port) |
|---|---|---|---|---|---|
| 1 | `nginx` | `nginx:alpine` | `btl-nguyenvanmanh-nginx` | Reverse Proxy, Virtual Host 2 website & định tuyến `/api/`, `/bt2/`, `/pma/` | `80:80` |
| 2 | `nodered` | Custom `Dockerfile` (`nodered/node-red` + `mysql2`) | `btl-nguyenvanmanh-nodered` | Flow Engine & Backend Full-Stack RESTful API kết nối MariaDB | `1880:1880` |
| 3 | `mariadb` | `mariadb:11` | `btl-nguyenvanmanh-mariadb` | CSDL quan hệ `web_lab` (bảng `sinh_vien` UTF-8) | Nội bộ (`3306`, không expose) |
| 4 | `phpmyadmin` | `phpmyadmin/phpmyadmin:latest` | `btl-nguyenvanmanh-phpmyadmin` | Giao diện web quản trị MariaDB | Nội bộ (`80`, qua Nginx proxy) |
| 5 | `cloudflared` | `cloudflare/cloudflared:latest` | `btl-nguyenvanmanh-cloudflared` (+ `web2`) | Thiết lập Cloudflare Tunnel đưa tên miền thật ra Internet | Outbound QUIC (không cần mở port router) |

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
    build:
      context: ./nodered
      dockerfile: Dockerfile
    image: btl-nguyenvanmanh-nodered:latest
    container_name: btl-nguyenvanmanh-nodered
    ports:
      - "1880:1880"
    volumes:
      - nodered_data:/data
      - ./nodered/flows.json:/data/flows.json
      - ./nodered/settings.js:/data/settings.js:ro
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    depends_on:
      mariadb:
        condition: service_healthy
    environment:
      - TZ=${TZ:-Asia/Ho_Chi_Minh}
      - MARIADB_HOST=mariadb
      - MARIADB_PORT=3306
      - MARIADB_DATABASE=web_lab
      - MARIADB_USER=webuser
      - MARIADB_PASSWORD=${MARIADB_PASSWORD}

  mariadb:
    image: mariadb:11
    container_name: btl-nguyenvanmanh-mariadb
    volumes:
      - mariadb_data:/var/lib/mysql
      - ./mariadb/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    networks:
      - btl-nguyenvanmanh-network
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "healthcheck.sh", "--connect", "--innodb_initialized"]
      interval: 15s
      timeout: 5s
      retries: 5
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

**Khởi chạy toàn bộ stack (bao gồm build Node-RED + Cloudflare Tunnel):**
```bash
cd BT01_NguyenVanManh_K235480106082
docker compose --profile tunnel up -d --build
docker compose --profile tunnel ps
```

![Trạng thái các container Docker Compose đang hoạt động](images/02_docker_compose_ps.png)
*Hình 1.2: Kết quả lệnh `docker compose --profile tunnel ps` và `nginx -t` xác nhận toàn bộ các dịch vụ mang định danh sinh viên đang hoạt động ổn định.*

---

### 2.4. Cấu hình Nginx Reverse Proxy & Virtual Host (02 website / 02 domain)

Nginx sử dụng kỹ thuật **Name-based Virtual Hosting** đọc HTTP `Host` header để phân luồng độc lập yêu cầu tới từng thư mục website hoặc dịch vụ nội bộ:

- **`web1.nguyenmanh05.id.vn`** → Phục vụ Website 1 (**Student Portal**, `/var/www/website1`), đồng thời định tuyến `/bt2/` và `/api/` phục vụ Bài tập 2 kế thừa.
- **`web2.nguyenmanh05.id.vn`** → Phục vụ Website 2 (**Technology Hub**, `/var/www/website2`).
- **`api.nguyenmanh05.id.vn`** → Subdomain chuyên biệt sẵn sàng cho giao diện & API Bài tập 2 (`/var/www/bt2` + `/api/`).
- **`phpmyadmin.local` / `localhost/pma/`** → Reverse proxy tới `http://phpmyadmin:80`.
- **`nodered.local` / `nodered.nguyenmanh05.id.vn`** → Reverse proxy tới `http://nodered:1880` hỗ trợ nâng cấp WebSocket (`Upgrade`, `Connection "upgrade"`).

Cả 02 website đều hiển thị nổi bật thông tin cá nhân sinh viên thực hiện (**Nguyễn Văn Mạnh — MSSV: K235480106082 — Lớp: K59KTP — Học phần: Lập trình Web — Giảng viên: Đỗ Duy Cốp**) ngay vùng đầu trang (Hero) và cuối trang (Footer).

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

---

### 2.5. Triển khai tên miền thật công khai ra Internet qua Cloudflare Tunnel

Hệ thống sử dụng tên miền thật **`nguyenmanh05.id.vn`** quản lý DNS trên **Cloudflare**. Do máy chủ chạy trên máy cá nhân sau NAT/router gia đình, giải pháp **Cloudflare Tunnel (`cloudflared`)** được triển khai để công khai dịch vụ an toàn không cần Port Forwarding hay lộ IP WAN:

1. Trên **Cloudflare Zero Trust Dashboard → Networking → Tunnels**, khởi tạo 02 Tunnel (`web1`, `web2`) và cấu hình Public Hostname:
   - `web1.nguyenmanh05.id.vn` → `http://nginx:80`
   - `web2.nguyenmanh05.id.vn` → `http://nginx:80`
2. Lưu Tunnel Token vào tệp `.env` (loại trừ trong `.gitignore`, tuyệt đối không đưa lên GitHub).
3. Container `cloudflared` chủ động thiết lập kết nối mã hóa QUIC/TLS ra Cloudflare Edge, tự động cấp chứng chỉ SSL/TLS (HTTPS) hợp lệ cho toàn bộ tên miền phụ.

```text
Người dùng (Internet HTTPS)
        │  TLS 1.3 (Chứng chỉ Cloudflare tự động)
        ▼
Cloudflare Edge (DNS + DDoS Protection + SSL Termination)
        │  Encrypted Outbound Tunnel (QUIC)
        ▼
Container cloudflared (Docker Bridge Network)
        │  HTTP nội bộ
        ▼
Container nginx:80 (Virtual Host theo Host header)
   ├── web1.nguyenmanh05.id.vn       → /var/www/website1 (Student Portal)
   ├── web2.nguyenmanh05.id.vn       → /var/www/website2 (Technology Hub)
   ├── web1.nguyenmanh05.id.vn/bt2/  → /var/www/bt2 (Full-Stack Frontend BT2)
   └── web1.nguyenmanh05.id.vn/api/  → http://nodered:1880 ↔ MariaDB:3306 (web_lab)
```

![Trạng thái Cloudflare Tunnel Healthy trên Dashboard](images/03_cloudflare_tunnel_status.png)
*Hình 1.3: Bảng điều khiển Cloudflare xác nhận cả 2 Tunnel `web1` và `web2` hoạt động (`Healthy`, 1 replica active) định tuyến tới `http://nginx:80`.*

---

### 2.6. Minh chứng kiểm thử vận hành thực tế Bài tập 1

1. **Truy cập Website 1 (`https://web1.nguyenmanh05.id.vn`)** qua trình duyệt với HTTPS hợp lệ, hiển thị đầy đủ giao diện Student Portal và thông tin sinh viên Nguyễn Văn Mạnh (K235480106082 — K59KTP):

![Website 1 chạy thực tế trên domain web1.nguyenmanh05.id.vn](images/04_web1_domain_browser.png)
*Hình 1.4: Minh chứng Website 1 (`https://web1.nguyenmanh05.id.vn`) hoạt động thực tế trên trình duyệt (Full-screen kèm URL, Taskbar và ngày giờ hệ thống).*

2. **Truy cập Website 2 (`https://web2.nguyenmanh05.id.vn`)** độc lập với giao diện Technology Hub (dark mode) và thông tin cá nhân sinh viên:

![Website 2 chạy thực tế trên domain web2.nguyenmanh05.id.vn](images/05_web2_domain_browser.png)
*Hình 1.5: Minh chứng Website 2 (`https://web2.nguyenmanh05.id.vn`) hoạt động độc lập trên trình duyệt qua tên miền phụ thứ hai.*

3. **Kiểm thử dịch vụ MariaDB & phpMyAdmin**: Đăng nhập phpMyAdmin kết nối thành công tới container `mariadb`, cơ sở dữ liệu `web_lab` và bảng `sinh_vien` (UTF-8 `utf8mb4_unicode_ci`):

![phpMyAdmin kết nối thành công cơ sở dữ liệu MariaDB](images/06_phpmyadmin_mariadb.png)
*Hình 1.6: Minh chứng phpMyAdmin quản lý thành công bảng `web_lab.sinh_vien` trên MariaDB với đầy đủ dữ liệu tiếng Việt UTF-8.*

---

### 2.7. Tổng kết và bài học kinh nghiệm (Bài tập 1)

#### Các lỗi kỹ thuật đã gặp phải và phương pháp khắc phục

| STT | Lỗi kỹ thuật gặp phải | Nguyên nhân gốc rễ | Phương pháp khắc phục |
|---|---|---|---|
| 1 | Container `mariadb` liên tục restart (`Restarting`) ngay khi khởi động | Thiếu tệp `.env` hoặc chưa khai báo `MARIADB_ROOT_PASSWORD` khiến entrypoint của MariaDB từ chối khởi tạo DB. | Tạo `.env` từ `.env.example`, gán mật khẩu mạnh và khởi chạy lại bằng `docker compose up -d --force-recreate mariadb`. |
| 2 | `phpMyAdmin` báo lỗi *Connection refused* khi nối tới `localhost:3306` | Bên trong container, `localhost` trỏ về chính container phpMyAdmin chứ không phải container MariaDB. | Cấu hình `PMA_HOST=mariadb` (tên service trong cùng Docker bridge network `btl-nguyenvanmanh-network`) để dùng DNS nội bộ của Docker. |
| 3 | Lỗi font tiếng Việt bị mã hóa sai khi nạp SQL từ PowerShell trên Windows | PowerShell mặc định pipe văn bản không đúng bảng mã UTF-8 khi chuyển hướng `Get-Content` vào container. | Mount trực tiếp `./mariadb/init.sql:/docker-entrypoint-initdb.d/init.sql:ro` và chạy `mariadb --default-character-set=utf8mb4` với lệnh `SOURCE` bên trong container. |
| 4 | Truy cập 2 domain khác nhau nhưng đều trả về nội dung Website 1 | Thiếu block `server_name` khớp đúng tên miền phụ thật (chỉ cấu hình `.local`) nên Nginx rơi về `default_server`. | Bổ sung tường minh `server_name web1.nguyenmanh05.id.vn;` và `server_name web2.nguyenmanh05.id.vn;`, kiểm tra bằng `nginx -t` và `curl -H "Host: ..."`. |
| 5 | Nguy cơ lộ mật khẩu DB và Cloudflare Tunnel Token khi push lên GitHub Public | Nếu ghi trực tiếp mật khẩu/token vào `docker-compose.yml` sẽ bị công khai trên repository. | Tách toàn bộ bí mật ra file `.env`, đưa `.env` vào `.gitignore` và chỉ commit `.env.example` chứa placeholder. |

#### Kiến thức rút ra
- Hiểu rõ cơ chế điều phối đa container bằng **Docker Compose**: cô lập mạng bằng bridge network, phân giải tên dịch vụ nội bộ, healthcheck phụ thuộc thứ tự khởi động, duy trì dữ liệu bền vững bằng Named Volumes và hạn chế mở port không cần thiết (không expose MariaDB 3306 ra host).
- Nắm vững cách hoạt động của **Nginx Name-based Virtual Host** (dựa trên HTTP `Host` header) và **Reverse Proxy**.
- Hiểu cách vận hành **Cloudflare Tunnel** để đưa hệ thống máy chủ nội bộ ra Internet với HTTPS hoàn chỉnh mà không phụ thuộc IP tĩnh hay cấu hình NAT trên router.

---

## 3. Bài tập 2: Xây dựng hệ thống Full-Stack RESTful API kết nối trực tiếp MariaDB (Kế thừa hạ tầng Bài tập 1)

### 3.1. Kiến trúc Full-Stack tích hợp trọn vẹn 05 dịch vụ

Thay vì chỉ trả dữ liệu tĩnh (hardcoded), Bài tập 2 được mở rộng thành **kiến trúc Full-Stack thực tế kế thừa toàn bộ hạ tầng Bài tập 1**, kết nối xuyên suốt cả 05 dịch vụ:

```text
Trình duyệt người dùng (HTTPS: https://web1.nguyenmanh05.id.vn/bt2/)
        │  fetch("/api/students") | POST | DELETE | fetch("/api/rank?score=X")
        ▼
Cloudflare Tunnel (HTTPS → HTTP)
        │
        ▼
Nginx Reverse Proxy (:80)
   ├── location /bt2/  ──►  Static Frontend (Dashboard Thống kê + CRUD + Xếp loại)
   └── location /api/  ──►  proxy_pass http://nodered:1880
                                      │
                                      ▼
                            Node-RED Custom Container (:1880)
                            [http in] → [function (mysql2 pool)] → [http response (JSON)]
                                      │  Parameterized SQL (TCP :3306 nội bộ)
                                      ▼
                            MariaDB 11 (web_lab.sinh_vien) ◄── Quản trị qua phpMyAdmin
```

---

### 3.2. Kết nối bảo mật Node-RED ↔ MariaDB & Phát triển 04 RESTful API (CRUD + Thống kê + Xếp loại)

#### 1. Tích hợp driver `mysql2` và Connection Pool bảo mật (không hardcode mật khẩu)
- File `BT01_NguyenVanManh_K235480106082/nodered/Dockerfile` xây dựng image Node-RED tích hợp sẵn thư viện `mysql2`:
  ```dockerfile
  FROM nodered/node-red:latest
  RUN npm install --no-audit --no-fund mysql2
  ENV NODE_PATH=/usr/src/node-red/node_modules
  ```
- File `BT01_NguyenVanManh_K235480106082/nodered/settings.js` khởi tạo `mysql.createPool(...)` đọc thông số trực tiếp từ biến môi trường `.env` (`MARIADB_HOST`, `MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_DATABASE`) và đưa vào `functionGlobalContext.dbPool`. Nhờ đó tệp `flows.json` trên GitHub **hoàn toàn không chứa bất kỳ mật khẩu CSDL nào**.

#### 2. Đặc tả 04 RESTful API trong tab `BT2 - RESTful API CRUD (MariaDB)`

| STT | Method & Endpoint | Chức năng & Thuật toán xử lý | Mã HTTP phản hồi |
|---|---|---|---|
| 1 | `GET /api/students?q=&rank=` | Truy vấn trực tiếp bảng `web_lab.sinh_vien` trên MariaDB (hỗ trợ tìm kiếm theo tên/MSSV/lớp và lọc theo xếp loại); tự động tính **Thống kê lớp học thời gian thực** (tổng SV, điểm trung bình, điểm cao nhất/thấp nhất, phân bố Giỏi/Khá/TB/Yếu) và quy đổi điểm chữ + hệ 4 cho từng sinh viên. | `200 OK`, `500 DB_ERROR` |
| 2 | `POST /api/students` | Validate đầu vào (`mssv`, `name`, `class`, `score ∈ [0, 10]`), tự động tính xếp loại và thực thi `INSERT INTO sinh_vien (...) VALUES (?, ?, ?, ?, ?)` bằng **Parameterized Query** chống SQL Injection; xử lý trùng MSSV (`ER_DUP_ENTRY`). | `201 Created`, `400 Bad Request`, `409 Conflict` |
| 3 | `DELETE /api/students/:id` | Validate `id` nguyên dương, xóa trực tiếp bản ghi trong MariaDB bằng `DELETE FROM sinh_vien WHERE id = ?`. | `200 OK`, `400 Bad Request`, `404 Not Found` |
| 4 | `GET /api/rank?score=X` | Thuật toán xếp loại học lực & quy đổi điểm tín chỉ Đại học (Hệ 10 → Điểm chữ `A/B+/B/C+/C/D+/D/F` → Hệ 4 `4.0..0.0`) kèm 04 lớp kiểm tra đầu vào. | `200 OK`, `400 Bad Request` |

#### 3. Định dạng JSON phản hồi tiêu biểu (`GET /api/students` từ MariaDB)
```json
{
  "ok": 1,
  "msg": "Thành công (Dữ liệu trực tiếp từ MariaDB)",
  "source": "MariaDB (web_lab.sinh_vien)",
  "author": "Nguyễn Văn Mạnh - K235480106082 - K59KTP",
  "stats": {
    "total": 4,
    "filtered": 4,
    "avgScore": 7.88,
    "maxScore": 9,
    "minScore": 6.5,
    "distribution": { "Giỏi": 2, "Khá": 1, "Trung bình": 1, "Yếu": 0 }
  },
  "students": [
    { "id": 1, "mssv": "K235480106082", "name": "Nguyễn Văn Mạnh", "class": "K59KTP", "score": 9, "rank": "Giỏi", "grade": "A", "gpa4": 4 }
  ]
}
```

#### 4. Đoạn mã xử lý tiêu biểu trong Node-RED (`POST /api/students` chống SQL Injection & `GET /api/rank`)

```javascript
// POST /api/students — Parameterized Query bảo vệ chống SQL Injection
const dbPool = global.get('dbPool');
const ev = evalScore(score);
const [result] = await dbPool.execute(
    'INSERT INTO sinh_vien (mssv, ho_ten, lop, diem_he_10, xep_loai) VALUES (?, ?, ?, ?, ?)',
    [mssv, name, cls, score, ev.rank]
);
msg.statusCode = 201;
msg.headers = { 'Content-Type': 'application/json; charset=utf-8' };
msg.payload = {
    ok: 1,
    msg: 'Đã thêm sinh viên vào MariaDB thành công',
    student: { id: result.insertId, mssv, name, class: cls, score, ...ev }
};
```

```javascript
// GET /api/rank?score=X — Thuật toán xếp loại & quy đổi thang điểm tín chỉ
let rank, grade, gpa4;
if (score >= 8.5)      { rank = 'Giỏi';       grade = 'A';  gpa4 = 4.0; }
else if (score >= 8.0) { rank = 'Khá';        grade = 'B+'; gpa4 = 3.5; }
else if (score >= 7.0) { rank = 'Khá';        grade = 'B';  gpa4 = 3.0; }
else if (score >= 6.5) { rank = 'Trung bình'; grade = 'C+'; gpa4 = 2.5; }
else if (score >= 5.5) { rank = 'Trung bình'; grade = 'C';  gpa4 = 2.0; }
else if (score >= 5.0) { rank = 'Trung bình'; grade = 'D+'; gpa4 = 1.5; }
else if (score >= 4.0) { rank = 'Yếu';        grade = 'D';  gpa4 = 1.0; }
else                   { rank = 'Yếu';        grade = 'F';  gpa4 = 0.0; }
```

![Giao diện Node-RED Editor với flow RESTful API](images/07_nodered_api_flows.png)
*Hình 2.1: Kiến trúc các luồng RESTful API (`http in` → `function` → `http response`) trong Node-RED Editor.*

---

### 3.3. Định tuyến API qua Nginx Reverse Proxy & Phân tích bảo mật ứng dụng Web

```nginx
location /api/ {
    proxy_pass http://nodered:1880;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

**05 lớp bảo mật đã áp dụng trong toàn bộ hệ thống:**
1. **Chống lỗi CORS (Same-Origin Architecture):** Frontend (`/bt2/`) và API (`/api/`) cùng nằm trên một origin duy nhất `https://web1.nguyenmanh05.id.vn`, trình duyệt cho phép `fetch()` tự nhiên không bị Same-Origin Policy chặn.
2. **Chống Mixed Content:** Toàn bộ request từ trình duyệt đi qua HTTPS; Cloudflare Tunnel thực hiện TLS Termination ở biên mạng.
3. **Chống SQL Injection (SQLi):** Mọi câu truy vấn `SELECT`, `INSERT`, `DELETE` từ Node-RED tới MariaDB đều dùng **Prepared Statement / Parameterized Query (`?`)** qua `mysql2`, không bao giờ nối chuỗi trực tiếp dữ liệu người dùng vào SQL.
4. **Chống Cross-Site Scripting (XSS):** Toàn bộ chuỗi dữ liệu sinh viên từ API trước khi hiển thị vào DOM bảng HTML đều đi qua hàm `escapeHtml()`.
5. **Security Headers & Giảm thiểu bề mặt tấn công:** Nginx gắn `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, `X-XSS-Protection: 1; mode=block`; cổng MariaDB `3306` và phpMyAdmin không expose trực tiếp ra host; toàn bộ bí mật nằm trong `.env`.

---

### 3.4. Tích hợp Frontend HTML/JavaScript (`fetch` API — CRUD, Tìm kiếm, Lọc & Dashboard Thống kê)

Giao diện Frontend tại `BT02_NguyenVanManh_K235480106082/web/` (mount vào Nginx tại `/var/www/bt2`) cung cấp đầy đủ các tính năng tương tác trực tiếp với MariaDB:
- **Dashboard Thống kê thời gian thực:** 4 thẻ KPI (Tổng SV, Điểm TB lớp, Điểm cao nhất, Điểm thấp nhất) và thanh biểu đồ phân bố học lực.
- **Biểu mẫu thêm sinh viên (`POST /api/students`):** Lưu thẳng bản ghi mới vào `web_lab.sinh_vien` (có thể kiểm chứng ngay trong phpMyAdmin) và tự động cập nhật bảng + thống kê.
- **Tìm kiếm & Lọc tức thì (`GET /api/students?q=&rank=`):** Có debounce 250ms, hỗ trợ xóa bản ghi (`DELETE /api/students/:id`) có xác nhận.
- **Công cụ xếp loại & quy đổi điểm hệ 4 (`GET /api/rank?score=X`):** Kèm 5 nút thử nhanh các mức điểm và trường hợp lỗi validation HTTP 400.

**Đoạn mã HTML tiêu biểu — `BT02_NguyenVanManh_K235480106082/web/index.html`:**

```html
<header class="header">
    <div class="container">
        <div class="logo"><span>Student API &amp; MariaDB Demo</span></div>
        <div class="student-info-bar">
            <span><strong>Sinh viên:</strong> Nguyễn Văn Mạnh</span>
            <span><strong>MSSV:</strong> K235480106082</span>
            <span><strong>Lớp:</strong> K59KTP</span>
            <span><strong>Học phần:</strong> Lập trình Web</span>
        </div>
    </div>
</header>

<form id="add-student-form" class="crud-form">
    <input type="text" id="input-mssv" placeholder="MSSV (VD: K235480106099)" required>
    <input type="text" id="input-name" placeholder="Họ và tên sinh viên" required>
    <input type="text" id="input-class" value="K59KTP" required>
    <input type="number" id="input-score" min="0" max="10" step="0.1" required>
    <button type="submit" class="btn btn-primary">Lưu vào MariaDB</button>
</form>
<script src="script.js"></script>
```

**Đoạn mã JavaScript tiêu biểu — `BT02_NguyenVanManh_K235480106082/web/script.js`:**

```javascript
const API_BASE = '/api';

// GET /api/students?q=&rank= — Truy vấn MariaDB, cập nhật KPI & bảng sinh viên
async function fetchStudents() {
    const params = new URLSearchParams();
    if (searchInput.value.trim()) params.set('q', searchInput.value.trim());
    if (rankFilter.value) params.set('rank', rankFilter.value);
    const qs = params.toString() ? `?${params.toString()}` : '';

    const response = await fetch(`${API_BASE}/students${qs}`);
    const data = await response.json();
    if (!response.ok || data.ok !== 1) throw new Error(data.msg);

    renderStats(data.stats);
    studentsJson.textContent = JSON.stringify(data, null, 2);
    // Render từng dòng bảng với escapeHtml() chống XSS
}

// POST /api/students — Lưu sinh viên mới trực tiếp xuống MariaDB
const response = await fetch(`${API_BASE}/students`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ mssv, name, class: cls, score: Number(score) })
});

// DELETE /api/students/:id — Xóa bản ghi trong MariaDB
await fetch(`${API_BASE}/students/${encodeURIComponent(id)}`, { method: 'DELETE' });
```

---

### 3.5. Minh chứng kiểm thử vận hành thực tế & Ma trận Kịch bản Kiểm thử (Test Cases)

#### Ảnh chụp màn hình kiểm thử trên trình duyệt qua tên miền thật

1. **Kiểm thử trực tiếp Endpoint JSON (`https://web1.nguyenmanh05.id.vn/api/students`):**

![Kết quả JSON trực tiếp từ Endpoint API qua tên miền thật](images/08_api_json_endpoint.png)
*Hình 2.2: Endpoint `https://web1.nguyenmanh05.id.vn/api/students` trả về dữ liệu JSON chuẩn UTF-8 qua giao thức HTTPS.*

2. **Kiểm thử giao diện Web Frontend gọi API (`https://web1.nguyenmanh05.id.vn/bt2/`):**

![Giao diện Frontend gọi API thành công qua tên miền thật](images/09_bt2_frontend_students_rank.png)
*Hình 2.3: Giao diện Web Bài tập 2 tại `https://web1.nguyenmanh05.id.vn/bt2/` gọi thành công API `/api/students` qua HTTPS cùng origin (không lỗi CORS / Mixed Content), hiển thị đầy đủ JSON và bảng sinh viên.*

3. **Kiểm thử xử lý lỗi Validation (nhập điểm ngoài phạm vi `[0, 10]`):**

![Kiểm thử trả về HTTP 400 và hiển thị thông báo lỗi Validation](images/10_bt2_api_validation_error.png)
*Hình 2.4: Minh chứng kiểm thử trường hợp nhập dữ liệu không hợp lệ — API trả mã HTTP 400 và giao diện hiển thị thông báo lỗi rõ ràng.*

#### Bảng Ma trận Kiểm thử Hộp đen thực tế (Black-box Test Cases Matrix)

| ID | Kịch bản kiểm thử | Yêu cầu / Đầu vào thực tế | Kết quả kỳ vọng | Kết quả thực tế |
|---|---|---|---|---|
| TC01 | Virtual Host Website 1 | `GET https://web1.nguyenmanh05.id.vn` | HTTP `200`, hiện Student Portal + thông tin SV | ✅ PASS |
| TC02 | Virtual Host Website 2 | `GET https://web2.nguyenmanh05.id.vn` | HTTP `200`, hiện Technology Hub + thông tin SV | ✅ PASS |
| TC03 | Cloudflare Tunnel SSL/TLS | Kiểm tra dashboard & chứng chỉ HTTPS | Cả 2 tunnel `Healthy`, HTTPS hợp lệ | ✅ PASS |
| TC04 | Kết nối phpMyAdmin ↔ MariaDB | Truy cập `/pma/` vào `web_lab.sinh_vien` | HTTP `200`, hiện 4 bản ghi tiếng Việt UTF-8 | ✅ PASS |
| TC05 | API đọc danh sách từ MariaDB | `GET https://web1.nguyenmanh05.id.vn/api/students` | HTTP `200`, `source: "MariaDB (web_lab.sinh_vien)"`, đủ `stats` (`avgScore: 7.88`) | ✅ PASS |
| TC06 | API thêm sinh viên vào MariaDB | `POST /api/students` (`K235480106099`, `Phạm Minh Tuấn`, `8.8`) | HTTP `201 Created`, tự xếp loại `Giỏi / A / 4.0`, lưu vào DB | ✅ PASS |
| TC07 | API chống trùng khóa `mssv` | `POST /api/students` trùng `K235480106099` | HTTP `409 Conflict`, `error: "DUPLICATE_MSSV"` | ✅ PASS |
| TC08 | API tìm kiếm trên MariaDB | `GET /api/students?q=K235480106099` | HTTP `200`, trả đúng 1 bản ghi khớp | ✅ PASS |
| TC09 | API xóa sinh viên khỏi MariaDB | `DELETE /api/students/5` | HTTP `200`, `deletedId: 5`, bản ghi bị xóa khỏi DB | ✅ PASS |
| TC10 | API xếp loại điểm hợp lệ | `GET /api/rank?score=8.5` | HTTP `200`, `rank: "Giỏi"`, `grade: "A"`, `gpa4: 4` | ✅ PASS |
| TC11 | API Validation điểm `> 10` | `GET /api/rank?score=11` | HTTP `400`, `error: "SCORE_TOO_HIGH"` | ✅ PASS |
| TC12 | API Validation chuỗi sai / thiếu | `GET /api/rank?score=8.5abc` và `GET /api/rank` | HTTP `400`, `INVALID_SCORE` / `MISSING_SCORE` | ✅ PASS |

---

### 3.6. Tổng kết và bài học kinh nghiệm (Bài tập 2)

#### Các lỗi kỹ thuật đã gặp phải và phương pháp khắc phục

| STT | Lỗi kỹ thuật gặp phải | Nguyên nhân gốc rễ | Phương pháp khắc phục |
|---|---|---|---|
| 1 | Trình duyệt chặn request bằng lỗi **CORS** và **Mixed Content** | Gọi trực tiếp `http://localhost:1880/api/...` từ trang web chạy trên `https://web1.nguyenmanh05.id.vn` (khác scheme và khác origin). | Định tuyến `location /api/` qua Nginx Reverse Proxy tới `http://nodered:1880` và đặt `const API_BASE = '/api'` cùng origin. |
| 2 | API trả về lỗi `404 Not Found` khi gọi qua Nginx | Viết nhầm `proxy_pass http://nodered:1880/;` (có dấu `/` ở cuối) khiến Nginx cắt mất tiền tố `/api/`. | Bỏ dấu `/` ở cuối thành `proxy_pass http://nodered:1880;` để giữ nguyên URI `/api/...`. |
| 3 | Node-RED khởi chạy trước khi MariaDB sẵn sàng nhận kết nối | `depends_on` mặc định chỉ chờ container MariaDB start chứ không chờ dịch vụ SQL bên trong khởi tạo xong. | Thêm `healthcheck` cho MariaDB và cấu hình `depends_on: mariadb: condition: service_healthy` trên service `nodered`. |
| 4 | Chuỗi sai định dạng như `8.5abc` vẫn được chấp nhận là hợp lệ | Hàm `parseFloat("8.5abc")` chỉ đọc phần số ở đầu chuỗi và trả về `8.5`. | Chuyển sang dùng `Number(scoreParam)` kết hợp kiểm tra `isNaN(score)` và chuỗi rỗng `''`. |
| 5 | Nguy cơ lộ mật khẩu CSDL nếu lưu cứng trong `flows.json` | File `flows.json` được commit lên GitHub Public để chấm bài. | Khởi tạo `mysql2` Connection Pool trong `nodered/settings.js` đọc `process.env.MARIADB_PASSWORD` từ `.env` và truy cập qua `global.get('dbPool')`. |

#### Kiến thức rút ra
- Nắm vững kiến trúc **Full-Stack Web hiện đại**: `Client (HTML/JS)` → `Cloudflare HTTPS` → `Nginx Reverse Proxy` → `Node-RED RESTful API` → `MariaDB` (kết nối trọn vẹn cả 5 dịch vụ trong Docker Compose).
- Thành thạo thiết kế RESTful API chuẩn mã trạng thái HTTP (`200`, `201`, `400`, `404`, `409`, `500`), xây dựng thuật toán xử lý & thống kê dữ liệu theo thời gian thực.
- Hiểu sâu và áp dụng thực tế các nguyên tắc bảo mật Web quan trọng: **Same-Origin/CORS**, **HTTPS/Mixed Content**, **Parameterized Query chống SQL Injection**, **HTML Escaping chống XSS** và **quản lý bí mật bằng biến môi trường**.

---

## 4. Hướng dẫn triển khai, tái lập hệ thống và hướng phát triển

### Triển khai và tái lập hệ thống
```bash
# Bước 1: Thiết lập tệp biến môi trường .env
cd BT01_NguyenVanManh_K235480106082
cp .env.example .env
# Điền MARIADB_ROOT_PASSWORD, MARIADB_PASSWORD, CLOUDFLARE_TUNNEL_TOKEN, CLOUDFLARE_TUNNEL_TOKEN_WEB2

# Bước 2: Build Node-RED (kèm driver mysql2) và khởi chạy toàn bộ hệ thống
docker compose --profile tunnel up -d --build
docker compose --profile tunnel ps
```

### Các điểm truy cập kiểm thử
- **Website 1 (Student Portal):** `https://web1.nguyenmanh05.id.vn`
- **Website 2 (Technology Hub):** `https://web2.nguyenmanh05.id.vn`
- **Bài tập 2 — Giao diện Full-Stack CRUD & Thống kê:** `https://web1.nguyenmanh05.id.vn/bt2/`
- **Bài tập 2 — Các Endpoint RESTful API:**
  - `GET / POST https://web1.nguyenmanh05.id.vn/api/students`
  - `DELETE https://web1.nguyenmanh05.id.vn/api/students/:id`
  - `GET https://web1.nguyenmanh05.id.vn/api/rank?score=8.5`
- **Node-RED Editor (local):** `http://localhost:1880` · **phpMyAdmin (local proxy):** `http://localhost/pma/`

### Hướng phát triển mở rộng
1. **Xác thực & Phân quyền (Authentication/RBAC):** Tích hợp JWT (JSON Web Token) để phân quyền Giảng viên (CRUD đầy đủ) và Sinh viên (chỉ xem/tra cứu điểm).
2. **Sao lưu CSDL tự động:** Thiết lập cron job `mariadb-dump` định kỳ lưu snapshot dữ liệu `web_lab` sang dịch vụ lưu trữ đám mây.
3. **CI/CD & Giám sát (Observability):** Kết nối GitHub Actions tự động kiểm tra cấu hình (`docker compose config`, `nginx -t`) và tích hợp Prometheus + Grafana theo dõi lưu lượng truy cập & thời gian phản hồi API.

---

## 5. SƠ ĐỒ KIẾN TRÚC, TUẦN TỰ, ERD & ĐỐI CHIẾU YÊU CẦU

### 5.1. Sơ đồ kiến trúc tổng thể và triển khai 06 container Docker
![Sơ đồ kiến trúc tổng thể và triển khai 06 container Docker trên WSL2](docs/diagrams/diag1_architecture_docker.png)

### 5.2. Biểu đồ tuần tự (Sequence Diagram) gọi Full-Stack RESTful API cùng origin
![Biểu đồ tuần tự luồng gọi Full-Stack RESTful API cùng origin](docs/diagrams/diag2_sequence_api.png)

### 5.3. Sơ đồ thực thể liên kết (ERD) cơ sở dữ liệu `web_lab` & mô hình chuẩn hóa 3NF mở rộng
![Sơ đồ ERD cơ sở dữ liệu web_lab và mô hình chuẩn hóa 3NF mở rộng](docs/diagrams/diag4_erd_mariadb.png)

### 5.4. Sơ đồ luồng xử lý 04 RESTful API trong Node-RED kết nối MariaDB
![Sơ đồ luồng xử lý 04 RESTful API trong Node-RED kết nối MariaDB](docs/diagrams/diag3_nodered_db_flow.png)

### 5.5. Bảng đối chiếu yêu cầu chức năng & quy cách đề bài

| Mã | Yêu cầu chức năng & Quy cách | Minh chứng triển khai thực tế | Kết quả |
|---|---|---|---|
| **FR-01** | Môi trường ảo hóa Linux OS (WSL2) | Ubuntu 26.04.1 LTS (Kernel 6.18-WSL2) — `images/01_wsl_docker_version.png` | Đạt |
| **FR-02** | Cài đặt Docker & Docker Compose | Docker Engine 29.8.0 & Compose v5.5.1 — `images/01_wsl_docker_version.png` | Đạt |
| **FR-03** | Triển khai 05 nhóm dịch vụ bằng `docker-compose.yml` | 06 container mang tên SV đang chạy — `images/02_docker_compose_ps.png` | Đạt |
| **FR-04** | Nginx Virtual Host 02 website / 02 tên miền phụ thật | `web1.nguyenmanh05.id.vn` & `web2.nguyenmanh05.id.vn` — `images/04`, `05` | Đạt |
| **FR-05** | Công khai HTTPS qua Cloudflare Tunnel | 02 Tunnel `web1` & `web2` trạng thái Healthy — `images/03_cloudflare_tunnel_status.png` | Đạt |
| **FR-06** | Quản trị MariaDB bằng phpMyAdmin (UTF-8) | Bảng `web_lab.sinh_vien` tiếng Việt UTF-8 & ERD — `images/06_phpmyadmin_mariadb.png` | Đạt |
| **FR-07** | Node-RED API (`http in`, `function`, `http response`) nối DB | 04 RESTful API CRUD & Rank nối MariaDB — `images/07_nodered_api_flows.png` | Đạt |
| **FR-08** | Nginx Reverse Proxy `/api/` chống CORS & Mixed Content | `location /api/` cùng origin HTTPS — `images/08_api_json_endpoint.png` | Đạt |
| **FR-09** | Frontend HTML/CSS/JS gọi Fetch API & Validation 400 | Giao diện `/bt2/` hiển thị JSON, bảng SV & lỗi HTTP 400 (`score=11`) — `images/09`, `10` | Đạt |
| **FR-10** | Định danh, 10 ảnh Full-screen, Tổng kết & GitHub Public | Repo `BTL_Web_NguyenVanManh_K235480106082` (Public), `README.md` + `images/` + PDF | Đạt |

---

## 6. PHỤ LỤC — BỘ LỆNH KIỂM THỬ NHANH (`curl` & MariaDB)

```bash
# 1. Kiểm tra mã HTTP của 02 tên miền phụ thực tế (kỳ vọng: 200 OK)
curl -s -o /dev/null -w "web1: %{http_code}\n" https://web1.nguyenmanh05.id.vn
curl -s -o /dev/null -w "web2: %{http_code}\n" https://web2.nguyenmanh05.id.vn

# 2. Kiểm thử GET /api/students (dữ liệu MariaDB + thống kê lớp)
curl -s https://web1.nguyenmanh05.id.vn/api/students

# 3. Kiểm thử POST /api/students (thêm SV -> 201 Created, trùng MSSV -> 409)
curl -i -X POST https://web1.nguyenmanh05.id.vn/api/students \
  -H "Content-Type: application/json" \
  -d '{"mssv":"K235480106099","name":"Phạm Minh Tuấn","class":"K59KTP","score":8.8}'

# 4. Kiểm thử GET /api/rank (hợp lệ -> 200 OK; sai phạm vi -> 400 Bad Request)
curl -s "https://web1.nguyenmanh05.id.vn/api/rank?score=8.5"
curl -i "https://web1.nguyenmanh05.id.vn/api/rank?score=11"

# 5. Đối chiếu trực tiếp dữ liệu UTF-8 trong MariaDB
docker compose exec mariadb mariadb -u webuser -p web_lab \
  --default-character-set=utf8mb4 -e "SELECT * FROM sinh_vien;"
```
