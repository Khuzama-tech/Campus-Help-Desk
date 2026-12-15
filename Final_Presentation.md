\# Final Project Presentation

\## Electronics \& Robotics Help Desk – AI-Powered Technical Assistant



\*\*Presentation Duration:\*\* 10 Minutes  

\*\*Q\&A Duration:\*\* 3 Minutes  

\*\*Group Members:\*\* Rafi Haider, Muhammed Bilal, Khuaima Ahmad



\---



\## Slide 1 – Title and Introduction

\*\*Presenter: Rafi Haider | 40 Seconds\*\*



\### Electronics \& Robotics Help Desk

AI-Powered Technical Assistant



\*\*Introduction:\*\*

\- An AI-powered technical assistant.

\- Designed for electronics, robotics, and computer vision learning.

\- Combines document-based question answering with calculation tools.

\- Developed using Python and Streamlit.



\*\*Speaking Notes:\*\*



Assalam-o-Alaikum everyone. Today, we are presenting our project, Electronics \& Robotics Help Desk. It is an AI-powered technical assistant designed to help students understand electronics, robotics, and computer vision concepts using technical documents and calculation tools.



\## Slide 2 – Problem Statement

\*\*Presenter: Rafi Haider | 1 Minute\*\*



\### Problems We Address



\- Technical information is spread across different PDF documents.

\- Students may find technical concepts difficult to understand.

\- Manual calculations take additional time.

\- Finding specific information in long datasheets can be challenging.



\*\*Our Solution:\*\*



A single AI-powered platform that retrieves technical information and performs useful calculations.



\*\*Speaking Notes:\*\*



Students often use different datasheets and technical documents for their studies. Finding the correct information takes time. Our application provides one platform where users can ask technical questions and perform calculations.



\## Slide 3 – Project Objectives

\*\*Presenter: Rafi Haider | 1 Minute\*\*



\### Main Objectives



1\. Develop an interactive technical assistant.

2\. Implement Retrieval-Augmented Generation.

3\. Retrieve relevant information from PDF documents.

4\. Integrate AI Agent tools.

5\. Perform electronics-related calculations.

6\. Provide an easy-to-use Streamlit interface.



\*\*Speaking Notes:\*\*



Our main objective was to combine document retrieval and AI tools in one application. We wanted to make technical information easier to access and provide calculation functionality through a simple interface.



\## Slide 4 – System Architecture

\*\*Presenter: Rafi Haider | 1 Minute 20 Seconds\*\*



\### Main System Components



1\. User Interface – Streamlit

2\. AI Agent – Understands user requests and selects tools.

3\. RAG System – Retrieves relevant document information.

4\. Technical Documents – PDF datasheets and references.

5\. MCP Tools – Perform calculations and save notes.

6\. Response – Displays the answer to the user.



\*\*Speaking Notes:\*\*



The user enters a question through the Streamlit interface. The AI Agent processes the request and decides whether document retrieval or a calculation tool is needed. The RAG system searches relevant technical documents, while calculation tools perform mathematical operations. Finally, the application displays the response.



\## Slide 5 – RAG Implementation

\*\*Presenter: Rafi Haider | 1 Minute\*\*



\### Retrieval-Augmented Generation



Our RAG pipeline includes:



\- PDF loading and text extraction.

\- Text chunking.

\- Embedding generation.

\- BM25 keyword search.

\- Hybrid retrieval.

\- Relevant information retrieval.



\*\*Technical Documents:\*\*

\- HC-SR04 Datasheet

\- ESP32-S3 Datasheet

\- OpenCV Computer Vision

\- TB6612FNG Datasheet



\*\*Speaking Notes:\*\*



RAG allows our application to retrieve information from technical documents before generating an answer. We extract PDF text, divide it into smaller chunks, generate embeddings, and use keyword and hybrid search to find relevant content.



\## Slide 6 – AI Agent and MCP Tools

\*\*Presenter: Muhammed Bilal | 1 Minute\*\*



\### Integrated AI Tools



| Tool | Purpose |

|---|---|

| search\_documents | Search technical PDF documents |

| calculate\_ohms\_law | Calculate voltage, current, or resistance |

| calculate\_current\_from\_voltage\_resistance | Calculate current and power |

| calculate\_hcsr04\_distance | Calculate ultrasonic sensor distance |

| save\_calculation\_note | Save calculation results |



\*\*Speaking Notes:\*\*



Our AI Agent uses tools to perform specific tasks. For example, it can search technical documents, calculate electrical values, calculate distance using the HC-SR04 sensor, and save calculation notes. These tools make the application more useful than a basic question-answering system.



\## Slide 7 – Application Demonstration

\*\*Presenter: Rafi Haider | 1 Minute 20 Seconds\*\*



\### Main Application Functions



Demonstrate the following:



1\. Ask a question about the HC-SR04 sensor.

2\. Show the retrieved document sources.

3\. Ask an Ohm's Law calculation question.

4\. Demonstrate an HC-SR04 distance calculation.

