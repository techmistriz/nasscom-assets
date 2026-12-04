// form-handler.js

document.getElementById("assessmentForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const form = e.target;

  // Clear previous errors
  document.querySelectorAll(".error-msg").forEach(el => el.textContent = "");

  const formData = {
    org_name: form.org_name.value.trim(),
    industry: form.industry.value,
    employee_headcount: form.employee_headcount.value,
    company_revenue: form.company_revenue.value,
    accessor_name: form.accessor_name.value.trim(),
    designation: form.designation.value.trim(),
    email: form.email.value.trim(),
    consent: form.querySelector("#consent").checked,
    timestamp: new Date().toISOString()
  };

  let hasError = false;

  if (!formData.org_name) {
    document.getElementById("org_name_error").textContent = "Organization name is required.";
    hasError = true;
  }

  if (!formData.industry) {
    document.getElementById("industry_error").textContent = "Industry is required.";
    hasError = true;
  }

  if (!formData.accessor_name) {
    document.getElementById("accessor_name_error").textContent = "Accessor name is required.";
    hasError = true;
  }

  if (!formData.email || !/^\S+@\S+\.\S+$/.test(formData.email)) {
    document.getElementById("email_error").textContent = "Valid email is required.";
    hasError = true;
  }

  if (!formData.consent) {
    document.getElementById("consent_error").textContent = "Consent is required.";
    hasError = true;
  }

  if (hasError) return;

  try {
    const docRef = await db.collection("nasscom-form").add(formData);
    document.getElementById("submit_status").textContent = "";
    form.reset();
    window.location.href = `/ai/responsible-ai/assessment-tools.html?assessment=${docRef.id}`;

  } catch (err) {
    console.log(err, "errerrerrerr")
    console.error("Firestore error:", err);
    document.getElementById("submit_status").textContent = "Submission failed. Try again.";
  }
});
