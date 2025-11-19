<<<<<<< HEAD
const API_BASE = ""; 

const moodToValue = {
  amazing: 10,
  great: 9,
  happy: 8,
  decent: 7,
  okay: 6,
  neutral: 5,
  off: 4,
  drained: 3,
  miserable: 2,
  spiraling: 1
};

const auraCircle = document.getElementById("auraCircle");
const auraText = document.getElementById("auraText");
const auraStatsText = document.getElementById("auraStatsText");
const welcomeText = document.getElementById("welcomeText");

const moodButtons = document.querySelectorAll(".mood-btn");
const noteInput = document.getElementById("noteInput");
const saveBtn = document.getElementById("saveBtn");

function getAuraStyle(moodKey) {
  const n = moodToValue[moodKey];

  if (!n) {
    return {
      text: `Mood: ${moodKey}`,
      gradient: "radial-gradient(circle at 30% 30%, #cccccc, #888, #444)",
      shadow: "0 0 18px rgba(136, 136, 136, 0.7)"
    };
  }

  if (n >= 9) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #f3e5f5, #ce93d8, #6a1b9a)",
      shadow: "0 0 24px rgba(206, 147, 216, 0.8)"
    };
  } else if (n >= 7) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #e0f4ff, #4dbbff, #1b3b73)",
      shadow: "0 0 22px rgba(77, 187, 255, 0.7)"
    };
  } else if (n >= 5) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #fff4d0, #ffca28, #f57f17)",
      shadow: "0 0 22px rgba(255, 202, 40, 0.7)"
    };
  } else if (n >= 3) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #f8d7da, #f06292, #880e4f)",
      shadow: "0 0 22px rgba(240, 98, 146, 0.7)"
    };
  } else {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle, #838383, #555, #222)",
      shadow: "0 0 22px rgba(120, 120, 120, 0.7)"
    };
  }
}

function highlightMoodButton(moodLabel) {
  moodButtons.forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.mood === moodLabel);
  });
}

function applyAuraFromEntry(entry) {
  if (!entry) {
    auraText.textContent = "No entries yet.";
    auraCircle.style.background = "#232849";
    auraCircle.style.boxShadow = "none";
    return;
  }

  const moodKey = entry.mood;
  const style = getAuraStyle(moodKey);

  auraCircle.style.background = style.gradient;
  auraCircle.style.boxShadow = style.shadow;

  if (entry.note && entry.note.trim() !== "") {
    auraText.textContent = `${style.text} • “${entry.note}”`;
  } else {
    auraText.textContent = style.text;
  }

  highlightMoodButton(moodKey);
}

async function loadUser() {
  try {
    const res = await fetch(`${API_BASE}/user`);
    const data = await res.json();
    if (data.name) {
      welcomeText.textContent = `Welcome back, ${data.name}.`;
    } else {
      welcomeText.textContent = "Welcome to your mood tracker.";
    }
  } catch (err) {
    console.error("Error loading user:", err);
    welcomeText.textContent = "Welcome to your mood tracker.";
  }
}

async function loadHistoryAndStats() {
  try {
    const [histRes, statsRes] = await Promise.all([
      fetch(`${API_BASE}/moods`),
      fetch(`${API_BASE}/stats`)
    ]);

    const history = await histRes.json();
    const stats = await statsRes.json();

    const latest = history.length > 0 ? history[history.length - 1] : null;
    applyAuraFromEntry(latest);

    if (stats && stats.count > 0 && stats.avg_mood !== null) {
      const avg = Number(stats.avg_mood).toFixed(1);
      let text = `Entries: ${stats.count} • Avg: ${avg}/10`;
      if (stats.best !== null && stats.worst !== null) {
        text += ` • Best: ${stats.best}/10 • Toughest: ${stats.worst}/10`;
      }
      auraStatsText.textContent = text;
    } else {
      auraStatsText.textContent = "";
    }
  } catch (err) {
    console.error("Error loading history/stats:", err);
    auraText.textContent = "Error loading aura.";
    auraStatsText.textContent = "";
  }
}

async function saveMood() {
  const activeBtn = Array.from(moodButtons).find((btn) =>
    btn.classList.contains("active")
  );
  const moodLabel = activeBtn ? activeBtn.dataset.mood : null;

  if (!moodLabel) {
    alert("Pick a mood first.");
    return;
  }

  const note = noteInput.value.trim();

  try {
    const res = await fetch(`${API_BASE}/moods`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mood: moodLabel, note })
    });

    if (!res.ok) throw new Error("Failed to save mood");

    const entry = await res.json();
    applyAuraFromEntry(entry);
    noteInput.value = "";
    await loadHistoryAndStats();
  } catch (err) {
    console.error("Error saving mood:", err);
    alert("Could not save mood. Check console for details.");
  }
}

moodButtons.forEach((btn) => {
  btn.addEventListener("click", () => {
    moodButtons.forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
  });
});

saveBtn.addEventListener("click", saveMood);

loadUser();
loadHistoryAndStats();
=======
const API_BASE = ""; 

