// Sign-in strip + global board for the fault challenge. Signed-out visitors keep everything local.
import { auth, db, GoogleAuthProvider, signInWithCredential, signInWithRedirect, getRedirectResult, signOut, onAuthStateChanged, doc, getDoc, setDoc, collection, query, orderBy, limit, getDocs, serverTimestamp } from "./fb.js?v=3";

let user = null;
const $ = (id) => document.getElementById(id);

function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }

function paintAuth() {
  const box = $("authbox");
  if (!box) return;
  if (user) {
    box.innerHTML = '<span class="who">مسجل بجوجل: <b>' + esc(user.displayName || user.email) + '</b></span>' +
      '<button class="tbtn" id="soBtn">تسجيل خروج</button>';
    $("soBtn").onclick = () => signOut(auth);
  } else {
    box.innerHTML = '<span class="who">التقدم والترتيب العالمي بيحتاجوا تسجيل. كل حاجة تانية شغالة من غير حساب.</span>' +
      '<span id="gbtn"></span><span class="err" id="gerr"></span>';
    mountGoogle();
  }
}

async function paintBoard() {
  const tb = $("gboard");
  if (!tb) return;
  if (!user) { tb.innerHTML = '<tr><td colspan="3" class="muted">سجّل بجوجل عشان تشوف الترتيب العالمي.</td></tr>'; return; }
  tb.innerHTML = '<tr><td colspan="3" class="muted">بيحمّل…</td></tr>';
  try {
    const q = query(collection(db, "scores"), orderBy("score", "desc"), limit(20));
    const snap = await getDocs(q);
    const rows = [];
    snap.forEach((d) => rows.push(d.data()));
    tb.innerHTML = rows.length ? rows.map((r, i) =>
      '<tr><td>' + (i + 1) + '</td><td>' + esc(r.name || "لاعب") + '</td><td>' + esc(r.score) + '</td></tr>').join("")
      : '<tr><td colspan="3" class="muted">لسه محدش سجل نتيجة. كن أول واحد.</td></tr>';
  } catch (e) {
    tb.innerHTML = '<tr><td colspan="3" class="muted">الترتيب مش متاح دلوقتي (' + esc(e.code || "خطأ") + ').</td></tr>';
  }
}

window.__engOnScore = async function (score, level) {
  if (!user) return;
  try {
    await setDoc(doc(db, "scores", user.uid), {
      uid: user.uid, name: (user.displayName || "لاعب").slice(0, 40), score: score, level: level, at: serverTimestamp()
    });
    const pref = doc(db, "progress", user.uid);
    const cur = await getDoc(pref);
    const best = (cur.exists() && cur.data().best) || {};
    best[level] = Math.max(best[level] || 0, score);
    await setDoc(pref, { best: best, updatedAt: serverTimestamp() }, { merge: true });
    paintBoard();
  } catch (e) {
    console.warn("score save failed", e.code || e.message);
  }
};

const CLIENT_ID = "38873129497-k26i1s9u2fd8e2p0ar0kkfluke2se1pr.apps.googleusercontent.com";
function loadGis() {
  return new Promise((res, rej) => {
    if (window.google && window.google.accounts && window.google.accounts.id) return res();
    const s = document.createElement("script");
    s.src = "https://accounts.google.com/gsi/client?hl=ar";
    s.async = true; s.defer = true; s.onload = res; s.onerror = () => rej(new Error("gsi load failed"));
    document.head.appendChild(s);
  });
}
async function mountGoogle() {
  const host = $("gbtn");
  if (!host) return;
  try {
    await loadGis();
    window.google.accounts.id.initialize({
      client_id: CLIENT_ID,
      locale: "ar",
      callback: async (resp) => {
        try { await signInWithCredential(auth, GoogleAuthProvider.credential(resp.credential)); }
        catch (e) { $("gerr").textContent = "التسجيل مكملش: " + (e.code || e.message); }
      }
    });
    window.google.accounts.id.renderButton(host, { theme: "filled_black", size: "large", text: "continue_with", shape: "pill", locale: "ar", width: 240 });
  } catch (e) { $("gerr").textContent = "زر جوجل مش راضي يحمّل. جرّب تحديث الصفحة."; }
}
getRedirectResult(auth).catch((e) => { console.warn("redirect result", e.code || e.message); });
onAuthStateChanged(auth, (u) => { user = u; paintAuth(); paintBoard(); });
paintAuth();
