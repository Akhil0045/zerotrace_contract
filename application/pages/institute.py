import inspect

if not hasattr(inspect, 'getargspec'):
    inspect.getargspec = inspect.getfullargspec

import streamlit as st
from pathlib import Path
import requests
import json
import os
from dotenv import load_dotenv
import hashlib
from utils.cert_utils import generate_certificate
from utils.streamlit_utils import view_certificate
from connection import contract, w3
from utils.streamlit_utils import hide_icons, hide_sidebar, remove_whitespaces

st.set_page_config(layout="wide", initial_sidebar_state="collapsed")
hide_icons()
hide_sidebar()
remove_whitespaces()

load_dotenv()

api_key = os.getenv("PINATA_API_KEY")
api_secret = os.getenv("PINATA_API_SECRET")


def upload_to_pinata(file_path, api_key, api_secret):
    # Set up the Pinata API endpoint and headers
    pinata_api_url = "https://api.pinata.cloud/pinning/pinFileToIPFS"
    headers = {
        "pinata_api_key": api_key,
        "pinata_secret_api_key": api_secret,
    }

    # Prepare the file for upload
    with open(file_path, "rb") as file:
        files = {"file": (file.name, file)}

        # Make the request to Pinata
        response = requests.post(pinata_api_url, headers=headers, files=files)

        # Parse the response
        result = json.loads(response.text)

        if "IpfsHash" in result:
            ipfs_hash = result["IpfsHash"]
            print(f"File uploaded to Pinata. IPFS Hash: {ipfs_hash}")
            return ipfs_hash
        else:
            print(f"Error uploading to Pinata: {result.get('error', 'Unknown error')}")
            return None


options = ("Generate Certificate", "View Certificates")
selected = st.selectbox("", options, label_visibility="hidden")

if selected == options[0]:
    form = st.form("Generate-Certificate")
    device_serial = form.text_input(label="Device Serial Number")
    device_model = form.text_input(label="Device Model")
    destruction_method = form.selectbox(
        label="Destruction Method",
        # options=["NIST 800-88 Purge", "Physical Destruction", "Cryptographic Erase", "Block Erase"]
         options=["Firmware Erase", "Overwrite -Zerofill", "Cryptographic Write", "Cryptographic Erase"]
    )

    submit = form.form_submit_button("Generate Certificate")
    if submit:
        pdf_file_path = "certificate.pdf"
        base_dir = Path(__file__).parent.parent.parent
        institute_logo_path = str(base_dir / "assets/zerotrace.png")
        print(f"DEBUG: Calculated logo path: {institute_logo_path}")
        print(f"DEBUG: File exists: {os.path.exists(institute_logo_path)}")
        
        # Generate hash/ID first (or generic unique ID)
        # We can use Serial + Model + Method as the unique data to hash
        data_to_hash = f"{device_serial}{device_model}{destruction_method}".encode('utf-8')
        certificate_id = hashlib.sha256(data_to_hash).hexdigest()

        generate_certificate(pdf_file_path, device_serial, device_model, destruction_method, institute_logo_path)

        # Upload the PDF to Pinata
        ipfs_hash = upload_to_pinata(pdf_file_path, api_key, api_secret)
        os.remove(pdf_file_path)

        # Smart Contract Call
        # generateCertificate(certificate_id, device_serial, device_model, destruction_method, ipfs_hash)
        contract.functions.generateCertificate(
            certificate_id, 
            device_serial, 
            device_model, 
            destruction_method, 
            ipfs_hash
        ).transact({'from': w3.eth.accounts[0]})
        
        st.success(f"Certificate successfully generated with Certificate ID: {certificate_id}")

# else:
#     form = st.form("View-Certificate")
#     certificate_id = form.text_input("Enter the Certificate ID")
#     submit = form.form_submit_button("Submit")
#     if submit:
#         try:
#             view_certificate(certificate_id)
#         except Exception as e:
#             st.error("Invalid Certificate ID!")
        
