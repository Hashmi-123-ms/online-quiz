// Progress bar, unanswered warning and countdown timer for the quiz page
(function () {
  const form = document.getElementById("quiz-form");
  if (!form) return;

  const questions = form.querySelectorAll(".question");
  const total = questions.length;
  const bar = document.getElementById("progress-bar");
  const text = document.getElementById("progress-text");
  const note = document.getElementById("unanswered-note");
  let submitting = false;

  function answeredCount() {
    return [...questions].filter(q => q.querySelector("input:checked")).length;
  }

  function updateProgress() {
    const done = answeredCount();
    bar.style.width = (done / total) * 100 + "%";
    text.textContent = `${done} / ${total} answered`;
    note.textContent = done < total ? `${total - done} unanswered` : "All questions answered ✓";
  }

  form.addEventListener("change", updateProgress);
  updateProgress();

  form.addEventListener("submit", e => {
    if (submitting) return;
    const left = total - answeredCount();
    if (left > 0 && !confirm(`You have ${left} unanswered question(s). Submit anyway?`)) {
      e.preventDefault();
      return;
    }
    submitting = true;
  });

  // Countdown timer — auto-submits when time runs out
  const timer = document.getElementById("timer");
  if (timer) {
    let seconds = parseInt(timer.dataset.seconds, 10) * 60;
    const value = document.getElementById("timer-value");
    const tick = () => {
      const m = String(Math.floor(seconds / 60)).padStart(2, "0");
      const s = String(seconds % 60).padStart(2, "0");
      value.textContent = `${m}:${s}`;
      if (seconds <= 60) timer.classList.add("warn");
      if (seconds <= 0) {
        clearInterval(interval);
        submitting = true;
        form.submit();
      }
      seconds--;
    };
    const interval = setInterval(tick, 1000);
    tick();
  }
})();
