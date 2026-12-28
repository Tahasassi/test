import json
B=[(3.55,'9:12','Marco','Taglio e barba · 10:30'),(4.5,'9:47','Luca','Taglio · 11:15'),(5.35,'10:20','Andrea','Barba · 12:00'),(6.05,'11:36','Paolo','Taglio e barba · 15:00'),(6.65,'12:58','Matteo','Taglio · 15:45'),(7.15,'14:10','Davide','Taglio · 16:30'),(7.6,'15:22','Simone','Barba · 17:15'),(8.0,'16:05','Giulio','Taglio e barba · 18:00'),(8.4,'16:40','Pietro','Taglio · 18:45')]
T=dict(b=[list(x) for x in B],run=3.2,zoom=9.0,vib=9.75,msg=11.35,back=14.1,diff=16.4,sito=17.35,sassi=20.3,total=23.6)
json.dump(T,open('app5/pub/timeline.json','w'),ensure_ascii=False)
