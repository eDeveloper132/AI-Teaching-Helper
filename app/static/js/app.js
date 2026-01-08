// Data Model: AppState
const AppState = {
    currentView: 'start', // start, loading, explanation, quiz, result, login, signup, performance
    topic: '',
    sessionId: null,
    explanation: null,
    quiz: null,
    answers: {}, // { questionId: selectedIndex }
    result: null,
    isLoggedIn: false,
    curriculum: null, // Current active curriculum
    currentModuleId: null,
    // User data for advanced features
    user: {
        email: null,
        name: 'Guest User',
        topics_completed: 0,
        total_score: 0,
        streak: 0,
        bookmarks: [],
        learning_history: []
    }
};

// --- View Management ---

function switchView(viewName) {
    // Hide all views
    ['view-start', 'view-loading', 'view-explanation', 'view-quiz', 'view-result', 'view-login', 'view-signup', 'view-curriculum', 'view-performance'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.classList.add('hidden');
    });

    // Show requested view
    const viewId = `view-${viewName}`;
    const el = document.getElementById(viewId);
    if (el) {
        el.classList.remove('hidden');
        el.classList.add('animate-fade-in-up'); // Add animation class
        AppState.currentView = viewName;
    } else {
        console.error(`View ${viewName} not found`);
    }

    // Clear errors when switching views
    showError(null);

    // Update UI elements based on current view
    updateUIForView(viewName);
}

// --- Authentication ---

async function login(email, password) {
    if (!email || !password) {
        showError("Please enter both email and password.");
        return;
    }

    try {
        const response = await fetch('/api/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Login failed');
        }

        AppState.isLoggedIn = true;
        AppState.user.email = email;
        AppState.user.name = email.split('@')[0];
        
        updateAuthUI();
        switchView('start');
        await refreshUserStats();
    } catch (err) {
        showError(err.message);
    }
}

async function signup(email, password) {
    if (!email || !password) {
        showError("Please enter both email and password.");
        return;
    }

    try {
        const response = await fetch('/api/auth/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Signup failed');
        }

        AppState.isLoggedIn = true;
        AppState.user.email = email;
        AppState.user.name = email.split('@')[0];
        
        updateAuthUI();
        switchView('start');
        await refreshUserStats();
    } catch (err) {
        showError(err.message);
    }
}

async function logout() {
    try {
        await fetch('/api/auth/logout', { method: 'POST' });
        AppState.isLoggedIn = false;
        AppState.user.email = null;
        AppState.user.name = 'Guest User';
        AppState.curriculum = null;
        updateAuthUI();
        switchView('start');
    } catch (err) {
        console.error('Logout failed:', err);
    }
}

async function generateCurriculum(topic, difficulty) {
    if (!topic.trim()) {
        showError("Please enter a topic.");
        return;
    }

    switchView('loading');

    try {
        const response = await fetch('/api/curriculum/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ topic, difficulty })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Generation failed');
        }

        const data = await response.json();
        AppState.curriculum = data;
        renderCurriculum();
        switchView('curriculum');
    } catch (err) {
        handleApiError(err);
    }
}

async function refreshCurriculum() {
    if (!AppState.curriculum || !AppState.curriculum._id || AppState.curriculum._id === 'None') {
        console.warn("Cannot refresh curriculum: No valid curriculum ID found", AppState.curriculum);
        return;
    }
    try {
        console.log(`Fetching latest curriculum state for ID: ${AppState.curriculum._id}...`);
        const response = await fetch(`/api/curriculum/${AppState.curriculum._id}?t=${Date.now()}`);
        
        if (!response.ok) {
            console.error(`Failed to refresh curriculum: ${response.status} ${response.statusText}`);
            return;
        }
        
        const data = await response.json();
        console.log("Received curriculum update:", data);
        AppState.curriculum = data;
        renderCurriculum();
        updateStatsDisplay(); // Added to refresh progress bars
    } catch (e) {
        console.error('Failed to refresh curriculum', e);
    }
}

