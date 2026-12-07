// Syncs the 50 lesson ticks to Firestore for a signed-in learner.
// Signed out: everything stays in localStorage, exactly as before.
// First sign-in merges what is already ticked on this device into the account.
import { auth, db, onAuthStateChanged, doc, getDoc, setDoc, serverTimestamp, GoogleAuthProvider, signInWithCredential } from "./fb.js?v=3";

const KEY = "engdx.path.v1";
const CLIENT_ID = "38873129497-k26i1s9u2fd8e2p0ar0kkfluke2se1pr.apps.googleusercontent.com";
const $ = (id) => document.getElementById(id);
const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } };
const save = (s) => { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} };
const count = (s) => Object.keys(s).filter((k) => s[k]).length;

let user = null;
let last = "";

function paintStrip() {
  const box = $("authbox");
  if (!box) return;
  if (user) {
    box.innerHTML = '<span class="who">تقدمك محفوظ على حسابك: <b>' + (user.displayName || user.email) + '</b> · ' + count(load()) + ' من 50 درس</span>' +
      '<span class="who" style="color:#7fd7c4">افتح المسار من أي جهاز وهتلاقي علاماتك زي ما هي.</span>';
  } else {
    box.innerHTML = '<span class="who">علاماتك محفوظة على الجهاز ده. سجّل بجوجل عشان تتفتح معاك على أي جهاز.</span><span id="gbtn"></span><span class="err" id="gerr"></span>';
    mountGoogle();
  }
}

function loadGis() {
  return new Promise((res, rej) => {
    if (window.google && window.google.accounts && window.google.accounts.id) return res();
    const s = document.createElement("script");
    s.src = "https://accounts.google.com/gsi/client?hl=ar";
    s.async = true; s.defer = true; s.onload = res; s.onerror = () => rej(new Error("gsi"));
    document.head.appendChild(s);
  });
}
async function mountGoogle() {
  const host = $("gbtn");
  if (!host || host.childElementCount) return;
  try {
    await loadGis();
    window.google.accounts.id.initialize({
      client_id: CLIENT_ID, locale: "ar",
      callback: async (resp) => {
        try { await signInWithCredential(auth, GoogleAuthProvider.credential(resp.credential)); }
        catch (e) { $("gerr").textContent = "التسجيل مكملش: " + (e.code || e.message); }
      }
    });
    window.google.accounts.id.renderButton(host, { theme: "filled_black", size: "large", text: "continue_with", shape: "pill", locale: "ar", width: 240 });
  } catch (e) { if ($("gerr")) $("gerr").textContent = "زر جوجل مش راضي يحمّل."; }
}

async function push() {
  if (!user) return;
  const s = load();
  const body = JSON.stringify(s);
  if (body === last) return;
  last = body;
  try {
    await setDoc(doc(db, "progress", user.uid), { path: s, pathCount: count(s), updatedAt: serverTimestamp() }, { merge: true });
    paintStrip();
  } catch (e) { console.warn("progress push failed", e.code || e.message); }
}

async function pullMerge() {
  if (!user) return;
  try {
    const snap = await getDoc(doc(db, "progress", user.uid));
    const remote = (snap.exists() && snap.data().path) || {};
    const local = load();
    const merged = Object.assign({}, remote, local);
    const gained = Object.keys(merged).filter((k) => merged[k] && !local[k]).length;
    save(merged);
    last = JSON.stringify(merged);
    await setDoc(doc(db, "progress", user.uid), { path: merged, pathCount: count(merged), updatedAt: serverTimestamp() }, { merge: true });
    if (gained > 0 && !sessionStorage.getItem("engdx.merged")) {
      sessionStorage.setItem("engdx.merged", "1");
      location.reload();
      return;
    }
    paintStrip();
    document.dispatchEvent(new CustomEvent("engdx-progress"));
  } catch (e) { console.warn("progress pull failed", e.code || e.message); }
}

document.addEventListener("change", (e) => {
  if (!e.target.closest(".lrow input")) return;
  setTimeout(push, 400);
});
document.addEventListener("click", (e) => {
  if (e.target.id === "resetPath") { last = ""; setTimeout(push, 400); }
});

onAuthStateChanged(auth, (u) => { user = u; if (u) pullMerge(); else paintStrip(); });
paintStrip();
