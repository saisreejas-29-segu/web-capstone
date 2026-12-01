const state = {
  csrf: "",
  user: null,
  dashboard: null,
  conversationId: null,
  activeLesson: null,
  isRegistering: false,
  language: localStorage.getItem("littleloop-language") || "en",
};

const translations = {
  en: {
    navClassroom: "My classroom",
    navCourses: "Explore courses",
    navTutor: "Ask your tutor",
    lessonsDone: "lessons done",
    welcomeEyebrow: "YOUR NEXT CHAPTER STARTS HERE",
    hey: "Hey",
    welcomeSubtitle: "A little progress adds up to something big. Ready when you are.",
    tutorBannerTitle: "Stuck on something?<br>Let's figure it out together.",
    tutorBannerCopy: "No silly questions. Just small hints, clear explanations, and your next “aha!” moment.",
    startConversation: "Start a conversation",
    learningEyebrow: "PICK UP A NEW SKILL",
    learningPaths: "Your learning paths",
    seeAllPaths: "See all paths",
    exploreEyebrow: "FIND YOUR NEXT ADVENTURE",
    exploreTitle: "Explore learning paths",
    exploreCopy: "Start anywhere. Follow your curiosity. Every small step counts.",
    chatEyebrow: "YOUR PERSONAL CODING BUDDY",
    chatTitle: "Let's work it out.",
    chatModeCopy: "Ask anything. We'll take it one step at a time.",
    newSession: "＋ New session",
  },
  hi: {
    navClassroom: "मेरी कक्षा",
    navCourses: "कोर्स देखें",
    navTutor: "अपने ट्यूटर से पूछें",
    lessonsDone: "पाठ पूरे हुए",
    welcomeEyebrow: "आपका अगला अध्याय यहां से शुरू होता है",
    hey: "नमस्ते",
    welcomeSubtitle: "थोड़ी-थोड़ी प्रगति बड़ी उपलब्धि बनती है। आप तैयार हों तभी शुरू करें।",
    tutorBannerTitle: "कहीं अटक गए?<br>चलो मिलकर समझते हैं।",
    tutorBannerCopy: "कोई सवाल मूर्खतापूर्ण नहीं है। छोटे संकेत, स्पष्ट समझ और अगला “आहा!” पल।",
    startConversation: "बातचीत शुरू करें",
    learningEyebrow: "एक नया कौशल सीखें",
    learningPaths: "आपके सीखने के रास्ते",
    seeAllPaths: "सभी रास्ते देखें",
    exploreEyebrow: "अपना अगला रोमांच खोजें",
    exploreTitle: "सीखने के रास्ते खोजें",
    exploreCopy: "कहीं से भी शुरू करें। अपनी जिज्ञासा का पालन करें। हर छोटा कदम मायने रखता है।",
    chatEyebrow: "आपका निजी कोडिंग दोस्त",
    chatTitle: "चलो इसे समझते हैं।",
    chatModeCopy: "कुछ भी पूछें। हम इसे एक-एक कदम समझेंगे।",
    newSession: "＋ नया सत्र",
  },
  te: {
    navClassroom: "నా తరగతి",
    navCourses: "కోర్సులు చూడండి",
    navTutor: "మీ గురువు అడగండి",
    lessonsDone: "పాఠాలు పూర్తయ్యాయి",
    welcomeEyebrow: "మీ తదుపరి అధ్యాయం ఇక్కడ ప్రారంభమవుతుంది",
    hey: "హాయ్",
    welcomeSubtitle: "చిన్న చిన్న పురోగతి పెద్ద విజయంగా మారుతుంది. సిద్ధమైతే ప్రారంభించండి.",
    tutorBannerTitle: "ఏదైనా అడ్డుకోలుగా ఉందా?<br>ఇద్దరం కలిసి తెలుసుకుందాం.",
    tutorBannerCopy: "అవివేకమైన ప్రశ్నలు లేవు. చిన్న సూచనలు, స్పష్టమైన వివరణలు మరియు మీ తదుపరి “అర్థమైంది!”moment.",
    startConversation: "సంభాషణ ప్రారంభించండి",
    learningEyebrow: "కొత్త నైపుణ్యం నేర్చుకోండి",
    learningPaths: "మీ అభ్యాస మార్గాలు",
    seeAllPaths: "అన్ని మార్గాలు చూడండి",
    exploreEyebrow: "మీ తదుపరి సాహసాన్ని కనుగొనండి",
    exploreTitle: "అభ్యాస మార్గాలను చూడండి",
    exploreCopy: "ఎక్కడ నుండైనా ప్రారంభించండి. మీ ఆసక్తిని అనుసరించండి. ప్రతి చిన్న అడుగు ముఖ్యమే.",
    chatEyebrow: "మీ వ్యక్తిగత కోడింగ్ స్నేహితుడు",
    chatTitle: "ఇదాన్ని కలిసి చేయుదాం.",
    chatModeCopy: "ఏది కావాలంటే అడగండి. ఒక్కొక్క అడుగుగా ముందుకెళ్దాం.",
    newSession: "＋ కొత్త సెషన్",
  },
};

