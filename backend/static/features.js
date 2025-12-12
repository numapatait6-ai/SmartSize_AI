// Features Page Functionality - Multi-Brand Version
document.addEventListener('DOMContentLoaded', function() {
    initializeTabs();
    initializeFileUploads();
    initializeFallbacks();
    initializeAnalysis();
    initializeFeedback();
});

// Tab Switching
function initializeTabs() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    const panels = document.querySelectorAll('.panel');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const targetTab = button.getAttribute('data-tab');
            
            // Update active tab
            tabButtons.forEach(btn => btn.classList.remove('active'));
            button.classList.add('active');
            
            // Show target panel
            panels.forEach(panel => {
                panel.classList.remove('active');
                if (panel.id === `${targetTab}-panel`) {
                    panel.classList.add('active');
                }
            });
            
            // Update analyze button text based on active tab
            const analyzeBtn = document.getElementById('analyzeBtn');
            if (targetTab === 'photo') {
                analyzeBtn.innerHTML = '<i class="fas fa-magic"></i> Analyze Photo';
            } else {
                analyzeBtn.innerHTML = '<i class="fas fa-magic"></i> Calculate Size';
            }
        });
    });
}

function displayConfidence(confidence) {
    const confidenceFill = document.getElementById('confidenceFill');
    const confidencePercentage = document.getElementById('confidencePercentage');
    const confidenceText = document.getElementById('confidenceText');
    
    if (!confidenceFill || !confidencePercentage || !confidenceText) return;
    
    const percentage = Math.round(confidence * 100);
    
    // Update the visual elements
    confidenceFill.style.width = `${percentage}%`;
    confidencePercentage.textContent = `${percentage}%`;
    
    // Update confidence text based on percentage
    if (percentage >= 90) {
        confidenceText.textContent = 'Very high confidence - Excellent match!';
    } else if (percentage >= 80) {
        confidenceText.textContent = 'High confidence - Great match!';
    } else if (percentage >= 70) {
        confidenceText.textContent = 'Good confidence - Reliable prediction';
    } else if (percentage >= 60) {
        confidenceText.textContent = 'Moderate confidence - Consider trying this size';
    } else {
        confidenceText.textContent = 'Lower confidence - May want to verify with measurements';
    }
    
    // Update confidence bar color based on percentage
    if (percentage >= 80) {
        confidenceFill.style.background = 'linear-gradient(90deg, #10b981, #34d399)'; // Green
    } else if (percentage >= 60) {
        confidenceFill.style.background = 'linear-gradient(90deg, #f59e0b, #fbbf24)'; // Yellow
    } else {
        confidenceFill.style.background = 'linear-gradient(90deg, #ef4444, #f87171)'; // Red
    }
}

// File Upload Handling
function initializeFileUploads() {
    // Photo tab file upload
    const photoInput = document.getElementById('photoInput');
    const photoPreview = document.getElementById('photoPreview');
    
    photoInput.addEventListener('change', function(e) {
        handleFileUpload(e.target.files[0], photoPreview, 'photoUploadBox');
    });

    // Manual tab file upload
    const manualPhotoInput = document.getElementById('manualPhotoInput');
    const manualPhotoPreview = document.getElementById('manualPhotoPreview');
    
    manualPhotoInput.addEventListener('change', function(e) {
        handleFileUpload(e.target.files[0], manualPhotoPreview, 'manualPhotoFallback');
    });
}

function handleFileUpload(file, previewElement, uploadBoxId) {
    if (!file) return;
    
    if (!file.type.startsWith('image/')) {
        showNotification('Please upload an image file', 'error');
        return;
    }
    
    if (file.size > 10 * 1024 * 1024) {
        showNotification('Image size should be less than 10MB', 'error');
        return;
    }
    
    const reader = new FileReader();
    reader.onload = function(e) {
        previewElement.innerHTML = `
            <div class="preview-content">
                <img src="${e.target.result}" alt="Preview">
                <button class="remove-preview" onclick="removePreview(this)">
                    <i class="fas fa-times"></i>
                </button>
            </div>
        `;
        
        // Update upload box appearance
        const uploadBox = document.getElementById(uploadBoxId);
        if (uploadBox) {
            uploadBox.style.borderColor = 'var(--success-color)';
            uploadBox.style.background = 'rgba(16, 185, 129, 0.05)';
        }
        
        // Store image data
        previewElement.dataset.imageData = e.target.result.split(',')[1];
    };
    reader.readAsDataURL(file);
}

