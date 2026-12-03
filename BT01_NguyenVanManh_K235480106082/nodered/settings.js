/**
 * Cấu hình Node-RED kết nối trực tiếp MariaDB thông qua biến môi trường (.env)
 * Sinh viên: Nguyễn Văn Mạnh - MSSV: K235480106082 - Lớp: K59KTP
 * Bảo mật: Không hardcode mật khẩu trong flows.json; sử dụng Connection Pool + Parameterized Query.
 */
const mysql = require('mysql2/promise');

const dbPool = mysql.createPool({
    host: process.env.MARIADB_HOST || 'mariadb',
    port: Number(process.env.MARIADB_PORT || 3306),
    user: process.env.MARIADB_USER || 'webuser',
    password: process.env.MARIADB_PASSWORD || '',
    database: process.env.MARIADB_DATABASE || 'web_lab',
    charset: 'utf8mb4',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
});

module.exports = {
    flowFile: 'flows.json',
    uiPort: process.env.PORT || 1880,
    functionGlobalContext: {
        dbPool: dbPool
    },
    editorTheme: {
        projects: {
            enabled: false
        }
    },
    logging: {
        console: {
            level: 'info',
            metrics: false,
            audit: false
        }
    }
};