const $ = (selector) => document.querySelector(selector);

const codingGames = {
  concept: [
    { question: "Which value is commonly used for true or false?", options: ["Boolean", "Array", "Loop", "Class"], answer: "Boolean" },
    { question: "What gives a value a reusable name?", options: ["Variable", "Comment", "Tag", "Server"], answer: "Variable" },
    { question: "What structure repeats work?", options: ["Loop", "Button", "Font", "Database"], answer: "Loop" },
    { question: "What bundles steps under a name?", options: ["Function", "Browser", "Pixel", "Folder"], answer: "Function" },
  ],
  loop: [
    { question: "for i in [1, 2, 3]: print(i) — what prints?", options: ["1 2 3", "1 2", "0 1 2", "3"], answer: "1 2 3" },
    { question: "A loop has three items. How many times does it run?", options: ["Three", "Two", "Four", "One"], answer: "Three" },
    { question: "Which number comes first in a zero-indexed array?", options: ["0", "1", "-1", "A"], answer: "0" },
  ],
  match: [
    { question: "Match: a reusable block of code", options: ["Variable", "Function", "Pixel", "Syntax"], answer: "Function" },
    { question: "Match: an ordered collection", options: ["Loop", "Array", "Comment", "Method"], answer: "Array" },
    { question: "Match: a name for a stored value", options: ["Variable", "Server", "Header", "Query"], answer: "Variable" },
  ],
};

const gameState = { type: "concept", questions: [], index: 0, score: 0 };

async function api(url, options = {}) {
  const headers = { ...(options.headers || {}) };
  if (options.body) headers["Content-Type"] = "application/json";
  if (options.method && options.method !== "GET") headers["X-CSRF-Token"] = state.csrf;
  const response = await fetch(url, { ...options, headers, credentials: "same-origin" });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || "Something went wrong. Please try again.");
  if (data.csrf_token) state.csrf = data.csrf_token;
  return data;
}

function showToast(message) {
  const toast = $("#toast");
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(showToast.timeout);
  showToast.timeout = setTimeout(() => toast.classList.remove("show"), 3200);
}

function applyLanguage(language) {
  state.language = language;
  localStorage.setItem("littleloop-language", language);
  const copy = translations[language] || {};
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const key = element.dataset.i18n;
    if (copy[key]) element.innerHTML = copy[key];
  });
  $("#language-select").value = language;
  document.documentElement.lang = language === "hi" ? "hi" : language === "te" ? "te" : "en";

  $("#chat-input").placeholder = language === "hi"
    ? "प्रश्न पूछें या आप क्या बना रहे हैं यह साझा करें..."
    : language === "te"
      ? "ప్రశ్న అడగండి లేదా మీరు ఏమి నిర్మిస్తున్నారో చెప్పండి..."
      : "Ask a question or share what you're working on...";

  if (language === "hi") {
    $("#chat-mode-copy").textContent = state.aiEnabled
      ? "कुछ भी पूछें। हम इसे एक-एक कदम समझेंगे।"
      : "डेमो मोड शुरुआती विषयों को समझाता है।";
  } else if (language === "te") {
    $("#chat-mode-copy").textContent = state.aiEnabled
      ? "ఏది కావాలంటే అడగండి. ఒక్కొక్క అడుగుగా ముందుకెళ్దాం."
      : "డెमो మోడ్ ప్రారంభ అంశాలను చర్చిస్తుంది.";
  }
}

