"""Optional re-registration of the six included portrait controls. No network access."""
from pathlib import Path
import csv
import numpy as np
import cv2 as cv
from scipy.optimize import minimize
cv.setNumThreads(1)
D=Path(__file__).resolve().parent
A=D/'images'
def get(f):
 return cv.imread(str(A/f),0).astype('float32')
def sample(im,x,y,s,a):
 c=np.cos(a)*s;b=np.sin(a)*s
 return cv.warpAffine(im,np.float32([[c,-b,x-c*120+b*120],[b,c,y-c*120-b*120]]),(241,241),flags=cv.WARP_INVERSE_MAP|cv.INTER_LINEAR)
def prep(im,sd):
 def blur(x,r):return cv.GaussianBlur(x,(0,0),r)
 z=blur(im,sd)-blur(im,sd*3.6)
 z=z/np.sqrt(9+blur(z*z,sd*4))
 dx=cv.Sobel(z,-1,1,0);dy=cv.Sobel(z,-1,0,1)
 g=cv.magnitude(dx,dy)
 return z,(g-blur(g,sd*3))/(g.mean()+.01)
def corr(a,b):
 a=a-a.mean();b=b-b.mean()
 return float((a*b).mean()/np.sqrt((a*a).mean()*(b*b).mean()+1e-8))
y,x=np.indices((241,241),dtype=np.float32)-120
r=np.hypot(x,y)
def register(f,c,s0,src,sd):
 u,v=c
 im=get(f);fixed=prep(src[:241,:241],sd);moving=prep(im,s0*sd)
 # Inscribe training square in inner 75-pixel radius. Exclude captions throughout fitting.
 q=51;t=slice(120-q,121+q)
 best=(-2,)
 for a in np.arange(-12,13,3):
  for scale in np.arange(.84,1.19,.04):
   s=s0*scale
   m=sum(cv.matchTemplate(sample(g,u,v,s,np.radians(a)),h[t,t],cv.TM_CCOEFF_NORMED)*weight for g,h,weight in zip(moving,fixed,[.60,.40]))
   i,j=np.array(np.unravel_index(m[46:93,46:93].argmax(),(47,47)))+46
   if m[i,j]>best[0]:
    z=complex(j-69,i-69)*s*np.exp(1j*np.radians(a))
    best=(m[i,j],np.array([u+z.real,v+z.imag,100*scale,float(a)]))
 train=r<74
 def score(k,detail=False):
  X,Y,S,R=k
  m=[sample(g,X,Y,S*s0/100,np.radians(R)) for g in moving]
  def cc(mask):return [corr(i[mask],j[mask]) for i,j in zip(fixed,m)]
  if detail:return [cc(t) for t in (train, (r>=78)&(r<94)&(x< -64),(r>=78)&(r<94)&(x>64),(r>=95)&(r<106))]
  a,b=cc(train)
  return -(.6*a+.4*b)
 k=minimize(score,best[1],method='Powell',options={'xtol':.002,'ftol':.0002,'maxiter':12}).x
 X,Y,S,R=k
 return [X,Y,S*s0/100,R]+[a for pair in score(k,True) for a in pair]

def check():
 with (D/'data'/'Khyber32-outer.tsv').open(encoding='utf8') as f:
  original=list(csv.DictReader(f,delimiter='\t'))
 for item,name,s0 in [(f'BM{i}',f'bm-{i}.png',.5) for i in [1263,1264,1266,1126]]+[(f'K{i}',f'khyber-{i}-ob.png',1.) for i in [31,33]]:
  h,w=get(name).shape
  c=(h/2,h/2) if s0==.5 else (122,120)
  for sd in (1.35,2.1):
   src=get('khyber-32-ob.png')
   u,v,s,a=register(name,c,s0,src,sd)[:4]
   t=prep(src,sd)[0][:241,:241]
   m=sample(prep(get(name),sd*s)[0],u,v,s,np.radians(a))
   vals=[]
   for deg in range(0,360,30):
    mask=(r>=86)&(r<=108)&(((np.degrees(np.arctan2(x,-y))-deg)%360)<30)
    vals.append(corr(t[mask],m[mask]))
   old=np.mean([float(row['local_r'])for row in original if row['item']==item and float(row['sigma'])==sd])
   print(f'{item:7s} sigma {sd:4.2f}  mean {np.mean(vals):.4f}  archive {old:.4f}  delta {np.mean(vals)-old:+.4f}')
if __name__=='__main__':check()
