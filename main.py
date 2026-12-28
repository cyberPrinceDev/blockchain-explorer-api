# Import the required libraries

import os
from dotenv import load_dotenv
from web3 import Web3


# Load environment variables from our .env file
load_dotenv()


# Retrieve our Sepolia RPC URL
rpc_url = os.getenv("SEPOLIA_RPC_URL")


# Connect to Ethereum using Web3
web3 = Web3(Web3.HTTPProvider(rpc_url))


# Check if the connection was successful
if web3.is_connected():

    print("Successfully connected to Ethereum!")

    # Get the current network chain ID
    chain_id = web3.eth.chain_id

    # Get the latest block number
    latest_block = web3.eth.block_number

    print(f"Network Chain ID: {chain_id}")
    print(f"Latest Block Number: {latest_block}")

else:

    print("Connection failed. Check your RPC URL.")