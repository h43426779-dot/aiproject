import langchain_core.tools as lct
import langchain_community.utilities as lcu
import langgraph as lang
from langchain_community.utilities import SQLDatabase
from dataclasses import dataclass
import langchain.agents as lg
import ollama

from langgraph.runtime import get_runtime

hell=lcu.SQLDatabase.from_uri("mysql+pymysql://harsh:123456@localhost:3306/collage")
@dataclass()
class RuntimeContext:
    hell: SQLDatabase

@lct.tool()
def agent (s:str):
    runtime=get_runtime(RuntimeContext)
    hell=runtime.context.hell
    try :
        hell.run(s)
    except Exception as e:
        return f'error as e'

system_promt=('you are a sql db create with a experence of 5years '
              'rules'
              '1 if i error occures do fix it snd recheck the query and user question')

la=ollama.list()
vab=([])
for i in la.models:

    vab.append(i.model)

lise=[]
for i,j in enumerate(vab,start=1):
    lap=(i,j)

    lise.append(lap)

print(vab)
r=int(input('enter yhe agent'))
agent=lg.create_agent(
    model=r,
    system_promt=system_promt,
    tool=[agent],
    context_schema=RuntimeContext
)
question=input('create a table with name student with rolenumber marks total mark and paractile marks list role number as primary key list of student are 1th rolenumber and write his name as has ,akes as 60 practile marks 60 and total mark 120')
for step in agent(
        {'message':question},
        context=RuntimeContext,
    stream_mode='update'
):
    set['message'] [-1].pretty_print()