import pymupdf as puf

import ollama
la=ollama.list()
vab=([])
for i in la.models:

    vab.append(i.model)

lise=[]
for i,j in enumerate(vab,start=1):
    lap=(i,j)

    lise.append(lap)

path=puf.open('/home/harsh/Downloads/Hyprland_Setup_Progress_Report.pdf')
t='\n'.join(page.get_text() for page in path)

print(lise)

cho=int(input('please chouse you model'))

roles=input('if you want the ai to give you ans type user if you want ai to learn from you type system')
while True:
    q=input('please enter your question if you want to exit please type q')
    #if q==q:
    #    break


    ai=ollama.chat(
        model=lise[cho-1][1],
        messages=[{
            'role': 'system',
            'content': t},
            {'role':roles ,
            'content':q
        }],
        options={
            "temperature": 0.3
                 }
    )

    print(ai.message.content)


