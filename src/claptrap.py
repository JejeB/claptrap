import requests
import yaml
from pathlib import Path


CONFIG_PATH = Path(__file__).with_name("config.yml")


def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run():
    print("--------------CLAPTRAP BOOTING -----------")
    conf = load_config()
    print("Language model: " + conf["llm"]["model"])
    print("Running on: " + conf["llm"]["base_url"])
    messages = [{"role": "system", "content": conf["llm"]["system_prompt"]}]
    
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        messages.append({"role": "user", "content": user_input})
        try:
            reply = talk(conf, messages)
        except Exception as e:
            print(f"Error calling server: {e}")
            messages.pop()
            continue
        messages.append({"role": "assistant", "content": reply})
        print(f"Assistant: {reply}\n")
    
def talk(conf, messages):
    base_url = conf["llm"]["base_url"].rstrip("/")
    chat_url = f"{base_url}/v1/chat/completions"
    model = conf["llm"]["model"]

    temperature = conf["llm"].get("temperature", 0.7)
    max_tokens = conf["llm"].get("max_tokens", 512)

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    resp = requests.post(chat_url, json=payload, timeout=300)
    resp.raise_for_status()
    data = resp.json()
    return data["choices"][0]["message"]["content"]  



    
if __name__ == "__main__":
    run()