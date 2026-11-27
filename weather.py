from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from typing import Literal
@tool

def weather(location:str,unit:Literal['celsius','farinite']='celsius'):
 'please do chose your ans'
 return f'{location} weather is {unit}'
city=input('enter the city')
#forc=input('enter the choise of wheather you want cicelsiusty or ai')


ai=ChatOllama(

    model='mistral:7b'
)

ans=ai.invoke([HumanMessage(content=f'find the weather of {city} in celsius'),
    SystemMessage(content='you are a weather reporter')]
          )
print(ans)