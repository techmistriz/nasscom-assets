async function handleLogin() {
    try {
        const email = document.getElementById("loginId").value.trim();
        const password = document.getElementById("loginPassword").value.trim();
        const errorElem = document.getElementById("loginError");

        // Clear previous errors
        errorElem.style.display = "none";
        errorElem.textContent = "";

        const userCredential = await auth.signInWithEmailAndPassword(email, password);
        console.log("Logged in as:", userCredential.user.email);

        // Show main content and hide login overlay
        document.getElementById("loginOverlay").style.display = "none";
        document.getElementById("mainContent").style.display = "block";

    } catch (error) {
        console.error("Login error:", error);

        const errorElem = document.getElementById("loginError");
        errorElem.style.display = "block";

        if (error.code === "auth/user-not-found" || error.code === "auth/wrong-password") {
            errorElem.textContent = "Invalid email or password.";
        } else if (error.code === "auth/invalid-email") {
            errorElem.textContent = "Please enter a valid email address.";
        } else {
            errorElem.textContent = "An error occurred during login. Please try again.";
        }
    }
}
