from PIL import Image, ImageDraw, ImageFont
import os
OUT=os.path.expanduser("~/workspace/goals/instagram-home-feed-follows/hidden_files/worker4/images")
os.makedirs(OUT,exist_ok=True)
BLACK="/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
BOLD="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
W,H=1280,640
BG=(8,8,14); PANEL=(18,18,28); INK=(245,242,235); MUT=(165,165,180)
ACC=(255,176,0); RED=(255,62,92); TEAL=(0,220,190); VIO=(140,110,255)

def font(p,s): return ImageFont.truetype(p,s)
def fit(d,text,path,size,maxw):
    while size>10:
        f=font(path,size)
        if d.textbbox((0,0),text,font=f)[2]<=maxw: return f
        size-=2
    return font(path,size)
def base():
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im,"RGBA")
    for x in range(0,W,64): d.line([(x,0),(x,H)],fill=(255,255,255,14),width=1)
    for y in range(0,H,64): d.line([(0,y),(W,y)],fill=(255,255,255,14),width=1)
    d.rectangle([0,0,W,10],fill=ACC); d.rectangle([0,H-10,W,H],fill=RED)
    return im,d
def txt(d,xy,s,path,size,fill=INK,maxw=1100,anchor="la"):
    f=fit(d,s,path,size,maxw); d.text(xy,s,font=f,fill=fill,anchor=anchor); return f

# HERO
im,d=base()
txt(d,(56,44),"HOME FEED",MONO,30,TEAL,500)
txt(d,(56,84),"100",BLACK,230,INK,520)
txt(d,(56,308),"TODAY. MAX.",BLACK,76,ACC,560)
txt(d,(56,398),"25 batches of 5 checked = 125 candidates",BOLD,30,INK,600)
txt(d,(56,442),"Follow at most 100 new people.",BOLD,30,INK,600)
txt(d,(56,486),"Extra 25: duplicates / already-followed",REG,25,MUT,600)
txt(d,(56,520),"skips, or held for tomorrow. Not today.",REG,25,MUT,600)
txt(d,(56,566),"CHECKPOINTS  50  →  100 FOLLOWED",MONO,24,TEAL,620)
# dot grid right: 125 dots, 25 cols? 5 rows x25? Better 25 batches columns? Use 10 cols x13 rows incomplete.
# 125 dots: 25 columns x 5 rows = batches as columns, each column 5. Color first 100 (20 cols) accent/teal, last 25 outline.
x0,y0,dx,dy=700,92,20,52
txt(d,(700,44),"125 CHECKED",MONO,24,MUT,500)
for col in range(25):
    for row in range(5):
        idx=col*5+row; cx=x0+col*dx; cy=y0+row*dy
        if idx<100:
            c=TEAL if idx<50 else ACC
            d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=c)
        else:
            d.ellipse([cx-7,cy-7,cx+7,cy+7],outline=(150,150,165),width=2)
# checkpoint ticks under grid: after col10 (50) and col20 (100)
for col,label,c in [(10,"50",TEAL),(20,"100",ACC)]:
    x=x0+col*dx-10; d.line([(x,y0-24),(x,y0+4*dy+24)],fill=c,width=3)
    txt(d,(x,y0+4*dy+34),label,MONO,22,c,80,anchor="ma")
txt(d,(700,452),"100 FOLLOWED MAX",BOLD,28,ACC,520)
txt(d,(700,496),"25 HELD / SKIPPED",BOLD,28,MUT,520)
txt(d,(700,548),"5 follows per 5 minutes",BOLD,28,INK,520)
txt(d,(700,588),"@git_fed  ·  home feed only",MONO,20,MUT,520)
im.save(f"{OUT}/hero.png")

# PACING
im,d=base()
txt(d,(56,40),"PACING, NOT RUSHING",MONO,28,TEAL,700)
txt(d,(56,78),"5 PER 5 MIN",BLACK,104,INK,900)
txt(d,(56,196),"100 follows = 100-minute pacing floor",BOLD,36,ACC,1050)
txt(d,(56,248),"25 batches of 5 checked = 125 candidates. Cap stays 100.",REG,27,MUT,1150)
# timeline
x0,x1,y=80,1200,410
d.line([(x0,y),(x1,y)],fill=(90,90,110),width=6)
for minute in range(0,101,5):
    x=x0+(x1-x0)*minute/100
    major=minute%25==0
    d.line([(x,y-(26 if major else 13)),(x,y+(26 if major else 13))],fill=INK if major else MUT,width=3 if major else 2)
    if major: txt(d,(x,y+42),f"{minute}m",MONO,22,MUT,90,anchor="ma")
for minute,label,c in [(0,"START 0",TEAL),(50,"CHECKPOINT 50",TEAL),(100,"STOP 100",RED)]:
    x=x0+(x1-x0)*minute/100
    d.ellipse([x-17,y-17,x+17,y+17],fill=c,outline=BG,width=4)
    anchor="ma" if minute==50 else ("la" if minute==0 else "ra")
    xx=x if minute==50 else (x-4 if minute==0 else x+4)
    txt(d,(xx,y-78),label,BLACK,34,c,420,anchor=anchor)
# bottom boxes
boxes=[("25 × 5","125 CHECKED",TEAL),("CAP","100 FOLLOWED",ACC),("HELD","25 NOT TODAY",RED)]
for i,(a,b,c) in enumerate(boxes):
    bx=56+i*400
    d.rounded_rectangle([bx,500,bx+368,592],radius=14,fill=PANEL,outline=c,width=3)
    txt(d,(bx+24,516),a,BLACK,38,c,320)
    txt(d,(bx+24,558),b,MONO,21,INK,320)
im.save(f"{OUT}/pacing.png")
print("done")
