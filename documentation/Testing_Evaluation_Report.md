\# Week 12 – Testing and Evaluation Report

\## Electronics \& Robotics Help Desk – AI-Powered Technical Assistant



\### 1. Introduction



The purpose of testing was to evaluate the functionality, accuracy, document retrieval, and AI agent tools of the Streamlit-based Electronics \& Robotics Help Desk application.



Testing was performed internally by the project developer using technical questions related to electronics, robotics, and computer vision.



\### 2. Testing Summary



A total of 15 test cases were performed.



| Test | Feature Tested | Result |

|---|---|---|

| 1 | HC-SR04 explanation and document retrieval | Successful |

| 2 | Ohm's Law – Current and Power | Successful |

| 3 | Resistance and Power calculation | Successful |

| 4 | HC-SR04 distance calculation | Successful |

| 5 | ESP32-S3 main features retrieval | Partial – answer inaccuracies |

| 6 | OpenCV introduction and applications | Successful |

| 7 | TB6612FNG purpose and control pins | Successful |

| 8 | Save Calculation Note agent tool | Successful |

| 9 | Ohm's Law – 9V battery calculation | Successful |

| 10 | HC-SR04 technical specifications | Successful |

| 11 | ESP32-S3 CPU cores and clock frequency | Successful |

| 12 | OpenCV image thresholding | Unsuccessful – answer not found |

| 13 | OpenCV feature detection | Successful |

| 14 | TB6612FNG STBY pin functionality | Successful |

| 15 | Combined document retrieval and distance calculation | Partial – sources missing |



\### 3. AI Agent Tool Testing



The following tools were verified during testing:



\- `search\_documents` – retrieved relevant PDF content.

\- `calculate\_ohms\_law` – performed electrical calculations.

\- `calculate\_current\_from\_voltage\_resistance` – calculated current and power.

\- `calculate\_hcsr04\_distance` – calculated ultrasonic sensor distance.

\- `save\_calculation\_note` – successfully saved a calculation note.



The note-saving operation returned the status `saved` and confirmed successful completion.



\### 4. Issues Identified



The following issues were observed during testing:



1\. \*\*Answer Accuracy:\*\* Some ESP32-S3 feature descriptions contained technical inaccuracies.

2\. \*\*Retrieval Limitations:\*\* The OpenCV thresholding question did not receive a useful answer despite retrieved document pages.

3\. \*\*Missing Sources:\*\* The combined HC-SR04 question produced a correct calculation but did not display retrieved document sources.

4\. \*\*Response Formatting:\*\* Some mathematical expressions were not displayed clearly in the Streamlit interface.

5\. \*\*Repeated Content:\*\* One test response included the previous calculation answer along with the new answer.



\### 5. Prioritized Improvements



| Priority | Improvement |

|---|---|

| High | Improve retrieval accuracy and answer grounding. |

| High | Ensure document-based questions display relevant sources. |

| Medium | Improve mathematical expression formatting. |

| Medium | Reduce repeated content in responses. |

| Medium | Improve handling of questions with insufficient document information. |



\### 6. User Evaluation Status



The 15 tests above represent internal developer testing.



The formal evaluation involving five independent user sessions and the System Usability Scale (SUS) questionnaire has not yet been completed.



Therefore, no formal SUS score, five-user success rate, or participant satisfaction result is reported.



\### 7. Conclusion



The internal testing demonstrated that the application can perform electrical calculations, retrieve technical information from PDF documents, and execute AI agent tools.



The calculation and note-saving functions worked successfully in the tested cases. However, some document retrieval and answer-generation issues were identified.



Further improvements and formal user evaluation are required before final deployment.



\---



\*\*Project:\*\* Electronics \& Robotics Help Desk – AI-Powered Technical Assistant  

\*\*Testing Phase:\*\* Week 12  

\*\*Testing Type:\*\* Internal Functional Testing  

\*\*Total Test Cases:\*\* 15

