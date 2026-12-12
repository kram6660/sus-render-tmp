# merge public/tracks from per-box archive copies: base = overlay box2..6, then for ids in seq/ take the seq source box
import json,os,shutil,glob,sys
S='arch'; P='public/tracks'; os.makedirs(P,exist_ok=True)
for b in [2,3,4,5,6]:
    for f in glob.glob(f'{S}/box{b}/h3/rm/public/tracks/*.json'): shutil.copy2(f,P)
n=0
for b,i,*_ in json.load(open('tools/seq_assign.json')):
    f=f'{S}/box{b}/h3/rm/public/tracks/{i}.json'
    if os.path.exists(f): shutil.copy2(f,P); n+=1
    else: print('WARN no tracks json in source box',b,i)
for m in glob.glob(f'{S}/box6/h3/rm/public/*.mp3'): shutil.copy2(m,'public/')
print('tracks',len(os.listdir(P)),'seq-source overrides',n)