const moodToValue = {
  amazing: 10,
  great: 9,
  happy: 8,
  decent: 7,
  okay: 6,
  neutral: 5,
  off: 4,
  drained: 3,
  miserable: 2,
  spiraling: 1
};

const auraCircle = document.getElementById("auraCircle");
const auraText = document.getElementById("auraText");
const auraStatsText = document.getElementById("auraStatsText");
const welcomeText = document.getElementById("welcomeText");

const moodButtons = document.querySelectorAll(".mood-btn");
const noteInput = document.getElementById("noteInput");
const saveBtn = document.getElementById("saveBtn");

function getAuraStyle(moodKey) {
  const n = moodToValue[moodKey];

  if (!n) {
    return {
      text: `Mood: ${moodKey}`,
      gradient: "radial-gradient(circle at 30% 30%, #cccccc, #888, #444)",
      shadow: "0 0 18px rgba(136, 136, 136, 0.7)"
    };
  }

  if (n >= 9) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #f3e5f5, #ce93d8, #6a1b9a)",
      shadow: "0 0 24px rgba(206, 147, 216, 0.8)"
    };
  } else if (n >= 7) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #e0f4ff, #4dbbff, #1b3b73)",
      shadow: "0 0 22px rgba(77, 187, 255, 0.7)"
    };
  } else if (n >= 5) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #fff4d0, #ffca28, #f57f17)",
      shadow: "0 0 22px rgba(255, 202, 40, 0.7)"
    };
  } else if (n >= 3) {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle at 30% 30%, #f8d7da, #f06292, #880e4f)",
      shadow: "0 0 22px rgba(240, 98, 146, 0.7)"
    };
  } else {
    return {
      text: `${moodKey} • (${n}/10)`,
      gradient: "radial-gradient(circle, #838383, #555, #222)",
      shadow: "0 0 22px rgba(120, 120, 120, 0.7)"
    };
  }
}

function highlightMoodButton(moodLabel) {
  moodButtons.forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.mood === moodLabel);
  });
}

function applyAuraFromEntry(entry) {
  if (!entry) {
    auraText.textContent = "No entries yet.";
    auraCircle.style.background = "#232849";
    auraCircle.style.boxShadow = "none";
    return;
  }

  const moodKey = entry.mood;
  const style = getAuraStyle(moodKey);

  auraCircle.style.background = style.gradient;
  auraCircle.style.boxShadow = style.shadow;

  if (entry.note && entry.note.trim() !== "") {
    auraText.textContent = `${style.text} • “${entry.note}”`;
  } else {
    auraText.textContent = style.text;
  }

  highlightMoodButton(moodKey);
}

async function loadUser() {
  try {
    const res = await fetch(`${API_BASE}/user`);
    const data = await res.json();
    if (data.name) {
      welcomeText.textContent = `Welcome back, ${data.name}.`;
    } else {
      welcomeText.textContent = "Welcome to your mood tracker.";
    }
  } catch (err) {
    console.error("Error loading user:", err);
    welcomeText.textContent = "Welcome to your mood tracker.";
  }
}

async function loadHistoryAndStats() {
  try {
    const [histRes, statsRes] = await Promise.all([
      fetch(`${API_BASE}/moods`),
      fetch(`${API_BASE}/stats`)
    ]);

    const history = await histRes.json();
    const stats = await statsRes.json();

    const latest = history.length > 0 ? history[history.length - 1] : null;
    applyAuraFromEntry(latest);

    if (stats && stats.count > 0 && stats.avg_mood !== null) {
      const avg = Number(stats.avg_mood).toFixed(1);
      let text = `Entries: ${stats.count} • Avg: ${avg}/10`;
      if (stats.best !== null && stats.worst !== null) {
        text += ` • Best: ${stats.best}/10 • Toughest: ${stats.worst}/10`;
      }
      auraStatsText.textContent = text;
    } else {
      auraStatsText.textContent = "";
    }
  } catch (err) {
    console.error("Error loading history/stats:", err);
    auraText.textContent = "Error loading aura.";
    auraStatsText.textContent = "";
  }
}

async function saveMood() {
  const activeBtn = Array.from(moodButtons).find((btn) =>
    btn.classList.contains("active")
  );
  const moodLabel = activeBtn ? activeBtn.dataset.mood : null;

  if (!moodLabel) {
    alert("Pick a mood first.");
    return;
  }

  const note = noteInput.value.trim();

  try {
    const res = await fetch(`${API_BASE}/moods`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mood: moodLabel, note })
    });

    if (!res.ok) throw new Error("Failed to save mood");

    const entry = await res.json();
    applyAuraFromEntry(entry);
    noteInput.value = "";
    await loadHistoryAndStats();
  } catch (err) {
    console.error("Error saving mood:", err);
    alert("Could not save mood. Check console for details.");
  }
}

moodButtons.forEach((btn) => {
  btn.addEventListener("click", () => {
    moodButtons.forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
  });
});

saveBtn.addEventListener("click", saveMood);

loadUser();
loadHistoryAndStats();
>>>>>>> 23e3cc1 (inital commit from vscode)
