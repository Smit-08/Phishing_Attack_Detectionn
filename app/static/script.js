document.addEventListener('DOMContentLoaded', () => {
    loadHistory();
});

async function scanUrl() {
    const urlInput = document.getElementById('urlInput');
    const resultArea = document.getElementById('resultArea');
    const resultContent = document.getElementById('resultContent');
    const predictionText = document.getElementById('predictionText');
    const scoreFill = document.getElementById('scoreFill');
    const riskScore = document.getElementById('riskScore');
    const analysisGrid = document.getElementById('analysisGrid');

    const url = urlInput.value.trim();
    if (!url) return;

    // UI Feedback
    resultArea.classList.remove('hidden');
    resultContent.classList.add('loading');
    predictionText.innerText = "Analyzing Threat...";

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();
        resultContent.classList.remove('loading');

        if (data.error) {
            predictionText.innerText = "Error: " + data.error;
            return;
        }

        // Update UI with Core Results
        predictionText.innerText = data.result;
        riskScore.innerText = data.risk_score;
        scoreFill.style.width = `${data.risk_score}%`;

        // Color coding based on risk
        const isPhish = data.result === 'Phishing';
        predictionText.style.color = isPhish ? 'var(--danger)' : 'var(--safe)';
        scoreFill.style.background = isPhish ? 'var(--danger)' : 'var(--safe)';

        // Render Analysis Breakdown (Explainable AI)
        if (analysisGrid && data.analysis) {
            analysisGrid.innerHTML = '';
            Object.entries(data.analysis).forEach(([key, value]) => {
                const card = document.createElement('div');
                card.className = 'analysis-card';
                card.innerHTML = `
                    <span class="label">${key}</span>
                    <span class="value">${value}</span>
                `;
                analysisGrid.appendChild(card);
            });
        }

        // Save to History
        saveToHistory({
            url: data.url,
            result: data.result,
            risk: data.risk_score,
            time: new Date().toLocaleTimeString()
        });

    } catch (e) {
        console.error(e);
        predictionText.innerText = "Connection Failed";
        resultContent.classList.remove('loading');
    }
}

function saveToHistory(scan) {
    let history = JSON.parse(localStorage.getItem('phishHistory') || '[]');
    history.unshift(scan);
    history = history.slice(0, 5); // Keep last 5
    localStorage.setItem('phishHistory', JSON.stringify(history));
    loadHistory();
}

function loadHistory() {
    const historyList = document.getElementById('historyList');
    if (!historyList) return;

    const history = JSON.parse(localStorage.getItem('phishHistory') || '[]');
    if (history.length === 0) {
        historyList.innerHTML = '<p class="muted">No recent scans</p>';
        return;
    }

    historyList.innerHTML = history.map(scan => `
        <div class="history-item">
            <span class="history-url" title="${scan.url}">${scan.url.substring(0, 30)}${scan.url.length > 30 ? '...' : ''}</span>
            <span class="history-badge ${scan.result.toLowerCase()}">${scan.risk}%</span>
        </div>
    `).join('');
}
