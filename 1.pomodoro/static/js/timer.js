class PomodoroTimer {
    constructor(workMinutes = 25, breakMinutes = 5) {
        this.workSeconds = workMinutes * 60;
        this.breakSeconds = breakMinutes * 60;
        this.remainingSeconds = this.workSeconds;
        this.phase = "work";
        this.isRunning = false;
    }

    start() {
        this.isRunning = true;
    }

    pause() {
        this.isRunning = false;
    }

    tick() {
        if (!this.isRunning) {
            return this.getState();
        }

        this.remainingSeconds--;

        if (this.remainingSeconds <= 0) {
            this.isRunning = false;
            if (this.phase === "work") {
                this.phase = "break";
                this.remainingSeconds = this.breakSeconds;
            } else {
                this.phase = "work";
                this.remainingSeconds = this.workSeconds;
            }
            return { ...this.getState(), completed: true };
        }

        return this.getState();
    }

    reset() {
        this.phase = "work";
        this.remainingSeconds = this.workSeconds;
        this.isRunning = false;
    }

    getState() {
        return {
            phase: this.phase,
            remainingSeconds: this.remainingSeconds,
            isRunning: this.isRunning,
        };
    }
}

if (typeof module !== "undefined" && module.exports) {
    module.exports = PomodoroTimer;
}