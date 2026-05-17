// Theme management
function toggleTheme() {
    const html = document.documentElement;
    const curr = html.getAttribute('data-theme');
    const next = curr === 'dark' ? 'light' : 'dark';
    html.setAttribute('data-theme', next);
    localStorage.setItem('theme', next);
    document.querySelector('.theme-icon').textContent = next === 'dark' ? '🌙' : '☀️';
}

(function initTheme() {
    const saved = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', saved);
    const icon = document.querySelector('.theme-icon');
    if (icon) icon.textContent = saved === 'dark' ? '🌙' : '☀️';
})();

// Mobile nav
function toggleMobileNav() {
    document.getElementById('mobileNav')?.classList.toggle('open');
}

// History sidebar
function toggleHistory() {
    document.getElementById('historySidebar')?.classList.toggle('open');
    document.getElementById('historyOverlay')?.classList.toggle('open');
    loadHistory();
}

async function loadHistory() {
    try {
        const res = await fetch('/api/history');
        const history = await res.json();
        renderHistory(history);
    } catch(e) {}
}

function renderHistory(history) {
    const list = document.getElementById('historyList');
    if (!list) return;
    if (!history || history.length === 0) {
        list.innerHTML = '<div class="history-empty">Belum ada riwayat</div>';
        return;
    }
    list.innerHTML = history.map(item => `
        <div class="history-item">
            <div class="history-item-header">
                <span class="history-algo">${item.algorithm}</span>
                <span class="history-time">${item.time}</span>
            </div>
            <span class="history-mode">${item.mode === 'encrypt' ? '🔒 ENKRIPSI' : '🔓 DEKRIPSI'}</span>
            <div class="history-input">Input: ${truncate(item.input, 40)}</div>
            <div class="history-input" style="color:var(--text3)">Key: ${item.key}</div>
            <div class="history-output">Output: ${truncate(item.output, 40)}</div>
        </div>
    `).join('');
}

async function clearHistory() {
    await fetch('/api/history/clear', { method: 'POST' });
    renderHistory([]);
}

function truncate(str, n) {
    if (!str) return '';
    return str.length > n ? str.substring(0, n) + '...' : str;
}

// Step renderer
function renderSteps(steps, container) {
    container.innerHTML = '';
    steps.forEach((step, idx) => {
        const card = document.createElement('div');
        card.className = 'step-card';
        card.style.animationDelay = (idx * 0.05) + 's';
        card.innerHTML = buildStepHTML(step, idx);
        container.appendChild(card);
    });
}

