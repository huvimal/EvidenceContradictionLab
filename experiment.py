from common import *

def conflicts(facts):
    output=[]
    for i,a in enumerate(facts):
        for b in facts[i+1:]:
            if (a['entity'],a['field'],a['time'])==(b['entity'],b['field'],b['time']) and a['value']!=b['value']:
                output.append({'a':a['id'],'b':b['id'],'entity':a['entity'],'field':a['field'],'time':a['time']})
    return output
def run():
    facts=[{'id':'a','entity':'queue','field':'state','time':10,'value':'up'}, {'id':'b','entity':'queue','field':'state','time':10,'value':'down'},
           {'id':'c','entity':'queue','field':'state','time':11,'value':'down'}, {'id':'d','entity':'cache','field':'state','time':10,'value':'down'}]
    found=conflicts(facts)
    return {'conflicts':found,'checks':[check(len(found)==1 and found[0]['a']=='a' and found[0]['b']=='b','Only same-entity same-field same-time disagreement flagged'),check(not conflicts([facts[0],facts[2]]),'Time-separated state changes are not contradictions')],
            'scope':'Typed-fact consistency checks for authored retrieval evidence. Does not extract facts from prose or infer natural-language contradiction like an LLM claim auditor.'}
