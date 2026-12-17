"""Recheck descriptive results using only the Python standard library. Run without -O."""
import csv, hashlib, statistics
from pathlib import Path
from collections import defaultdict
root = Path(__file__).resolve().parent
def read(name):
    with (root/'data'/(name+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

assert len(read('images'))==len(list((root/'images').iterdir()))==24
for r in read('images'):
    assert hashlib.sha256((root/'images'/r['filename']).read_bytes()).hexdigest()==r['sha256']
print('Photograph checksums verified.')
sectors=defaultdict(dict)
for r in read('Khyber32-outer'):
    sectors[(r['sigma'],r['item'])][int(r['start_deg'])//30]=float(r['local_r'])
assert len(sectors)==48 and all(set(t)==set(range(12)) for t in sectors.values())
for width in [0,1,3,6]:
    same=0
    for sigma in ('1.35','2.1'):
        for first in range(12):
            ranks=sorted([(statistics.mean(v for j,v in t.items() if (j-first)%12>=width),k)
                           for (sd,k),t in sectors.items() if sd==sigma], reverse=True)
            same+=int({k for _,k in ranks[:2]}=={'BM1264','BM1266'})
            if width==0 and first==0:print(sigma,'top five',[(k,round(v,4)) for v,k in ranks[:5]])
    if width:
        print('Masking',width*30,'degrees, both controls lead in',same,'of 24 windows')
        assert same=={1:24,3:24,6:18}[width]
for name in ['603vol1.png','3540292-enlarged.jpg']:
    box=[float(z['percent_box_in_actual_hole']) for z in read('Khyber32-box') if z['file']==name]
    assert len(box)==81
    print(name,'projected box overlap in percent, min / middle setting / max',min(box),box[40],max(box))
q='ΤΑΡΟΟΑΝΑΧΑΟ'
pairs=read('BM603-celestial37')
for r in pairs:
    pred=r['prediction']
    if len(pred)==8:assert sum(a!=b for a,b in zip(pred,q[3:]))==int(r['best_eight_site_differences'])
print('Miiro right, Mao left. Minimum changes in last eight sites',
      min(int(r['best_eight_site_differences'])for r in pairs if r['right']=='ΜΙΙΡΟ' and r['left']=='ΜΑΟ'))
titles=read('BM603-decision-titles')
for r in titles:
    s=r['title']+r['other']
    if r['orientation']=='ccw': s=s[::-1]
    options=[]
    for i in range(len(s)):
        visible=(s[i:]+s[:i])[:11].upper()
        bad={j for j,(a,b) in enumerate(zip(visible,q),1) if a!=b}
        options.append((len(bad),len(bad-{1,3,9})))
    assert min(a for a,b in options)==int(r['min_changes'])
    assert min(b for a,b in options)==int(r['min_ignoring_1_3_9'])
for direction in ('cw','ccw'):
    rr=[r for r in titles if r['orientation']==direction]
    print(direction,len(rr),'title combinations. Smallest mismatch counts with all signs and ignoring 1,3,9',
          min(int(r['min_changes']) for r in rr),min(int(r['min_ignoring_1_3_9']) for r in rr))
print('All checks completed.')
