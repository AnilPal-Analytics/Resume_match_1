# Resume_match_1
This app will check the resume comparibility for the given job description

# 📄 Resume–Job Description Matching System

An NLP-based application that analyzes how well a resume matches a given job description by calculating a similarity score.

---

## 📌 Project Overview
This project helps **job seekers** and **recruiters** evaluate resume compatibility with job descriptions using **Natural Language Processing (NLP)** and **Machine Learning** techniques.

The system extracts text from PDF resumes, preprocesses the content, and computes a similarity score using **TF-IDF** and **Cosine Similarity**.

---

## 🎯 Problem Statement
- Manual resume screening is time-consuming
- Candidates often apply without knowing job relevance
- Recruiters need faster shortlisting tools

**Solution:** Automate resume screening using NLP.

---

## 💡 Solution Approach
- Extract resume text from PDF
- Clean and preprocess text
- Convert text into vectors
- Calculate similarity score
- Display compatibility result

---

## ⚙️ Workflow

### 1️⃣ Resume Upload
- Upload resume in PDF format
- Text extracted using `PyPDF`

### 2️⃣ Job Description Input
- User inputs job description text

### 3️⃣ Text Preprocessing
- Lowercasing
- Removing punctuation & symbols
- Stopword removal
- Tokenization
- Lemmatization

### 4️⃣ Feature Engineering
- TF-IDF Vectorization

### 5️⃣ Similarity Calculation
- Cosine Similarity used
- Output shown as percentage

---

## 🧠 NLP & ML Concepts Used

| Concept | Description |
|-------|------------|
| NLP | Language processing |
| Tokenization | Word splitting |
| Stopwords | Removing common words |
| Lemmatization | Root word conversion |
| TF-IDF | Feature extraction |
| Cosine Similarity | Text similarity |

---

## 🛠️ Technologies Used

### Language
- Python

### Libraries
- PyPDF
- NLTK / spaCy
- Scikit-learn
- Streamlit

### Platform
- GitHub

---

## 🖥️ User Interface
- Built with Streamlit
- Resume upload option
- Job description input
- One-click analysis
- Real-time results

---

## 📊 Sample Output
- Resume Match Score: **78%**
- Indicates strong alignment

---

## 🎯 Use Cases
- Job seekers
- Recruiters
- HR teams
- ATS simulation

---

## 🚀 Future Enhancements
- Skill gap analysis
- Resume ranking
- ATS keyword optimization
- Multiple resume comparison
- Skill extraction using NER

---

## 📁 Project Structure
```bash
Resume_match_1/
│
├── app.py
├── pdf_text_extractor.py
├── requirements.txt
├── README.md