function showAuth() {
  window.location.reload();
}

function showApp() {
  const firstName = state.user.name.trim().split(/\s+/)[0] || "learner";
  $("#welcome-name").textContent = firstName;
  $("#profile-name").textContent = state.user.name;
  $("#profile-avatar").textContent = firstName[0].toUpperCase();
  $("#header-avatar").textContent = firstName[0].toUpperCase();
  $("#tutor-mode").textContent = state.language === "hi"
    ? (state.aiEnabled ? "आपका AI ट्यूटर उपलब्ध है" : "आपका ट्यूटर उपलब्ध है · डेमो मोड")
    : state.language === "te"
      ? (state.aiEnabled ? "మీ AI గురువు ఇక్కడ ఉన్నారు" : "మీ గురువు ఇక్కడ ఉన్నారు · డెमो మోడ్")
      : (state.aiEnabled ? "YOUR AI TUTOR IS HERE" : "YOUR TUTOR IS HERE · DEMO MODE");
  applyLanguage(state.language);
}

function renderCourseCard(course) {
  const total = course.lessons.length;
  const count = course.completed_count || 0;
  const percent = total ? Math.round((count / total) * 100) : 0;
  return `<article class="course-card">
    <div class="course-card-top"><div class="course-icon ${course.color}">${escapeHtml(course.icon)}</div><span class="course-tag">${escapeHtml(course.tag)}</span></div>
    <h3>${escapeHtml(course.name)}</h3><p>${escapeHtml(course.description)}</p>
    <div class="course-meta"><span>${total} bite-sized lessons</span><strong>${count}/${total} done</strong></div>
    <div class="progress-track" aria-label="${percent}% complete"><span style="width:${percent}%"></span></div>
    <button class="course-open" data-course="${escapeHtml(course.slug)}">Explore this path&nbsp; →</button>
  </article>`;
}

function renderDashboard() {
  if (!state.dashboard) return;
  $("#progress-count").textContent = state.dashboard.completed_count;
  $("#course-grid").innerHTML = state.dashboard.courses.map(renderCourseCard).join("");
  $("#all-course-grid").innerHTML = state.dashboard.courses.map((course) => {
    const lessons = course.lessons.map((lesson) => `
      <button class="course-open lesson-open" data-course="${escapeHtml(course.slug)}" data-lesson="${escapeHtml(lesson.slug)}">
        ${lesson.completed ? "✓ " : ""}${escapeHtml(lesson.title)} <span>${escapeHtml(lesson.time)}</span>
      </button>`).join("");
    return `<article class="course-card course-expanded">
      <div class="course-card-top"><div class="course-icon ${course.color}">${escapeHtml(course.icon)}</div><span class="course-tag">${escapeHtml(course.tag)}</span></div>
      <h3>${escapeHtml(course.name)}</h3><p>${escapeHtml(course.description)}</p>
      <div class="course-meta"><span>${course.lessons.length} bite-sized lessons</span><strong>${course.completed_count}/${course.lessons.length} done</strong></div>
      <div class="progress-track"><span style="width:${course.lessons.length ? Math.round(course.completed_count / course.lessons.length * 100) : 0}%"></span></div>
      <div class="lesson-list">${lessons}</div>
    </article>`;
  }).join("");
  const sessions = state.dashboard.conversations;
  $("#session-list").innerHTML = sessions.length
    ? sessions.map((item) => `<button class="session-link ${item.id === state.conversationId ? "active" : ""}" data-conversation="${item.id}" title="${escapeHtml(item.title)}">${escapeHtml(item.title)}</button>`).join("")
    : '<div class="session-link">Your chats will show up here</div>';
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[char]);
}

