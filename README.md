# mini-rag
This is minimal implemetation

## Requirements
-Python 3.8 or later

# Install Python using MiniConda
Download and install MiniConda from here
Create a new environment using the following command:
$ conda create -n mini-rag python=3.8
Activate the environment:
$ conda activate mini-rag


# Installation
Install the required packages
pip install -r requirements.txt


#  Setup the environment variables
cp .env.example .env


# Run fastAPI server
uvicorn main:app --reload --host 0.0.0.0 --port 5000