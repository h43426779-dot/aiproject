from dataclasses import dataclass


from langchain_core.messages import (
    HumanMessage , AIMessage , SystemMessage
)
from langchain_ollama import ChatOllama
chat=ChatOllama(
    model='qwen2.5:3b'

)




sys=SystemMessage(
    content='you are a hi engener with 20year of experence'
)

ai=AIMessage(
    content='hi boss may i help you in you coding work just ask '
)
hystory = []
hystory.append(
    sys
)
while True:
    ace = input(
        'please enter your q to exut press l'
    )
    if ace.lower() == 'l':
        break

    user2 = HumanMessage(
        content=ace
    )
    hystory.append(user2)
    ans=chat.invoke(
    hystory
    )
    print(
        ans.content
    )
    hystory.append(
        ans
                   )

