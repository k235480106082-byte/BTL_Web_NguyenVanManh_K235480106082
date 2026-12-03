// Student API & MariaDB Full-Stack Demo - Bài Tập 2
// Sinh viên: Nguyễn Văn Mạnh - MSSV: K235480106082 - Lớp: K59KTP

document.addEventListener('DOMContentLoaded', function() {
    const API_BASE = '/api';

    // Stats Elements
    const statTotal = document.getElementById('stat-total');
    const statAvg = document.getElementById('stat-avg');
    const statMax = document.getElementById('stat-max');
    const statMin = document.getElementById('stat-min');
    const distBar = document.getElementById('dist-bar');
    const distLegend = document.getElementById('dist-legend');

    // CRUD Elements
    const addForm = document.getElementById('add-student-form');
    const inputMssv = document.getElementById('input-mssv');
    const inputName = document.getElementById('input-name');
    const inputClass = document.getElementById('input-class');
    const inputScore = document.getElementById('input-score');
    const btnAddStudent = document.getElementById('btn-add-student');
    const addFeedback = document.getElementById('add-feedback');

    const searchInput = document.getElementById('search-input');
    const rankFilter = document.getElementById('rank-filter');
    const btnFetchStudents = document.getElementById('btn-fetch-students');
    const studentsLoading = document.getElementById('students-loading');
    const studentsError = document.getElementById('students-error');
    const studentsData = document.getElementById('students-data');
    const studentsJson = document.getElementById('students-json');
    const studentsTableWrapper = document.getElementById('students-table-wrapper');
    const studentsTbody = document.getElementById('students-tbody');
    const studentsStatus = document.getElementById('students-status');
    const toggleStudentsJson = document.getElementById('toggle-students-json');

    // Rank Elements
    const btnFetchRank = document.getElementById('btn-fetch-rank');
    const scoreInput = document.getElementById('score-input');
    const rankLoading = document.getElementById('rank-loading');
    const rankError = document.getElementById('rank-error');
    const rankResult = document.getElementById('rank-result');
    const rankJson = document.getElementById('rank-json');
    const resultCard = document.getElementById('result-card');
    const resultRank = document.getElementById('result-rank');
    const resultScore = document.getElementById('result-score');
    const resultMessage = document.getElementById('result-message');
    const toggleJson = document.getElementById('toggle-json');
    const rankStatus = document.getElementById('rank-status');

    function show(el) { el.classList.add('active'); }
    function hide(el) { el.classList.remove('active'); }
    function showError(el, msg) { el.textContent = msg; show(el); }
    function hideError(el) { hide(el); el.textContent = ''; }
    function formatJson(obj) { return JSON.stringify(obj, null, 2); }
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = String(text ?? '');
        return div.innerHTML;
    }

    function rankBadgeClass(rank) {
        switch (rank) {
            case 'Giỏi': return 'badge-gioi';
            case 'Khá': return 'badge-kha';
            case 'Trung bình': return 'badge-tb';
            default: return 'badge-yeu';
        }
    }

    function renderStats(stats) {
        if (!stats) return;
        statTotal.textContent = stats.total;
        statAvg.textContent = stats.avgScore.toFixed(2);
        statMax.textContent = stats.maxScore.toFixed(1);
        statMin.textContent = stats.minScore.toFixed(1);

        const total = stats.total || 1;
        const items = [
            { label: 'Giỏi', count: stats.distribution['Giỏi'] || 0, cls: 'seg-gioi' },
            { label: 'Khá', count: stats.distribution['Khá'] || 0, cls: 'seg-kha' },
            { label: 'Trung bình', count: stats.distribution['Trung bình'] || 0, cls: 'seg-tb' },
            { label: 'Yếu', count: stats.distribution['Yếu'] || 0, cls: 'seg-yeu' }
        ];

        distBar.innerHTML = items.map(it => {
            const pct = ((it.count / total) * 100).toFixed(1);
            return it.count > 0 ? `<div class="dist-seg ${it.cls}" style="width:${pct}%" title="${it.label}: ${it.count} (${pct}%)"></div>` : '';
        }).join('');

        distLegend.innerHTML = items.map(it => {
            const pct = stats.total ? ((it.count / stats.total) * 100).toFixed(0) : 0;
            return `<span class="legend-item"><i class="dot ${it.cls}"></i>${it.label}: <strong>${it.count}</strong> (${pct}%)</span>`;
        }).join('');
    }

    // ============ GET /api/students ============
    async function fetchStudents() {
        hideError(studentsError);
        show(studentsLoading);
        btnFetchStudents.disabled = true;

        try {
            const params = new URLSearchParams();
            const q = searchInput.value.trim();
            const rk = rankFilter.value;
            if (q) params.set('q', q);
            if (rk) params.set('rank', rk);
            const qs = params.toString() ? `?${params.toString()}` : '';

            const response = await fetch(`${API_BASE}/students${qs}`);
            const data = await response.json();
            hide(studentsLoading);

            if (!response.ok || data.ok !== 1) {
                throw new Error(data.msg || 'Lỗi không xác định');
            }

            studentsStatus.textContent = `✓ Kết nối MariaDB (${data.students.length} bản ghi)`;
            studentsStatus.className = 'status-indicator success';

            renderStats(data.stats);
            studentsJson.textContent = formatJson(data);
            if (toggleStudentsJson.checked) show(studentsData);
            else hide(studentsData);

            studentsTbody.innerHTML = '';
            if (data.students.length === 0) {
                studentsTbody.innerHTML = '<tr><td colspan="8" style="text-align:center;color:#64748b;">Không có sinh viên nào khớp bộ lọc.</td></tr>';
            } else {
                data.students.forEach(st => {
                    const tr = document.createElement('tr');
                    tr.innerHTML = `
                        <td>${st.id}</td>
                        <td><strong>${escapeHtml(st.mssv || '—')}</strong></td>
                        <td>${escapeHtml(st.name)}</td>
                        <td>${escapeHtml(st.class)}</td>
                        <td><strong>${Number(st.score).toFixed(1)}</strong></td>
                        <td>${escapeHtml(st.grade || '—')} (${st.gpa4 !== undefined ? Number(st.gpa4).toFixed(1) : '—'})</td>
                        <td><span class="rank-pill ${rankBadgeClass(st.rank)}">${escapeHtml(st.rank || '—')}</span></td>
                        <td><button type="button" class="btn-del" data-id="${st.id}" data-name="${escapeHtml(st.name)}">Xóa</button></td>
                    `;
                    studentsTbody.appendChild(tr);
                });
            }
            show(studentsTableWrapper);
        } catch (error) {
            hide(studentsLoading);
            showError(studentsError, `Lỗi: ${error.message}`);
            studentsStatus.textContent = '✗ Lỗi kết nối';
            studentsStatus.className = 'status-indicator error';
        } finally {
            btnFetchStudents.disabled = false;
        }
    }

    // ============ POST /api/students ============
    addForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        addFeedback.className = 'form-feedback';
        addFeedback.textContent = 'Đang lưu vào MariaDB...';
        btnAddStudent.disabled = true;

        try {
            const payload = {
                mssv: inputMssv.value.trim(),
                name: inputName.value.trim(),
                class: inputClass.value.trim(),
                score: Number(inputScore.value)
            };
            const response = await fetch(`${API_BASE}/students`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            const data = await response.json();
            if (!response.ok || data.ok !== 1) {
                throw new Error(data.msg || 'Không thể thêm sinh viên');
            }
            addFeedback.className = 'form-feedback ok';
            addFeedback.textContent = `✓ ${data.msg}: ${data.student.mssv} - ${data.student.name} (${data.student.rank} / ${data.student.grade})`;
            inputMssv.value = '';
            inputName.value = '';
            inputScore.value = '';
            await fetchStudents();
        } catch (err) {
            addFeedback.className = 'form-feedback err';
            addFeedback.textContent = `✗ ${err.message}`;
        } finally {
            btnAddStudent.disabled = false;
        }
    });

    // ============ DELETE /api/students/:id ============
    studentsTbody.addEventListener('click', async function(e) {
        const btn = e.target.closest('.btn-del');
        if (!btn) return;
        const id = btn.getAttribute('data-id');
        const name = btn.getAttribute('data-name');
        if (!confirm(`Xác nhận xóa sinh viên "${name}" (ID: ${id}) khỏi MariaDB?`)) return;

        btn.disabled = true;
        try {
            const response = await fetch(`${API_BASE}/students/${encodeURIComponent(id)}`, { method: 'DELETE' });
            const data = await response.json();
            if (!response.ok || data.ok !== 1) {
                throw new Error(data.msg || 'Xóa thất bại');
            }
            await fetchStudents();
        } catch (err) {
            alert('Lỗi xóa: ' + err.message);
            btn.disabled = false;
        }
    });

    // ============ GET /api/rank ============
    async function fetchRank() {
        const scoreValue = scoreInput.value.trim();
        hideError(rankError);
        hide(rankResult);
        hide(rankJson);
        show(rankLoading);
        btnFetchRank.disabled = true;
        rankStatus.textContent = '';

        try {
            const response = await fetch(`${API_BASE}/rank?score=${encodeURIComponent(scoreValue)}`);
            const data = await response.json();
            hide(rankLoading);

            rankJson.textContent = formatJson(data);
            if (toggleJson.checked) show(rankJson);

            if (!response.ok || data.ok !== 1) {
                throw new Error(data.msg || 'Lỗi không xác định');
            }

            rankStatus.textContent = '✓ Thành công';
            rankStatus.className = 'status-indicator success';

            const rankCls = data.rank.toLowerCase().replace(' ', '-');
            resultCard.className = 'result-card ' + rankCls;
            const gradeInfo = (data.grade !== undefined && data.gpa4 !== undefined)
                ? ` — Điểm chữ: ${data.grade} | Hệ 4: ${Number(data.gpa4).toFixed(1)}`
                : '';
            resultRank.textContent = data.rank;
            resultScore.textContent = `Điểm hệ 10: ${data.score}${gradeInfo}`;
            resultMessage.textContent = getRankMessage(data.rank, data.score);
            show(rankResult);
        } catch (error) {
            hide(rankLoading);
            showError(rankError, `Lỗi: ${error.message}`);
            rankStatus.textContent = '✗ Thất bại (HTTP 400)';
            rankStatus.className = 'status-indicator error';
            scoreInput.classList.add('error-input');
        } finally {
            btnFetchRank.disabled = false;
            if (window.location.hash === '#rank-section') {
                const rankSec = document.getElementById('rank-section');
                if (rankSec) rankSec.scrollIntoView({ behavior: 'instant', block: 'start' });
            }
        }
    }

    function getRankMessage(rank, score) {
        switch (rank) {
            case 'Giỏi': return `Xuất sắc! Điểm ${score} đạt loại Giỏi.`;
            case 'Khá': return `Tốt! Điểm ${score} đạt loại Khá.`;
            case 'Trung bình': return `Đạt. Điểm ${score} đạt loại Trung bình.`;
            case 'Yếu': return `Cần cố gắng hơn. Điểm ${score} loại Yếu.`;
            default: return '';
        }
    }

    // Event Listeners
    btnFetchStudents.addEventListener('click', fetchStudents);
    rankFilter.addEventListener('change', fetchStudents);
    let searchTimer;
    searchInput.addEventListener('input', () => {
        clearTimeout(searchTimer);
        searchTimer = setTimeout(fetchStudents, 250);
    });
    toggleStudentsJson.addEventListener('change', function() {
        if (this.checked) show(studentsData); else hide(studentsData);
    });

    btnFetchRank.addEventListener('click', function() {
        scoreInput.classList.remove('error-input');
        fetchRank();
    });
    scoreInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            scoreInput.classList.remove('error-input');
            fetchRank();
        }
    });
    toggleJson.addEventListener('change', function() {
        if (this.checked) show(rankJson); else hide(rankJson);
    });
    document.querySelectorAll('.quick-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            scoreInput.value = this.getAttribute('data-score');
            scoreInput.classList.remove('error-input');
            fetchRank();
        });
    });

    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.has('score')) {
        scoreInput.value = urlParams.get('score');
    }

    fetchStudents();
    fetchRank();
});
