# ChatBot-RAG

this is a minimal implementaion of the RAG model for question answering.

## Requirements 
python 3.8 or later

### Install python using Miniconda 
1. Download Miniconda installer:
   ```bash
   wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O ~/miniconda.sh
   ```
2. Run the installer:
   ```bash
    ~/miniconda.sh -b -u -p HOME/miniconda3
   ```
3. Initialize the environment:
  ```bash
   export PATH="HOME/miniconda3/bin:$PATH"
   ```
4. Verify installation:
   ```bash
   conda --version
   ```
5. (Optional)Auto-activate base environment on terminal start:
   ```bash
   conda config --set auto_activate_base true
   ```
## Installation

### Install required packages
   ```bash
   pip install -r requirements.txt
   ```
### setup the environment variables
   ```bash
   cp .env.examole .env
   ```
   set your environment variables in the `.env` file. like `OPENAI-API-KEY` value.
## run the fast api server
  ```bash
  uvicorn main:app --reload --host 0.0.0.0 --port 5000
  ```
  ## postman collection
  download the postman collection from [\assets\rag-app.postman_collection.json](\assets\rag-app.postman_collection.json)

