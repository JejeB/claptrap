# Claptrap backend code

Apt packages

```
sudo apt install libasound2-dev
```

Python 3 Package
```
python3 venv .env
source .env/bin/activate
pip install -r requirements.txt
```


# Claptrap listening device

https://github.com/ggml-org/whisper.cpp




# Claptrap "thinking" device 
Server run on https://github.com/ggml-org/llama.cpp

```bash
./install_lamacpp.sh
./lib/llama-b7410/llama-server -hf TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF:Q4_K_M
```


# Claptrap speaking device
https://github.com/OHF-Voice/piper1-gpl


# TODO
* Init LLM reply with python
* Create small dataSet
* Fine tune model with data set
* Dev speaking reply
* Train model for speaking
* Dev listening model
* Optimising with streaming