function removePreview(button) {
    const previewContent = button.closest('.preview-content');
    const previewElement = previewContent.parentElement;
    const uploadBox = previewContent.closest('.upload-box');
    
    previewElement.innerHTML = '';
    previewElement.dataset.imageData = '';
    
    if (uploadBox) {
        uploadBox.style.borderColor = '';
        uploadBox.style.background = '';
    }
}

// Fallback Sections
function initializeFallbacks() {
    // Photo tab measurements fallback
    const addMeasurementsBtn = document.getElementById('addMeasurementsBtn');
    const measurementsFallback = document.getElementById('measurementsFallback');
    
    if (addMeasurementsBtn && measurementsFallback) {
        addMeasurementsBtn.addEventListener('click', () => {
            measurementsFallback.classList.toggle('active');
            addMeasurementsBtn.innerHTML = measurementsFallback.classList.contains('active') 
                ? '<i class="fas fa-minus"></i> Hide Measurements'
                : '<i class="fas fa-plus"></i> Add Manual Measurements (Optional)';
        });
    }

    // Manual tab photo fallback
    const addPhotoBtn = document.getElementById('addPhotoBtn');
    const photoFallback = document.getElementById('photoFallback');
    
    if (addPhotoBtn && photoFallback) {
        addPhotoBtn.addEventListener('click', () => {
            photoFallback.classList.toggle('active');
            addPhotoBtn.innerHTML = photoFallback.classList.contains('active')
                ? '<i class="fas fa-minus"></i> Hide Photo'
                : '<i class="fas fa-plus"></i> Add Photo for Better Accuracy (Optional)';
        });
    }
}

// Analysis Functionality - Updated for Multi-Brand
function initializeAnalysis() {
    const analyzeBtn = document.getElementById('analyzeBtn');
    
    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', async function() {
            const activeTab = document.querySelector('.tab-btn.active').getAttribute('data-tab');
            
            if (activeTab === 'photo') {
                await analyzeWithPhoto();
            } else {
                await analyzeWithMeasurements();
            }
        });
    }
}

async function analyzeWithPhoto() {
    const photoPreview = document.getElementById('photoPreview');
    const imageData = photoPreview?.dataset.imageData;
    
    const measurements = {};
    const measurementsFallback = document.getElementById('measurementsFallback');
    
    if (measurementsFallback && measurementsFallback.classList.contains('active')) {
        measurements.height_cm = document.getElementById('photoHeight')?.value || '';
        measurements.chest_cm = document.getElementById('photoChest')?.value || '';
        measurements.waist_cm = document.getElementById('photoWaist')?.value || '';
        measurements.hip_cm = document.getElementById('photoHip')?.value || '';
    }
    
    // Get clothing type only (no brand selection)
    const clothing_type = document.getElementById('photoClothingType')?.value || 'T-Shirts';
    
    if (!imageData && Object.keys(measurements).length === 0) {
        showNotification('Please upload a photo or add measurements', 'warning');
        return;
    }
    
    await performAnalysis({ 
        image: imageData, 
        measurements, 
        clothing_type 
    });
}

