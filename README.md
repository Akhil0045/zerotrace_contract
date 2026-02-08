Certificate of Data Destruction Validation System
A Blockchain-based solution for generating, issuing, verifying, and downloading tamper-proof Certificates of Data Destruction. This system ensures that device destruction records are immutable and easily verifiable.

🚀 Features
Immutable Records: Uses Ethereum smart contracts to store certificate details (Device Serial, Model, Destruction Method).
Decentralized Storage: Stores certificate PDFs on IPFS via Pinata for secure, distributed access.
Dual Verification: Verify certificates by uploading the PDF or entering the Certificate ID.
Easy Access: Download verified certificates directly from the verification page.
Modern UI: Built with Streamlit for a responsive and intuitive user experience.
🛠 Prerequisites
Ensure you have the following installed:

Node.js (v16+) & npm
Python (v3.9+)
Ganache CLI (Global install recommended)
npm install -g ganache-cli
⚙️ Installation & Setup
Clone the Repository


cd Certificate-Validation-System
Install Python Dependencies It is recommended to use a virtual environment.

pip install -r application/requirements.txt
Configure Environment Variables Create a .env file in the root directory (see .env.example or below):

PINATA_API_KEY="<Your Pinata Key>"
PINATA_API_SECRET="<Your Pinata Secret>"

1. Start the Blockchain
Start ganache-cli on port 8547.

ganache-cli -h 127.0.0.1 -p 8547
> Note: We use port 8547 to avoid conflicts with other default services.

2. Deploy Smart Contracts
Use the manual deployment script to deploy contracts to the local blockchain.

python deploy_manual.py
This script handles deployment and updates the deployment_config.json file automatically.

3. Start the Web App
Run the Streamlit application.

python -m streamlit run application/app.py
📖 Usage Guide
Institute (Generator)

Navigate to Generate Certificate.
Enter Device Details:
Device Serial Number
Device Model
Destruction Method (e.g., Shredding, Degaussing)
Click Generate.
Copy the Certificate ID once generated.
Verifier
Navigate to Verify Certificate.
Choose verification method:
By ID: Paste the Certificate ID.
By PDF: Upload the certificate file.
Click Validate.
If valid, you will see the device details and a Download Certificate button.
🔧 Troubleshooting
"Connection Refused" / Web3 Error:

Ensure ganache-cli is running on port 8547.
Run python deploy_manual.py again to ensure the app is pointing to the correct contract address.
"Invalid Certificate ID":

Ensure you are using a Certificate ID generated on the current running blockchain session. Restarting Ganache resets the chain.
"Index Out of Range":

This issue has been fixed in the latest update. Ensure you have the latest streamlit_utils.py.
📜 License
This project is licensed under the MIT license.