function buildStepHTML(step, idx) {
    const icons = ['📐', '📊', '🔢', '⚙️', '✅'];
    const icon = icons[idx % icons.length];
    let bodyHTML = '';

    if (step.type === 'formula') {
        bodyHTML = `
            <div class="formula-block">${step.content}</div>
            <div class="formula-desc">${step.description}</div>
        `;
    } else if (step.type === 'table' || step.type === 'affine_table') {
        bodyHTML = buildCharTable(step.char_steps, ['Karakter', 'Numerik', 'Formula', 'Hasil']);
    } else if (step.type === 'vigenere_table') {
        bodyHTML = buildVigenereTable(step.char_steps);
    } else if (step.type === 'text_prep') {
        bodyHTML = `
            <div class="info-block">
                <strong>Teks Original:</strong> <code>${step.original}</code><br>
                <strong>Teks Bersih:</strong> <code>${step.cleaned || step.prepared || ''}</code><br>
                ${step.pairs ? '<strong>Pasangan:</strong> ' + step.pairs.map(p => `<code>${p}</code>`).join(' ') : ''}
                <br><small style="color:var(--text3)">${step.note}</small>
            </div>
        `;
    } else if (step.type === 'info') {
        const cls = step.valid ? 'success' : 'warning';
        bodyHTML = `
            <div class="info-block ${cls}">
                ${step.content}<br><code>${step.detail || ''}</code>
            </div>
        `;
    } else if (step.type === 'inverse_calc') {
        bodyHTML = `
            <div class="info-block">
                ${step.content}<br>
                <code>${step.detail}</code>
            </div>
        `;
    } else if (step.type === 'matrix_display') {
        bodyHTML = buildMatrixHTML(step.matrix, `Matriks Kunci ${step.size}×${step.size}`);
    } else if (step.type === 'inverse_matrix') {
        bodyHTML = `
            <div style="margin-bottom:0.75rem">
                <div class="formula-desc">det(K) mod 26 = ${step.det}, det⁻¹ mod 26 = ${step.det_inv}</div>
            </div>
            <div class="matrix-container">
                ${buildMatrixHTMLInner(step.original, 'K (Original)')}
                <div class="matrix-op">→</div>
                ${buildMatrixHTMLInner(step.inverse, 'K⁻¹ (Invers)')}
            </div>
        `;
    } else if (step.type === 'hill_blocks') {
        bodyHTML = buildHillBlocks(step.blocks, step.n, step.mode);
    } else if (step.type === 'playfair_matrix') {
        bodyHTML = buildPlayfairMatrix(step.matrix, step.key);
    } else if (step.type === 'playfair_pairs') {
        bodyHTML = buildPlayfairPairs(step.pairs, step.matrix);
    } else if (step.type === 'result') {
        bodyHTML = `
            <div class="result-step">
                <div class="result-row">
                    <span class="result-label">Plaintext</span>
                    <div class="result-value plain">${step.plaintext}</div>
                </div>
                <div class="result-row">
                    <span class="result-label">Ciphertext</span>
                    <div class="result-value cipher">${step.ciphertext}</div>
                </div>
            </div>
        `;
    }

    return `
        <div class="step-card-header">${icon} Langkah ${idx + 1}: ${step.title}</div>
        <div class="step-card-body">${bodyHTML}</div>
    `;
}

function buildCharTable(charSteps, headers) {
    return `
        <div style="overflow-x:auto">
        <table class="process-table">
            <thead><tr>
                <th>${headers[0]}</th>
                <th>${headers[1]}</th>
                <th>${headers[2]}</th>
                <th>${headers[3]}</th>
            </tr></thead>
            <tbody>
                ${charSteps.map(s => `<tr>
                    <td class="cell-char">${s.original}</td>
                    <td>${s.numeric}</td>
                    <td class="${s.formula === 'tidak diubah' || s.formula === 'tidak diubah (bukan huruf)' ? 'cell-skip' : 'cell-formula'}">${s.formula}</td>
                    <td class="cell-result">${s.result}</td>
                </tr>`).join('')}
            </tbody>
        </table>
        </div>
    `;
}

function buildVigenereTable(charSteps) {
    return `
        <div style="overflow-x:auto">
        <table class="process-table">
            <thead><tr>
                <th>Karakter</th>
                <th>Key</th>
                <th>P Val</th>
                <th>K Val</th>
                <th>Formula</th>
                <th>Hasil</th>
            </tr></thead>
            <tbody>
                ${charSteps.map(s => `<tr>
                    <td class="cell-char">${s.original}</td>
                    <td class="cell-key">${s.key_char}</td>
                    <td>${s.p_val}</td>
                    <td>${s.k_val}</td>
                    <td class="${s.formula === 'tidak diubah' ? 'cell-skip' : 'cell-formula'}">${s.formula}</td>
                    <td class="cell-result">${s.result}</td>
                </tr>`).join('')}
            </tbody>
        </table>
        </div>
    `;
}

function buildMatrixHTML(matrix, label) {
    return `<div class="matrix-wrap">
        <div class="matrix-label">${label}</div>
        ${buildMatrixGrid(matrix)}
    </div>`;
}

function buildMatrixHTMLInner(matrix, label) {
    return `<div class="matrix-wrap">
        <div class="matrix-label">${label}</div>
        ${buildMatrixGrid(matrix)}
    </div>`;
}

function buildMatrixGrid(matrix) {
    const n = matrix.length;
    return `<div class="matrix" style="grid-template-columns: repeat(${n}, 42px)">
        ${matrix.map(row => row.map(cell => `<div class="matrix-cell">${cell}</div>`).join('')).join('')}
    </div>`;
}

