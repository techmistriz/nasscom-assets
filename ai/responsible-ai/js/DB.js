const Practitioner_Maturity =  [
  {
    principle: "Protection & Reinforcement of Positive Human Values",
    question: "Have we envisioned the AI system end to end and scrutinized it's role in society based on it's stated use and potential misuses (if any)?",
    response_options: [
      { option: "Unknown", score: 0 },
      { option: "No mechanisms are in place to scrutinize the AI application", score: 1 },
      { option: "Adhoc review mechanisms in place to scrutinize the AI service and determine it's fit for society", score: 2 },
      { option: "Partial review mechanisms are in place to scrutinize the AI service end to end and determine it's fit for society", score: 3 },
      { option: "All stakeholders review the AI service end to end and scrutinize the applications fit for society and mitigate issues before deploying", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Privacy",
    question: "Rate your organizational ability to source the right data, the right way",
    response_options: [
      { option: "Strongly Disagree", score: 0 },
      { option: "Disagree", score: 1 },
      { option: "Neutral", score: 2 },
      { option: "Agree", score: 3 },
      { option: "Strongly Agree", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Privacy",
    question: "We have a clearly defined privacy policy in collecting storing and analysing data",
    response_options: [
      { option: "Unknown", score: 0 },
      { option: "No privacy policy in place", score: 1 },
      { option: "Developers cannot use PII for any usecase", score: 2 },
      { option: "ad-hoc approval process in place that allows selected PII data to be used for selected/approved projects", score: 3 },
      { option: "Software defined/controlled privacy protection that allows analytics to be done while preserving privacy based on predefined policies", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Inclusivity & Non-Discrimination",
    question: "Do we have processes in place to remove biases and assess fairness of the models before releasing to production?",
    response_options: [
      { option: "We lack any governance and processes to detect and remove any AI biases before releasing to production", score: 0 },
      { option: "We rely on practitioners and focus primarily on known biases in the industry", score: 1 },
      { option: "We have partially implemented review mechanisms to detect & remove biases, measure fairness from AI models before releasing to production", score: 2 },
      { option: "We have established review processes and we rely on tools & libraries available in the industry to detect and remove biases. We measure the fairness & efficacy and mitigate risks that affect individuals and communities", score: 3 },
      { option: "We have established review processes and rely on multiple stakeholders to identify potential biases & fairness along with in-house libraries. We deliberately measure & mitigate risks that affect individuals & communities", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Inclusivity & Non-Discrimination",
    question: "Have we examined the data for possible sources of bias and taken steps to mitigate or address these biases (e.g., stereotype perpetuation, confirmation bias, imbalanced classes, or omitted confounding variables)?",
    response_options: [
      { option: "We do not examine the data for bias", score: 0 },
      { option: "We focus on known biases identified from past experience and strictly adhere to regulatory and legal guidelines.", score: 1 },
      { option: "We rely on industry trained practitioners with regulatory and compliance knowledge to identify potential sample and feature biases", score: 2 },
      { option: "We rely on practitioners to identify potential biases in the sample and the feature space using statistical, similarity based and causal reasoning measures", score: 3 },
      { option: "We rely on multiple stakeholders and practitioners to identify potential biases in the sample and the feature space using statistical, similarity based and causal reasoning measures.", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Responsibility & Accountability",
    question: "How committed are we on effective governance and oversight mechanisms for the AI project?",
    response_options: [
      { option: "No commitment", score: 0 },
      { option: "Unclear commitment", score: 1 },
      { option: "Ad-hoc governance and oversight mechanisms in place as required by the business units", score: 2 },
      { option: "Consistent policies and governance structure deployed across the org", score: 3 },
      { option: "Strong commitment across the organization including senior stakeholder alignment on consistent policies and governance structure", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Transparency & Reliability",
    question: "Do we have a clear framework for AI governance that covers all steps of the model-development process and manages AI-related risks including well documented and reproducible model generation with mechanisms to address issues in the future?",
    response_options: [
      { option: "We have no processes in place for AI governance", score: 0 },
      { option: "We have some processes that can partially perform documentation, maintenance and monitoring", score: 1 },
      { option: "We have adhoc processes in place that provide AI developers the ability to document, maintain and monitor AI services", score: 2 },
      { option: "We have human augmented processes in place that provide AI developers the ability to document, maintain and monitor AI services", score: 3 },
      { option: "We have technology driven processes in place that provide AI developers the ability to document, maintain and monitor AI services", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "All Principles",
    question: "Considering the options below, where do you place yourself in terms of innovating using AI technologies as an effort for good",
    response_options: [
      { option: "Unknown", score: 0 },
      { option: "We lack any innovation engines to experiment and drive business growth", score: 1 },
      { option: "We are primarily focused on AI innovation to optimize business growth and impact. There is lack of any assessment to measure societal impact", score: 2 },
      { option: "We are focused on business growth by leveraging innovative AI technologies. We partially consider societal impact of proposed solutions", score: 3 },
      { option: "We balance the need to innovate and experiment with immediate business and societal impact created by the solutions.", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Explainability",
    question: "What is your organizations overall ability to explain in understandable terms decisions the AI model made in cases where a justification is needed?",
    response_options: [
      { option: "We lack the ability to explain decisions taken by the AI model", score: 0 },
      { option: "We can explain decisions made by the model in the way AI practitioners understand using tools available in the industry", score: 1 },
      { option: "We can explain decisions made by the model in the way all stakeholders understand using tools available in the industry", score: 2 },
      { option: "We can explain decisions made by the model in the way AI practitioners understand using in-house libraries as well as tools available in the industry", score: 3 },
      { option: "We can explain decisions made by the model in the way all stakeholders understand using in-house libraries as well as tools available in the industry", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Transparency",
    question: "What is your organizations overall ability to communicate the shortcomings, limitations, and biases of the model to relevant stakeholders in ways that can be generally understood?",
    response_options: [
      { option: "We have adhoc processes to understand and explain models to uncover limitations and biases. We focus on limited areas of model development (data input, model explanation or post deployment) depending on the context", score: 0 },
      { option: "We have processes in place to communicate the limitations and biases by understanding and describing data used in deveoping models.", score: 1 },
      { option: "We have established processes in place to communicate the shortcomings and limitations and biases of the model. Focused on understanding and describing data inputs and create models that are inherently explainable", score: 2 },
      { option: "We have ad-hoc processes in place to communicate the shortcomings, limitations and biases of the model to AI developers, project stakeholders. Focused on understanding and describing data inputs and creating models that are inherently explainable. We also ensure deployed models can be interpretted by end users (consumers)", score: 3 },
      { option: "We have established processes in place to communicate the shortcomings and limitations and biases of the model to all relevant stakeholders (AI developers, Project leaders and consumers) at all stages of the AI development process", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Transparency & Reliability",
    question: "Rate on how well your AI teams are empowered to ensure the AI solution are auditable including traceability, logging of all procedures and outputs",
    response_options: [
      { option: "We lack governance policies that guide AI project stakeholders to trace, log and evaluate decision made in an AI development effort", score: 0 },
      { option: "We have adhoc mechanisms under various stages of project management, AI development and outcome evaluation to ensure the AI solutions are traceable with appropriate logging and evaluation processes", score: 1 },
      { option: "We have distinct governance mechanisms for project management, AI development and outcome evaluation. We align with multiple governance mechanisms to ensure the AI solutions are auditable", score: 2 },
      { option: "We have established organization level governance mechanisms to ensure the AI solutions are auditable during project inception, and evaluation of the AI results. We have guiding policies to help project stakeholders trace, maintain and evaluate decision made in a AI engagement", score: 3 },
      { option: "We have established governance mechanisms in place to ensure the AI solutions are auditable at every stage of the AI development process from project inception, Data acquisition, AI Development and deployment, until evaluation of the results", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Compliance",
    question: "Our teams can freely and openly clarify concerns about the ethics of any business problem statement and review AI products with counsel on possible legal risks?",
    response_options: [
      { option: "Unaware of existing mechanism to review legal/ethical aspects of AI projects", score: 0 },
      { option: "We follow established guidelines set by the legal council to assess any risk on a given a AI project", score: 1 },
      { option: "Leaders and project owners review guidelines established by business legal council before engaging in a AI project.", score: 2 },
      { option: "Project owners and all key stakeholders review the scope, measure risks established by the legal council as well as ethical risks before engaging in a AI project.", score: 3 },
      { option: "All stakeholders including AI developers, and project owners are empowered to reach out to any stakeholder to discuss, flag and document decisions made on potential legal risk with council from legal as well as ethical risk", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  },
  {
    principle: "Security",
    question: "What is your organizations overall ability to develop robust solutions that withstand adversarial attacks",
    response_options: [
      { option: "Unknown", score: 0 },
      { option: "Minimal security measures in place like user authentication", score: 1 },
      { option: "Adhoc security measures in place to withstand known adversarial attacks", score: 2 },
      { option: "Processes and security measures are in place that can withstand known adversarial attacks like influencing the model, contaminating the data, model stealing", score: 3 },
      { option: "Established processes in place to ensure integrity and resilience of the AI system with active research towards unknown adversarial attacks", score: 4 },
      { option: "The question/repsonse options do not seem relevant to me", score: 0 }
    ]
  }
];
const organizational_maturity = [
    {
        "principle": "All Principles",
        "question": "We have a clearly defined AI vision & strategy that aligns with the broader corporate & business strategy",
        "response_options": [
            { "option": "Strongly Disagree", "score": 0 },
            { "option": "Disagree", "score": 1 },
            { "option": "Neutral", "score": 2 },
            { "option": "Agree", "score": 3 },
            { "option": "Strongly Agree", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "All Principles",
        "question": "We have a road map clearly prioritizing org-wide AI awareness & trainings programs",
        "response_options": [
            { "option": "Strongly Disagree", "score": 0 },
            { "option": "Disagree", "score": 1 },
            { "option": "Neutral", "score": 2 },
            { "option": "Agree", "score": 3 },
            { "option": "Strongly Agree", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "All Principles",
        "question": "We have an active responsible AI ethics council aligned with a governance structure",
        "response_options": [
            { "option": "Strongly Disagree", "score": 0 },
            { "option": "Disagree", "score": 1 },
            { "option": "Neutral", "score": 2 },
            { "option": "Agree", "score": 3 },
            { "option": "Strongly Agree", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Responsibility & Accountability",
        "question": "To what extent is the organization committed to a proactive and systematic MLOPs governance framework",
        "response_options": [
            { "option": "No commitment", "score": 0 },
            { "option": "Unclear commitment", "score": 1 },
            { "option": "Partial commitment", "score": 2 },
            { "option": "Consistent policies and governance structure deployed across the org", "score": 3 },
            { "option": "Strong commitment across the organization including senior stakeholder alignment on consistent policies and governance structure", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Compliance",
        "question": "What is your organisation's ability to design AI solutions and behaviours in terms of following accord with the law and all relevant regulatory regimes",
        "response_options": [
            { "option": "No process in place to consider law & regulatory regimes when designing an AI system", "score": 0 },
            { "option": "Handling law & regulatory regimes on a one-off basis", "score": 1 },
            { "option": "We leverage existing legal processes and governance structure to guide the business regardless of the use case", "score": 2 },
            { "option": "Law & regulatory compliance are built in  the design,development and governance process for all use cases including AI", "score": 3 },
            { "option": "We have pre-emptive legal processes and established frameworks that align with local and global regulation or law.We also implement the principle of compliance by design", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Transparency",
        "question": "At what steps of the AI development process are you documenting and tracing AI system design choices?",
        "response_options": [
            { "option": "No documentation or adhoc documentation of design choices", "score": 0 },
            { "option": "Primarily during data sourcing, evaluation  and AI development", "score": 1 },
            { "option": "Documentation of the project is distributed in the team with specific responsibilities - Developers for feature logging, project managers with project level documentation", "score": 2 },
            { "option": "At selective stages from project ideation and identification, data sourcing and AI development - managed through a centralized repository", "score": 3 },
            { "option": "At all stages from project ideation and identification, data sourcing, AI development, documentation and monitoring - managed through a centralized repository", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Transparency",
        "question": "What range of artifacts do you have prepared, updated and readily available to present to auditors, corporate executives or the public?",
        "response_options": [
            { "option": "None", "score": 0 },
            { "option": "Not all of the following risk assessment, data assessment, model assessment and model monitoring logs", "score": 1 },
            { "option": "Material requirements that meet selective regulatory and compliance requirements are documented nothing more", "score": 2 },
            { "option": "Material requirements that meet regulatory and compliance requirements are documented and may include some but not all documentation on risk assessment, data assessment, model assessment and model monitoring logs", "score": 3 },
            { "option": "Overall risk assessment, data assessment, model assessment and model monitoring logs along with material requirements that meet regulatory and compliance requirements are additionally documented", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Security",
        "question": "What is your organizations cyber security risk assessment ability?",
        "response_options": [
            { "option": "Unknown", "score": 0 },
            { "option": "Basic level of cyber security risk assessment", "score": 1 },
            { "option": "Cyber security risk assessment processes are established and governance policy is informally defined-but only partially applied", "score": 2 },
            { "option": "Cyber security risk assessment processes are established and governance policy is implemented with greater levels of reporting and automation", "score": 3 },
            { "option": "Cyber security risk assessment processes are comprehensive and formally adopted across the organisation and are constantly optimized through monitoring", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Reliability, Inclusivity & Non-Discrimination",
        "question": "What is your organizations ability to plan for a response if users are harmed by the results?",
        "response_options": [
            { "option": "Unknown", "score": 0 },
            { "option": "AI services are monitored on a adhoc basis with no flexible mechanism to redress issues when detected", "score": 1 },
            { "option": "We have the ability to roll back the AI service if potential harm is detected however grievance redressal mechanism remains ad-hoc with no MLOPs governance framework", "score": 2 },
            { "option": "Established MLOPs frameworks are in place to monitor changes and detect any unintended harm. Decision making on redressal are evaluated separately", "score": 3 },
            { "option": "Established MLOPs and governance processes in place to monitor and respond to new changes rapidly, correct AI services if any unintended harm is realized", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Reliability",
        "question": "How agile is the organisation in responding to rapid AI changes and development (e.g. turn off or roll back the model in production rapidly)?",
        "response_options": [
            { "option": "We lack MLOPs and agile practices to respond to rapid AI shifts", "score": 0 },
            { "option": "We manage changes through manual builds and deployments under an agile process", "score": 1 },
            { "option": "Under an agile process - We have partially automated training and deployment processes but lack automated model deployment mechanisms", "score": 2 },
            { "option": "Under an agile process - We have fully automated training and deployment processes lacking an org wide governenance policies for MLOPs", "score": 3 },
            { "option": "We have established devops and MLOPs practices along with governance policies integrated with our agile practices to allow for rapid response to changes", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Reliability",
        "question": "What is your organization's ability to monitor the AI services in production for data drift, model drift , staleness and potential negative feedback loops",
        "response_options": [
            { "option": "We have no mechanism in place to monitor AI services in production", "score": 0 },
            { "option": "We have ad-hoc review mechanisms in place to monitor AI services in production for data drift , model drift and staleness", "score": 1 },
            { "option": "We have model monitoring services managed through individual practicioners to flag for any issues", "score": 2 },
            { "option": "We have in-built capacity to monitor the AI services in production along with a mechanism for humans to flag for any  issues", "score": 3 },
            { "option": "Model monitoring is integrated within MLOPs in production along with an established mechanism for human intervention to flag any issues and redeploy updated models", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    },
    {
        "principle": "Inclusivity & Non-Discrimination",
        "question": "We are able to define the problem for practitioners in an inter-disciplinary manner - taking inputs from diverse perspective",
        "response_options": [
            { "option": "Strongly Disagree", "score": 0 },
            { "option": "Disagree", "score": 1 },
            { "option": "Neutral", "score": 2 },
            { "option": "Agree", "score": 3 },
            { "option": "Strongly Agree", "score": 4 },
            { "option": "The question/repsonse options do not seem relevant to me", "score": 0 }
        ]
    }
]
