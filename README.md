# Steps on **Setup** and  **contributing**
 ## **Project Setup**
1. **create a virtual environment** 
    ```bash
   python -m venv .venv
2. **activate the virtual environment** 
  - (on **windows**)
      ```bash
       .your_env\Scripts\activate
  - on WSL or Linux:
     ```bash
      source your_env/bin/activate
3. **install dependencies**
    ```bash
    pip install -r requirements.txt
4. **run the server**
    1. create an output folder in the root directory
    ```bash
     mkdir -p Remorph/outputs
  2. run the serve
     ```bash
      python -m uvicorn src.api.main:app --reload --port 8080
5. **Visit the URL to explore the API.**
[REMORPH](http://127.0.0.1:8080/docs)
<img width="926" height="415" alt="remorph api" src="https://github.com/user-attachments/assets/8460dabe-c9ad-44b6-b9fa-5880bd3c0745" />
## 🤝 Contributing to Remorph
 contributions are welcomed to Remorph! Whether you're fixing bugs, adding features, or improving documentation, your input helps make this project stronger.

### Installation steps
1. Fork the repo
2. Clone the repo:
```bash
git clone https://github.com/kehn-Marv/Remorph/remorph.git
cd remorph
