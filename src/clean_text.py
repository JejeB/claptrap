from ollama import chat
from ollama import ChatResponse, generate

def parse_clapline():
    with open("facefxhinttext.ini") as f:
        with open("raw_setences", 'w') as out_file:
            for l in f.readlines():
                splited = l.split("=")
                if "Claptrap" in splited[0]:
                    out_file.write(splited[1])
    
    
def gen_reply():
    model = 'gemma3:1b'
    quote = "Minion, you may wonder why I don't just take a replacement eye from one of these broken Claptraps. Two reasons: firstly, because me and my eye have been through a lot. Secondly, because shut up."
    ass = 'Here a claptrap line (XXX), give me what could have been the lines before this one : '.replace("XXX",quote)
    messages = [
  {
    'role': 'user',
    'content': ass,
  },
]
    response = chat(model,messages=messages,options={
    'num_predict': 200,
    'temperature': 0.9,
    'stop': ['<EOT>'],
  },)
    print(response['message']['content'])
    
gen_reply()