5\. Show the calculation note-saving functionality.



\*\*Example Calculation:\*\*



Given:



\- Voltage = 12 V

\- Resistance = 6 Ω



Using Ohm's Law:



I = V / R



I = 12 / 6 = 2 A



Power:



P = V × I = 12 × 2 = 24 W



\*\*Speaking Notes:\*\*



This is our working application. Here, users can ask questions about technical documents. The system can retrieve relevant information and display sources. It can also perform electrical calculations and save calculation notes.



\## Slide 8 – Testing and Evaluation

\*\*Presenter: Muhammed Bilal | 1 Minute\*\*



\### Internal Testing



\- 15 internal test cases were performed.

\- Tested document retrieval.

\- Tested electrical calculations.

\- Tested ultrasonic distance calculations.

\- Tested AI Agent tools.

\- Tested calculation note saving.



\### Issues Identified



\- Some technical answers contained inaccuracies.

\- One OpenCV thresholding question was not answered successfully.

\- Sources were missing in one combined test.

\- Some mathematical formatting needed improvement.



\*\*Formal Evaluation Status:\*\*



Five independent user sessions and SUS questionnaire evaluation remain pending. No formal user evaluation score is claimed yet.



\*\*Speaking Notes:\*\*



We performed 15 internal test cases to check the main application features. The calculation and note-saving tools worked in the tested cases. We also identified some limitations in document retrieval, answer accuracy, and mathematical formatting. Formal evaluation with five independent users is still pending.



\## Slide 9 – Team Contributions and Future Improvements

\*\*Presenter: Khuaima Ahmad | 1 Minute\*\*



\### Team Contributions



| Member | Contribution |

|---|---|

| Rafi Haider | MVP development, application integration, and internal testing |

| Muhammed Bilal | Evaluation, performance analysis, and testing observations |

| Khuaima Ahmad | Documentation and presentation |



\### Future Improvements



\- Improve retrieval accuracy.

\- Improve technical answer reliability.

\- Display sources consistently.

\- Improve mathematical formatting.

\- Complete formal user evaluation.

\- Deploy after final testing.



\*\*Speaking Notes:\*\*



Our team divided the project responsibilities among development, evaluation, and documentation. In the future, we plan to improve retrieval accuracy, complete formal user evaluation, and deploy the application after final testing.



\## Slide 10 – Conclusion

\*\*Presenter: Khuaima Ahmad | 40 Seconds\*\*



\### Conclusion



\- Developed an AI-powered technical assistant.

\- Integrated RAG and AI Agent tools.

\- Connected technical PDF documents.

\- Implemented electronics calculation tools.

\- Created an interactive Streamlit application.

\- Completed 15 internal test cases.



\*\*Thank You!\*\*



Questions and Answers



\*\*Speaking Notes:\*\*



In conclusion, our project combines RAG technology and AI Agent tools to help students access technical information and perform electronics calculations. We have developed and internally tested the main application functionality. Thank you for your attention. We are ready for your questions.



\---



\# 3-Minute Q\&A Preparation



\### Q1. What is RAG?

\*\*Answer:\*\* RAG stands for Retrieval-Augmented Generation. It retrieves relevant information from external documents and uses that information to generate answers.



\### Q2. Why did you use Streamlit?

\*\*Answer:\*\* Streamlit provides a simple way to create an interactive web application using Python.



\### Q3. What is BM25?

\*\*Answer:\*\* BM25 is a keyword-based search algorithm that ranks documents according to how relevant their words are to a search query.



\### Q4. What is hybrid search?

\*\*Answer:\*\* Hybrid search combines keyword-based search and semantic search to improve document retrieval.



\### Q5. What is an AI Agent?

\*\*Answer:\*\* An AI Agent is a system that can understand a task, select an appropriate tool, execute it, and use the result to respond.



\### Q6. What is MCP?

\*\*Answer:\*\* MCP stands for Model Context Protocol. It provides a standard way for AI applications to communicate with external tools and resources.



\### Q7. Which documents are used in the project?

\*\*Answer:\*\* HC-SR04, ESP32-S3, OpenCV, and TB6612FNG technical documents.



\### Q8. How many internal tests were performed?

\*\*Answer:\*\* We performed 15 internal test cases covering document retrieval, calculations, and AI Agent functionality.



\### Q9. What are the current limitations?

\*\*Answer:\*\* Some retrieval inaccuracies, missing sources in one combined test, and mathematical formatting issues were identified.



\### Q10. What is the future scope?

\*\*Answer:\*\* Improving retrieval accuracy, completing formal user evaluation, improving the interface, and deploying the application.



\---



\*\*Presentation Reminder:\*\*



\- Total presentation time: 10 minutes.

\- Q\&A time: 3 minutes.

\- Rafi: Development and application demonstration.

\- Bilal: AI Agent tools and evaluation.

\- Khuaima: Team contributions, documentation, and conclusion.



\*\*Note:\*\* The presentation describes completed internal work separately from pending formal evaluation and deployment.