async function analyzeWithMeasurements() {
    const measurements = {
        height_cm: document.getElementById('manualHeight')?.value || '',
        chest_cm: document.getElementById('manualChest')?.value || '',
        waist_cm: document.getElementById('manualWaist')?.value || '',
        hip_cm: document.getElementById('manualHip')?.value || ''
    };
    
    // Check if at least one measurement is provided
    const hasMeasurements = Object.values(measurements).some(val => val.trim() !== '');
    
    if (!hasMeasurements) {
        showNotification('Please enter at least one measurement', 'warning');
        return;
    }
    
    const manualPhotoPreview = document.getElementById('manualPhotoPreview');
    const imageData = manualPhotoPreview?.dataset.imageData;
    
    // Get clothing type only (no brand selection)
    const clothing_type = document.getElementById('manualClothingType')?.value || 'T-Shirts';
    
    await performAnalysis({ 
        image: imageData, 
        measurements, 
        clothing_type 
    });
}

async function performAnalysis(data) {
    const loadingOverlay = document.getElementById('loadingOverlay');
    
    try {
        // Show loading
        if (loadingOverlay) {
            loadingOverlay.classList.add('active');
        }
        animateLoadingSteps();
        
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            displayResults(result);
            showNotification('Analysis completed successfully!', 'success');
        } else {
            throw new Error(result.error || 'Analysis failed');
        }
        
    } catch (error) {
        console.error('Analysis error:', error);
        showNotification('Analysis failed. Please try again.', 'error');
    } finally {
        if (loadingOverlay) {
            loadingOverlay.classList.remove('active');
        }
    }
}

function animateLoadingSteps() {
    const steps = document.querySelectorAll('.loading-steps .step');
    let currentStep = 0;
    
    const interval = setInterval(() => {
        if (currentStep > 0) {
            steps[currentStep - 1]?.classList.remove('active');
        }
        
        if (currentStep < steps.length) {
            steps[currentStep]?.classList.add('active');
            currentStep++;
        } else {
            clearInterval(interval);
        }
    }, 1000);
}

function displayResults(data) {
    // Show results section
    const resultsSection = document.getElementById('resultsSection');
    if (resultsSection) {
        resultsSection.classList.add('active');
        
        // Scroll to results
        resultsSection.scrollIntoView({ 
            behavior: 'smooth',
            block: 'start'
        });
        
        // Display measurements
        displayMeasurements(data.body_measurements);
        
        // Display main size prediction
        displaySizePrediction(data.main_prediction || data.size_prediction);
        
        // Display multi-brand comparison
        if (data.brand_predictions && data.brand_predictions.length > 0) {
            displayMultiBrandResults(data.brand_predictions);
        }
        
        // Store current analysis for feedback
        window.currentAnalysis = data;
    }
}

function displayMeasurements(measurements) {
    const container = document.getElementById('measurementsList');
    
    if (!container) return;
    
    const measurementItems = [
        { label: 'Height', value: measurements.height_cm, unit: 'cm' },
        { label: 'Chest', value: measurements.chest_cm, unit: 'cm' },
        { label: 'Waist', value: measurements.waist_cm, unit: 'cm' },
        { label: 'Hip', value: measurements.hip_cm, unit: 'cm' }
    ];
    
    container.innerHTML = measurementItems.map(item => `
        <div class="measurement-item">
            <span class="label">${item.label}</span>
            <span class="value">${item.value} ${item.unit}</span>
        </div>
    `).join('');
}

function displaySizePrediction(prediction) {
    const sizeDisplay = document.getElementById('sizeDisplay');
    const reasoning = document.getElementById('sizeReasoning');
    
    if (!sizeDisplay || !reasoning) return;
    
    // Update size display
    const sizeValue = sizeDisplay.querySelector('.size-value');
    if (sizeValue) {
        sizeValue.textContent = prediction.predicted_size;
    }
    
    // Update confidence display
    displayConfidence(prediction.confidence);
    
    // Update reasoning
    reasoning.innerHTML = `
        <p>${prediction.size_reasoning}</p>
        ${prediction.fit_recommendations ? `
            <div style="margin-top: 1rem;">
                <strong>Recommended Fits:</strong> ${prediction.fit_recommendations.join(', ')}
            </div>
        ` : ''}
    `;
}