function renderCurriculum() {
    if (!AppState.curriculum) return;

    document.getElementById('curriculum-topic').textContent = AppState.curriculum.topic;
    
    const container = document.getElementById('curriculum-modules-container');
    container.innerHTML = '';

    let completedCount = 0;
    AppState.curriculum.modules.forEach(mod => {
        if (mod.status === 'completed') completedCount++;

        const modEl = document.createElement('div');
        modEl.className = `p-4 border-2 rounded-lg transition-all ${ 
            mod.status === 'locked' ? 'border-gray-100 bg-gray-50 opacity-60' : 
            mod.status === 'completed' ? 'border-green-200 bg-green-50' : 'border-brand-200 bg-white shadow-sm hover:border-brand-500 cursor-pointer'
        }`;

        modEl.innerHTML = `
            <div class="flex justify-between items-start">
                <div>
                    <h3 class="font-bold text-lg ${mod.status === 'locked' ? 'text-gray-400' : 'text-gray-900'}">${mod.title}</h3>
                    <p class="text-sm ${mod.status === 'locked' ? 'text-gray-300' : 'text-gray-600'}">${mod.description}</p>
                </div>
                ${mod.status === 'completed' ? '<span class="text-green-600 text-sm font-bold">✓ DONE</span>' : 
                  mod.status === 'unlocked' ? '<span class="text-brand-600 text-sm font-bold">START</span>' : 
                  '<span class="text-gray-400">🔒</span>'}
            </div>
        `;

        if (mod.status !== 'locked') {
            modEl.addEventListener('click', () => {
                AppState.currentModuleId = mod.id;
                startLearning(mod.title, AppState.curriculum._id, mod.id);
            });
        }

        container.appendChild(modEl);
    });

    const progress = Math.round((completedCount / AppState.curriculum.modules.length) * 100);
    document.getElementById('curriculum-progress-text').textContent = `${progress}% Complete`;
    document.getElementById('curriculum-progress-bar').style.width = `${progress}%`;
}

function updateAuthUI() {
    const loginBtn = document.getElementById('btn-show-login');
    const logoutBtn = document.getElementById('btn-logout');
    const avatar = document.getElementById('user-avatar');
    const userName = document.getElementById('user-name');
    const stats = document.getElementById('learning-stats');

    // Get the new buttons on the start screen
    const continueCurriculumBtn = document.getElementById('btn-continue-curriculum');
    const viewPerformanceBtn = document.getElementById('btn-view-performance');

    if (AppState.isLoggedIn) {
        if (loginBtn) loginBtn.classList.add('hidden');
        if (logoutBtn) logoutBtn.classList.remove('hidden');
        if (avatar) avatar.classList.remove('hidden');
        // Enable curriculum and performance buttons for logged-in users
        if (continueCurriculumBtn) {
            continueCurriculumBtn.disabled = false;
            continueCurriculumBtn.classList.remove('opacity-50', 'cursor-not-allowed');
            continueCurriculumBtn.classList.add('hover:bg-brand-50');
        }
        if (viewPerformanceBtn) {
            viewPerformanceBtn.disabled = false;
            viewPerformanceBtn.classList.remove('opacity-50', 'cursor-not-allowed');
            viewPerformanceBtn.classList.add('hover:bg-green-50');
        }
        userName.textContent = AppState.user.name;
        document.getElementById('user-initial').textContent = AppState.user.name.charAt(0).toUpperCase();
        stats.textContent = `Topics: ${AppState.user.topics_completed}`;
    } else {
        if (loginBtn) loginBtn.classList.remove('hidden');
        if (logoutBtn) logoutBtn.classList.add('hidden');
        if (avatar) avatar.classList.add('hidden');
        // Disable curriculum and performance buttons for non-logged-in users
        if (continueCurriculumBtn) {
            continueCurriculumBtn.disabled = true;
            continueCurriculumBtn.classList.add('opacity-50', 'cursor-not-allowed');
            continueCurriculumBtn.classList.remove('hover:bg-brand-50');
        }
        if (viewPerformanceBtn) {
            viewPerformanceBtn.disabled = true;
            viewPerformanceBtn.classList.add('opacity-50', 'cursor-not-allowed');
            viewPerformanceBtn.classList.remove('hover:bg-green-50');
        }
        userName.textContent = 'Guest User';
        stats.textContent = 'Not logged in';
    }
}

