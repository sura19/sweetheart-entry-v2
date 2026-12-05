import json,re,os
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
M='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
W=lambda t:re.findall(r'\w+',t)
N=lambda t:[w for w in W(t)if w[0].isupper()]
f=os.listdir(I)[0]
n,m,h,s=json.load(open(I+'/'+f)).values()
r=[*dict.fromkeys(z for l in h if l[0]=='u'for z in N(l[6:])if{*map(str.lower,W(l[6:]))}&{x.lower()for x in W(s)if x[2:]})]
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':f'{n}, {M[M.index(m)+1]}! noted {' '.join(r)}.','remember':[*dict.fromkeys(N(s))]}))
