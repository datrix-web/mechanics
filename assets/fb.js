// Firebase for ENG:Datrix — Google sign-in, saved progress, global board.
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import { getAuth, GoogleAuthProvider, signInWithPopup, signInWithRedirect, getRedirectResult, signInWithCredential, signOut, onAuthStateChanged } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import { getFirestore, doc, getDoc, setDoc, collection, query, orderBy, limit, getDocs, serverTimestamp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";

const CFG = {
  apiKey: "AIzaSyCgC5uYeZsGE_pePhmDv_d9IHT1fy7UJWs",
  authDomain: "eng-datrix.firebaseapp.com",
  projectId: "eng-datrix",
  messagingSenderId: "38873129497",
  appId: "1:38873129497:web:9acedb850fdf78cea18088"
};

export const app = initializeApp(CFG);
export const auth = getAuth(app);
export const db = getFirestore(app);
export { GoogleAuthProvider, signInWithPopup, signInWithRedirect, getRedirectResult, signInWithCredential, signOut, onAuthStateChanged, doc, getDoc, setDoc, collection, query, orderBy, limit, getDocs, serverTimestamp };