function handleApiError(err) {
    console.error(err);
    if (err.message.includes('Unauthorized') || err.status === 401) {
        AppState.isLoggedIn = false;
        updateAuthUI();
        switchView('login');
        showError("Please login to continue.");
    } else {
        showError(err.message);
    }
}

// --- View Management ---

function showError(message) {
    const container = document.getElementById('error-container');
    const msgEl = document.getElementById('error-message');
    if (message) {
        msgEl.textContent = message;
        container.classList.remove('hidden');
    } else {
        container.classList.add('hidden');
    }
}

// --- UI Updates ---

function updateUIForView(viewName) {
    switch(viewName) {
        case 'start': {
            // Show progress and stats if user has data
            if (AppState.user.topics_completed > 0) {
                document.getElementById('progress-container').classList.remove('hidden');
                document.getElementById('stats-dashboard').classList.remove('hidden');
                updateStatsDisplay();
            }

            // Update curriculum button text based on whether user has active curriculum
            const continueCurriculumBtn = document.getElementById('btn-continue-curriculum');
            if (continueCurriculumBtn) {
                if (AppState.curriculum && AppState.curriculum.modules && AppState.curriculum.modules.length > 0) {
                    // Count completed modules
                    const completedCount = AppState.curriculum.modules.filter(m => m.status === 'completed').length;
                    const totalCount = AppState.curriculum.modules.length;
                    continueCurriculumBtn.innerHTML = `
                        <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-2" viewBox="0 0 20 20" fill="currentColor">
                            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clip-rule="evenodd" />
                        </svg>
                        Continue Curriculum (${completedCount}/${totalCount})
                    `;
                } else {
                    continueCurriculumBtn.innerHTML = `
                        <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-2" viewBox="0 0 20 20" fill="currentColor">
                            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clip-rule="evenodd" />
                        </svg>
                        Continue Curriculum
                    `;
                }
            }
            break;
        }
        case 'explanation':
            // Update topic in header
            document.getElementById('explanation-topic').textContent = AppState.explanation?.topic || 'Topic Name';
            break;
        case 'quiz':
            // Update quiz progress
            updateQuizProgress();
            break;
        case 'result':
            // Show recommendations if available
            showRecommendations();
            break;
        case 'performance':
            // Load performance data if not already loaded
            if (AppState.currentView !== 'performance') {
                loadAcademicPerformance();
            }
            break;
        case 'curriculum': {
            // Update curriculum button text when on curriculum view
            const continueCurriculumBtn = document.getElementById('btn-continue-curriculum');
            if (continueCurriculumBtn) {
                if (AppState.curriculum && AppState.curriculum.modules && AppState.curriculum.modules.length > 0) {
                    const completedCount = AppState.curriculum.modules.filter(m => m.status === 'completed').length;
                    const totalCount = AppState.curriculum.modules.length;
                    continueCurriculumBtn.innerHTML = `
                        <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-2" viewBox="0 0 20 20" fill="currentColor">
                            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clip-rule="evenodd" />
                        </svg>
                        Continue Curriculum (${completedCount}/${totalCount})
                    `;
                }
            }
            // Ensure performance button is visible
            const perfBtn = document.getElementById('btn-curriculum-performance');
            if (perfBtn) perfBtn.classList.remove('hidden');
            break;
        }
    }
}