function formatMessage(text) {
  const escaped = escapeHtml(text);
  const codeBlocks = [];
  let html = escaped.replace(/```([\w+-]*)\n?([\s\S]*?)```/g, (_match, language, code) => {
    const placeholder = `%%CODE${codeBlocks.length}%%`;
    codeBlocks.push(`<pre>${language ? `<span class="code-language">${escapeHtml(language)}</span>` : ""}<code>${code.trim()}</code></pre>`);
    return placeholder;
  });
  html = html.replace(/`([^`\n]+)`/g, "<code>$1</code>")
    .split(/\n{2,}/).map((part) => `<p>${part.replace(/\n/g, "<br>")}</p>`).join("");
  return html.replace(/%%CODE(\d+)%%/g, (_match, index) => codeBlocks[Number(index)]);
}

function addMessage(role, text) {
  $("#empty-chat").classList.add("hidden");
  const message = document.createElement("div");
  message.className = `chat-message ${role}`;
  const avatar = role === "assistant" ? "✳" : escapeHtml(state.user.name[0].toUpperCase());
  message.innerHTML = `<div class="message-avatar">${avatar}</div><div class="message-body">${formatMessage(text)}</div>`;
  $("#chat-messages").append(message);
  $("#chat-messages").scrollTop = $("#chat-messages").scrollHeight;
}

function showEmptyChat() {
  $("#chat-messages").innerHTML = `<div class="empty-chat" id="empty-chat">
    <div class="empty-chat-icon">{ }</div><h2>Every expert started somewhere.</h2>
    <p>Ask a question, share an error, or tell me what you're trying to build.</p>
    <div class="suggestion-list">
      <button class="suggestion-chip">Can you explain a for loop?</button>
      <button class="suggestion-chip">Help me understand functions</button>
      <button class="suggestion-chip">I have a bug I can't figure out</button>
    </div></div>`;
}

async function refreshDashboard() {
  state.dashboard = await api("/api/dashboard");
  renderDashboard();
}

async function createSession() {
  const result = await api("/api/conversations", { method: "POST", body: JSON.stringify({}) });
  state.conversationId = result.id;
  showEmptyChat();
  await refreshDashboard();
}

async function openSession(id) {
  try {
    const conversation = await api(`/api/conversations/${id}`);
    state.conversationId = conversation.id;
    $("#chat-messages").innerHTML = "";
    if (!conversation.messages.length) showEmptyChat();
    else conversation.messages.forEach((message) => addMessage(message.role, message.content));
    renderDashboard();
    setView("tutor");
  } catch (error) {
    showToast(error.message);
  }
}

async function loadApp(user, csrfToken, aiEnabled) {
  state.user = user;
  state.csrf = csrfToken;
  state.aiEnabled = aiEnabled;
  showApp();
  try {
    await refreshDashboard();
    if (!state.conversationId) await createSession();
  } catch (error) {
    showToast(error.message);
  }
}

function setView(view) {
  const labels = state.language === "hi"
    ? { home: "कक्षा", courses: "सीखने के रास्ते", games: "कोडिंग गेम", tutor: "आपका ट्यूटर" }
    : state.language === "te"
      ? { home: "తరగతి", courses: "అభ్యాస మార్గాలు", games: "కోడింగ్ గేమ్స్", tutor: "మీ గురువు" }
      : { home: "Classroom", courses: "Learning paths", games: "Coding games", tutor: "Your tutor" };
  document.querySelectorAll(".view-panel").forEach((panel) => panel.classList.add("hidden"));
  $(`#${view}-view`).classList.remove("hidden");
  $("#breadcrumb-current").textContent = labels[view];
  document.querySelectorAll(".nav-item").forEach((item) => item.classList.toggle("active", item.dataset.view === view));
  $("#sidebar").classList.remove("open");
}