function buildHillBlocks(blocks, n, mode) {
    return blocks.map((b, i) => {
        const inputVec = mode === 'decrypt' ? b.c_vec : b.p_vec;
        const outputVec = mode === 'decrypt' ? b.p_vec : b.c_vec;
        const outputChars = mode === 'decrypt' ? b.p_chars : b.c_chars;
        return `
        <div class="hill-block-calc">
            <div class="hill-block-header">Blok ${i+1}: "${b.block}" → [${inputVec.join(', ')}]</div>
            <div class="matrix-container" style="margin-bottom:0.75rem">
                ${buildMatrixHTMLInner(b.matrix, 'Matriks')}
                <div class="matrix-op">×</div>
                <div class="matrix-wrap">
                    <div class="matrix-label">Vektor</div>
                    <div class="matrix" style="grid-template-columns: 42px">
                        ${inputVec.map(v => `<div class="matrix-cell">${v}</div>`).join('')}
                    </div>
                </div>
                <div class="matrix-op">=</div>
                <div class="matrix-wrap">
                    <div class="matrix-label">Hasil mod 26</div>
                    <div class="matrix" style="grid-template-columns: 42px">
                        ${outputVec.map(v => `<div class="matrix-cell" style="color:var(--green)">${v}</div>`).join('')}
                    </div>
                </div>
            </div>
            ${b.calc_detail.map(d => `<div class="hill-calc-row">${d}</div>`).join('')}
            <div class="hill-result-chars">→ ${outputChars.join(' ')}</div>
        </div>`;
    }).join('');
}

function buildPlayfairMatrix(matrix, key) {
    const keySet = new Set(key.replace(/J/g, 'I').split('').filter(c => /[A-Z]/.test(c)));
    const cells = matrix.flat();
    return `
        <div style="display:flex;flex-direction:column;align-items:center;gap:0.75rem">
            <div class="playfair-matrix">
                ${cells.map(c => `<div class="playfair-cell ${keySet.has(c) ? 'key-letter' : ''}">${c}</div>`).join('')}
            </div>
            <div style="font-size:0.75rem;color:var(--text3);font-family:'Space Mono',monospace">
                <span style="background:var(--accent3);color:var(--accent2);padding:0.2rem 0.5rem;border-radius:4px;margin-right:0.5rem">■ Huruf dari key</span>
                Huruf lainnya
            </div>
        </div>
    `;
}

function buildPlayfairPairs(pairs, matrix) {
    return `<div class="pair-steps">
        ${pairs.map(p => `
            <div class="pair-step">
                <span class="pair-chars">${p.pair[0]} ${p.pair[1]}</span>
                <span style="color:var(--text3);font-size:0.75rem">(${p.pos_a[0]},${p.pos_a[1]}) & (${p.pos_b[0]},${p.pos_b[1]})</span>
                <span class="pair-rule">${p.rule}</span>
                <span class="pair-arrow">→</span>
                <span class="pair-result">${p.result[0]} ${p.result[1]}</span>
            </div>
        `).join('')}
    </div>`;
}

// Generic cipher form handler
async function submitCipher(endpoint, getPayload, resultEl, stepsEl, errorEl, btnEl) {
    errorEl.classList.remove('show');
    btnEl.innerHTML = '<div class="spinner"></div> Memproses...';
    btnEl.classList.add('loading');

    try {
        const payload = getPayload();
        if (!payload) {
            btnEl.innerHTML = '🔐 Proses';
            btnEl.classList.remove('loading');
            return;
        }
        const res = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const data = await res.json();
        if (data.error) {
            errorEl.textContent = '⚠️ ' + data.error;
            errorEl.classList.add('show');
        } else {
            resultEl.innerHTML = `<span style="letter-spacing:0.1em">${data.result}</span>`;
            renderSteps(data.steps, stepsEl);
        }
    } catch(e) {
        errorEl.textContent = '⚠️ Terjadi kesalahan koneksi';
        errorEl.classList.add('show');
    }

    btnEl.innerHTML = '🔐 Proses';
    btnEl.classList.remove('loading');
}