function updateStatsDisplay() {
    document.getElementById('total-topics').textContent = AppState.user.topics_completed;
    const avgScore = AppState.user.topics_completed > 0 ? Math.round(AppState.user.total_score / AppState.user.topics_completed) : 0;
    document.getElementById('avg-score').textContent = `${avgScore}%`;
    document.getElementById('mastery-rate').textContent = `${Math.min(100, Math.round((AppState.user.topics_completed / 10) * 100))}%`; // Simplified mastery calculation
    document.getElementById('streak-days').textContent = AppState.user.streak;
    document.getElementById('learning-stats').textContent = `Topics: ${AppState.user.topics_completed} | Score: ${avgScore}%`;
    
    // Update progress bar
    let progressPercent = Math.min(100, (AppState.user.topics_completed / 20) * 100); // Default target 20
    let progressLabel = "Overall";

    // If in a curriculum, use curriculum progress for the main bar
    if (AppState.curriculum && AppState.curriculum.modules) {
        const modules = AppState.curriculum.modules;
        const completedCount = modules.filter(m => m.status === 'completed').length;
        progressPercent = Math.round((completedCount / modules.length) * 100);
        progressLabel = "Curriculum";
        
        // Also update the bar on the result screen
        const resBar = document.getElementById('result-progress-bar');
        const resText = document.getElementById('result-progress-text');
        const resSection = document.getElementById('result-curriculum-progress');
        if (resSection) {
            resSection.classList.remove('hidden');
            if (resBar) resBar.style.width = `${progressPercent}%`;
            if (resText) resText.textContent = `${progressPercent}% Complete`;
        }
    }

    document.getElementById('overall-progress').style.width = `${progressPercent}%`;
    document.getElementById('progress-percent').textContent = `${Math.round(progressPercent)}% (${progressLabel})`;
}

function updateQuizProgress() {
    if (!AppState.quiz || !AppState.quiz.questions) return; 
    
    const totalQuestions = AppState.quiz.questions.length;
    const answeredCount = Object.keys(AppState.answers).length;
    const progressPercent = (answeredCount / totalQuestions) * 100;
    
    document.getElementById('quiz-progress-bar').style.width = `${progressPercent}%`;
    document.getElementById('current-question').textContent = Math.min(answeredCount + 1, totalQuestions);
    document.getElementById('total-questions').textContent = totalQuestions;
}

function showRecommendations() {
    const recSection = document.getElementById('recommendations-section');
    const recList = document.getElementById('recommendations-list');
    
    // Generate recommendations based on performance
    const recommendations = [];
    
    if (AppState.result && !AppState.result.passed) {
        recommendations.push(`Review "${AppState.topic}" - focus on areas where you struggled`);
    }
    
    if (AppState.topic.toLowerCase().includes('math') || AppState.topic.toLowerCase().includes('physics')) {
        recommendations.push('Try related science topics');
    } else if (AppState.topic.toLowerCase().includes('history') || AppState.topic.toLowerCase().includes('social')) {
        recommendations.push('Explore related historical periods');
    } else {
        recommendations.push(`Continue with more "${AppState.topic}" concepts`);
    }
    
    recommendations.push('Try a different subject to maintain variety');
    
    if (recommendations.length > 0) {
        recList.innerHTML = recommendations.map(rec => `<li>${rec}</li>`).join('');
        recSection.classList.remove('hidden');
    } else {
        recSection.classList.add('hidden');
    }
}

// --- API Calls ---

async function startLearning(topic, curriculumId = null, moduleId = null) {
    if (!topic.trim()) {
        showError("Please enter a topic.");
        return;
    }

    AppState.topic = topic;
    switchView('loading');

    try {
        const response = await fetch('/api/learn', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                topic: topic,
                curriculum_id: curriculumId,
                module_id: moduleId
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Failed to start session');
        }

        const data = await response.json();

        // Update State
        AppState.sessionId = data.session_id;
        AppState.explanation = data.explanation;
        AppState.quiz = data.quiz;

        // Render Explanation
        renderExplanation();
        switchView('explanation');

    } catch (err) {
        handleApiError(err);
        if (!AppState.isLoggedIn) switchView('login');
        else switchView('start');
    }
}

