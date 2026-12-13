/*
 * Nexora: progress, XP, badges, activities and knowledge checks.
 * Progress is saved in this browser only (localStorage). No sign-in, no server.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "nexora-progress-v2";
  var QUIZ_XP = 25; // passing a lesson's quiz
  var ACTIVITY_XP = 0; // lessons no longer have a separate activity
  var PASS_RATIO = 0.7; // share of questions needed to pass (3 out of 4)

  var WORLDS = [
    {
      id: 1,
      name: "AI Foundations",
      badge: "AI Foundations",
      lessons: [
        ["1-1", "What Exactly Is Artificial Intelligence?"],
        ["1-2", "How Does AI Learn?"],
        ["1-3", "Types of Artificial Intelligence"],
        ["1-4", "AI in the Real World"],
      ],
    },
    {
      id: 2,
      name: "The AI Toolbox",
      badge: "The AI Toolbox",
      lessons: [
        ["2-1", "Exploring AI Tools"],
        ["2-2", "The Art of Prompt Engineering"],
        ["2-3", "Using AI for School"],
        ["2-4", "Can You Trust AI?"],
      ],
    },
    {
      id: 3,
      name: "The Ethics Dimension",
      badge: "The Ethics Dimension",
      lessons: [
        ["3-1", "AI and Academic Integrity"],
        ["3-2", "Understanding AI Bias"],
        ["3-3", "Privacy and AI Safety"],
        ["3-4", "The Future of Artificial Intelligence"],
      ],
    },
  ];

  var RANKS = [
    [0, "Rookie"],
    [50, "Explorer"],
    [125, "Navigator"],
    [200, "Specialist"],
    [300, "AI Champion"],
  ];

  var MAX_XP = 12 * (QUIZ_XP + ACTIVITY_XP);

  /* ---------- storage ---------- */

  var memoryFallback = { lessons: {} };

  function load() {
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      var data = raw ? JSON.parse(raw) : null;
      if (data && typeof data === "object" && data.lessons) return data;
    } catch (e) {
      /* storage blocked: fall back to memory for this visit */
    }
    return memoryFallback;
  }

  function save(data) {
    memoryFallback = data;
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    } catch (e) {
      /* ignore */
    }
  }

  function lessonState(data, id) {
    if (!data.lessons[id]) data.lessons[id] = { best: 0, passed: false, activity: false };
    return data.lessons[id];
  }

  /* ---------- derived values ---------- */

  function lessonXp(state) {
    if (!state) return 0;
    return (state.passed ? QUIZ_XP : 0) + (state.activity ? ACTIVITY_XP : 0);
  }

  function totalXp(data) {
    var xp = 0;
    Object.keys(data.lessons).forEach(function (id) {
      xp += lessonXp(data.lessons[id]);
    });
    return xp;
  }

  function worldPassedCount(data, world) {
    return world.lessons.filter(function (l) {
      var s = data.lessons[l[0]];
      return s && s.passed;
    }).length;
  }

  function worldStarted(data, world) {
    return world.lessons.some(function (l) {
      var s = data.lessons[l[0]];
      return s && (s.passed || s.activity || s.best > 0);
    });
  }

  function worldComplete(data, world) {
    return worldPassedCount(data, world) === world.lessons.length;
  }

  function rankFor(xp) {
    var name = RANKS[0][1];
    RANKS.forEach(function (r) {
      if (xp >= r[0]) name = r[1];
    });
    return name;
  }

  function findLesson(id) {
    for (var i = 0; i < WORLDS.length; i++) {
      for (var j = 0; j < WORLDS[i].lessons.length; j++) {
        if (WORLDS[i].lessons[j][0] === id) return { world: WORLDS[i], index: j };
      }
    }
    return null;
  }

  /* ---------- toasts ---------- */

  var toastHost;
  function toast(message, kind) {
    if (!toastHost) {
      toastHost = document.createElement("div");
      toastHost.className = "nx-toasts";
      toastHost.setAttribute("role", "status");
      toastHost.setAttribute("aria-live", "polite");
      document.body.appendChild(toastHost);
    }
    var t = document.createElement("div");
    t.className = "nx-toast" + (kind ? " nx-toast-" + kind : "");
    t.textContent = message;
    toastHost.appendChild(t);
    setTimeout(function () {
      t.classList.add("nx-toast-out");
      setTimeout(function () {
        t.remove();
      }, 400);
    }, 3600);
  }

  /* Award changes and announce XP / badges gained. */
  function commit(data, before) {
    save(data);
    var gained = totalXp(data) - before.xp;
    if (gained > 0) toast("+" + gained + " XP", "xp");
    WORLDS.forEach(function (w) {
      if (worldComplete(data, w) && before.complete.indexOf(w.id) === -1) {
        toast("You earned the " + w.badge + " badge", "badge");
      }
    });
    var newRank = rankFor(totalXp(data));
    if (newRank !== before.rank) toast("Rank up: you're now " + (/^[AEIOU]/.test(newRank) ? "an " : "a ") + newRank, "rank");
    render();
  }

  function snapshot(data) {
    return {
      xp: totalXp(data),
      rank: rankFor(totalXp(data)),
      complete: WORLDS.filter(function (w) {
        return worldComplete(data, w);
      }).map(function (w) {
        return w.id;
      }),
    };
  }

  /* ---------- rendering (runs on every page) ---------- */

  function setText(selector, text) {
    document.querySelectorAll(selector).forEach(function (el) {
      el.textContent = text;
    });
  }

  function render() {
    var data = load();
    var xp = totalXp(data);
    var done = WORLDS.filter(function (w) {
      return worldComplete(data, w);
    }).length;
    var lessonsPassed = 0;
    WORLDS.forEach(function (w) {
      lessonsPassed += worldPassedCount(data, w);
    });

    setText("[data-xp-total]", String(xp));
    setText("[data-xp-max]", String(MAX_XP));
    setText("[data-rank]", rankFor(xp));
    setText("[data-worlds-completed]", done + " / " + WORLDS.length);
    setText("[data-lessons-passed]", lessonsPassed + " / 12");

    document.querySelectorAll("[data-progress-bar]").forEach(function (bar) {
      var mode = bar.getAttribute("data-progress-bar");
      var pct = mode === "lessons" ? (lessonsPassed / 12) * 100 : (done / WORLDS.length) * 100;
      var fill = bar.querySelector("div");
      if (fill) fill.style.width = pct + "%";
      bar.setAttribute("aria-valuenow", String(mode === "lessons" ? lessonsPassed : done));
    });

    WORLDS.forEach(function (w) {
      var passed = worldPassedCount(data, w);
      var complete = passed === w.lessons.length;
      var started = worldStarted(data, w);

      document.querySelectorAll('[data-world-status="' + w.id + '"]').forEach(function (el) {
        el.textContent = complete
          ? "● COMPLETE"
          : started
          ? "IN PROGRESS • " + passed + " / 4"
          : "○ NOT STARTED";
        el.classList.toggle("is-complete", complete);
      });

      document.querySelectorAll('[data-world-bar="' + w.id + '"] > div').forEach(function (fill) {
        fill.style.width = (passed / w.lessons.length) * 100 + "%";
      });

      document.querySelectorAll('[data-badge="' + w.id + '"]').forEach(function (el) {
        el.classList.toggle("is-earned", complete);
        var icon = el.querySelector("[data-badge-icon]");
        if (icon) icon.textContent = complete ? "★" : "☆";
        var label = el.querySelector("[data-badge-label]");
        if (label) label.textContent = complete ? "EARNED" : "LOCKED • " + passed + " / 4";
      });

      w.lessons.forEach(function (l) {
        var s = data.lessons[l[0]];
        document.querySelectorAll('[data-lesson-status="' + l[0] + '"]').forEach(function (el) {
          if (s && s.passed) {
            el.textContent = "✓ Passed (" + s.best + "/" + (s.total || 4) + ")";
            el.className = "nx-status is-passed";
          } else if (s && (s.best > 0 || s.activity)) {
            el.textContent = s.best > 0 ? "Best so far: " + s.best + "/" + (s.total || 4) : "In progress";
            el.className = "nx-status is-started";
          } else {
            el.textContent = "Not started";
            el.className = "nx-status";
          }
        });
      });
    });
  }

  /* ---------- lesson page: activity ---------- */

  function initActivity(root, lessonId) {
    var form = root.querySelector("[data-activity]");
    if (!form) return;
    var feedback = form.querySelector("[data-activity-feedback]");
    var data = load();
    if (lessonState(data, lessonId).activity) {
      feedback.textContent = "Done. You got them all right.";
      feedback.className = "nx-feedback is-good";
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var items = form.querySelectorAll("[data-answer]");
      var correct = 0;
      var unanswered = 0;
      items.forEach(function (item) {
        var select = item.querySelector("select");
        var note = item.querySelector("[data-item-note]");
        item.classList.remove("is-right", "is-wrong");
        if (!select.value) {
          unanswered++;
          if (note) note.textContent = "";
          return;
        }
        var ok = select.value === item.getAttribute("data-answer");
        if (ok) correct++;
        item.classList.add(ok ? "is-right" : "is-wrong");
        if (note) note.textContent = ok ? "✓ " + item.getAttribute("data-why") : "✗ Not this one. Have another look.";
      });
      if (unanswered) {
        feedback.textContent = "You still have " + unanswered + " left to sort.";
        feedback.className = "nx-feedback is-warn";
        return;
      }
      if (correct === items.length) {
        var d = load();
        var before = snapshot(d);
        lessonState(d, lessonId).activity = true;
        feedback.textContent = "All " + correct + " right. That's the activity done.";
        feedback.className = "nx-feedback is-good";
        commit(d, before);
      } else {
        feedback.textContent = correct + " out of " + items.length + " right so far. Change the ones marked in red and check again.";
        feedback.className = "nx-feedback is-warn";
      }
    });
  }

  /* ---------- lesson page: knowledge check ---------- */

  function initQuiz(root, lessonId) {
    var form = root.querySelector("[data-quiz]");
    if (!form) return;
    var result = form.querySelector("[data-quiz-result]");
    var retry = form.querySelector("[data-quiz-retry]");
    var data = load();
    var state = data.lessons[lessonId];
    if (state && state.passed) {
      result.textContent = "You've already passed this one (best score " + state.best + "/" + (state.total || 4) + "). You can take it again if you want.";
      result.className = "nx-feedback is-good";
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var questions = form.querySelectorAll("[data-question]");
      var score = 0;
      var missing = 0;
      questions.forEach(function (q) {
        if (!q.querySelector("input:checked")) missing++;
      });
      if (missing) {
        result.textContent = "You haven't answered " + missing + (missing === 1 ? " question" : " questions") + " yet.";
        result.className = "nx-feedback is-warn";
        return;
      }
      questions.forEach(function (q) {
        var chosen = q.querySelector("input:checked");
        var ok = chosen.value === q.getAttribute("data-answer");
        if (ok) score++;
        q.classList.remove("is-right", "is-wrong");
        q.classList.add(ok ? "is-right" : "is-wrong");
        var explain = q.querySelector("[data-explain]");
        if (explain) {
          explain.hidden = false;
          explain.firstChild.textContent = ok ? "✓ Right. " : "✗ Not quite. ";
        }
        q.querySelectorAll("input").forEach(function (input) {
          input.disabled = true;
        });
      });

      var d = load();
      var before = snapshot(d);
      var s = lessonState(d, lessonId);
      s.best = Math.max(s.best, score);
      var total = questions.length;
      var needed = Math.ceil(total * PASS_RATIO);
      s.total = total;
      var passed = score >= needed;
      if (passed) s.passed = true;
      result.textContent = passed
        ? "You got " + score + " out of " + total + ". You passed."
        : "You got " + score + " out of " + total + ", and you need " + needed + " to pass. Check the answers under the questions you missed, then try again.";
      result.className = "nx-feedback " + (passed ? "is-good" : "is-warn");
      form.querySelector("[type=submit]").hidden = true;
      retry.hidden = false;
      commit(d, before);
      result.scrollIntoView({ behavior: "smooth", block: "center" });
    });

    retry.addEventListener("click", function () {
      form.reset();
      form.querySelectorAll("[data-question]").forEach(function (q) {
        q.classList.remove("is-right", "is-wrong");
        var explain = q.querySelector("[data-explain]");
        if (explain) explain.hidden = true;
        q.querySelectorAll("input").forEach(function (input) {
          input.disabled = false;
        });
      });
      form.querySelector("[type=submit]").hidden = false;
      retry.hidden = true;
      result.textContent = "";
      result.className = "nx-feedback";
      form.querySelector("[data-question]").scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  /* ---------- reset ---------- */

  function initReset() {
    document.querySelectorAll("[data-reset-progress]").forEach(function (button) {
      button.addEventListener("click", function () {
        if (!window.confirm("This deletes all your XP, badges and quiz scores in this browser. Are you sure?")) return;
        save({ lessons: {} });
        render();
        toast("Your progress has been reset", "rank");
      });
    });
  }

  /* ---------- boot ---------- */

  function boot() {
    var lessonRoot = document.querySelector("[data-lesson]");
    if (lessonRoot) {
      var id = lessonRoot.getAttribute("data-lesson");
      if (findLesson(id)) {
        initActivity(lessonRoot, id);
        initQuiz(lessonRoot, id);
      }
    }
    initReset();
    render();
    window.addEventListener("storage", function (e) {
      if (e.key === STORAGE_KEY) render();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