function startCodingGame(type) {
  const titles = {
    concept: ["CONCEPT SPRINT", "Concept Sprint"],
    loop: ["LOGIC CHALLENGE", "Loop Logic"],
    match: ["CODE MATCH", "Code Match"],
  };
  gameState.type = type;
  gameState.questions = codingGames[type];
  gameState.index = 0;
  gameState.score = 0;
  $("#game-kicker").textContent = titles[type][0];
  $("#game-title").textContent = titles[type][1];
  $("#game-score").textContent = "0";
  $("#game-play").classList.remove("hidden");
  showGameQuestion();
  $("#game-play").scrollIntoView({ behavior: "smooth", block: "start" });
}

function showGameQuestion() {
  const question = gameState.questions[gameState.index];
  $("#game-question").textContent = question.question;
  $("#game-feedback").classList.add("hidden");
  $("#game-next").classList.add("hidden");
  $("#game-options").innerHTML = question.options.map((option) =>
    `<button class="game-option" data-answer="${escapeHtml(option)}">${escapeHtml(option)}</button>`
  ).join("");
}

document.addEventListener("click", async (event) => {
  const viewButton = event.target.closest("[data-view]");
  if (viewButton) {
    setView(viewButton.dataset.view);
    return;
  }
  if (event.target.closest("#concept-game")) {
    startCodingGame("concept");
    return;
  }
  if (event.target.closest("#loop-game")) {
    startCodingGame("loop");
    return;
  }
  if (event.target.closest("#match-game")) {
    startCodingGame("match");
    return;
  }
  const gameOption = event.target.closest(".game-option");
  if (gameOption) {
    const question = gameState.questions[gameState.index];
    const selected = gameOption.dataset.answer;
    document.querySelectorAll(".game-option").forEach((option) => {
      option.disabled = true;
      if (option.dataset.answer === question.answer) option.classList.add("correct");
    });
    if (selected === question.answer) {
      gameState.score += 1;
      $("#game-feedback").textContent = "Correct — nice work!";
    } else {
      gameOption.classList.add("wrong");
      $("#game-feedback").textContent = `Not quite. The answer is ${question.answer}.`;
    }
    $("#game-score").textContent = gameState.score;
    $("#game-feedback").classList.remove("hidden");
    $("#game-next").classList.remove("hidden");
    $("#game-next").textContent = gameState.index === gameState.questions.length - 1
      ? "See final score"
      : "Next question →";
    return;
  }
  const suggestion = event.target.closest(".suggestion-chip");
  if (suggestion) {
    $("#chat-input").value = suggestion.textContent;
    $("#chat-input").focus();
    return;
  }
  const sessionButton = event.target.closest("[data-conversation]");
  if (sessionButton) {
    await openSession(Number(sessionButton.dataset.conversation));
    return;
  }
  const courseButton = event.target.closest("[data-course]");
  if (courseButton && !courseButton.dataset.lesson) {
    setView("courses");
    const course = state.dashboard.courses.find((item) => item.slug === courseButton.dataset.course);
    if (course) showToast(`${course.name} — choose a bite-sized lesson to get started.`);
  }
  const lessonButton = event.target.closest("[data-lesson]");
  if (lessonButton) {
    await openLesson(lessonButton.dataset.course, lessonButton.dataset.lesson);
  }
});

async function openLesson(courseSlug, lessonSlug) {
  try {
    const data = await api(`/api/courses/${encodeURIComponent(courseSlug)}/lessons/${encodeURIComponent(lessonSlug)}`);
    state.activeLesson = { course: courseSlug, lesson: lessonSlug };
    $("#lesson-course").textContent = data.course_name;
    $("#lesson-title").textContent = data.lesson.title;
    $("#lesson-explanation").textContent = data.explanation;
    $("#lesson-code").textContent = data.code;
    $("#lesson-exercise").textContent = data.exercise;
    const completeButton = $("#lesson-complete");
    completeButton.disabled = data.completed;
    completeButton.innerHTML = data.completed ? "Lesson completed ✓" : "Mark lesson complete <span>✓</span>";
    $("#lesson-overlay").classList.remove("hidden");
    $("#lesson-close").focus();
  } catch (error) {
    showToast(error.message);
  }
}

