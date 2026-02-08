Certificate of Data Destruction Validation System

A blockchain-based solution for generating, issuing, verifying, and downloading tamper-proof Certificates of Data Destruction.
This system ensures device destruction records are immutable, transparent, and verifiable — ideal for audits and compliance.

🔗 Repo: https://github.com/Akhil0045/zerotrace_contract/

🚀 Key Features

Immutable Records:
All certificate metadata (Serial, Model, Method) is stored on the Ethereum blockchain.

Decentralized Storage:
Certificate PDFs are hosted on IPFS via Pinata for persistent and distributed access.

Dual Verification:
Certificates can be verified by:

Certificate ID

Uploading the certificate PDF

Downloadable Certificates:
Once verified, users can download the certificate directly.

Streamlit UI:
A modern, responsive interface built with Streamlit.

🛠 Prerequisites

Install the following:

Node.js (v16+)

Python (v3.9+)

Ganache CLI

npm install -g ganache-cli

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/Akhil0045/zerotrace_contract.git
cd zerotrace_contract

2️⃣ Python dependencies

Create a virtual environment optional but recommended:

pip install -r application/requirements.txt

3️⃣ Configure environment variables

Create a .env file in the root directory:

PINATA_API_KEY="<Your Pinata API Key>"
PINATA_API_SECRET="<Your Pinata Secret>"

🔗 Blockchain Deployment
4️⃣ Start Ganache (Local blockchain)
ganache-cli -h 127.0.0.1 -p 8547


(Keep this terminal open — this simulates your blockchain)

5️⃣ Deploy Smart Contracts

In a separate terminal:

python deploy_manual.py


This deploys your contract and updates deployment_config.json with the deployed address.

🖥️ Running the App
6️⃣ Start the UI
python -m streamlit run application/app.py

📖 Usage Guide
🏢 For Certificate Generator

Go to Generate Certificate

Enter:

Device Serial Number

Device Model

Destruction Method (e.g., Shredding)

Click Generate

Save the generated Certificate ID

🔍 For Certificate Verifier

Go to Verify Certificate

Choose:

By ID → Enter Certificate ID

By PDF → Upload certificate

Click Validate

If valid: view details and download the certificate.

🔧 Troubleshooting
❌ Connection Refused / Web3 Error

✔ Ensure Ganache is running on port 8547
✔ Re-deploy:

python deploy_manual.py

❌ Invalid Certificate ID

Certificate IDs are only valid for the current session of Ganache. If Ganache restarts, the chain resets.

❌ Index Out of Range

Fixed in latest versions — make sure your local copy has the latest streamlit_utils.py.

📜 License

This project is licensed under the MIT License.