async function submitQuiz() {
    // Validate all questions answered
    const questionIds = AppState.quiz.questions.map(q => q.id);
    const answeredIds = Object.keys(AppState.answers).map(Number);

    if (answeredIds.length < questionIds.length) {
        showError("Please answer all questions before submitting.");
        return;
    }

    switchView('loading');

    try {
        const payload = {
            session_id: AppState.sessionId,
            answers: Object.entries(AppState.answers).map(([qid, ans]) => ({
                question_id: parseInt(qid),
                selected_option_index: ans
            }))
        };

        const response = await fetch('/api/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Failed to submit quiz');
        }

        const result = await response.json();
        console.log("Quiz submitted successfully, result:", result);
        AppState.result = result;

        // Refresh user stats and curriculum after submission
        await refreshUserStats();

        renderResults();
        switchView('result');

        // Refresh curriculum state if we are in one
        if (AppState.curriculum && result.passed) {
            console.log("Passing score! Refreshing curriculum...");
            refreshCurriculum();
        }

    } catch (err) {
        handleApiError(err);
        if (!AppState.isLoggedIn) switchView('login');
        else switchView('quiz');
    }
}

// --- Rendering Functions ---

function renderExplanation() {
    document.getElementById('explanation-topic').textContent = AppState.explanation.topic;
    // Simple conversion of newlines to <br> and bolding for this MVP
    // Ideally use a markdown library like marked.js, but sticking to vanilla for now as per plan
    let content = AppState.explanation.content;

    // Basic Markdown Parsing (Bold and Paragraphs)
    content = content
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>') // Bold
        .replace(/\n\n/g, '</p><p class="mb-4">') // Paragraphs
        .replace(/\n/g, '<br>'); // Line breaks

    document.getElementById('explanation-content').innerHTML = `<p class="mb-4">${content}</p>`;
}

function renderQuiz() {
    document.getElementById('quiz-topic').textContent = AppState.quiz.topic;
    const container = document.getElementById('quiz-questions-container');
    container.innerHTML = '';
    AppState.answers = {}; // Reset answers

    AppState.quiz.questions.forEach((q, index) => {
        const qEl = document.createElement('div');
        qEl.className = 'card';

        const questionText = document.createElement('p');
        questionText.className = 'font-semibold text-lg text-gray-800 mb-4';
        questionText.textContent = `${index + 1}. ${q.text}`;
        qEl.appendChild(questionText);

        const optionsList = document.createElement('div');
        optionsList.className = 'space-y-3';

        q.options.forEach((opt, optIndex) => {
            const label = document.createElement('label');
            label.className = 'quiz-option';

            const radio = document.createElement('input');
            radio.type = 'radio';
            radio.name = `question-${q.id}`;
            radio.value = optIndex;
            radio.className = 'h-5 w-5 text-brand-600 focus:ring-brand-500';

            radio.onchange = () => {
                AppState.answers[q.id] = optIndex;
                showError(null); // Clear validation error
                
                // Update UI to show selected option
                const allLabels = document.querySelectorAll(`[name="question-${q.id}"]`);
                allLabels.forEach(lbl => {
                    lbl.classList.remove('selected');
                });
                label.classList.add('selected');
                
                // Update progress
                updateQuizProgress();
            };

            const span = document.createElement('span');
            span.className = 'ml-3 text-gray-700';
            span.textContent = opt;

            label.appendChild(radio);
            label.appendChild(span);
            optionsList.appendChild(label);
        });

        qEl.appendChild(optionsList);
        container.appendChild(qEl);
    });
    
    // Initialize quiz progress
    updateQuizProgress();
}

function renderResults() {
    const result = AppState.result;

    // Score
    const scoreEl = document.getElementById('score-display');
    scoreEl.textContent = `${Math.round(result.score)}%`;
    scoreEl.className = result.passed ? 'text-6xl font-extrabold text-green-600' : 'text-6xl font-extrabold text-red-600';

    // Status
    const passedEl = document.getElementById('result-passed');
    passedEl.textContent = result.passed ? 'Great job! You passed.' : 'Keep trying. You can do this.';

    // Feedback
    document.getElementById('result-feedback').textContent = result.feedback;

    // Remedial Content
    const remedialSection = document.getElementById('remedial-section');
    if (!result.passed && result.remedial_plan && result.remedial_plan.remedial_explanation) {
        remedialSection.classList.remove('hidden');
        let content = result.remedial_plan.remedial_explanation;
        content = content
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\n\n/g, '</p><p class="mb-2">')
            .replace(/\n/g, '<br>');
        document.getElementById('remedial-content').innerHTML = `<p>${content}</p>`;
    } else {
        remedialSection.classList.add('hidden');
    }
    
    // Update stats display
    updateStatsDisplay();

    // Ensure curriculum progress section is hidden if no curriculum is active
    if (!AppState.curriculum) {
        document.getElementById('result-curriculum-progress')?.classList.add('hidden');
    }
}

