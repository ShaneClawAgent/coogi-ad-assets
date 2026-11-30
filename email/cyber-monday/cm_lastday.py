src=open('cm4.py').read().split('# ---- desktop')[0] if '# ---- desktop' in open('cm4.py').read() else open('cm4.py').read().split("OUT=")[0]
exec(src)
OUT='/mnt/user-data/outputs/'
def make(photos,tag,pillbg=None):
    S=2; W_,H_=900*S,600*S
    f=Image.new('RGB',(W_,H_),BG); grid(f,60); d=ImageDraw.Draw(f)
    px0=560*S; g=5*S; pw=(W_-px0-g)//2
    for i,(n,cx,t,b) in enumerate(photos): f.paste(photo(n,pw,H_,cx,t,b,1.0),(px0+i*(pw+g),0))
    d.rectangle((px0-8*S,0,px0-1,H_),fill=LIME)
    x0=30*S; cw=px0-8*S-x0-28*S
    y=pill(f,d,x0,30*S,'CYBER MONDAY · ENDS TONIGHT',13*S)+10*S
    h1=fit('LAST',AB,cw,150*S,WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+4*S
    h2=fit('DAY',AB,cw,150*S,LIME)
    f.paste(h2,(x0-3,y),h2); y+=h2.height+16*S
    grid4(f,d,x0,y,cw,H_-30*S-y,8*S)
    out=OUT+f'tapcart/coogi-cyber-monday-last-day-push-{tag}-900x600.jpg'
    f.resize((900,600),Image.LANCZOS).save(out,quality=93); f.resize((300,200),Image.LANCZOS).save(out.replace('900x600','300x200'),quality=93)
    return out
a=make([P3[0],P3[2]],'a'); b=make([('classic-crewneck-night.jpg',0.5,0.17,0.89),P3[1]],'b')
Sh=Image.new('RGB',(1810,600),'white'); Sh.paste(Image.open(a),(0,0)); Sh.paste(Image.open(b),(910,0)); Sh.save('/tmp/ld.jpg',quality=88)
