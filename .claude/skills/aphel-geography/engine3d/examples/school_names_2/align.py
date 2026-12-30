import json,re,subprocess,numpy as np,os,sys   # voice_full.mp3 = the downloaded voice

L=[re.sub(r'\[[a-z]+\] ?','',l).split() for l in open('script.txt').read().strip().split('\n')]
sr=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_full.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
h=220;n=len(a)//h;r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));r=np.convolve(r,np.ones(5)/5,'same');th=np.abs(a).max()*.016;dt=h/sr
S=[];i=0
while i<n:
    if r[i]<th:
        j=i
        while j<n and r[j]<th:j+=1
        if (j-i)*dt>=.05:S.append((i*dt,j*dt))
        i=j
    else:i+=1
print('silences',len(S),'total',len(a)/sr)
def syl(w):
    w=w.lower().strip(".,:!?'");v=len(re.findall(r'[aeiou]',w));v+= .5*len(re.findall(r'[^aeiou]{2,}',w));return max(1,v)+(.35 if w.isupper() else 0)
PH=[];
for i,l in enumerate(L):
    c=[]
    for w in l:
        c.append(w)
        if w[-1] in '.,:!?': PH.append((i,c));c=[]
    if c: PH.append((i,c))
wt=[sum(syl(w) for w in c)+.6 for _,c in PH]
st0=S[0][1] if S[0][0]<.05 else 0;last=S[-1][0] if S[-1][1]>len(a)/sr-.1 else len(a)/sr
sp=last-st0;C=[s for s in S if s[0]>st0+.1 and s[1]<last-.05]
rate=(sp-sum(s[1]-s[0] for s in C if s[1]-s[0]>.12))/sum(wt);print('rate',rate,'phr',len(PH),'cand',len(C))
# dp[p][k]: phrase p ends at candidate k
INF=1e9;K=len(C);P=len(PH);dp=np.full((P,K+1),INF);bk=np.zeros((P,K+1),int)
B=[c[0] for c in C]+[last];E=[c[1] for c in C]+[last]
def cost(p,s,k):
    d=B[k]-s
    if d<=.08:return INF
    # inner silences inside a phrase are unlikely when long
    inn=sum(max(0,(c[1]-c[0])-.07) for c in C if c[0]>=s-.001 and c[1]<=B[k]+.001)
    x=(d-inn*.6)/(wt[p]*rate);g=(E[k]-B[k]) if k<K else .5;endl=(p==P-1 or PH[p+1][0]!=PH[p][0])
    return 9*np.log(x)**2+inn*9-min(g,.5)*(7 if endl else 5)
for k in range(K+1): dp[0][k]=cost(0,st0,k)
for p in range(1,P):
    for k in range(K+1):
        for q in range(max(0,k-14),k):
            if dp[p-1][q]<INF/2:
                v=dp[p-1][q]+cost(p,E[q],k)
                if v<dp[p][k]:dp[p][k]=v;bk[p][k]=q
k=K;ends=[]
for p in range(P-1,-1,-1):ends.append(k);k=bk[p][k]
ends=ends[::-1];W=[];s=st0
for (i,c),k,w0 in zip(PH,ends,wt):
    e=B[k];sy=[syl(w) for w in c];inn=[q for q in C if q[0]>s+.05 and q[1]<e-.05 and q[1]-q[0]>.05]
    t=s;tot=sum(sy);out=[]
    for w,y in zip(c,sy):
        d=(e-s)*y/tot;out.append([t,t+d]);t+=d
    # snap inner borders to the nearest inner silence
    for z in range(len(out)-1):
        m=[q for q in inn if abs((q[0]+q[1])/2-out[z][1])<.14]
        if m:
            q=min(m,key=lambda q:abs((q[0]+q[1])/2-out[z][1]))
            if q[0]>out[z][0]+.06 and q[1]<out[z+1][1]-.06: out[z][1]=q[0];out[z+1][0]=q[1]
    for w,(x,y) in zip(c,out):W.append(dict(text=w,start=x,end=y,l=i))
    print(f"{i:2d} {s:6.2f}-{e:6.2f} x{(e-s)/(wt[PH.index((i,c))]*rate):.2f} gap {E[k]-B[k]:.2f} {' '.join(c)}");s=E[k]
json.dump(W,open('rawwords.json','w'),ensure_ascii=False)
