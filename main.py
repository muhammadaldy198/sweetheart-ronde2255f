import os,re,json;f=os.listdir('/input')[0];n,m,h,s=json.load(open('/input/'+f)).values()
json.dump({'reply':' '.join(['hug nap-hype calm-rant alone-game yay'.split()[ord(m[0])%5],n]+[x[5:]for x in h if x>'d'and set(re.findall(r'\w{3,}',s))&set(re.findall(r'\w+',x[5:]))]),'remember':[s]},open('/output/'+f[:-2]+'out','w'))
