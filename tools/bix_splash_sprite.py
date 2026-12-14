# 32x48 Bix, 3/4 view, crimper raised. 0 light,1 skin,2 mid,3 dark, . transparent
W,H=32,48
g=[['.']*W for _ in range(H)]
def px(x,y,c):
    if 0<=x<W and 0<=y<H: g[y][x]=c
def rect(x,y,w,h,c):
    for j in range(h):
        for i in range(w): px(x+i,y+j,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(min(ys),max(ys)+1):
        xs=[]
        n=len(pts)
        for i in range(n):
            (x1,y1),(x2,y2)=pts[i],pts[(i+1)%n]
            if (y1<=y<y2) or (y2<=y<y1):
                xs.append(x1+(y+0.5-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for a,b in zip(xs[::2],xs[1::2]):
            for x in range(int(round(a)),int(round(b))): px(x,y,c)
def outline():
    src=[r[:] for r in g]
    for y in range(H):
        for x in range(W):
            if src[y][x]=='.':
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    xx,yy=x+dx,y+dy
                    if 0<=xx<W and 0<=yy<H and src[yy][xx] not in '.3':
                        g[y][x]='3';break
# horns (swept back/right)
poly([(12,8),(14,8),(10,0)],'2'); poly([(15,7),(17,7),(15,0)],'2')
# head
poly([(10,7),(19,6),(21,9),(21,15),(18,19),(13,19),(10,15)],'1')
# hair cap
rect(10,6,9,2,'3'); px(10,8,'3');px(10,9,'3')
# ear (big, left)
poly([(11,9),(11,13),(0,8)],'1'); px(3,9,'2');px(5,10,'2');px(7,10,'2');px(9,11,'2')
# nose long to right
poly([(19,10),(28,11),(19,13)],'1'); px(20,12,'2');px(22,12,'2')
# eye half lidded
rect(16,9,3,2,'0'); rect(16,9,3,1,'3'); px(18,10,'3')
# grin
poly([(10,13),(22,13),(20,19),(12,19)],'3')
poly([(11,14),(21,14),(19,18),(13,18)],'0')
rect(12,16,8,1,'2')
for x in (14,16,18): px(x,15,'2'); px(x,17,'2')
# braids
for y in range(9,27):
    px(9,y,'3' if y%3 else '2'); 
for y in range(12,24): px(8 if y%3==0 else 9, y,'3')
# neck
rect(13,19,4,2,'1')
# torso tank top
poly([(10,21),(20,21),(20,31),(10,31)],'3')
# strap diagonal
for i in range(11): px(19-i,21+i,'2')
# left arm hanging
poly([(8,21),(10,21),(10,30),(8,31)],'1'); rect(7,31,3,3,'1'); px(7,29,'2')
px(8,27,'0');px(9,27,'0')  # bracelet
# right arm raised up-right
poly([(19,21),(21,20),(26,13),(28,14),(23,22),(20,23)],'1')
rect(25,11,4,4,'1')  # fist
px(26,17,'0');px(27,17,'0') # bracelet
# crimper held up
for i in range(7): px(26,10-i,'2'); px(29 if i>3 else 28,10-i,'2')
rect(26,2,5,2,'3'); px(28,2,'0')
px(26,1,'3');px(25,0,'3');px(30,1,'3');px(31,0,'3')
# belt
rect(10,30,11,2,'2'); rect(12,29,3,3,'0'); px(13,30,'2')  # yellow tester
rect(18,29,2,3,'1')
# legs
rect(10,32,5,9,'3'); rect(16,32,5,9,'3'); px(15,32,'3')
for y in range(33,40,2): px(17,y,'2')
# chain
for x in range(11,20,2): px(x,33,'0')
# tone probe holster
rect(10,34,2,4,'2'); px(10,35,'0')
# boots
rect(9,40,6,7,'3'); rect(16,40,6,7,'3'); rect(7,45,8,2,'3'); rect(16,45,9,2,'3')
px(11,41,'2');px(18,41,'2');px(12,44,'2');px(19,44,'2')
outline()
rows=[''.join(r).translate(str.maketrans('12','21')) for r in g]
open('bix_rows.txt','w').write('\n'.join(rows))
from PIL import Image
pal={'0':(155,188,15),'1':(139,172,15),'2':(48,98,48),'3':(15,56,15),'.':(200,200,200)}
im=Image.new('RGB',(W,H))
for y in range(H):
    for x in range(W): im.putpixel((x,y),pal[rows[y][x]])
im.resize((W*8,H*8),Image.NEAREST).save('bix_prev.png')