// --- Event Listeners ---

document.addEventListener('DOMContentLoaded', () => {
    // Initialize user profile
    initializeUserProfile();
    updateAuthUI();
    
    // Auth UI triggers
    document.getElementById('btn-show-login')?.addEventListener('click', () => switchView('login'));
    document.getElementById('btn-goto-signup')?.addEventListener('click', () => switchView('signup'));
    document.getElementById('btn-goto-login')?.addEventListener('click', () => switchView('login'));
    document.getElementById('btn-logout')?.addEventListener('click', logout);

    // Auth Actions
    document.getElementById('btn-do-login')?.addEventListener('click', () => {
        const email = document.getElementById('login-email').value;
        const pass = document.getElementById('login-password').value;
        login(email, pass);
    });

    document.getElementById('btn-do-signup')?.addEventListener('click', () => {
        const email = document.getElementById('signup-email').value;
        const pass = document.getElementById('signup-password').value;
        signup(email, pass);
    });

    // Start Screen
    document.getElementById('btn-start').addEventListener('click', () => {
        if (!AppState.isLoggedIn) {
            switchView('login');
            showError("Please login to generate a curriculum.");
            return;
        }
        const topic = document.getElementById('topic-input').value;
        const diff = document.getElementById('difficulty-select').value;
        generateCurriculum(topic, diff);
    });

    // Curriculum Map
    document.getElementById('btn-restart-curriculum').addEventListener('click', () => {
        document.getElementById('topic-input').value = '';
        switchView('start');
    });

    // Explanation Screen
    document.getElementById('btn-take-quiz').addEventListener('click', () => {
        renderQuiz();
        switchView('quiz');
    });
    
    // Back to start from explanation
    document.getElementById('btn-back-to-start').addEventListener('click', () => {
        switchView('start');
    });

    // Quiz Screen
    document.getElementById('btn-submit-quiz').addEventListener('click', () => {
        submitQuiz();
    });
    
    // Back to explanation from quiz
    document.getElementById('btn-back-to-explanation').addEventListener('click', () => {
        switchView('explanation');
    });

    // Result Screen
    document.getElementById('btn-restart').addEventListener('click', () => {
        AppState.topic = '';
        AppState.sessionId = null;
        document.getElementById('topic-input').value = '';
        switchView('start');
    });
    
    // Review lesson from results
    document.getElementById('btn-review-lesson').addEventListener('click', () => {
        switchView('explanation');
    });
    
    // Next topic from results
    document.getElementById('btn-next-topic').addEventListener('click', async () => {
        if (AppState.curriculum) {
            await refreshCurriculum();
            switchView('curriculum');
        } else {
            // Suggest a related topic based on previous learning
            const suggestions = [
                'Advanced ' + AppState.topic,
                'Applications of ' + AppState.topic,
                'History of ' + AppState.topic,
                'Practical examples of ' + AppState.topic
            ];
            const randomSuggestion = suggestions[Math.floor(Math.random() * suggestions.length)];
            document.getElementById('topic-input').value = randomSuggestion;
            startLearning(randomSuggestion);
        }
    });
    
    // Bookmark button
    document.getElementById('btn-bookmark').addEventListener('click', async () => {
        if (AppState.topic) {
            try {
                const response = await fetch('/api/bookmark', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ topic: AppState.topic })
                });
                if (response.ok) {
                    alert(`"${AppState.topic}" has been bookmarked!`);
                    await refreshUserStats();
                } else {
                    throw new Error("Failed to save bookmark");
                }
            } catch (e) {
                console.error(e);
                alert("Could not save bookmark.");
            }
        }
    });
    
    // Share button
    document.getElementById('btn-share').addEventListener('click', () => {
        if (navigator.share) {
            navigator.share({
                title: `Learn about ${AppState.topic}`,
                text: `Check out this lesson on ${AppState.topic} from EduLoop AI`,
                url: window.location.href
            }).catch(console.error);
        } else {
            // Fallback: copy to clipboard
            navigator.clipboard.writeText(window.location.href).then(() => {
                alert('Link copied to clipboard!');
            });
        }
    });


    // Back to dashboard from performance view
    document.getElementById('btn-back-to-dashboard')?.addEventListener('click', () => {
        switchView('start');
    });

    // Continue Curriculum button
    document.getElementById('btn-continue-curriculum')?.addEventListener('click', async () => {
        if (!AppState.isLoggedIn) {
            switchView('login');
            showError("Please login to continue your curriculum.");
            return;
        }

        // Check if user has an active curriculum
        if (AppState.curriculum) {
            switchView('curriculum');
        } else {
            // If no active curriculum, try to fetch the latest one
            await refreshCurriculumFromServer();
            if (AppState.curriculum) {
                switchView('curriculum');
            } else {
                // If still no curriculum, show a message
                showError("No active curriculum found. Start a new topic to begin a curriculum.");
            }
        }
    });

    // View Performance button
    document.getElementById('btn-view-performance')?.addEventListener('click', async () => {
        if (!AppState.isLoggedIn) {
            switchView('login');
            showError("Please login to view your performance.");
            return;
        }

        await loadAcademicPerformance();
        switchView('performance');
    });

    // Curriculum Performance button
    document.getElementById('btn-curriculum-performance')?.addEventListener('click', async () => {
        if (!AppState.isLoggedIn) {
            switchView('login');
            showError("Please login to view your performance.");
            return;
        }
        await loadAcademicPerformance();
        switchView('performance');
    });
});

