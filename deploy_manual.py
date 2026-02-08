import inspect

if not hasattr(inspect, 'getargspec'):
    inspect.getargspec = inspect.getfullargspec

import json

import os
from web3 import Web3
from pathlib import Path

def deploy():
    # Connect to Ganache
    w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8547'))
    if not w3.isConnected():
        print("Failed to connect to Ganache.")
        return

    w3.eth.default_account = w3.eth.accounts[0]

    # Load artifacts
    base_dir = Path(__file__).parent
    cert_json_path = base_dir / 'build/contracts/Certification.json'
    
    if not cert_json_path.exists():
        print(f"Error: {cert_json_path} not found. Ensure you are in the project root.")
        return

    with open(cert_json_path, 'r') as f:
        cert_data = json.load(f)
        abi = cert_data['abi']
        bytecode = cert_data['bytecode']

    # Deploy
    Certification = w3.eth.contract(abi=abi, bytecode=bytecode)
    print("Deploying contract...")
    try:
        tx_hash = Certification.constructor().transact()
        tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        
        contract_address = tx_receipt.contractAddress
        print(f"Contract deployed at: {contract_address}")

        # Save to deployment_config.json
        config_path = base_dir / 'deployment_config.json'
        with open(config_path, 'w') as f:
            json.dump({"Certification": contract_address}, f)
        print(f"Updated {config_path}")
    except Exception as e:
        print(f"Deployment failed: {e}")

if __name__ == "__main__":
    deploy()
