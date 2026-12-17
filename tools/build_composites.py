from PIL import Image
import numpy as np
C=Image.open('source/bottle-colors.jpg').convert('RGB'); L=Image.open('source/lids.jpg').convert('RGB')
cg=np.asarray(C.convert('L')).astype(int); lg=np.asarray(L.convert('L')).astype(int)
def run(g,y,cx,thr=215):
  x=cx
  while g[y,x-1]<thr: x-=1
  l=x; x=cx
  while g[y,x+1]<thr: x+=1
  return l,x
def seam(g,y0,y1,x):
  band=g[y0:y1,x-4:x+4].mean(1); return y0+int(np.argmin(band))
# colors photo: bottle centers
bodies={}
for name,cx in [('charcoal',89),('aqua',275),('forest',443),('orange',621)]:
  l,r={'charcoal':(47,157),'aqua':(220,330),'forest':(388,497),'orange':(566,676)}[name]; cx=(l+r)//2
  s=seam(cg,108,124,l+14)
  bodies[name]=dict(l=l,r=r,cx=cx,seam=s)
print(bodies)
cells={'loop':[(0,0,'black'),(1,0,'teal'),(2,0,'blue')],'grip':[(0,1,'black'),(1,1,'red'),(2,1,'yellow')],'pivot':[(0,2,'black'),(1,2,'purple'),(2,2,'orange')]}
xs=[(66,221),(292,449),(518,676)]; ys=[(77,290),(306,518),(536,745)]
centers=[120,346,572]
lids={}
for st,lst in cells.items():
  for r,c,cid in lst:
    x0,x1=xs[c]; y0,y1=ys[r]
    # find seam: darkest row in band left of center within y0+60..y0+110
    yb=y0+130
    l,rr=run(lg,yb,centers[c] if c!=0 or r!=2 else 120,thr=200)
    s=seam(lg,y0+55,y0+105,l+14)
    lids[(st,cid)]=dict(x0=x0,x1=x1,y0=y0,l=l,r=rr,cx=(l+rr)//2,seam=s)
    print(st,cid,lids[(st,cid)])
H=620; W=330
for bn,b in bodies.items():
  bw=b['r']-b['l']
  body=C.crop((b['l']-6,b['seam']+1,b['r']+7,494))
  for (st,cid),d in lids.items():
    lw=d['r']-d['l']; k=bw/lw
    lid=L.crop((d['x0'],d['y0'],d['x1'],d['seam']+2))
    lid=lid.resize((round(lid.width*k),round(lid.height*k)),Image.LANCZOS)
    canvas=Image.new('RGB',(W,H),'white')
    top=H-body.height
    bx=W//2-(b['cx']-(b['l']-6))
    canvas.paste(body,(bx,top))
    lx=round(W/2-(d['cx']-d['x0'])*k); ly=top-lid.height+round(1*k)
    # paste lid with darken blending so white margins don't cover
    region=canvas.crop((lx,ly,lx+lid.width,ly+lid.height))
    merged=Image.fromarray(np.minimum(np.asarray(region),np.asarray(lid)))
    canvas.paste(merged,(lx,ly))
    # fade reflection: rows below bottle bottom (~ body bottom at y~412 in source)
    a=np.asarray(canvas).astype(float)
    bot=top+(412-(b['seam']+1))
    for y in range(bot,H):
      t=min(1,(y-bot)/(H-bot))*0.9+0.1
      a[y]=a[y]*(1-t)+255*t
    # trim top whitespace consistently: keep fixed canvas
    Image.fromarray(a.astype('uint8')).crop((0,40,W,H)).save(f'img/{bn}-{st}-{cid}.jpg',quality=88)
print('done')
