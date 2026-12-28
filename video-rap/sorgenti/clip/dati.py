import json,re
R=json.load(open('clip/ritmo.json'));V=[v[0] for v in R['v']]
L=[(2.6,3.4,'Wallit','luna'),(3.4,4.72,'jeld_3la|3dham','busto'),(4.72,6.05,'7ata_l7ajem|y9olli_onfe5','lato'),(6.05,7.0,'msayeb|fel_bar','vicino'),(7.0,8.05,'9adech_wech|men_calories','busto'),(8.05,9.15,'wa9t|menich_le9i','orologio'),(9.15,9.85,'ta9a|ma_le9i','lato2'),(9.85,10.6,'hazzetni|se9i','salita'),(10.6,12.05,'bessif_7al_sif|wahj_yonfe5','fuoco'),(12.05,12.85,'fel_5otta|7amessi','vicino'),(12.85,15.15,'w_le_jour_J|te5ouni_3ini|fi_anfe9i','occhi'),(15.15,16.8,'N5arrej|zouz_jnoun|men_ra9i','jnoun'),(16.8,18.4,'enna9em|psychologue|3la_bouh','busto'),(18.4,20.15,'n5arrej_el_tma3|men_west|l7arra9','mare')]
O=[]
for a,b,t,s in L:
    ws=[(w,i) for i,r in enumerate(t.split('|')) for w in r.split('_')];k=[max(1,len(re.findall('[aeiou]+',w,re.I))+.25*(len(w)>4)) for w,_ in ws];tot=sum(k);x=a;last=a-.1;W=[]
    for (w,i),q in zip(ws,k):
        c=[v for v in V if abs(v-x)<.1 and v>last+.07];y=a if not W else (min(c,key=lambda v:abs(v-x)) if c else x);y=max(y,last+.07);W.append([w,i,round(y,3)]);last=y;x+=(b-a)*.94*q/tot
    O.append(dict(a=a,b=b,s=s,w=W))
json.dump(dict(l=O,k=R['k'],t=R['t'],e=R['e']),open('clip/dati.json','w'))
print([w for o in O for w in o['w']][-9:])
