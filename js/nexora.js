/*
 * Nexora: progress, XP, badges, activities and knowledge checks.
 * Progress is saved in this browser only (localStorage). No sign-in, no server.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "nexora-progress-v2";
  var QUIZ_XP = 20; // passing a lesson's quiz
  var ACTIVITY_XP = 5; // finishing a lesson's hands-on activity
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

  function finishActivity(lessonId, feedback, message) {
    var d = load();
    var before = snapshot(d);
    var already = lessonState(d, lessonId).activity;
    lessonState(d, lessonId).activity = true;
    feedback.textContent = message + (already ? "" : " +5 XP.");
    feedback.className = "nx-feedback is-good";
    if (!already) commit(d, before);
  }

  function initSortActivity(form, lessonId) {
    var feedback = form.querySelector("[data-activity-feedback]");
    var items = form.querySelectorAll("[data-answer]");
    if (lessonState(load(), lessonId).activity) {
      feedback.textContent = "You've finished this activity. You can still try it again.";
      feedback.className = "nx-feedback is-good";
    }
    function check() {
      var correct = 0;
      var answered = 0;
      items.forEach(function (item) {
        var select = item.querySelector("select");
        if (!select.value) return;
        answered++;
        if (select.value === item.getAttribute("data-answer")) correct++;
      });
      if (correct === items.length) {
        finishActivity(lessonId, feedback, "All " + correct + " right. Activity complete!");
      } else if (answered) {
        feedback.textContent = correct + " of " + items.length + " right so far.";
        feedback.className = "nx-feedback";
      }
    }
    items.forEach(function (item) {
      var select = item.querySelector("select");
      var note = item.querySelector("[data-item-note]");
      select.addEventListener("change", function () {
        item.classList.remove("is-right", "is-wrong");
        if (!select.value) {
          note.textContent = "";
        } else if (select.value === item.getAttribute("data-answer")) {
          item.classList.add("is-right");
          note.textContent = "✓ Right. " + item.getAttribute("data-why");
        } else {
          item.classList.add("is-wrong");
          note.textContent = "✗ Not quite. Hint: " + item.getAttribute("data-hint");
        }
        check();
      });
    });
    form.addEventListener("submit", function (e) { e.preventDefault(); });
  }

  var PROMPT_CHECKS = {
    task: /\b(explain|describe|compare|list|summari[sz]e|outline|give|write|create|show|tell me how|tell me why|define|teach)\b/i,
    audience: /\b(grade|grader|year[- ]olds?|students?|kids?|children|beginners?|class|teenagers?|teens?|audience|middle school|high school|someone who)\b/i,
    format: /(\b\d+\b|\b(one|two|three|four|five|six|seven|eight|nine|ten)\b)\s*(short\s+)?(words?|sentences?|paragraphs?|bullets?|bullet points?|points?|steps?|lines?|facts?|examples?)|\b(bullet|list|table|outline|short|brief|paragraph)\b/i,
    extra: /\b(example|analogy|compare|comparison|tone|simple|friendly|fun|everyday|real[- ]world|avoid|include|focus|without)\b/i
  };

  function initPromptActivity(form, lessonId) {
    var input = form.querySelector("[data-prompt-input]");
    var feedback = form.querySelector("[data-activity-feedback]");
    if (lessonState(load(), lessonId).activity) {
      feedback.textContent = "You've finished this activity. Try writing another prompt if you like.";
      feedback.className = "nx-feedback is-good";
    }
    function score() {
      var text = input.value;
      var hits = 0;
      form.querySelectorAll("[data-check]").forEach(function (li) {
        var ok = PROMPT_CHECKS[li.getAttribute("data-check")].test(text);
        if (ok) hits++;
        li.classList.toggle("is-done", ok);
        li.firstElementChild.textContent = ok ? "✓" : "○";
      });
      return hits;
    }
    input.addEventListener("input", score);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var words = input.value.trim().split(/\s+/).filter(Boolean).length;
      var hits = score();
      if (words < 8) {
        feedback.textContent = "That's only " + words + " words. A strong prompt usually needs at least a full sentence or two.";
        feedback.className = "nx-feedback is-warn";
      } else if (hits >= 3) {
        finishActivity(lessonId, feedback, "Nice. Your prompt hits " + hits + " of 4 parts. Compare it with the black hole example above.");
      } else {
        feedback.textContent = "Your prompt hits " + hits + " of 4 parts. Add the ones still marked ○ and check again.";
        feedback.className = "nx-feedback is-warn";
      }
    });
  }

  function initActivity(root, lessonId) {
    var form = root.querySelector("[data-activity]");
    if (!form) return;
    if (form.getAttribute("data-activity-type") === "prompt") initPromptActivity(form, lessonId);
    else initSortActivity(form, lessonId);
  }

  /* ---------- lesson page: quiz with instant feedback ---------- */

  function initQuiz(root, lessonId) {
    var form = root.querySelector("[data-quiz]");
    if (!form) return;
    var result = form.querySelector("[data-quiz-result]");
    var retry = form.querySelector("[data-quiz-retry]");
    var questions = form.querySelectorAll("[data-question]");
    var total = questions.length;
    var needed = Math.ceil(total * PASS_RATIO);
    var state = load().lessons[lessonId];
    if (state && state.passed) {
      result.textContent = "You've already passed this one (best score " + state.best + "/" + (state.total || total) + "). You can take it again if you want.";
      result.className = "nx-feedback is-good";
    }

    function finish() {
      var score = form.querySelectorAll("[data-question].is-right").length;
      var d = load();
      var before = snapshot(d);
      var s = lessonState(d, lessonId);
      s.best = Math.max(s.best, score);
      s.total = total;
      var passed = score >= needed;
      if (passed) s.passed = true;
      result.textContent = passed
        ? "You got " + score + " out of " + total + ". You passed!"
        : "You got " + score + " out of " + total + ", and you need " + needed + " to pass. Read the explanations above, then try again.";
      result.className = "nx-feedback " + (passed ? "is-good" : "is-warn");
      retry.hidden = false;
      commit(d, before);
    }

    questions.forEach(function (q) {
      q.addEventListener("change", function (event) {
        if (q.classList.contains("is-right") || q.classList.contains("is-wrong")) return;
        var chosen = event.target;
        var answer = q.getAttribute("data-answer");
        var ok = chosen.value === answer;
        q.classList.add(ok ? "is-right" : "is-wrong");
        q.querySelectorAll("input").forEach(function (input) {
          input.disabled = true;
          if (input.value === answer) input.parentElement.classList.add("is-answer");
        });
        chosen.parentElement.classList.add("is-chosen");
        var explain = q.querySelector("[data-explain]");
        explain.hidden = false;
        explain.firstChild.textContent = ok ? "✓ Correct. " : "✗ Not quite. ";
        var text = chosen.getAttribute("data-why");
        if (!ok) {
          var right = q.querySelector('input[value="' + answer + '"]');
          text += " The right answer is: " + right.nextElementSibling.textContent.replace(/^[A-D]\. /, "") + ". " + right.getAttribute("data-why");
        }
        explain.lastChild.textContent = text;
        var answered = form.querySelectorAll("[data-question].is-right, [data-question].is-wrong").length;
        if (answered === total) finish();
        else {
          result.textContent = answered + " of " + total + " answered.";
          result.className = "nx-feedback";
        }
      });
    });

    retry.addEventListener("click", function () {
      form.reset();
      questions.forEach(function (q) {
        q.classList.remove("is-right", "is-wrong");
        q.querySelector("[data-explain]").hidden = true;
        q.querySelectorAll("label").forEach(function (l) { l.classList.remove("is-answer", "is-chosen"); });
        q.querySelectorAll("input").forEach(function (input) { input.disabled = false; });
      });
      retry.hidden = true;
      result.textContent = "";
      result.className = "nx-feedback";
      questions[0].scrollIntoView({ behavior: "smooth", block: "start" });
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
