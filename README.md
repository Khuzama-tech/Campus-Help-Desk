# Electronics \& Robotics Help Desk

## AI-Powered Technical Assistant



### 1. Project Overview



The Electronics \& Robotics Help Desk is an AI-powered technical assistant developed using Python and Streamlit.



The application helps users understand electronics, robotics, and computer vision concepts. It uses Retrieval-Augmented Generation (RAG) to retrieve information from technical PDF documents and AI Agent tools to perform calculations.

## 🚀 Live Application

**Try Campus Help Desk here:**

[Open Campus Help Desk](https://campus-app-desk-dkf8s5yafcbmscgnmxkrmc.streamlit.app/)

The application is deployed on Streamlit Community Cloud.

## Application Screenshots

### 1. Home Page
![Campus Help Desk Home Page](<img width="959" height="539" alt="Screenshot 2026-12-16 060754" src="https://github.com/user-attachments/assets/2fa2c1ff-fad9-4da9-8304-2fecdd586a99" />.png
)

### 2. AI-Generated Answer
![Campus Help Desk Answer](<img width="959" height="503" alt="Screenshot 2026-12-16 061014" src="https://github.com/user-attachments/assets/3830d0e1-3b8a-42ed-96da-94a8f0cff92e" />.png
)

### 3. Retrieved Document Sources
![Retrieved Sources](<img width="959" height="511" alt="Screenshot 2026-12-16 060844" src="https://github.com/user-attachments/assets/6ae84f48-f2c8-4054-b572-f9a0b4d38465" />.png
)


### 2. Main Features



- Technical question answering.

- PDF document retrieval.

- Source references for retrieved information.

- Ohm's Law calculations.

- Current and power calculations.

- HC-SR04 ultrasonic distance calculations.

- Save Calculation Note functionality.

- Interactive Streamlit user interface.



### 3. Technologies Used



- Python

- Streamlit

- Retrieval-Augmented Generation (RAG)

- AI Agents

- MCP Tools

- PDF Processing

- Sentence Transformers

- BM25 Search

- Hybrid Search



### 4. Project Documents



The application uses technical documents related to:



- HC-SR04 Ultrasonic Sensor

- ESP32-S3 Microcontroller

- OpenCV Computer Vision

- TB6612FNG Motor Driver



### 5. Group Members and Responsibilities



| Group Member | Responsibilities |

|---|---|

| Rafi Haider | MVP development, Streamlit integration, application functionality, and internal testing. |

| Muhammed Bilal | Evaluation, performance analysis, testing results, and improvement identification. |

| Khuaima Ahmad | Project documentation, README preparation, and presentation. |



### 6. Individual Understanding Questions and Answers



Each group member should understand their assigned responsibilities and the overall project.



#### A. Rafi Haider – Development and MVP



**Q1. What is Streamlit, and why is it used in this project?**



Answer: Streamlit is a Python framework used to create interactive web applications. It is used to provide a simple interface for users to interact with our AI assistant.



**Q2. What is Retrieval-Augmented Generation (RAG)?**



Answer: RAG is a technique that retrieves relevant information from external documents and provides that information to an AI model to generate a more relevant answer.



**Q3. How does the application retrieve information from PDF documents?**



Answer: The application extracts text from PDF files, divides it into smaller chunks, converts the text into embeddings, and searches for relevant information when a user asks a question.



**Q4. What is the purpose of the `search\_documents` tool?**



Answer: It searches the stored technical document chunks and returns relevant information to help answer the user's question.



**Q5. How does the Ohm's Law calculator work?**



Answer: It uses Ohm's Law, V = I × R, to calculate voltage, current, or resistance. It can also calculate electrical power using P = V × I.



**Q6. What is the purpose of the HC-SR04 distance calculation tool?**



Answer: It calculates the distance measured by the HC-SR04 ultrasonic sensor using the echo time. The approximate formula is Distance (cm) = Echo Time (µs) / 58.



**Q7. How does the Streamlit application communicate with AI Agent tools?**



Answer: The application sends user requests to the AI agent. The agent can select an appropriate tool, execute it, receive the result, and return a response to the user.



#### B. Muhammed Bilal – Evaluation and Performance



**Q1. What is software testing?**



Answer: Software testing is the process of checking an application to identify errors and verify that its features work as expected.



**Q2. What is the difference between functional testing and performance testing?**



Answer: Functional testing checks whether application features work correctly. Performance testing evaluates factors such as response time, speed, and resource usage.



**Q3. How were the 15 internal test cases performed?**



Answer: The developer tested the application using different technical questions, calculations, PDF retrieval requests, and AI agent tools. The results were recorded to identify successful operations and problems.



**Q4. What does retrieval accuracy mean?**



Answer: Retrieval accuracy describes how effectively a system finds relevant information from its stored documents in response to a user's question.



**Q5. What is the System Usability Scale (SUS)?**



Answer: SUS is a standard questionnaire containing 10 statements used to measure how easy a system is to use. Its responses are converted into a usability score from 0 to 100.



**Q6. What problems were identified during testing?**



Answer: Some technical answers contained inaccuracies, one OpenCV thresholding question was not answered successfully, sources were missing in one combined test, and some mathematical expressions had formatting problems.



**Q7. How can the accuracy of RAG responses be improved?**



Answer: Accuracy can be improved by using better document chunking, relevant embeddings, effective retrieval methods, reliable source references, and checking generated answers against retrieved information.



#### C. Khuaima Ahmad – Documentation and Presentation



**Q1. What is the main objective of this project?**



Answer: The main objective is to develop an AI-powered assistant that helps users understand electronics, robotics, and computer vision topics using technical documents and calculation tools.



**Q2. What are the major components of the application?**



Answer: The main components are the Streamlit interface, RAG document retrieval system, technical PDF documents, AI agent, and calculation tools.



**Q3. Which technologies were used in the project?**



Answer: Python, Streamlit, RAG, sentence-transformer embeddings, BM25 search, hybrid search, and MCP-based AI agent tools.



**Q4. What is the role of technical PDF documents?**



Answer: Technical PDFs provide reference information about sensors, microcontrollers, motor drivers, and computer vision. The RAG system retrieves relevant content from these documents.



**Q5. What are the main features of the application?**



Answer: The application supports technical question answering, PDF retrieval, source references, electrical calculations, ultrasonic distance calculations, and saving calculation notes.



**Q6. What improvements are required before deployment?**



Answer: Retrieval accuracy, answer reliability, source display, mathematical formatting, and response consistency need further improvement. Formal user evaluation should also be completed.



**Q7. What are the limitations of the current system?**



Answer: The system may sometimes retrieve incomplete information, generate inaccurate technical answers, miss relevant sources, or display mathematical expressions incorrectly.



### 7. How to Run the Application



1. Open the project directory.

2. Activate the Python virtual environment.

3. Run the following command:



```bash

streamlit run app.py

```



4. Open the local URL displayed in the terminal, usually:



```text

http://localhost:8501

```



### 8. Testing and Evaluation



A total of 15 internal test cases were performed by the project developer.



Testing covered:


- Technical document retrieval.

- Electronics calculations.

- Ultrasonic distance calculations.

- AI Agent tool execution.

- Calculation note saving.

- Response quality and source availability.



**Internal Testing and Formal User Evaluation are two separate activities.**



The 15 test cases represent internal developer testing. They are not counted as five independent user sessions.



The formal evaluation involving five independent users, their consent, and the System Usability Scale (SUS) questionnaire is pending.



No formal SUS score, five-user success rate, or participant satisfaction result is claimed at this stage. These results will be added after actual user sessions and questionnaire responses are collected.



### 9. Identified Issues and Improvements



| Issue | Proposed Improvement | Priority |

|---|---|---|

| Technical answer inaccuracies | Improve answer grounding and verify retrieved information. | High |

| OpenCV thresholding answer not found | Improve document retrieval and question matching. | High |

| Sources missing in a combined test | Ensure relevant document sources are displayed consistently. | High |

| Mathematical formatting problems | Improve equation rendering. | Medium |

| Repeated response content | Improve response handling and conversation context. | Medium |



### 10. Future Work



- Improve document retrieval accuracy.

- Improve answer reliability and technical grounding.

- Display relevant sources consistently.

- Improve mathematical formatting.

- Reduce repeated responses.

- Complete five independent user sessions.

- Collect consent and SUS questionnaire responses.

- Analyze evaluation results.

- Deploy the application after final testing.



### 11. Conclusion



The Electronics \& Robotics Help Desk combines document-based question answering and AI Agent tools in a Streamlit application.



Internal testing demonstrated that the application can retrieve technical information, perform electrical calculations, calculate ultrasonic sensor distances, and save calculation notes.



Some limitations were also identified, particularly in retrieval accuracy, source availability, and mathematical formatting.



Further improvements and formal user evaluation are required before final deployment.



---



**Project:** Electronics \& Robotics Help Desk – AI-Powered Technical Assistant  

**Team Members:** Rafi Haider, Muhammed Bilal, Khuaima Ahmad  

**Project Phase:** Week 12  

**Internal Test Cases:** 15  

**Formal User Evaluation:** Pending