function closeLesson() {
  $("#lesson-overlay").classList.add("hidden");
  state.activeLesson = null;
}

$("#lesson-close").addEventListener("click", closeLesson);
$("#lesson-overlay").addEventListener("click", (event) => {
  if (event.target === $("#lesson-overlay")) closeLesson();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && !$("#lesson-overlay").classList.contains("hidden")) closeLesson();
});
$("#lesson-complete").addEventListener("click", async () => {
  if (!state.activeLesson) return;
  const { course, lesson } = state.activeLesson;
  const button = $("#lesson-complete");
  button.disabled = true;
  try {
    await api("/api/progress", {
      method: "POST",
      body: JSON.stringify({ course_slug: course, lesson_slug: lesson }),
    });
    await refreshDashboard();
    button.textContent = "Lesson completed ✓";
    showToast("Nice work — lesson marked complete!");
  } catch (error) {
    button.disabled = false;
    showToast(error.message);
  }
});

$("#new-session").addEventListener("click", async () => {
  try {
    await createSession();
    setView("tutor");
    $("#chat-input").focus();
  } catch (error) {
    showToast(error.message);
  }
});
$("#new-chat-top").addEventListener("click", async () => {
  try {
    await createSession();
    $("#chat-input").focus();
  } catch (error) {
    showToast(error.message);
  }
});
$("#mobile-menu").addEventListener("click", () => $("#sidebar").classList.toggle("open"));
$("#logout-button").addEventListener("click", async () => {
  try {
    const result = await api("/api/logout", { method: "POST", body: JSON.stringify({}) });
    state.user = null;
    state.conversationId = null;
    state.csrf = result.csrf_token;
    showAuth();
  } catch (error) {
    showToast(error.message);
  }
});

$("#chat-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const input = $("#chat-input");
  const message = input.value.trim();
  if (!message || !state.conversationId) return;
  input.value = "";
  input.style.height = "";
  addMessage("user", message);
  const button = $("#send-button");
  button.disabled = true;
  const typing = document.createElement("div");
  typing.className = "chat-message assistant";
  typing.id = "typing-indicator";
  typing.innerHTML = '<div class="message-avatar">✳</div><div class="message-body"><span class="typing-dots"><span></span><span></span><span></span></span></div>';
  $("#chat-messages").append(typing);
  $("#chat-messages").scrollTop = $("#chat-messages").scrollHeight;
  try {
    const result = await api("/api/chat", {
      method: "POST",
      body: JSON.stringify({ conversation_id: state.conversationId, message }),
    });
    typing.remove();
    addMessage("assistant", result.reply);
    await refreshDashboard();
  } catch (error) {
    typing.remove();
    addMessage("assistant", `I couldn't send that just now: ${error.message}`);
  } finally {
    button.disabled = false;
    input.focus();
  }
});

$("#chat-input").addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    $("#chat-form").requestSubmit();
  }
});

async function start() {
  try {
    const result = await api("/api/me");
    state.csrf = result.csrf_token;
    state.aiEnabled = result.ai_enabled;
    if (result.user) await loadApp(result.user, result.csrf_token, result.ai_enabled);
  } catch (error) {
    showToast(error.message);
  }
}

$("#language-select").addEventListener("change", (event) => applyLanguage(event.target.value));
$("#game-next").addEventListener("click", () => {
  if (gameState.index < gameState.questions.length - 1) {
    gameState.index += 1;
    showGameQuestion();
  } else {
    $("#game-question").textContent = `Final score: ${gameState.score} / ${gameState.questions.length}`;
    $("#game-options").innerHTML = "";
    $("#game-feedback").textContent = gameState.score === gameState.questions.length
      ? "Perfect run — you're getting stronger!"
      : "Good practice — try another round to improve.";
    $("#game-feedback").classList.remove("hidden");
    $("#game-next").classList.add("hidden");
  }
});
applyLanguage(state.language);
start();
