const firebaseConfig = {
    apiKey: "AIzaSyDrW7D5Kn7tihcC6hM2OWvRsx6fkdigBJg",
    authDomain: "nasscom-e8b98.firebaseapp.com",
    projectId: "nasscom-e8b98",
    storageBucket: "nasscom-e8b98.firebasestorage.app",
    messagingSenderId: "499193173343",
    appId: "1:499193173343:web:460901e919730ef0ba52ea",
    measurementId: "G-32B2JK75JF"
};

// Initialize Firebase
firebase.initializeApp(firebaseConfig);

// Get Firestore instance globally
const db = firebase.firestore();
const auth = firebase.auth();