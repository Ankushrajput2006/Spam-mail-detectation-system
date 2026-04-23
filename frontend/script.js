const API_URL = 'http://127.0.0.1:5000';

// Check API connection on page load
document.addEventListener('DOMContentLoaded', () => {
    checkAPIConnection();
    setupEventListeners();
});

function setupEventListeners() {
    document.getElementById('classifyBtn').addEventListener('click', classifySingleEmail);
    document.getElementById('classifyBatchBtn').addEventListener('click', classifyBatchEmails);
    
    // Allow Enter+Ctrl to submit
    document.getElementById('emailInput').addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && e.ctrlKey) {
            classifySingleEmail();
        }
    });
}

function checkAPIConnection() {
    fetch(`${API_URL}/api/health`)
        .then(response => response.json())
        .then(data => {
            updateStatus(true);
        })
        .catch(error => {
            console.error('API connection error:', error);
            updateStatus(false);
        });
}

function updateStatus(isOnline) {
    const statusElement = document.getElementById('status');
    const statusText = document.getElementById('statusText');
    
    if (isOnline) {
        statusElement.classList.remove('offline');
        statusElement.classList.add('online');
        statusText.textContent = '✓ Connected to API';
    } else {
        statusElement.classList.remove('online');
        statusElement.classList.add('offline');
        statusText.textContent = '✗ API Not Available - Make sure backend is running';
    }
}

function classifySingleEmail() {
    const emailText = document.getElementById('emailInput').value.trim();
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');
    const classifyBtn = document.getElementById('classifyBtn');
    
    // Clear previous results and errors
    resultDiv.style.display = 'none';
    errorDiv.style.display = 'none';
    errorDiv.textContent = '';
    
    if (!emailText) {
        errorDiv.textContent = '⚠️ Please enter an email to classify';
        errorDiv.style.display = 'block';
        return;
    }
    
    // Disable button during request
    classifyBtn.disabled = true;
    classifyBtn.textContent = 'Classifying...';
    
    fetch(`${API_URL}/api/classify`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ email: emailText })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            errorDiv.textContent = `⚠️ Error: ${data.error}`;
            errorDiv.style.display = 'block';
        } else {
            displayResult(data);
        }
    })
    .catch(error => {
        console.error('Classification error:', error);
        errorDiv.textContent = `⚠️ Error: ${error.message}. Make sure the API is running on http://127.0.0.1:5000`;
        errorDiv.style.display = 'block';
    })
    .finally(() => {
        classifyBtn.disabled = false;
        classifyBtn.textContent = 'Classify Email';
    });
}

function displayResult(data) {
    const resultDiv = document.getElementById('result');
    const resultCard = document.getElementById('resultCard');
    
    const label = data.label;
    const confidence = (data.confidence * 100).toFixed(2);
    const isSpam = data.prediction === 1;
    
    // Update result card styling
    resultCard.classList.remove('spam', 'legitimate');
    resultCard.classList.add(isSpam ? 'spam' : 'legitimate');
    
    // Update content
    document.getElementById('resultLabel').textContent = label;
    document.getElementById('resultIcon').textContent = isSpam ? '🚫' : '✅';
    document.getElementById('resultClassification').textContent = label;
    document.getElementById('resultConfidence').textContent = `${confidence}%`;
    document.getElementById('probLegitimate').textContent = 
        `${(data.probabilities.legitimate * 100).toFixed(2)}%`;
    document.getElementById('probSpam').textContent = 
        `${(data.probabilities.spam * 100).toFixed(2)}%`;
    
    // Update confidence bar
    const confidenceBar = document.getElementById('confidenceBar');
    confidenceBar.style.width = confidence + '%';
    
    resultDiv.style.display = 'block';
    
    // Scroll to result
    resultDiv.scrollIntoView({ behavior: 'smooth' });
}

function classifyBatchEmails() {
    const batchText = document.getElementById('batchInput').value.trim();
    const batchResultsDiv = document.getElementById('batchResults');
    const classifyBatchBtn = document.getElementById('classifyBatchBtn');
    
    // Clear previous results
    batchResultsDiv.style.display = 'none';
    
    if (!batchText) {
        alert('⚠️ Please enter emails to classify');
        return;
    }
    
    // Split emails by '---'
    const emails = batchText
        .split('---')
        .map(e => e.trim())
        .filter(e => e.length > 0);
    
    if (emails.length === 0) {
        alert('⚠️ Please enter at least one email');
        return;
    }
    
    // Disable button during request
    classifyBatchBtn.disabled = true;
    classifyBatchBtn.textContent = `Classifying ${emails.length} emails...`;
    
    fetch(`${API_URL}/api/classify-batch`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ emails: emails })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert(`⚠️ Error: ${data.error}`);
        } else {
            displayBatchResults(data.results);
        }
    })
    .catch(error => {
        console.error('Batch classification error:', error);
        alert(`⚠️ Error: ${error.message}`);
    })
    .finally(() => {
        classifyBatchBtn.disabled = false;
        classifyBatchBtn.textContent = 'Classify Batch';
    });
}

function displayBatchResults(results) {
    const batchResultsDiv = document.getElementById('batchResults');
    const batchResultsContainer = document.getElementById('batchResultsContainer');
    
    batchResultsContainer.innerHTML = '';
    
    let spamCount = 0;
    let legitimateCount = 0;
    
    results.forEach((result, index) => {
        const isSpam = result.prediction === 1;
        if (isSpam) spamCount++;
        else legitimateCount++;
        
        const resultItem = document.createElement('div');
        resultItem.className = `batch-result-item ${isSpam ? 'spam' : 'legitimate'}`;
        
        const truncatedEmail = result.email.length > 50 
            ? result.email.substring(0, 50) + '...' 
            : result.email;
        
        resultItem.innerHTML = `
            <div class="batch-item-text">
                <strong>Email ${index + 1}:</strong> ${truncatedEmail}
                <br>
                <small style="opacity: 0.7;">Confidence: ${(result.confidence * 100).toFixed(2)}%</small>
            </div>
            <span class="batch-item-label ${isSpam ? 'spam' : 'legitimate'}">
                ${isSpam ? '🚫 Spam' : '✅ Legitimate'}
            </span>
        `;
        
        batchResultsContainer.appendChild(resultItem);
    });
    
    // Add summary
    const summary = document.createElement('div');
    summary.style.cssText = 'margin-top: 20px; padding: 15px; background: #f0f0f0; border-radius: 8px;';
    summary.innerHTML = `
        <strong>Summary:</strong>
        <br>Total: ${results.length} | 
        ✅ Legitimate: ${legitimateCount} | 
        🚫 Spam: ${spamCount}
    `;
    batchResultsContainer.appendChild(summary);
    
    batchResultsDiv.style.display = 'block';
    batchResultsDiv.scrollIntoView({ behavior: 'smooth' });
}

function loadExample(button) {
    const emailText = button.parentElement.querySelector('p').textContent.slice(1, -1); // Remove quotes
    document.getElementById('emailInput').value = emailText;
    document.getElementById('emailInput').focus();
    classifySingleEmail();
}

// Retry API connection periodically
setInterval(checkAPIConnection, 30000); // Check every 30 seconds
