async function scanUrl() {
    const urlInput = document.getElementById('urlInput');
    const resultArea = document.getElementById('resultArea');
    const resultContent = document.getElementById('resultContent');
    const predictionText = document.getElementById('predictionText');
    const scoreFill = document.getElementById('scoreFill');
    const riskScore = document.getElementById('riskScore');

    const url = urlInput.value;
    if (!url) return;

    resultArea.classList.remove('hidden');
    resultContent.style.opacity = '0.5';
    predictionText.innerText = "Analyzing...";

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        resultContent.style.opacity = '1';

        if (data.error) {
            predictionText.innerText = "Error";
            return;
        }

        predictionText.innerText = data.result;
        riskScore.innerText = data.risk_score;
        scoreFill.style.width = `${data.risk_score}%`;

        if (data.result === 'Phishing') {
            predictionText.style.color = 'var(--danger)';
            scoreFill.style.background = 'var(--danger)';
        } else {
            predictionText.style.color = 'var(--safe)';
            scoreFill.style.background = 'var(--safe)';
        }

    } catch (e) {
        console.error(e);
        predictionText.innerText = "Connection Error";
    }
}
