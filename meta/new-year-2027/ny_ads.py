from PIL import Image, ImageDraw, ImageFont, ImageFilter
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
GOLD=(212,175,95); WHITE=(255,255,255); BLK=(8,8,8); GREY=(185,185,185)
U='/mnt/user-data/uploads/'; OUT='/home/claude/ny/out/'
LOGO=Image.open('/tmp/coogi-dl/repo/brand/logo_white.png').convert('RGBA')
def M(s,w):
    f=ImageFont.truetype(MONT,int(s)); f.set_variation_by_axes([w]); return f
def A(s): return ImageFont.truetype(ANTON,int(s))
def tr(d,text,f,cx,y,fill,sp=0):
    ws=[d.textlength(c,font=f) for c in text]; tot=sum(ws)+sp*(len(text)-1); x=cx-tot/2
    for c,w in zip(text,ws): d.text((x,y),c,font=f,fill=fill); x+=w+sp
    return tot
def trw(d,text,f,sp=0): return sum(d.textlength(c,font=f) for c in text)+sp*(len(text)-1)
def head(d,lines,cx,y,maxw,size,fill=WHITE,gap=14):
    while max(d.textlength(l,font=A(size)) for l in lines)>maxw: size-=2
    f=A(size)
    for l in lines:
        bb=d.textbbox((0,0),l,font=f); d.text((cx-d.textlength(l,font=f)/2,y-bb[1]),l,font=f,fill=fill); y+=bb[3]-bb[1]+gap
    return y-gap
def cta(d,text,cx,y,solid=True):
    f=M(26,800); w=trw(d,text,f,3)+90; h=70
    if solid: d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),radius=35,fill=GOLD); col=BLK
    else: d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),radius=35,outline=GOLD,width=3); col=GOLD
    tr(d,text,f,cx,y+19,col,3); return y+h
def eyebrow(d,text,cx,y):
    f=M(24,700); w=trw(d,text,f,7); tr(d,text,f,cx,y,GOLD,7)
    d.line((cx-w/2-70,y+15,cx-w/2-20,y+15),fill=GOLD,width=2); d.line((cx+w/2+20,y+15,cx+w/2+70,y+15),fill=GOLD,width=2); return y+30
def grad(cv,y0,y1,H,a=245):
    W=cv.width; g=Image.new('L',(1,H),0)
    for y in range(H):
        t=0 if y<y0 else (1 if y>=y1 else (y-y0)/(y1-y0)); g.putpixel((0,y),int(a*(t**1.25)))
    cv.paste(Image.new('RGB',(W,H),BLK),(0,0),g.resize((W,H)))
def logo(cv,cx,y,w):
    l=LOGO.resize((w,int(LOGO.height*w/LOGO.width)),Image.LANCZOS); cv.paste(l,(int(cx-w/2),y),l); return y+l.height
def cover(im,w,h,fx=.5,fy=.5):
    r=max(w/im.width,h/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=int((im.width-w)*fx); y=int((im.height-h)*fy); return im.crop((x,y,x+w,y+h))
def rounded(im,r):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),radius=r,fill=255); return m
def save(cv,name):
    cv.convert('RGB').save(OUT+name+'.jpg',quality=92,optimize=True); print(name,cv.size)

# ---------- lifestyle (photo with baked COOGI logo) ----------
def life(name,src,lines,sub,fmt):
    im=Image.open(U+src).convert('RGB'); W=1080
    ph=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
    if fmt=='4x5':
        H=1350; cv=Image.new('RGB',(W,H),BLK); cv.paste(ph.crop((0,0,W,H)),(0,0)); grad(cv,880,1140,H,250); d=ImageDraw.Draw(cv)
        y=eyebrow(d,'NEW YEAR 2027',540,1068)+16; y=head(d,lines,540,y,980,112)+18
        tr(d,sub,M(27,500),540,y,WHITE,.5); cta(d,'SHOP NOW',540,y+48)
    else:
        H=1920; cv=Image.new('RGB',(W,H),BLK); oy=190; cv.paste(ph,(0,oy)); grad(cv,1090,1400,H,255); d=ImageDraw.Draw(cv)
        y=eyebrow(d,'NEW YEAR 2027',540,1290)+18; y=head(d,lines,540,y,980,112)+20
        tr(d,sub,M(27,500),540,y,WHITE,.5); cta(d,'SHOP NOW',540,y+52)
    save(cv,f'{name}_{fmt}')