// --- Initialization ---

async function initializeUserProfile() {
    // Set user name
    document.getElementById('user-name').textContent = AppState.user.name;
    await refreshUserStats();

    // Update button states based on login status
    updateAuthUI();
}

async function refreshCurriculumFromServer() {
    // Fetch the latest curriculum for the user
    try {
        const response = await fetch('/api/curriculum/latest');
        const data = await response.json();

        if (data.is_logged_in) {
            AppState.isLoggedIn = true;
            if (data.user) {
                AppState.user = {
                    ...AppState.user,
                    ...data.user,
                    name: data.user.email.split('@')[0]
                };
            }
            if (data.curriculum) {
                AppState.curriculum = data.curriculum;
                renderCurriculum();
                return true; // Indicate that curriculum was found and loaded
            }
        }
        return false; // No curriculum found
    } catch (e) {
        console.error('Failed to fetch latest curriculum', e);
        return false;
    }
}

async function refreshUserStats() {
    // Check Auth Status and get stats from server
    try {
        const response = await fetch('/api/curriculum/latest');

        // Check if the response is unauthorized
        if (response.status === 401) {
            // User is not logged in
            AppState.isLoggedIn = false;
            updateAuthUI();
            return;
        }

        const data = await response.json();
        if (data && data.is_logged_in) {
            AppState.isLoggedIn = true;
            if (data.user) {
                AppState.user = {
                    ...AppState.user,
                    ...data.user,
                    name: data.user.email.split('@')[0]
                };
            }
            if (data.curriculum) {
                AppState.curriculum = data.curriculum;
                renderCurriculum();
                // Curriculum data is loaded but user stays on current view
            }
        } else {
            // Explicitly set isLoggedIn to false if not logged in
            AppState.isLoggedIn = false;
        }
        updateAuthUI();
        updateStatsDisplay();

        // If currently on performance view, refresh the data
        if (AppState.currentView === 'performance') {
            await loadAcademicPerformance();
        }
    } catch (e) {
        console.error('Failed to fetch user stats', e);
        // If there's an error, assume user is not logged in
        AppState.isLoggedIn = false;
        updateAuthUI();
    }
}

// --- Academic Performance Functions ---

