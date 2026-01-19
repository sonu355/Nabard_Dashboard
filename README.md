📊 Mapping Analysis Command Center
A high-performance, local-first web application designed to automate the validation of financial data mapping. This tool cross-references Mapping Master Files with Data Templates to instantly identify reporting gaps across multiple sources (BW/DW).

🚀 Key Features
Automated Validation: Instantly compares "What should be there" (Mapping) vs "What is there" (Template).

Source Toggling: Seamlessly switch between Business Warehouse (BW) and Data Warehouse (DW) views.

Time-Series Analysis: Robust handling of data from 2024, 2025, and 2026 with intelligent date parsing.

Instant Health Scoring: Real-time KPI calculations showing percentage of data completeness.

Audit-Ready Exports: One-click generation of Excel and PDF reports with dynamic naming conventions (e.g., State_Source_Year_Mapping.pdf).

Local Privacy: All data processing happens on your local machine; no data is ever uploaded to a third-party cloud.

🛠️ Technical Stack
Backend: Python 3.x, FastAPI (High-performance web framework).

Data Engine: Pandas & OpenPyXL (Complex Excel merging and transformation).

Frontend: HTML5, Tailwind CSS (Modern UI), and JavaScript (ES6+).

Communication: WebSockets (Real-time data streaming).

Export Libraries: SheetJS (Excel) and jsPDF (PDF).

📋 Prerequisites
Ensure you have Python installed. You will need to install the following dependencies:

Bash
pip install fastapi uvicorn pandas openpyxl
🏃 Quick Start
Clone or Download: Save main.py and index.html into a single folder.

Run the Server:

Bash
python main.py
Launch the App: Open your browser and navigate to: http://127.0.0.1:8080

Initialize: Upload your four core Excel files (Templates and Mapping) to unlock the Command Center.

📂 File Requirements
The system requires four specific Excel inputs to function:

BW/DW Templates: The actual data files containing state-wise quarterly metrics.

BW/DW Mappings: The "Source of Truth" files defining which metrics are required for each state.

🛡️ Data Security
This application is designed for Enterprise Privacy.

Localhost Execution: The server runs on 127.0.0.1, meaning the data never leaves your internal network.

In-Memory Processing: Data is processed in real-time and not stored in a persistent database, reducing the risk of data leaks.
