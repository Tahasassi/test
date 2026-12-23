import sherpa_onnx as s,numpy as np,sys,wave,json,glob
d=glob.glob('tts/sherpa-onnx-supertonic-3*')[0]+'/'
L=["Ogni sera, alla chiusura, si stampa uno scontrino.","Quello dei clienti che hai perso. E nessuno te lo fa vedere!","Tavolo da sei? Andato da un altro.","Un preventivo? Mai chiesto.","Taglio e colore? Pensava fossi chiuso.","Un messaggio su Instagram? Nessuno ha risposto.","Totale?","Ottocentocinque euro! In un giorno solo.","E domani... si ristampa.","Oppure... lo strappi!","Sassi Lab. Fatti trovare."]
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=1))
T=s.OfflineTts(c)
if __name__=='__main__':
    print(T.num_speakers,T.sample_rate)
    for sid in map(int,sys.argv[1].split(',')):
        X=[]
        for i,l in enumerate(L):
            g=s.GenerationConfig();g.sid=sid;g.speed=1.08;g.num_steps=12;g.extra={'lang':'it'}
            a=T.generate(l,g);x=np.array(a.samples,np.float32);X.append(x);sr=a.sample_rate
        np.savez(f'tts/s{sid}.npz',*X,sr=sr);print(sid,[round(len(x)/sr,2) for x in X],round(sum(map(len,X))/sr,1))