async function loadAcademicPerformance() {
    try {
        const response = await fetch('/api/performance/academic');
        if (!response.ok) {
            throw new Error('Failed to load academic performance data');
        }

        const data = await response.json();

        // Update performance metrics
        document.getElementById('perf-total-sessions').textContent = data.total_sessions;
        document.getElementById('perf-total-topics').textContent = data.total_topics_covered;
        document.getElementById('perf-avg-score').textContent = `${data.avg_score}%`;
        document.getElementById('perf-pass-rate').textContent = `${data.pass_rate}%`;

        // Populate difficulty breakdown
        const difficultyContainer = document.getElementById('difficulty-breakdown');
        difficultyContainer.innerHTML = '';

        for (const [difficulty, stats] of Object.entries(data.mastery_breakdown.by_difficulty)) {
            const item = document.createElement('div');
            item.className = 'breakdown-item';

            const label = document.createElement('div');
            label.className = 'item-label';
            label.textContent = difficulty;

            const valueContainer = document.createElement('div');
            valueContainer.className = 'item-value';

            const scoreSpan = document.createElement('span');
            scoreSpan.textContent = `${stats.avg_score}%`;

            const progressBar = document.createElement('div');
            progressBar.className = 'animated-progress-bar';

            const progressBarFill = document.createElement('div');
            progressBarFill.className = 'bar-fill';
            progressBarFill.style.width = `${stats.avg_score}%`;

            progressBar.appendChild(progressBarFill);

            valueContainer.appendChild(scoreSpan);
            valueContainer.appendChild(document.createElement('br'));
            valueContainer.appendChild(progressBar);

            item.appendChild(label);
            item.appendChild(valueContainer);

            difficultyContainer.appendChild(item);
        }

        // Populate subject breakdown
        const subjectContainer = document.getElementById('subject-breakdown');
        subjectContainer.innerHTML = '';

        for (const [subject, stats] of Object.entries(data.mastery_breakdown.by_subject)) {
            const item = document.createElement('div');
            item.className = 'breakdown-item';

            const label = document.createElement('div');
            label.className = 'item-label';
            label.textContent = subject;

            const valueContainer = document.createElement('div');
            valueContainer.className = 'item-value';

            const scoreSpan = document.createElement('span');
            scoreSpan.textContent = `${stats.avg_score}%`;

            const progressBar = document.createElement('div');
            progressBar.className = 'animated-progress-bar';

            const progressBarFill = document.createElement('div');
            progressBarFill.className = 'bar-fill';
            progressBarFill.style.width = `${stats.avg_score}%`;

            progressBar.appendChild(progressBarFill);

            valueContainer.appendChild(scoreSpan);
            valueContainer.appendChild(document.createElement('br'));
            valueContainer.appendChild(progressBar);

            item.appendChild(label);
            item.appendChild(valueContainer);

            subjectContainer.appendChild(item);
        }

        // Populate recent activity
        const activityContainer = document.getElementById('recent-activity');
        activityContainer.innerHTML = '';

        data.recent_activity.forEach(activity => {
            const item = document.createElement('div');
            item.className = 'breakdown-item';

            const label = document.createElement('div');
            label.className = 'item-label';
            label.textContent = activity.topic;

            const valueContainer = document.createElement('div');
            valueContainer.className = 'item-value';

            const scoreSpan = document.createElement('span');
            scoreSpan.textContent = `${activity.score}%`;
            if (activity.passed) {
                scoreSpan.style.color = 'var(--success-color)';
            } else {
                scoreSpan.style.color = 'var(--error-color)';
            }

            valueContainer.appendChild(scoreSpan);

            item.appendChild(label);
            item.appendChild(valueContainer);

            activityContainer.appendChild(item);
        });

        // Trigger animation by resetting widths and reapplying them after a small delay
        setTimeout(() => {
            const progressBars = document.querySelectorAll('.bar-fill');
            progressBars.forEach(bar => {
                const width = bar.style.width;
                bar.style.width = '0%';
                setTimeout(() => {
                    bar.style.width = width;
                }, 10);
            });
        }, 10);

    } catch (error) {
        console.error('Error loading academic performance:', error);
        showError('Failed to load academic performance data');
    }
}
