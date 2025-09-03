# Steps on **Setup** and  **contributing**
 ## **Project Setup**
1. **create a virtual environment** 

   ` python -m venv .venv

2. **activate the virtual environment** 
  - (on **windows**)
        ' .your_env\Scripts\activate
  - on WSL or Linux:
        ' source your_env/bin/activate
3. **install dependencies**
    ' pip install -r requirements.txt
4. **run the server**

   ' python -m uvicorn src.api.main:app --reload --port 8080
5. **Visit the URL to explore the API.**
[REMORPH](http://127.0.0.1:8080/docs)

## 🤝 Contributing to Remorph
contributions are welcomed to Remorph! Whether you're fixing bugs, adding features, or improving documentation, your input helps make this project stronger.
### Installation
1. Fork the repo
2. Clone the repo:
```bash
git clone https://github.com/yourusername/remorph.git
cd remorph