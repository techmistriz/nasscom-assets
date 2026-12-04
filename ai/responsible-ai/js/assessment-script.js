let orgQuestions = organizational_maturity;
let practitionerQuestions = Practitioner_Maturity;

let currentTab = 1;
let currentIndex = 0;
let orgAnswers = [];
let pracAnswers = [];

function loadQuestion() {
  const questions = currentTab === 1 ? orgQuestions : practitionerQuestions;
  if (currentIndex >= questions.length) return;

  const question = questions[currentIndex];

  // Show question number and text
  document.getElementById("questionNumber").innerText = `Question ${currentIndex + 1} of ${questions.length}`;
  document.getElementById("questionText").innerText = question.question;
  document.getElementById("testTitle").innerText = question.principle;

  // Clear form
  const form = document.getElementById("questionForm");
  form.innerHTML = "";

  // Find previous answer if exists
  const previousAnswer = currentTab === 1 ? orgAnswers[currentIndex] : pracAnswers[currentIndex];

  // Create options
  question.response_options.forEach((opt) => {
    const label = document.createElement("label");
    label.style.display = "flex";
    label.classList.add("label-box");

    const radio = document.createElement("input");
    radio.type = "radio";
    radio.name = "response";
    radio.value = opt.score;
    radio.required = true;

    // Preselect if previously answered
    if (previousAnswer && previousAnswer.score === opt.score && previousAnswer.option === opt.option) {
      radio.checked = true;
    }

    label.appendChild(radio);
    label.append(` ${opt.option}`);
    form.appendChild(label);
  });
}

function nextQuestion() {
  const selected = document.querySelector('input[name="response"]:checked');
  if (!selected) return alert("Please select an option.");

  const score = parseInt(selected.value);
  const optionText = selected.parentElement.textContent.trim();
  const questions = currentTab === 1 ? orgQuestions : practitionerQuestions;
  const questionText = questions[currentIndex].question;

  const answerObj = { score, option: optionText, question: questionText };

  if (currentTab === 1) orgAnswers[currentIndex] = answerObj;
  else pracAnswers[currentIndex] = answerObj;

  currentIndex++;

  if (currentIndex >= questions.length) {
    if (currentTab === 1) {
      currentTab = 2;
      currentIndex = 0;
      document.getElementById("step1").classList.remove("active");
      document.getElementById("step2").classList.add("active");
    } else {
      currentTab = 3;
      document.getElementById("step2").classList.remove("active");
      document.getElementById("step3").classList.add("active");
      showResults();
      return;
    }
  }

  loadQuestion();
}


function prevQuestion() {
  if (currentIndex > 0) {
    currentIndex--;
  } else if (currentTab === 2) {
    currentTab = 1;
    currentIndex = orgQuestions.length - 1;
    document.getElementById("step2").classList.remove("active");
    document.getElementById("step1").classList.add("active");
  }

  loadQuestion();
}

function evaluateMaturity(practitionerScore, organizationalScore) {
  if (practitionerScore <= 31 && organizationalScore <= 28) {
    return { type: "Laggards", data: "Laggards are organizations who have not clearly incorporated a Responsible AI culture or strategic alignment, nor do they have strong technology foundation or the talent" };
  } else if (practitionerScore > 31 && organizationalScore <= 28) {
    return { type: "Contenders", data: "Contenders are organizations who have a strong talent and AI foundation but lack the vision to succeed with AI" };
  } else if (practitionerScore <= 31 && organizationalScore > 28) {
    return { type: "Visionaries", data: "Visionaries are organizations that have identified how AI can be leveraged in its current business processes responsibly but lack the technology capabilities and the talent to execute those initiatives" };
  } else {
    return { type: "Leaders", data: "Leaders have strong business alignment and process robustness combined with the technology and talent to execute enterprise-level AI initiatives in keeping with Responsible AI principles" };
  }
}

async function sendResultsToDB(data) {
  try {

    const urlParams = new URLSearchParams(window.location.search);
    const assessmentId = urlParams.get('assessment');
    // const docRef = await db.collection("assessment").add(data);
    const docRef = await db.collection("nasscom-form").doc(assessmentId).update({
      ...data
    });
    console.log({ assessmentId, docRef, data }, "cge0dia")
  } catch (error) {
    alert('Failed to save results: ' + error.message);
  }
}

function showResults() {
  const orgScore = orgAnswers.reduce((sum, ans) => sum + ans.score, 0);
  const pracScore = pracAnswers.reduce((sum, ans) => sum + ans.score, 0);
  const maturityLevel = evaluateMaturity(pracScore, orgScore);

  document.querySelector(".question-area").style.display = "none";
  const resultContainer = document.getElementById("resultContainer");
  resultContainer.style.display = "block";

  document.getElementById("resultText").innerHTML = `
    


    <div class="testStepContent">
            <div id="AssessmentComplete" class="step">
              <div class="completeContent">
                <div class="secHead">
                  <div class="h1">
                    Thank you very much for taking the assessment.
                  </div>
                  <p>
                    Your responses have been recorded. We appreciate your time.
                  </p>
                </div>
                <div class="Messdes">
                  <ul class="counterPointer">
                    <li>
                      <div class="h2">Your organisational maturity score</div>
                      <div class="number">${orgScore}</div>
                    </li>
                    <li>
                      <div class="h2">Your practitioner maturity score</div>
                      <div class="number">${pracScore}</div>
                    </li>
                    <li>
                      <div class="h2">You belong to the group</div>
                      <div class="number">${maturityLevel.type}</div>
                    </li>
                  </ul>
                  
                  <div class="rowDiv">
                    <div class="left">
                      <div class="number">${maturityLevel.type}</div>
                    </div>
                    <div class="rightDes">
                       ${maturityLevel.data}
                    </div>
                  </div>
                  <p>
                    Please fill out this
                    <a
                      href="https://docs.google.com/forms/d/e/1FAIpQLSezTvr3phRUSD2oa1cxXa5TeW61zPj9V5Di_DmcKEs8lni_vw/viewform"
                      target="_blank"
                      >feedback form</a
                    >
                  </p>
                  <p>
                    to suggest how we can improve our Responsible AI Maturity
                    Assessment Tool. For any queries, reach out to our Program
                    Lead, Raj Shekhar at
                    <a href="mailto:responsibleai@nasscom.in">responsibleai@nasscom.in</a>
                  </p>
                </div>
              </div>
            </div>
          </div>

  `;

  const submissionData = {
    orgAnswers,
    pracAnswers,
    orgScore,
    pracScore,
    maturityLevel: maturityLevel.type,
    timestamp: new Date().toISOString()
  };

  sendResultsToDB(submissionData); // Uncomment to enable submission
}

// Start quiz on load
window.onload = () => loadQuestion();
