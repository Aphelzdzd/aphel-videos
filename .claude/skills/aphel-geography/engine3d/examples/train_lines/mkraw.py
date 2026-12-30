import json,subprocess
ID='SESSION_ID';o=None
def walk(x):
    global o
    if isinstance(x,str):
        if ID in x and x.lstrip().startswith('{'):
            try: walk(json.loads(x))
            except Exception: pass
    elif isinstance(x,dict):
        if x.get('media') and x.get('generation_links') and x['media'][0].get('words'): o=x
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for l in open('TRANSCRIPT.jsonl'):
    if ID in l: walk(json.loads(l))
subprocess.run(['curl','-sS','--fail','-o','voice_full.mp3',o['generation_links'][0]['fallback_download_url']],check=True)
R=[x for x in o['media'][0]['words'] if x['text'][0]!='['];ST=['Saan','LRT-1!','Dadaan','Alam','LRT-2!','Dadaan','Alam','MRT-3!','Sinusundan','Alam','Ikaw,'];out=[];i=0;li=-1
J={('LRT','One!'):'LRT-1!',('LRT','Two!'):'LRT-2!',('MRT','Three!'):'MRT-3!'}
while i<len(R):
    k=J.get((R[i]['text'],R[i+1]['text'])) if i+1<len(R) else None;e=R[i+1] if k else R[i];x=dict(text=k or R[i]['text'],start=R[i]['start'],end=e['end']);i+=2 if k else 1
    if li+1<len(ST) and x['text']==ST[li+1]: li+=1
    x['l']=li;out.append(x)
assert li==10,li
json.dump(out,open('rawwords.json','w'),ensure_ascii=False)
