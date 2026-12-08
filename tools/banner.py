# Banner of the home page (img/banner.webp, img/banner_800.webp): the studio logo and the games' feature art.
# Run: python3 tools/banner.py /tmp/banner.png, then convert it as in the README.
from PIL import Image, ImageDraw, ImageFilter
import sys
W,H=2160,760
P='/home/rodrigo/Projetos/'
out=sys.argv[1]
# background: navy with radial glow and faint dot grid
bg=Image.new('RGB',(W,H),(12,22,48))
glow=Image.new('L',(W,H),0); d=ImageDraw.Draw(glow)
d.ellipse((-300,-400,1100,1100),fill=150); d.ellipse((1100,-300,2600,1000),fill=90)
glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new('RGB',(W,H),(30,70,170)),bg,glow)
d=ImageDraw.Draw(bg)
for x in range(20,W,40):
    for y in range(20,H,40): d.ellipse((x-2,y-2,x+2,y+2),fill=(34,52,96))
bg=bg.convert('RGBA')
def card(path,w,angle):
    im=Image.open(path).convert('RGBA'); h=round(im.height*w/im.width); im=im.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=34,fill=255)
    b=10; c=Image.new('RGBA',(w+2*b,h+2*b),(0,0,0,0))
    ImageDraw.Draw(c).rounded_rectangle((0,0,w+2*b-1,h+2*b-1),radius=42,fill=(36,57,107,255))
    c.paste(im,(b,b),m)
    return c.rotate(angle,resample=Image.BICUBIC,expand=True)
def shadow(img,pos,off=(0,30),blur=40,alpha=170):
    s=Image.new('RGBA',bg.size,(0,0,0,0))
    a=img.split()[3].point(lambda v:v*alpha//255)
    sh=Image.new('RGBA',img.size,(0,0,0,255)); sh.putalpha(a)
    s.paste(sh,(pos[0]+off[0],pos[1]+off[1]),sh)
    return s.filter(ImageFilter.GaussianBlur(blur))
lig=card(P+'Grafo/store/feature_1024x500.png',820,-5)
gro=card(P+'Growall/store/feature_1024x500_title.png',900,4)
for img,pos in ((lig,(780,50)),(gro,(1170,225))):
    bg=Image.alpha_composite(bg,shadow(img,pos)); bg.alpha_composite(img,pos)
logo=Image.open(P+'RodrisStudio.png').convert('RGBA').resize((500,500),Image.LANCZOS)
m=Image.new('L',logo.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,499,499),radius=110,fill=255)
logo.putalpha(m)
lp=(150,120)
bg=Image.alpha_composite(bg,shadow(logo,lp,(0,30),50,200)); bg.alpha_composite(logo,lp)
bg.convert('RGB').save(out,quality=88)
