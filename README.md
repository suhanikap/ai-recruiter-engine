# ⚡ Ultimate Multi-Agent AI Recruiter Engine

A production-grade algorithmic screening and ranking ecosystem that eliminates traditional ATS biases by combining Intent Extraction, Contextual Semantic Matching, and Active Behavioral Signal tracking.

## 🚀 Live Demo
*If you deployed your app on Streamlit, paste your live link here, otherwise you can delete this section!*
🔗 [View Live Application](https://ai-recruiter-engine-jk65uf7f9qxqzqejhdsube.streamlit.app/)

---

## 🧠 Core Architecture & Agents

The system completely bypasses generative LLM hallucination traps and high latency bottlenecks by leveraging deterministic, extraction-based engineering constraints:

1. **Intent Extraction Agent:** Dynamically processes unstructured job descriptions, extracting and prioritizing core competency pillars (e.g., separating automation tasks from data analytics).
2. **Deep Trajectory & Signal Analytics Agent:** Evaluates candidate profiles concurrently across three isolated dimensions:
   * **Contextual Semantic Match:** Multi-gram TF-IDF mapping (1-to-3 word tokens) paired with geometric Cosine Similarity tracking.
   * **Trajectory Velocity:** Measures historical professional track records and career progression.
   * **Active Behavioral Signals:** Looks for explicit execution hooks (like verified project deployments) rather than passive keyword lists.

---

## 🛠️ Key Technical Solves

* **Keyword Stuffing Mitigation:** Vectorization parameters feature sub-linear term frequency scaling ($1 + \log(\text{tf})$), ensuring that repeating a single word multiple times drops drastically in mathematical reward.
* **Robust Stream Crash Fix:** Refactored the bulk-upload file ingestion pipeline to utilize an in-memory binary stream (`io.BytesIO(file.getvalue())`). This eliminates pointer state errors and `PdfStreamError` crashes during multithreaded PDF parsing.
* **100% Explainable UI:** Decouples candidate scoring into real-time interactive sliders. Decisions are fully supported on the interface with 1-by-1 trait justifications grounded directly in factual source text.

---

## 💻 Tech Stack
* **Frontend:** Streamlit
* **Machine Learning / NLP:** Scikit-Learn (`TfidfVectorizer`, `cosine_similarity`), NumPy
* **Parsing Engine:** pypdf (`PdfReader`)

---

## 🏃‍♂️ How to Run Locally

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
