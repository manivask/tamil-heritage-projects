/**
 * Claude Certified Architect Foundations - Complete Exam Prep & Simulator
 * Supports 3 Curriculum Modules (AI Fluency 4D, Building with Claude API, CCAR-F Exam Scenarios),
 * Dual Modes (Learn & Timed Test), Scenario Context Cards, Scaled Scoring, and Missed-Question Drills.
 */

(function () {
  'use strict';

  const DOMAIN_WEIGHTS = {
    'Agentic Architecture & Orchestration': '27%',
    'Claude Code Configuration & Workflows': '20%',
    'Prompt Engineering & Structured Output': '20%',
    'Tool Design & MCP Integration': '18%',
    'Context Management & Reliability': '15%'
  };

  // --- APPLICATION STATE ---
  const state = {
    mode: 'learn', // 'learn' | 'test'
    sessionType: 'standard', // 'standard' | 'ccar_mock'
    selectedModule: 'all',
    selectedTopic: 'all',
    selectedDifficulty: 'all',
    examOnly: false,
    questionCount: 20, // number or 'all'
    userName: 'Claude Architect Candidate',
    allQuestions: [],
    questionModules: [],
    modulesData: {},
    sessionQuestions: [],
    currentIndex: 0,
    userAnswers: {}, // { [qId]: selectedOptionIndex }
    revealedLearnState: {}, // { [qId]: { isAnswered, isCorrect, selectedIndex } }
    bookmarkedQuestions: new Set(),
    soundEnabled: true,
    theme: 'dark',
    timerInterval: null,
    timeSpentSeconds: 0,
    timeLimitSeconds: 0, // > 0 enables countdown mode
    lastResultDetails: [],
    reviewFilter: 'all' // 'all' | 'wrong'
  };

  // --- AUDIO SYNTHESIS FEEDBACK ---
  let audioCtx = null;
  function getAudioContext() {
    if (!audioCtx) {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      if (AudioContext) audioCtx = new AudioContext();
    }
    if (audioCtx && audioCtx.state === 'suspended') {
      audioCtx.resume();
    }
    return audioCtx;
  }

  function playSound(type) {
    if (!state.soundEnabled) return;
    try {
      const ctx = getAudioContext();
      if (!ctx) return;

      const now = ctx.currentTime;
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.connect(gain);
      gain.connect(ctx.destination);

      if (type === 'correct') {
        osc.type = 'sine';
        osc.frequency.setValueAtTime(523.25, now);
        osc.frequency.exponentialRampToValueAtTime(659.25, now + 0.08);
        osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.16);
        osc.frequency.exponentialRampToValueAtTime(1046.5, now + 0.24);
        gain.gain.setValueAtTime(0.14, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.45);
        osc.start(now);
        osc.stop(now + 0.45);
      } else if (type === 'incorrect') {
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(220, now);
        osc.frequency.setValueAtTime(196, now + 0.12);
        gain.gain.setValueAtTime(0.11, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.35);
        osc.start(now);
        osc.stop(now + 0.35);
      } else if (type === 'click') {
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(800, now);
        gain.gain.setValueAtTime(0.04, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.06);
        osc.start(now);
        osc.stop(now + 0.06);
      }
    } catch (e) {
      console.warn('Audio feedback error:', e);
    }
  }

  // --- DOM ELEMENTS ---
  const dom = {
    viewHome: document.getElementById('viewHome'),
    viewSlide: document.getElementById('viewSlide'),
    viewResults: document.getElementById('viewResults'),

    navHomeBtn: document.getElementById('navHomeBtn'),
    navCenterInfo: document.getElementById('navCenterInfo'),
    navModeBadge: document.getElementById('navModeBadge'),
    navCurrentQ: document.getElementById('navCurrentQ'),
    navTotalQ: document.getElementById('navTotalQ'),
    soundToggleBtn: document.getElementById('soundToggleBtn'),
    soundIcon: document.getElementById('soundIcon'),
    themeToggleBtn: document.getElementById('themeToggleBtn'),
    themeIcon: document.getElementById('themeIcon'),
    viewGuideBtn: document.getElementById('viewGuideBtn'),
    viewModulesBtn: document.getElementById('viewModulesBtn'),

    statTotalAvailable: document.getElementById('statTotalAvailable'),
    statTestsTaken: document.getElementById('statTestsTaken'),
    statAvgScore: document.getElementById('statAvgScore'),
    statBestRank: document.getElementById('statBestRank'),

    presetCcarMockBtn: document.getElementById('presetCcarMockBtn'),
    presetApiDrillBtn: document.getElementById('presetApiDrillBtn'),
    presetFluencyDrillBtn: document.getElementById('presetFluencyDrillBtn'),

    userNameInput: document.getElementById('userNameInput'),
    moduleSelectorGrid: document.getElementById('moduleSelectorGrid'),
    modeLearnCard: document.getElementById('modeLearnCard'),
    modeTestCard: document.getElementById('modeTestCard'),
    countSelectorGrid: document.getElementById('countSelectorGrid'),
    difficultyFilterRow: document.getElementById('difficultyFilterRow'),
    examOnlyToggleBtn: document.getElementById('examOnlyToggleBtn'),
    topicFilterChips: document.getElementById('topicFilterChips'),
    startSessionBtn: document.getElementById('startSessionBtn'),
    startSessionBtnLabel: document.getElementById('startSessionBtnLabel'),
    rescanModulesBtn: document.getElementById('rescanModulesBtn'),

    exitSessionBtn: document.getElementById('exitSessionBtn'),
    slideModuleBadge: document.getElementById('slideModuleBadge'),
    slideTopicBadge: document.getElementById('slideTopicBadge'),
    slideLessonBadge: document.getElementById('slideLessonBadge'),
    slideExamTag: document.getElementById('slideExamTag'),
    slideTimerDisplay: document.getElementById('slideTimerDisplay'),
    timerDigits: document.getElementById('timerDigits'),
    bookmarkBtn: document.getElementById('bookmarkBtn'),
    bookmarkIcon: document.getElementById('bookmarkIcon'),
    jumpDrawerBtn: document.getElementById('jumpDrawerBtn'),
    slideProgressFill: document.getElementById('slideProgressFill'),
    slideCard: document.getElementById('slideCard'),
    slideQIndex: document.getElementById('slideQIndex'),
    slideDiffBadge: document.getElementById('slideDiffBadge'),
    slideScenarioBox: document.getElementById('slideScenarioBox'),
    slideDomainWeight: document.getElementById('slideDomainWeight'),
    slideScenarioText: document.getElementById('slideScenarioText'),
    slideQText: document.getElementById('slideQText'),
    slideOptionsGrid: document.getElementById('slideOptionsGrid'),

    explanationBox: document.getElementById('explanationBox'),
    expStatusIcon: document.getElementById('expStatusIcon'),
    expStatusTitle: document.getElementById('expStatusTitle'),
    expText: document.getElementById('expText'),
    expCitationLabel: document.getElementById('expCitationLabel'),
    expCitationQuote: document.getElementById('expCitationQuote'),

    prevSlideBtn: document.getElementById('prevSlideBtn'),
    nextSlideBtn: document.getElementById('nextSlideBtn'),
    submitExamBtn: document.getElementById('submitExamBtn'),
    pillCurrent: document.getElementById('pillCurrent'),
    pillTotal: document.getElementById('pillTotal'),

    jumpDrawerOverlay: document.getElementById('jumpDrawerOverlay'),
    closeDrawerBtn: document.getElementById('closeDrawerBtn'),
    drawerGrid: document.getElementById('drawerGrid'),

    resRankBadge: document.getElementById('resRankBadge'),
    resRankTitle: document.getElementById('resRankTitle'),
    resRankTier: document.getElementById('resRankTier'),
    resScorePct: document.getElementById('resScorePct'),
    resFraction: document.getElementById('resFraction'),
    resScaledScore: document.getElementById('resScaledScore'),
    resThresholdSub: document.getElementById('resThresholdSub'),
    resStatusPill: document.getElementById('resStatusPill'),
    resTimeSpent: document.getElementById('resTimeSpent'),
    resTopicBars: document.getElementById('resTopicBars'),
    openCertificateBtn: document.getElementById('openCertificateBtn'),
    retryMissedBtn: document.getElementById('retryMissedBtn'),
    retryMissedLabel: document.getElementById('retryMissedLabel'),
    reviewAllAnswersBtn: document.getElementById('reviewAllAnswersBtn'),
    resRetakeBtn: document.getElementById('resRetakeBtn'),
    reviewSection: document.getElementById('reviewSection'),
    revFilterAllBtn: document.getElementById('revFilterAllBtn'),
    revFilterWrongBtn: document.getElementById('revFilterWrongBtn'),
    reviewList: document.getElementById('reviewList'),

    certificateModal: document.getElementById('certificateModal'),
    closeCertBtn: document.getElementById('closeCertBtn'),
    closeCertBtn2: document.getElementById('closeCertBtn2'),
    printCertBtn: document.getElementById('printCertBtn'),
    certStudentName: document.getElementById('certStudentName'),
    certTrackSubtitle: document.getElementById('certTrackSubtitle'),
    certTrackDesc: document.getElementById('certTrackDesc'),
    certScoreVal: document.getElementById('certScoreVal'),
    certRankVal: document.getElementById('certRankVal'),
    certDateVal: document.getElementById('certDateVal'),

    modulesModal: document.getElementById('modulesModal'),
    closeModulesBtn: document.getElementById('closeModulesBtn'),
    closeModulesBtn2: document.getElementById('closeModulesBtn2'),
    modalRescanBtn: document.getElementById('modalRescanBtn'),
    materialsList: document.getElementById('materialsList'),

    guideModal: document.getElementById('guideModal'),
    closeGuideBtn: document.getElementById('closeGuideBtn'),
    closeGuideBtn2: document.getElementById('closeGuideBtn2'),
    launchFromGuideBtn: document.getElementById('launchFromGuideBtn')
  };

  // --- INITIALIZATION ---
  async function init() {
    loadPreferences();
    loadLocalStats();
    setupEventListeners();
    await fetchCourseModules();
    await loadInitialQuestions();
    renderModuleSelector();
    renderTopicChips();
    updateLaunchSummary();
  }

  function loadPreferences() {
    try {
      const savedName = localStorage.getItem('claude_architect_username');
      if (savedName) {
        state.userName = savedName;
        dom.userNameInput.value = savedName;
      }
      const savedTheme = localStorage.getItem('claude_architect_theme');
      if (savedTheme === 'light' || savedTheme === 'dark') {
        state.theme = savedTheme;
        document.documentElement.setAttribute('data-theme', savedTheme);
        dom.themeIcon.textContent = savedTheme === 'dark' ? '🌙' : '☀️';
      }
    } catch (e) {
      console.warn('Pref load error:', e);
    }
  }

  // --- API CALLS ---
  async function fetchCourseModules() {
    try {
      const res = await fetch('/api/modules');
      const data = await res.json();
      if (data.success) {
        state.modulesData = data.modules || {};
        state.questionModules = data.question_modules || [];
        if (data.total_questions) {
          dom.statTotalAvailable.textContent = data.total_questions;
        }
      }
    } catch (e) {
      console.warn('Could not fetch modules from server:', e);
    }
  }

  async function loadInitialQuestions() {
    try {
      const res = await fetch('/api/questions?count=all');
      const data = await res.json();
      if (data.success && data.questions) {
        state.allQuestions = data.questions;
        dom.statTotalAvailable.textContent = data.questions.length;
      }
    } catch (e) {
      console.error('Error fetching questions:', e);
    }
  }

  // --- DYNAMIC HOME CONTROLS ---
  function renderModuleSelector() {
    if (!dom.moduleSelectorGrid) return;
    dom.moduleSelectorGrid.innerHTML = '';

    const cards = [
      {
        name: 'all',
        badge: 'Complete Track',
        title: 'All Modules Combined',
        description: 'Full curriculum spanning 4D Fluency, Claude API Engineering, and CCAR-F Certification Scenarios.',
        question_count: state.allQuestions.length || 144
      },
      ...state.questionModules
    ];

    cards.forEach(mod => {
      const card = document.createElement('div');
      card.className = `module-card ${state.selectedModule === mod.name ? 'active' : ''}`;
      card.innerHTML = `
        <div class="module-card-top">
          <span class="module-card-badge">${escapeHtml(mod.badge || 'Module')}</span>
          <span class="module-card-count">${mod.question_count} Qs</span>
        </div>
        <div class="module-card-title">${escapeHtml(mod.title || mod.name)}</div>
        <div class="module-card-desc">${escapeHtml(mod.description || '')}</div>
      `;
      card.addEventListener('click', () => {
        state.selectedModule = mod.name;
        state.selectedTopic = 'all';
        playSound('click');
        renderModuleSelector();
        renderTopicChips();
        updateLaunchSummary();
      });
      dom.moduleSelectorGrid.appendChild(card);
    });
  }

  function renderTopicChips() {
    if (!dom.topicFilterChips) return;
    dom.topicFilterChips.innerHTML = '';

    let topics = [];
    if (state.selectedModule === 'all') {
      topics = [...new Set(state.allQuestions.map(q => q.topic).filter(Boolean))];
    } else {
      const modInfo = state.questionModules.find(m => m.name === state.selectedModule);
      topics = modInfo ? modInfo.topics : [...new Set(state.allQuestions.filter(q => q.module === state.selectedModule).map(q => q.topic))];
    }

    const allBtn = document.createElement('button');
    allBtn.className = `topic-chip ${state.selectedTopic === 'all' ? 'active' : ''}`;
    allBtn.textContent = 'All Topics';
    allBtn.addEventListener('click', () => {
      state.selectedTopic = 'all';
      playSound('click');
      renderTopicChips();
      updateLaunchSummary();
    });
    dom.topicFilterChips.appendChild(allBtn);

    topics.forEach(t => {
      const weight = DOMAIN_WEIGHTS[t];
      const count = getFilteredPool({ ignoreTopic: false, overrideTopic: t }).length;
      const btn = document.createElement('button');
      btn.className = `topic-chip ${state.selectedTopic === t ? 'active' : ''}`;
      btn.textContent = weight ? `${t} (${weight}) · ${count}` : `${t} · ${count}`;
      btn.addEventListener('click', () => {
        state.selectedTopic = t;
        playSound('click');
        renderTopicChips();
        updateLaunchSummary();
      });
      dom.topicFilterChips.appendChild(btn);
    });
  }

  function getFilteredPool(opts = {}) {
    let pool = [...state.allQuestions];
    if (state.selectedModule !== 'all') {
      pool = pool.filter(q => q.module === state.selectedModule);
    }
    const topicToUse = opts.overrideTopic !== undefined ? opts.overrideTopic : state.selectedTopic;
    if (!opts.ignoreTopic && topicToUse !== 'all') {
      pool = pool.filter(q => q.topic === topicToUse);
    }
    if (state.selectedDifficulty !== 'all') {
      pool = pool.filter(q => q.difficulty === state.selectedDifficulty);
    }
    if (state.examOnly) {
      pool = pool.filter(q => q.is_exam_question);
    }
    return pool;
  }

  function updateLaunchSummary() {
    const pool = getFilteredPool();
    const targetCount = state.questionCount === 'all'
      ? pool.length
      : Math.min(state.questionCount, pool.length);
    const modeLabel = state.mode === 'learn' ? 'Learn' : 'Timed Test';
    if (dom.startSessionBtnLabel) {
      dom.startSessionBtnLabel.textContent = `Launch ${modeLabel} Session (${targetCount} of ${pool.length} Qs)`;
    }
  }

  // --- VIEW SWITCHING ---
  function showView(viewName) {
    dom.viewHome.style.display = 'none';
    dom.viewSlide.style.display = 'none';
    dom.viewResults.style.display = 'none';

    if (viewName === 'home') {
      dom.viewHome.style.display = 'flex';
      dom.navCenterInfo.style.display = 'none';
      clearInterval(state.timerInterval);
    } else if (viewName === 'slide') {
      dom.viewSlide.style.display = 'flex';
      dom.navCenterInfo.style.display = 'flex';
      updateNavInfo();
    } else if (viewName === 'results') {
      dom.viewResults.style.display = 'flex';
      dom.navCenterInfo.style.display = 'none';
      clearInterval(state.timerInterval);
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function updateNavInfo() {
    dom.navCurrentQ.textContent = state.currentIndex + 1;
    dom.navTotalQ.textContent = state.sessionQuestions.length;
    if (state.sessionType === 'ccar_mock') {
      dom.navModeBadge.textContent = 'CCAR-F MOCK EXAM';
      dom.navModeBadge.className = 'nav-mode-badge test-mode';
    } else {
      dom.navModeBadge.textContent = state.mode === 'learn' ? 'LEARN MODE' : 'TEST MODE';
      dom.navModeBadge.className = `nav-mode-badge ${state.mode === 'test' ? 'test-mode' : ''}`;
    }
  }

  // --- SESSION LAUNCHERS ---
  function launchSession(customQuestions = null, options = {}) {
    let selected = [];
    if (Array.isArray(customQuestions) && customQuestions.length > 0) {
      selected = [...customQuestions];
    } else {
      const pool = getFilteredPool();
      if (pool.length === 0) {
        alert('No questions match the selected filters. Try broadening Topic, Difficulty, or Exam-Style filters.');
        return;
      }
      pool.sort(() => Math.random() - 0.5);
      const targetCount = state.questionCount === 'all'
        ? pool.length
        : Math.min(state.questionCount, pool.length);
      selected = pool.slice(0, targetCount);
    }

    state.sessionType = options.sessionType || (state.selectedModule === 'CCAR-F Exam Scenarios' && state.mode === 'test' && selected.length >= 60 ? 'ccar_mock' : 'standard');
    state.timeLimitSeconds = options.timeLimitSeconds || (state.sessionType === 'ccar_mock' ? 120 * 60 : 0);
    state.sessionQuestions = selected;
    state.currentIndex = 0;
    state.userAnswers = {};
    state.revealedLearnState = {};
    state.bookmarkedQuestions.clear();
    state.timeSpentSeconds = 0;
    state.userName = dom.userNameInput.value.trim() || 'Claude Architect Candidate';

    try {
      localStorage.setItem('claude_architect_username', state.userName);
    } catch (e) { /* ignore */ }

    clearInterval(state.timerInterval);
    if (state.mode === 'test') {
      dom.slideTimerDisplay.style.display = 'flex';
      dom.slideTimerDisplay.classList.remove('warning');
      updateTimerDisplay();
      state.timerInterval = setInterval(() => {
        state.timeSpentSeconds++;
        updateTimerDisplay();
        if (state.timeLimitSeconds > 0 && state.timeSpentSeconds >= state.timeLimitSeconds) {
          clearInterval(state.timerInterval);
          alert('Exam time limit reached! Submitting your exam automatically.');
          finishSession();
        }
      }, 1000);
    } else {
      dom.slideTimerDisplay.style.display = 'none';
    }

    showView('slide');
    renderCurrentSlide();
  }

  function updateTimerDisplay() {
    if (state.timeLimitSeconds > 0) {
      const remaining = Math.max(0, state.timeLimitSeconds - state.timeSpentSeconds);
      const mins = Math.floor(remaining / 60).toString().padStart(2, '0');
      const secs = (remaining % 60).toString().padStart(2, '0');
      dom.timerDigits.textContent = `${mins}:${secs} left`;
      if (remaining <= 300) {
        dom.slideTimerDisplay.classList.add('warning');
      }
    } else {
      const mins = Math.floor(state.timeSpentSeconds / 60).toString().padStart(2, '0');
      const secs = (state.timeSpentSeconds % 60).toString().padStart(2, '0');
      dom.timerDigits.textContent = `${mins}:${secs}`;
    }
  }

  function launchCcarMockPreset() {
    state.mode = 'test';
    state.selectedModule = 'CCAR-F Exam Scenarios';
    state.selectedTopic = 'all';
    state.selectedDifficulty = 'all';
    state.examOnly = false;
    state.questionCount = 60;
    syncModeAndFilterUI();

    const pool = state.allQuestions.filter(q => q.module === 'CCAR-F Exam Scenarios');
    if (pool.length === 0) {
      alert('CCAR-F exam questions not loaded yet.');
      return;
    }
    const shuffled = [...pool].sort(() => Math.random() - 0.5).slice(0, 60);
    playSound('click');
    launchSession(shuffled, { sessionType: 'ccar_mock', timeLimitSeconds: 120 * 60 });
  }

  function launchApiDrillPreset() {
    state.mode = 'learn';
    state.selectedModule = 'Building with the Claude API';
    state.selectedTopic = 'all';
    state.selectedDifficulty = 'all';
    state.examOnly = false;
    state.questionCount = 'all';
    syncModeAndFilterUI();

    const pool = state.allQuestions.filter(q => q.module === 'Building with the Claude API');
    playSound('click');
    launchSession(pool, { sessionType: 'standard' });
  }

  function launchFluencyDrillPreset() {
    state.mode = 'learn';
    state.selectedModule = 'AI Fluency Framework & Foundations';
    state.selectedTopic = 'all';
    state.selectedDifficulty = 'all';
    state.examOnly = false;
    state.questionCount = 'all';
    syncModeAndFilterUI();

    const pool = state.allQuestions.filter(q => q.module === 'AI Fluency Framework & Foundations');
    playSound('click');
    launchSession(pool, { sessionType: 'standard' });
  }

  function syncModeAndFilterUI() {
    dom.modeLearnCard.classList.toggle('active', state.mode === 'learn');
    dom.modeTestCard.classList.toggle('active', state.mode === 'test');
    dom.countSelectorGrid.querySelectorAll('.count-chip').forEach(c => {
      const val = c.getAttribute('data-count');
      c.classList.toggle('active', String(state.questionCount) === val);
    });
    dom.difficultyFilterRow.querySelectorAll('.diff-chip[data-difficulty]').forEach(c => {
      c.classList.toggle('active', c.getAttribute('data-difficulty') === state.selectedDifficulty);
    });
    dom.examOnlyToggleBtn.classList.toggle('active', state.examOnly);
    renderModuleSelector();
    renderTopicChips();
    updateLaunchSummary();
  }

  // --- SLIDE RENDERING ---
  function renderCurrentSlide(direction = 'none') {
    const q = state.sessionQuestions[state.currentIndex];
    if (!q) return;

    dom.slideCard.classList.remove('slide-in-right', 'slide-in-left');
    void dom.slideCard.offsetWidth;
    if (direction === 'right') dom.slideCard.classList.add('slide-in-right');
    else if (direction === 'left') dom.slideCard.classList.add('slide-in-left');

    dom.slideModuleBadge.textContent = q.module || 'Core Module';
    const weight = q.domain_weight || DOMAIN_WEIGHTS[q.topic];
    dom.slideTopicBadge.textContent = weight ? `${q.topic} (${weight})` : (q.topic || 'Core Concept');
    dom.slideLessonBadge.textContent = q.lesson_ref || 'Course Reference';
    dom.slideExamTag.style.display = q.is_exam_question ? 'inline-block' : 'none';

    const progressPct = ((state.currentIndex + 1) / state.sessionQuestions.length) * 100;
    dom.slideProgressFill.style.width = `${progressPct}%`;
    dom.slideQIndex.textContent = `Question ${state.currentIndex + 1} of ${state.sessionQuestions.length}`;
    dom.slideDiffBadge.textContent = q.difficulty || 'Foundational';
    dom.pillCurrent.textContent = state.currentIndex + 1;
    dom.pillTotal.textContent = state.sessionQuestions.length;
    updateNavInfo();

    if (state.bookmarkedQuestions.has(q.id)) {
      dom.bookmarkBtn.classList.add('active');
      dom.bookmarkIcon.textContent = '★';
    } else {
      dom.bookmarkBtn.classList.remove('active');
      dom.bookmarkIcon.textContent = '🔖';
    }

    // Scenario Context Card
    if (q.scenario) {
      dom.slideScenarioBox.style.display = 'flex';
      dom.slideScenarioText.textContent = q.scenario;
      dom.slideDomainWeight.textContent = weight ? `Domain Weight: ${weight}` : q.id;
    } else {
      dom.slideScenarioBox.style.display = 'none';
    }

    dom.slideQText.textContent = q.question;

    // Options
    dom.slideOptionsGrid.innerHTML = '';
    const letters = ['A', 'B', 'C', 'D'];
    const userSelectedIdx = state.userAnswers[q.id];
    const isLearnRevealed = state.mode === 'learn' && state.revealedLearnState[q.id];

    q.options.forEach((optText, idx) => {
      const btn = document.createElement('button');
      btn.className = 'option-btn';
      btn.innerHTML = `
        <span class="option-badge">${letters[idx]}</span>
        <span class="option-text">${escapeHtml(optText)}</span>
      `;

      if (state.mode === 'learn') {
        if (isLearnRevealed) {
          btn.classList.add('disabled');
          if (idx === q.correct_index) btn.classList.add('correct');
          else if (idx === userSelectedIdx) btn.classList.add('incorrect');
        } else {
          btn.addEventListener('click', () => handleLearnOptionClick(q, idx));
        }
      } else {
        if (userSelectedIdx === idx) btn.classList.add('selected');
        btn.addEventListener('click', () => handleTestOptionClick(q, idx));
      }

      dom.slideOptionsGrid.appendChild(btn);
    });

    // Explanation Box
    if (state.mode === 'learn' && isLearnRevealed) {
      const isCorrect = userSelectedIdx === q.correct_index;
      dom.explanationBox.style.display = 'flex';
      if (isCorrect) {
        dom.explanationBox.className = 'explanation-box';
        dom.expStatusIcon.textContent = '✅';
        dom.expStatusTitle.textContent = 'Correct Answer!';
      } else {
        dom.explanationBox.className = 'explanation-box wrong-mode';
        dom.expStatusIcon.textContent = '❌';
        dom.expStatusTitle.textContent = `Incorrect — Correct answer: (${letters[q.correct_index]}) ${q.options[q.correct_index]}`;
      }
      dom.expText.textContent = q.explanation || 'No explanation available.';
      const srcLabel = q.citation_file || q.source_file || q.lesson_ref || 'Course Material';
      dom.expCitationLabel.textContent = `📖 Source Reference (${srcLabel}):`;
      dom.expCitationQuote.textContent = q.citation ? `"${q.citation}"` : `Reference: ${q.lesson_ref}`;
    } else {
      dom.explanationBox.style.display = 'none';
    }

    // Navigation Footer
    dom.prevSlideBtn.disabled = state.currentIndex === 0;
    const isLastQ = state.currentIndex === state.sessionQuestions.length - 1;

    if (state.mode === 'test') {
      if (isLastQ) {
        dom.nextSlideBtn.style.display = 'none';
        dom.submitExamBtn.style.display = 'inline-flex';
      } else {
        dom.nextSlideBtn.style.display = 'inline-flex';
        dom.submitExamBtn.style.display = 'none';
      }
    } else {
      dom.nextSlideBtn.style.display = 'inline-flex';
      dom.submitExamBtn.style.display = 'none';
      if (isLastQ) {
        dom.nextSlideBtn.innerHTML = '<span>Complete Session 🎉</span>';
      } else {
        dom.nextSlideBtn.innerHTML = '<span>Next (→)</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18l6-6-6-6"/></svg>';
      }
    }
  }

  function handleLearnOptionClick(q, selectedIdx) {
    if (state.revealedLearnState[q.id]) return;

    state.userAnswers[q.id] = selectedIdx;
    const isCorrect = selectedIdx === q.correct_index;
    state.revealedLearnState[q.id] = {
      isAnswered: true,
      isCorrect,
      selectedIndex: selectedIdx
    };

    playSound(isCorrect ? 'correct' : 'incorrect');
    renderCurrentSlide();
  }

  function handleTestOptionClick(q, selectedIdx) {
    playSound('click');
    state.userAnswers[q.id] = selectedIdx;
    renderCurrentSlide();
  }

  function goToPrev() {
    if (state.currentIndex > 0) {
      playSound('click');
      state.currentIndex--;
      renderCurrentSlide('left');
    }
  }

  function goToNext() {
    if (state.currentIndex < state.sessionQuestions.length - 1) {
      playSound('click');
      state.currentIndex++;
      renderCurrentSlide('right');
    } else if (state.mode === 'learn') {
      finishSession();
    }
  }

  function toggleBookmark() {
    const q = state.sessionQuestions[state.currentIndex];
    if (!q) return;
    if (state.bookmarkedQuestions.has(q.id)) state.bookmarkedQuestions.delete(q.id);
    else state.bookmarkedQuestions.add(q.id);
    playSound('click');
    renderCurrentSlide();
  }

  // --- FINISH SESSION & SCORING ---
  async function finishSession() {
    clearInterval(state.timerInterval);

    const questionIds = state.sessionQuestions.map(q => q.id);
    const moduleLabel = state.sessionType === 'ccar_mock'
      ? 'CCAR-F Certification Mock Exam'
      : (state.selectedModule === 'all' ? 'Full 3-Module Track' : state.selectedModule);

    try {
      const res = await fetch('/api/submit_test', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          answers: state.userAnswers,
          question_ids: questionIds,
          user_name: state.userName,
          time_spent_seconds: state.timeSpentSeconds,
          session_type: state.sessionType,
          module_label: moduleLabel
        })
      });
      const data = await res.json();
      if (data.success) {
        renderResultsView(data.summary, data.details);
        saveSessionToLocalStats(data.summary);
      } else {
        fallbackScoreCalculation(moduleLabel);
      }
    } catch (e) {
      console.warn('Network evaluation fallback:', e);
      fallbackScoreCalculation(moduleLabel);
    }

    showView('results');
  }

  function fallbackScoreCalculation(moduleLabel) {
    let correct = 0;
    const total = state.sessionQuestions.length;
    const details = [];
    const topicStats = {};

    state.sessionQuestions.forEach(q => {
      const userPick = state.userAnswers[q.id];
      const isCorrect = userPick !== undefined && userPick === q.correct_index;
      if (isCorrect) correct++;

      const topic = q.topic || 'General';
      if (!topicStats[topic]) topicStats[topic] = { correct: 0, total: 0 };
      topicStats[topic].total++;
      if (isCorrect) topicStats[topic].correct++;

      details.push({
        id: q.id,
        module: q.module,
        scenario: q.scenario || '',
        question: q.question,
        options: q.options,
        selected_index: userPick,
        correct_index: q.correct_index,
        is_correct: isCorrect,
        topic,
        domain_weight: q.domain_weight || '',
        explanation: q.explanation,
        citation: q.citation,
        lesson_ref: q.lesson_ref,
        source_file: q.source_file
      });
    });

    const pct = total > 0 ? Math.round((correct / total) * 1000) / 10 : 0;
    const scaled = Math.round(pct * 10);
    const passThreshold = state.sessionType === 'ccar_mock' ? 72.0 : 80.0;
    const passed = pct >= passThreshold;

    let rankTitle = 'Foundational Learner';
    let rankTier = 'Developing (Tier 4)';
    let rankBadge = '🥉';
    if (pct >= 90) {
      rankTitle = 'Claude Master Architect';
      rankTier = 'Master (Tier 1)';
      rankBadge = '🏆';
    } else if (pct >= 80) {
      rankTitle = 'Senior AI Specialist';
      rankTier = 'Advanced (Tier 2)';
      rankBadge = '🥇';
    } else if (pct >= 72) {
      rankTitle = 'Certified Architect Associate';
      rankTier = 'Exam Pass (Tier 3)';
      rankBadge = '🥈';
    }

    const topic_breakdown = {};
    for (const t in topicStats) {
      topic_breakdown[t] = {
        correct: topicStats[t].correct,
        total: topicStats[t].total,
        percentage: Math.round((topicStats[t].correct / topicStats[t].total) * 1000) / 10
      };
    }

    const summary = {
      user_name: state.userName,
      module_label: moduleLabel,
      session_type: state.sessionType,
      total_questions: total,
      correct_count: correct,
      incorrect_count: total - correct,
      percentage: pct,
      scaled_score: scaled,
      pass_threshold: passThreshold,
      passed,
      time_spent_seconds: state.timeSpentSeconds,
      rank_title: rankTitle,
      rank_tier: rankTier,
      rank_badge: rankBadge,
      completion_date: new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }),
      topic_breakdown
    };

    renderResultsView(summary, details);
    saveSessionToLocalStats(summary);
  }

  // --- RESULTS VIEW RENDERING ---
  function renderResultsView(summary, details) {
    if (summary.passed) playSound('correct');

    state.lastResultDetails = details || [];
    state.reviewFilter = 'all';
    dom.revFilterAllBtn.classList.add('active');
    dom.revFilterWrongBtn.classList.remove('active');

    dom.resRankBadge.textContent = summary.rank_badge;
    dom.resRankTitle.textContent = summary.rank_title;
    dom.resRankTier.textContent = `${summary.rank_tier} • ${summary.module_label || 'Claude Certified Architect'}`;

    dom.resScorePct.textContent = `${summary.percentage}%`;
    dom.resFraction.textContent = `${summary.correct_count} of ${summary.total_questions} Correct`;

    const scaled = summary.scaled_score !== undefined ? summary.scaled_score : Math.round(summary.percentage * 10);
    dom.resScaledScore.textContent = `${scaled} / 1000`;
    const thresholdScaled = summary.session_type === 'ccar_mock' ? 720 : 800;
    dom.resThresholdSub.textContent = `Pass Benchmark: ${thresholdScaled} / 1000 (${summary.pass_threshold || 80}%)`;

    if (summary.passed) {
      dom.resStatusPill.className = 'status-pill passed';
      dom.resStatusPill.textContent = summary.session_type === 'ccar_mock' ? 'PASSED (≥720)' : 'PASSED (≥80%)';
    } else {
      dom.resStatusPill.className = 'status-pill failed';
      dom.resStatusPill.textContent = summary.session_type === 'ccar_mock' ? 'NOT PASSED (<720)' : 'NEEDS STUDY (<80%)';
    }

    const mins = Math.floor(summary.time_spent_seconds / 60);
    const secs = summary.time_spent_seconds % 60;
    dom.resTimeSpent.textContent = `Elapsed: ${mins}m ${secs}s`;

    // Topic / Domain Bars
    dom.resTopicBars.innerHTML = '';
    const breakdown = summary.topic_breakdown || {};
    for (const [topic, stats] of Object.entries(breakdown)) {
      const weight = DOMAIN_WEIGHTS[topic];
      const barClass = stats.percentage < 65 ? 'weak' : (stats.percentage < 80 ? 'mid' : '');
      const row = document.createElement('div');
      row.className = 'topic-bar-row';
      row.innerHTML = `
        <div class="t-bar-header">
          <span>${escapeHtml(topic)}${weight ? ` (${weight})` : ''}</span>
          <span>${stats.correct}/${stats.total} (${stats.percentage}%)</span>
        </div>
        <div class="t-bar-track">
          <div class="t-bar-fill ${barClass}" style="width: ${stats.percentage}%;"></div>
        </div>
      `;
      dom.resTopicBars.appendChild(row);
    }

    // Retry Missed Button
    const missedCount = details.filter(d => !d.is_correct).length;
    if (missedCount > 0) {
      dom.retryMissedBtn.style.display = 'inline-flex';
      dom.retryMissedLabel.textContent = `Drill ${missedCount} Missed Question${missedCount > 1 ? 's' : ''} (Learn Mode)`;
    } else {
      dom.retryMissedBtn.style.display = 'none';
    }

    // Certificate Metadata
    dom.certStudentName.textContent = summary.user_name || 'Candidate Name';
    dom.certScoreVal.textContent = `${summary.percentage}% (${scaled}/1000)`;
    dom.certRankVal.textContent = summary.rank_title;
    dom.certDateVal.textContent = summary.completion_date;
    dom.certTrackSubtitle.textContent = `${summary.module_label || 'Foundations'} Assessment`;

    renderReviewCards();
  }

  function renderReviewCards() {
    dom.reviewList.innerHTML = '';
    const letters = ['A', 'B', 'C', 'D'];
    const items = state.reviewFilter === 'wrong'
      ? state.lastResultDetails.filter(d => !d.is_correct)
      : state.lastResultDetails;

    if (items.length === 0) {
      dom.reviewList.innerHTML = '<div class="review-card is-correct"><div class="review-q-title">Zero missed questions! Flawless session. 🎉</div></div>';
      return;
    }

    items.forEach((item, index) => {
      const card = document.createElement('div');
      card.className = `review-card ${item.is_correct ? 'is-correct' : 'is-wrong'}`;

      const userPickLabel = item.selected_index !== undefined && item.selected_index !== null
        ? `(${letters[item.selected_index]}) ${escapeHtml(item.options[item.selected_index] || 'Unanswered')}`
        : 'Unanswered';
      const correctPickLabel = `(${letters[item.correct_index]}) ${escapeHtml(item.options[item.correct_index])}`;

      card.innerHTML = `
        <div class="review-q-title">[${escapeHtml(item.id)}] ${escapeHtml(item.question)}</div>
        ${item.scenario ? `<p style="font-size: 0.84rem; color: var(--text-muted); border-left: 3px solid var(--accent-blue); padding-left: 10px;"><strong>Scenario:</strong> ${escapeHtml(item.scenario)}</p>` : ''}
        <div class="review-ans-grid">
          <div class="review-pill ${item.is_correct ? 'correct-pick' : 'user-pick'}">
            <strong>Your Answer:</strong> ${userPickLabel}
          </div>
          ${!item.is_correct ? `
            <div class="review-pill correct-pick">
              <strong>Correct Answer:</strong> ${correctPickLabel}
            </div>
          ` : ''}
        </div>
        <div class="exp-citation" style="margin-top: 8px;">
          <div class="citation-label">💡 Explanation & Reference (${escapeHtml(item.source_file || item.lesson_ref || '')}):</div>
          <p style="font-size: 0.9rem; color: var(--text-main); margin-bottom: 4px;">${escapeHtml(item.explanation || '')}</p>
          <blockquote class="citation-quote">"${escapeHtml(item.citation || item.lesson_ref || '')}"</blockquote>
        </div>
      `;
      dom.reviewList.appendChild(card);
    });
  }

  // --- LOCAL STATS PERSISTENCE ---
  function saveSessionToLocalStats(summary) {
    try {
      const stats = JSON.parse(localStorage.getItem('claude_architect_stats') || '{}');
      stats.testsTaken = (stats.testsTaken || 0) + 1;
      stats.totalScores = (stats.totalScores || 0) + summary.percentage;
      stats.bestPct = Math.max(stats.bestPct || 0, summary.percentage);
      stats.bestRank = stats.bestPct >= 90
        ? 'Master Architect'
        : (stats.bestPct >= 80 ? 'Senior Specialist' : (stats.bestPct >= 72 ? 'Exam Pass' : 'Learner'));
      localStorage.setItem('claude_architect_stats', JSON.stringify(stats));
      loadLocalStats();
    } catch (e) {
      console.warn('Storage save error:', e);
    }
  }

  function loadLocalStats() {
    try {
      const stats = JSON.parse(localStorage.getItem('claude_architect_stats') || '{}');
      dom.statTestsTaken.textContent = stats.testsTaken || 0;
      if (stats.testsTaken > 0) {
        const avg = Math.round(stats.totalScores / stats.testsTaken);
        dom.statAvgScore.textContent = `${avg}%`;
        dom.statBestRank.textContent = stats.bestRank || 'Learner';
      } else {
        dom.statAvgScore.textContent = '--%';
        dom.statBestRank.textContent = 'Learner';
      }
    } catch (e) {
      console.warn('Storage load error:', e);
    }
  }

  // --- JUMP DRAWER ---
  function openJumpDrawer() {
    dom.drawerGrid.innerHTML = '';
    state.sessionQuestions.forEach((q, idx) => {
      const item = document.createElement('div');
      item.className = 'drawer-item';
      item.textContent = idx + 1;

      if (idx === state.currentIndex) item.classList.add('current');
      if (state.userAnswers[q.id] !== undefined) item.classList.add('answered');
      if (state.bookmarkedQuestions.has(q.id)) item.classList.add('bookmarked');

      item.addEventListener('click', () => {
        state.currentIndex = idx;
        dom.jumpDrawerOverlay.style.display = 'none';
        playSound('click');
        renderCurrentSlide();
      });

      dom.drawerGrid.appendChild(item);
    });

    dom.jumpDrawerOverlay.style.display = 'flex';
  }

  // --- COURSE MATERIALS MODAL ---
  function openMaterialsModal() {
    dom.materialsList.innerHTML = '';
    const modules = state.modulesData || {};

    for (const [modName, modInfo] of Object.entries(modules)) {
      const header = document.createElement('div');
      header.innerHTML = `
        <h4 style="margin: 12px 0 6px; color: var(--accent-primary);">${escapeHtml(modName)}</h4>
        <p style="font-size: 0.8rem; color: var(--text-muted); margin-bottom: 8px;">
          ${modInfo.files_count} documents analyzed &bull; ~${modInfo.total_words} total words parsed
        </p>
      `;
      dom.materialsList.appendChild(header);

      (modInfo.files || []).forEach(f => {
        const item = document.createElement('div');
        item.className = 'material-item';
        item.innerHTML = `
          <div>
            <div class="mat-name">📄 ${escapeHtml(f.name)}</div>
            <div class="mat-sub">${f.type.toUpperCase()} &bull; ${(f.size_bytes / 1024).toFixed(1)} KB &bull; ~${f.word_count} words</div>
          </div>
          <span style="font-size: 0.75rem; color: var(--accent-emerald); font-weight: 700;">Verified</span>
        `;
        dom.materialsList.appendChild(item);
      });
    }

    dom.modulesModal.style.display = 'flex';
  }

  async function triggerRescan() {
    const btn = dom.rescanModulesBtn;
    const oldText = btn.innerHTML;
    btn.innerHTML = '<span>Scanning & Validating...</span>';
    btn.disabled = true;

    try {
      const res = await fetch('/api/rescan', { method: 'POST' });
      const data = await res.json();
      if (data.success) {
        await fetchCourseModules();
        await loadInitialQuestions();
        renderModuleSelector();
        renderTopicChips();
        updateLaunchSummary();
        if (dom.modulesModal.style.display === 'flex') openMaterialsModal();
        alert(`Rescan successful! Validated ${data.total_questions} questions across ${data.modules.length} modules.`);
      } else {
        alert('Rescan error: ' + (data.error || 'Unknown error'));
      }
    } catch (e) {
      alert('Rescan request failed: ' + e.message);
    } finally {
      btn.innerHTML = oldText;
      btn.disabled = false;
    }
  }

  // --- EVENT LISTENERS ---
  function setupEventListeners() {
    dom.navHomeBtn.addEventListener('click', () => {
      if (dom.viewSlide.style.display === 'none' || confirm('Return to home screen?')) {
        showView('home');
      }
    });

    dom.soundToggleBtn.addEventListener('click', () => {
      state.soundEnabled = !state.soundEnabled;
      dom.soundIcon.textContent = state.soundEnabled ? '🔊' : '🔇';
    });

    dom.themeToggleBtn.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme');
      const next = current === 'dark' ? 'light' : 'dark';
      state.theme = next;
      document.documentElement.setAttribute('data-theme', next);
      dom.themeIcon.textContent = next === 'dark' ? '🌙' : '☀️';
      try {
        localStorage.setItem('claude_architect_theme', next);
      } catch (e) { /* ignore */ }
    });

    // Modals
    dom.viewModulesBtn.addEventListener('click', openMaterialsModal);
    dom.closeModulesBtn.addEventListener('click', () => dom.modulesModal.style.display = 'none');
    dom.closeModulesBtn2.addEventListener('click', () => dom.modulesModal.style.display = 'none');
    dom.modalRescanBtn.addEventListener('click', triggerRescan);

    dom.viewGuideBtn.addEventListener('click', () => {
      dom.guideModal.style.display = 'flex';
      playSound('click');
    });
    dom.closeGuideBtn.addEventListener('click', () => dom.guideModal.style.display = 'none');
    dom.closeGuideBtn2.addEventListener('click', () => dom.guideModal.style.display = 'none');
    dom.launchFromGuideBtn.addEventListener('click', () => {
      dom.guideModal.style.display = 'none';
      launchCcarMockPreset();
    });

    // Quick Presets
    dom.presetCcarMockBtn.addEventListener('click', launchCcarMockPreset);
    dom.presetApiDrillBtn.addEventListener('click', launchApiDrillPreset);
    dom.presetFluencyDrillBtn.addEventListener('click', launchFluencyDrillPreset);

    // Mode Selector
    dom.modeLearnCard.addEventListener('click', () => {
      state.mode = 'learn';
      syncModeAndFilterUI();
      playSound('click');
    });

    dom.modeTestCard.addEventListener('click', () => {
      state.mode = 'test';
      syncModeAndFilterUI();
      playSound('click');
    });

    // Count Selector Chips
    dom.countSelectorGrid.querySelectorAll('.count-chip').forEach(chip => {
      chip.addEventListener('click', () => {
        const raw = chip.getAttribute('data-count');
        state.questionCount = raw === 'all' ? 'all' : (parseInt(raw, 10) || 20);
        syncModeAndFilterUI();
        playSound('click');
      });
    });

    // Difficulty & Exam-Only Filters
    dom.difficultyFilterRow.querySelectorAll('.diff-chip[data-difficulty]').forEach(chip => {
      chip.addEventListener('click', () => {
        state.selectedDifficulty = chip.getAttribute('data-difficulty') || 'all';
        syncModeAndFilterUI();
        playSound('click');
      });
    });

    dom.examOnlyToggleBtn.addEventListener('click', () => {
      state.examOnly = !state.examOnly;
      syncModeAndFilterUI();
      playSound('click');
    });

    // Start Session & Rescan
    dom.startSessionBtn.addEventListener('click', () => launchSession());
    dom.rescanModulesBtn.addEventListener('click', triggerRescan);

    // Slide Arena Nav
    dom.prevSlideBtn.addEventListener('click', goToPrev);
    dom.nextSlideBtn.addEventListener('click', goToNext);
    dom.submitExamBtn.addEventListener('click', () => {
      const unanswered = state.sessionQuestions.length - Object.keys(state.userAnswers).length;
      const msg = unanswered > 0
        ? `You still have ${unanswered} unanswered question(s). Submit exam anyway?`
        : 'Finish and submit your exam?';
      if (confirm(msg)) finishSession();
    });

    dom.exitSessionBtn.addEventListener('click', () => {
      if (confirm('Exit current session and return to home?')) showView('home');
    });

    dom.bookmarkBtn.addEventListener('click', toggleBookmark);
    dom.jumpDrawerBtn.addEventListener('click', openJumpDrawer);
    dom.closeDrawerBtn.addEventListener('click', () => dom.jumpDrawerOverlay.style.display = 'none');

    // Results Actions
    dom.openCertificateBtn.addEventListener('click', () => {
      dom.certificateModal.style.display = 'flex';
      playSound('click');
    });
    dom.closeCertBtn.addEventListener('click', () => dom.certificateModal.style.display = 'none');
    dom.closeCertBtn2.addEventListener('click', () => dom.certificateModal.style.display = 'none');
    dom.printCertBtn.addEventListener('click', () => window.print());

    dom.retryMissedBtn.addEventListener('click', () => {
      const missedIds = new Set(state.lastResultDetails.filter(d => !d.is_correct).map(d => d.id));
      const missedQuestions = state.allQuestions.filter(q => missedIds.has(q.id));
      if (missedQuestions.length === 0) return;
      state.mode = 'learn';
      playSound('click');
      launchSession(missedQuestions, { sessionType: 'standard' });
    });

    dom.reviewAllAnswersBtn.addEventListener('click', () => {
      const isHidden = dom.reviewSection.style.display === 'none';
      dom.reviewSection.style.display = isHidden ? 'flex' : 'none';
      dom.reviewAllAnswersBtn.querySelector('span').textContent = isHidden
        ? 'Hide Detailed Review'
        : 'Review All Answers & Citations';
      playSound('click');
    });

    dom.revFilterAllBtn.addEventListener('click', () => {
      state.reviewFilter = 'all';
      dom.revFilterAllBtn.classList.add('active');
      dom.revFilterWrongBtn.classList.remove('active');
      renderReviewCards();
    });

    dom.revFilterWrongBtn.addEventListener('click', () => {
      state.reviewFilter = 'wrong';
      dom.revFilterWrongBtn.classList.add('active');
      dom.revFilterAllBtn.classList.remove('active');
      renderReviewCards();
    });

    dom.resRetakeBtn.addEventListener('click', () => showView('home'));

    // Keyboard Shortcuts
    window.addEventListener('keydown', (e) => {
      if (dom.viewSlide.style.display === 'none') return;
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;

      if (e.key === 'ArrowLeft') {
        goToPrev();
      } else if (e.key === 'ArrowRight' || e.key === 'Enter') {
        goToNext();
      } else if (['1', '2', '3', '4'].includes(e.key)) {
        const idx = parseInt(e.key, 10) - 1;
        const q = state.sessionQuestions[state.currentIndex];
        if (q && q.options[idx]) {
          if (state.mode === 'learn') handleLearnOptionClick(q, idx);
          else handleTestOptionClick(q, idx);
        }
      } else if (['a', 'b', 'c', 'd', 'A', 'B', 'C', 'D'].includes(e.key)) {
        const letterMap = { a: 0, b: 1, c: 2, d: 3 };
        const idx = letterMap[e.key.toLowerCase()];
        const q = state.sessionQuestions[state.currentIndex];
        if (q && q.options[idx]) {
          if (state.mode === 'learn') handleLearnOptionClick(q, idx);
          else handleTestOptionClick(q, idx);
        }
      } else if (e.key.toLowerCase() === 'b' && !e.ctrlKey) {
        toggleBookmark();
      }
    });
  }

  function escapeHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  document.addEventListener('DOMContentLoaded', init);
})();
