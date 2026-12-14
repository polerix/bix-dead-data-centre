from PIL import Image
def new(): return [['.']*16 for _ in range(16)]
def mk():
    g=new()
    def px(x,y,c):
        if 0<=x<16 and 0<=y<16: g[y][x]=c
    def rect(x,y,w,h,c):
        for j in range(h):
            for i in range(w): px(x+i,y+j,c)
    def disc(cx,cy,r,c):
        for y in range(16):
            for x in range(16):
                if (x-cx)**2+(y-cy)**2<=r*r: px(x,y,c)
    def outline():
        src=[r[:] for r in g]
        for y in range(16):
            for x in range(16):
                if src[y][x]=='.':
                    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                        xx,yy=x+dx,y+dy
                        if 0<=xx<16 and 0<=yy<16 and src[yy][xx] not in '.3': g[y][x]='3';break
    return g,px,rect,disc,outline
B={}
# 1 shredder king
g,px,rect,disc,ol=mk()
for x in (3,6,9,12): rect(x,1,1,2,'1')
rect(3,3,10,2,'1'); px(7,1,'0'); px(8,2,'0')
rect(1,5,14,7,'2'); rect(2,7,12,1,'3'); rect(4,9,2,2,'0'); rect(10,9,2,2,'0'); px(5,10,'3'); px(11,10,'3')
for i,x in enumerate(range(2,14,2)): rect(x,12,1,2+(i%2)*2,'0')
ol(); B['shred']=g
# 2 mega jello
g,px,rect,disc,ol=mk()
rect(1,3,14,12,'1'); rect(2,2,12,1,'1'); rect(3,4,3,1,'0'); px(3,5,'0')
rect(4,7,3,3,'0'); rect(9,7,3,3,'0'); px(5,8,'3'); px(10,8,'3')
rect(5,11,6,2,'3'); px(6,11,'0'); px(9,11,'0')
ol(); B['jelly']=g
# 3 helpdesk hydra
g,px,rect,disc,ol=mk()
rect(4,10,8,5,'2'); rect(6,6,1,4,'2'); rect(9,6,1,4,'2'); rect(2,7,1,3,'2'); rect(13,7,1,3,'2')
for cx,cy in ((3,4),(8,2),(13,4)):
    disc(cx,cy,2,'1'); px(cx-1,cy,'3'); px(cx+1,cy,'3'); px(cx,cy+1,'0')
rect(5,12,6,1,'0')
ol(); B['hydra']=g
# 4 HR director
g,px,rect,disc,ol=mk()
disc(8,3,3,'0'); rect(6,3,1,1,'3'); rect(9,3,1,1,'3'); px(7,5,'3');px(9,5,'3')
rect(3,7,10,8,'3'); rect(7,7,2,1,'0'); rect(7,8,2,5,'1'); px(5,8,'2');px(10,8,'2')
rect(1,8,2,5,'3'); rect(13,8,2,5,'3'); rect(13,11,3,2,'2')  # briefcase
ol(); B['hrdir']=g
# 5 alpha hound
g,px,rect,disc,ol=mk()
rect(10,2,5,4,'3'); px(15,4,'3'); px(11,1,'3'); px(13,1,'3'); px(12,3,'0')
rect(2,6,11,5,'3'); rect(9,6,2,5,'1');  # spiked collar
px(9,5,'1'); px(10,5,'1')
rect(0,5,2,2,'3')
for x in (2,5,9,11): rect(x,11,1,4,'3')
px(13,5,'0'); px(14,5,'0')
ol(); B['alpha']=g
# 6 the model
g,px,rect,disc,ol=mk()
rect(2,2,12,12,'3')
for i in range(3,13,2):
    px(i,0,'2');px(i,1,'2');px(i,14,'2');px(i,15,'2');px(0,i,'2');px(1,i,'2');px(14,i,'2');px(15,i,'2')
disc(8,8,4,'0'); disc(8,8,2,'2'); px(8,8,'3'); px(7,7,'0')
ol(); B['model']=g
pal={'0':(155,188,15),'1':(139,172,15),'2':(48,98,48),'3':(15,56,15),'.':(200,200,200)}
im=Image.new('RGB',(16*6+5*2,16),(255,255,255))
out={}
for k,(n,g) in enumerate(B.items()):
    rows=[''.join(r) for r in g]; out[n]=rows
    for y in range(16):
        for x in range(16): im.putpixel((k*18+x,y),pal[rows[y][x]])
im.resize((im.width*8,128),Image.NEAREST).save('boss_prev.png')
import json; json.dump(out,open('boss.json','w'))
