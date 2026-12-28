import json,os,urllib.request
from html import escape
Q='''query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{stargazerCount languages(first:10){edges{size node{name}}}}}}}'''
req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':Q,'variables':{'u':os.environ['GH_USER']}}).encode(),{'Authorization':'bearer '+os.environ['GH_TOKEN']})
u=json.load(urllib.request.urlopen(req,timeout=30))['data']['user']
repos=u['repositories'];cal=u['contributionsCollection']['contributionCalendar']
langs={}
for r in repos['nodes']:
    for e in r['languages']['edges']:langs[e['node']['name']]=langs.get(e['node']['name'],0)+e['size']
total=sum(langs.values()) or 1
out=[]
def t(x,y,s,c='#E5E5E5'):out.append(f'<text x="{x}" y="{y}" fill="{c}" xml:space="preserve">{escape(str(s))}</text>')
t(30,45,f"REPOS PÚBLICOS: {repos['totalCount']}    STARS: {sum(r['stargazerCount'] for r in repos['nodes'])}    CONTRIBUIÇÕES (12 meses): {cal['totalContributions']}",'#FFF')
for i,(n,v) in enumerate(sorted(langs.items(),key=lambda x:-x[1])[:6]):
    k=round(v/total*30);t(30,90+i*30,f"{n:<14}[{'#'*k}{'.'*(30-k)}] {v/total*100:5.1f}%",'#BDBDBD')
weeks=[sum(d['contributionCount'] for d in w['contributionDays']) for w in cal['weeks']]
mx=max(weeks) or 1
t(30,295,'ATIVIDADE SEMANAL','#777')
for i,v in enumerate(weeks):
    h=max(2,v/mx*80);out.append(f'<rect x="{30+i*17.6:.1f}" y="{390-h:.1f}" width="12" height="{h:.1f}" fill="{"#E5E5E5" if v else "#333"}"/>')
open('assets/crt/metrics.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 410" font-family="Consolas,Menlo,DejaVu Sans Mono,monospace" font-size="19"><rect width="1000" height="410" fill="#000"/>'+''.join(out)+'</svg>')