// NEW: Display Multi-Brand Results
function displayMultiBrandResults(brandPredictions) {
    const brandsGrid = document.getElementById('brandsGrid');
    
    if (!brandsGrid) return;
    
    // Clear placeholder
    brandsGrid.innerHTML = '';
    
    // Create brand cards
    brandPredictions.forEach(brand => {
        const confidencePercent = Math.round(brand.confidence * 100);
        const confidenceClass = confidencePercent >= 85 ? 'high' : 
                               confidencePercent >= 70 ? 'medium' : 'low';
        
        const brandCard = document.createElement('div');
        brandCard.className = 'brand-card';
        brandCard.setAttribute('data-brand', brand.brand);
        brandCard.innerHTML = `
            <div class="brand-header">
                <h4>${brand.brand}</h4>
                <span class="confidence-badge ${confidenceClass}">${confidencePercent}%</span>
            </div>
            <div class="brand-size">
                <div class="size-value">${brand.predicted_size}</div>
                <div class="size-label">Recommended Size</div>
            </div>
            <div class="brand-details">
                <p><i class="fas fa-tshirt"></i> ${brand.fit_type}</p>
                <p class="fit-notes"><i class="fas fa-lightbulb"></i> ${brand.fit_notes}</p>
            </div>
        `;
        
        brandsGrid.appendChild(brandCard);
    });
}

function resetAnalysis() {
    // Hide results
    const resultsSection = document.getElementById('resultsSection');
    if (resultsSection) {
        resultsSection.classList.remove('active');
    }
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
    
    // Clear current analysis
    window.currentAnalysis = null;
}

// Feedback System
function initializeFeedback() {
    // Star rating
    const stars = document.querySelectorAll('.star');
    stars.forEach(star => {
        star.addEventListener('click', function() {
            const rating = parseInt(this.getAttribute('data-rating'));
            setRating(rating);
        });
    });
    
    // Submit feedback
    const submitBtn = document.getElementById('submitFeedbackBtn');
    if (submitBtn) {
        submitBtn.addEventListener('click', submitFeedback);
    }
}

function setRating(rating) {
    const stars = document.querySelectorAll('.star');
    stars.forEach((star, index) => {
        if (star) {
            star.classList.toggle('active', index < rating);
        }
    });
    window.currentRating = rating;
}

async function submitFeedback() {
    const actualSizeSelect = document.getElementById('actualSizeSelect');
    const actualSize = actualSizeSelect?.value;
    
    if (!actualSize || !window.currentRating) {
        showNotification('Please provide both actual size and rating', 'warning');
        return;
    }
    
    try {
        const response = await fetch('/api/feedback', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                predicted_size: window.currentAnalysis?.main_prediction?.predicted_size,
                actual_size: actualSize,
                fit_rating: window.currentRating,
                comments: 'Feedback from features page'
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Thank you for your feedback!', 'success');
            // Reset form
            if (actualSizeSelect) {
                actualSizeSelect.value = '';
            }
            setRating(0);
        } else {
            throw new Error(data.error);
        }
        
    } catch (error) {
        showNotification('Failed to submit feedback', 'error');
    }
}

// Utility Functions
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <i class="fas fa-${getNotificationIcon(type)}"></i>
            <span>${message}</span>
        </div>
    `;
    
    // Add styles
    notification.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        background: ${getNotificationColor(type)};
        color: white;
        padding: 12px 20px;
        border-radius: 8px;
        box-shadow: var(--shadow-lg);
        z-index: 10000;
        transform: translateX(400px);
        transition: transform 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 4 seconds
    setTimeout(() => {
        notification.style.transform = 'translateX(400px)';
        setTimeout(() => {
            if (notification.parentNode) {
                document.body.removeChild(notification);
            }
        }, 300);
    }, 4000);
}

function getNotificationIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || 'info-circle';
}

function getNotificationColor(type) {
    const colors = {
        success: '#10b981',
        error: '#ef4444',
        warning: '#f59e0b',
        info: '#3b82f6'
    };
    return colors[type] || '#3b82f6';
}