# ---------- studio card ----------
def card(name,imgs,lines,sub,fmt,labels=None):
    W=1080; H=1350 if fmt=='4x5' else 1920; cv=Image.new('RGB',(W,H),BLK); d=ImageDraw.Draw(cv)
    y=70 if fmt=='4x5' else 285
    y=logo(cv,540,y,210)+(26 if fmt=='4x5' else 40)
    y=eyebrow(d,'NEW YEAR 2027',540,y)+(24 if fmt=='4x5' else 34)
    y=head(d,lines,540,y,980,118 if fmt=='4x5' else 128)+(34 if fmt=='4x5' else 48)
    bottom=(H-205) if fmt=='4x5' else 1400
    ch=bottom-y; n=len(imgs); gap=24; cw=(960-gap*(n-1))//n; x=60
    for i,(im,fx,fy) in enumerate(imgs):
        c=cover(im,cw,ch,fx,fy); cv.paste(c,(x,y),rounded(c,26))
        if labels:
            f=M(22,700); lw=trw(d,labels[i],f,2)+36
            d.rounded_rectangle((x+16,y+ch-58,x+16+lw,y+ch-16),radius=21,fill=BLK); tr(d,labels[i],f,x+16+lw/2,y+ch-51,WHITE,2)
        x+=cw+gap
    y=bottom+(26 if fmt=='4x5' else 36)
    tr(d,sub,M(28,500),540,y,WHITE,.5); cta(d,'SHOP NOW',540,y+(58 if fmt=='4x5' else 70))
    save(cv,f'{name}_{fmt}')

def grid(name,imgs,labels,lines,sub,fmt):
    W=1080; H=1350 if fmt=='4x5' else 1920; cv=Image.new('RGB',(W,H),BLK); d=ImageDraw.Draw(cv)
    y=60 if fmt=='4x5' else 285
    y=logo(cv,540,y,190)+(20 if fmt=='4x5' else 36)
    y=eyebrow(d,'NEW YEAR 2027',540,y)+(20 if fmt=='4x5' else 30)
    y=head(d,lines,540,y,980,100 if fmt=='4x5' else 120)+(28 if fmt=='4x5' else 40)
    bottom=(H-190) if fmt=='4x5' else 1420
    gap=20; cw=(960-gap)//2; ch=(bottom-y-gap)//2
    for i,(im,fx,fy) in enumerate(imgs):
        x=60+(i%2)*(cw+gap); yy=y+(i//2)*(ch+gap); c=cover(im,cw,ch,fx,fy); cv.paste(c,(x,yy),rounded(c,22))
        f=M(19,700); lw=trw(d,labels[i],f,1.5)+30
        d.rounded_rectangle((x+12,yy+ch-50,x+12+lw,yy+ch-12),radius=19,fill=BLK); tr(d,labels[i],f,x+12+lw/2,yy+ch-44,WHITE,1.5)
    y=bottom+(22 if fmt=='4x5' else 34)
    tr(d,sub,M(27,500),540,y,WHITE,.5); cta(d,'SHOP NOW',540,y+(54 if fmt=='4x5' else 68))
    save(cv,f'{name}_{fmt}')

SA=Image.open('/home/claude/ny/sanantonio.png').convert('RGB')
QC=Image.open('/home/claude/src16/qz_cream.png').convert('RGB'); QN=Image.open('/home/claude/src16/qz_navy.png').convert('RGB')
PB=Image.open('/home/claude/src16/polo_blue.png').convert('RGB'); PC=Image.open('/home/claude/src16/polo_cream.png').convert('RGB')
RA=Image.open('/home/claude/src15/redalert.png').convert('RGB')
t0=Image.open('/home/claude/out/push3/email_12_days_two_truckers_hero_1200x800.jpg').convert('RGB').crop((566,0,1200,800))
ImageDraw.Draw(t0).rectangle((0,20,62,160),fill=t0.getpixel((70,90))); TR=t0.crop((34,0,634,800))
for fmt in ['4x5','9x16']:
    life('ny01_fort_worth_ring_in_2027','a1c2b737-image.png',['RING IN 2027 IN COOGI.'],'The Fort Worth Crewneck. New for the new year.',fmt)
    life('ny02_fort_worth_new_year_new_knit','1ced869a-image.jpg',['NEW YEAR. NEW KNIT.'],'The Fort Worth Crewneck. Just arrived.',fmt)
    card('ny03_san_antonio_start_in_color',[(SA,.5,.12)],['START 2027 IN COLOR.'],'The San Antonio Cable Knit Crewneck.',fmt)
    card('ny04_fine_gauge_finer_knit',[(QC,.5,.1),(QN,.5,.1)],['NEW YEAR. FINER KNIT.'],'Fine Gauge Knit. Quarter zips, polos and matching sets.',fmt)
    card('ny05_trucker_first_fit',[(TR,.5,.0)],['FIRST FIT OF THE YEAR.'],'The Knit Trucker Jacket. Sweater knit, jacket cut.',fmt)
    grid('ny06_the_2027_rotation',[(SA,.5,.1),(QN,.5,.08),(TR,.5,.0),(RA,.5,.15)],['SAN ANTONIO CREWNECK','FINE GAUGE QUARTER ZIP','KNIT TRUCKER JACKET','RED ALERT CREWNECK'],['THE 2027 ROTATION.'],'Four knits to start the year in.',fmt)
