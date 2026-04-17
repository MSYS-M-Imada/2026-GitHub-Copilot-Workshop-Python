document.addEventListener("DOMContentLoaded", () => {
    const timer = new PomodoroTimer();
    const CIRCUMFERENCE = 2 * Math.PI * 85; // SVG circle r=85

    // DOM elements
    const phaseLabel = document.getElementById("phase-label");
    const timerDisplay = document.getElementById("timer-display");
    const ringFg = document.getElementById("ring-fg");
    const btnStart = document.getElementById("btn-start");
    const btnReset = document.getElementById("btn-reset");
    const statCount = document.getElementById("stat-count");
    const statTime = document.getElementById("stat-time");

    let intervalId = null;

    function formatTime(totalSeconds) {
        const m = Math.floor(totalSeconds / 60);
        const s = totalSeconds % 60;
        return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    }

    function formatMinutes(totalMinutes) {
        if (totalMinutes < 60) {
            return `${totalMinutes}分`;
        }
        const h = Math.floor(totalMinutes / 60);
        const m = totalMinutes % 60;
        return m > 0 ? `${h}時間${m}分` : `${h}時間`;
    }

    function getTotalSeconds() {
        const state = timer.getState();
        return state.phase === "work" ? timer.workSeconds : timer.breakSeconds;
    }

    function updateDisplay() {
        const state = timer.getState();

        // Timer text
        timerDisplay.textContent = formatTime(state.remainingSeconds);

        // Phase label
        phaseLabel.textContent = state.phase === "work" ? "作業中" : "休憩中";

        // Progress ring
        const total = getTotalSeconds();
        const elapsed = total - state.remainingSeconds;
        const offset = (elapsed / total) * CIRCUMFERENCE;
        ringFg.style.strokeDashoffset = -offset;

        // Button label
        btnStart.textContent = state.isRunning ? "一時停止" : "開始";
    }

    function updateStats(data) {
        statCount.textContent = data.count;
        statTime.textContent = formatMinutes(data.total_minutes);
    }

    async function fetchStats() {
        try {
            const res = await fetch("/api/stats");
            const data = await res.json();
            updateStats(data);
        } catch (e) {
            // silently ignore network errors
        }
    }

    async function recordSession(durationMinutes) {
        try {
            const res = await fetch("/api/stats", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ duration_minutes: durationMinutes }),
            });
            const data = await res.json();
            updateStats(data);
        } catch (e) {
            // silently ignore network errors
        }
    }

    function startInterval() {
        if (intervalId) return;
        intervalId = setInterval(() => {
            const state = timer.tick();
            updateDisplay();

            if (state.completed) {
                clearInterval(intervalId);
                intervalId = null;

                // Record only work sessions
                if (state.phase === "break") {
                    recordSession(timer.workSeconds / 60);
                }
            }
        }, 1000);
    }

    function stopInterval() {
        if (intervalId) {
            clearInterval(intervalId);
            intervalId = null;
        }
    }

    // Button events
    btnStart.addEventListener("click", () => {
        if (timer.getState().isRunning) {
            timer.pause();
            stopInterval();
        } else {
            timer.start();
            startInterval();
        }
        updateDisplay();
    });

    btnReset.addEventListener("click", () => {
        timer.reset();
        stopInterval();
        updateDisplay();
    });

    // Initial render
    updateDisplay();
    fetchStats();
});