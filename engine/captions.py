"""Word-by-word captions, labels, vignette and the final encode."""
import cairocffi as cairo, numpy as np, cv2, json, subprocess, os, math
W_,H_=1080,1920; W,H=W_,H_; FPS=30; GOLD=(1,.80,.22); WH=(1,1,1)
def load(p):   # frames rendered small (st.PCT) are cleaned of grain and enlarged; the overlays stay full size
    im=cv2.imread(p)
    if im is None or im.shape[1]==W: return im
    im=cv2.resize(cv2.bilateralFilter(im,5,16,2.2),(W,H),interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(im,1.45,cv2.GaussianBlur(im,(0,0),1.1),-.45,0)
def ctx():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.select_font_face('Anton'); return s,c
def text(c,x,y,s,size,col,a=1,sw=.17,):
    c.set_font_size(size); c.move_to(x,y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size*sw); c.set_source_rgba(.05,.04,.06,a*.92); c.stroke_preserve(); c.set_source_rgba(*col,a); c.fill()
def wid(c,s,size): c.set_font_size(size); return c.text_extents(s)[4]
def main(st,SD,WD,ROOT,preview=None):
    T=st.T; L=json.load(open(SD+'/timing.json'))['lines']
    cards=[]
    for l in L:
        if l['shot'] in st.COUNT_SHOTS: cards.append(dict(s=l['start'],e=l['start']+.75,num=str(len([c for c in cards if 'num' in c])+1))); continue
        # numbers last as long as they are spoken (SAY)
        ws=l['text'].split(); sp=lambda x:getattr(st,'SAY',{}).get(x.strip(',.:?')); w=[(len(sp(x)) if x[0].isdigit() and sp(x) else len(x)+(7 if x[:4].isdigit() else 5 if x[:3].isdigit() else 0))+2+(4 if x[-1] in ',.:' else 0) for x in ws]; tot=sum(w)-(4 if ws[-1][-1]=='.' else 0); t=l['start']; k=(l['end']-l['start'])/tot; tm=[]
        for x,y in zip(ws,w): tm.append((x.upper(),t,t+y*k)); t+=y*k
        # clauses -> balanced groups of up to 3 words
        cl=[[]]
        for q in tm:
            cl[-1].append(q)
            if q[0][-1] in ',.:' and not q[0].startswith('OCTOBER'): cl.append([])
        for c0 in [c for c in cl if c]:
            best=None
            for n in range(1,len(c0)+1):
                k0=math.ceil(len(c0)/n); gs=[c0[a*len(c0)//n:(a+1)*len(c0)//n] for a in range(n)]
                if max(sum(len(q[0])+1 for q in g) for g in gs)<=18 and max(len(g) for g in gs)<=4: best=gs; break
            for g in best or [[q] for q in c0]: cards.append(dict(s=g[0][1],e=g[-1][2],w=g))
    for a,b in zip(cards,cards[1:]): a['e']=b['s'] if b['s']-a['e']<.35 else a['e']+.25
    def overlay(t):
        s,c=ctx(); used=False
        for d in cards:
            if d['s']-.02<=t<d['e']:
                used=True; u=(t-d['s'])/.13; pop=1+.16*(1-min(1,max(0,u)))**2
                if 'num' in d:
                    f=min(1,max(0,(t-d['s'])/.16)); size=430*(1.35-.35*(1-(1-f)**3)); n=d['num']; w=wid(c,n,size); text(c,790-w/2,520+size*.12,n,size,GOLD,min(1,(d['e']-t)/.12),.06); break
                size=108; full=' '.join(q[0] for q in d['w']); 
                while wid(c,full,size)>880: size-=4
                size0=size; size*=pop; x=W/2-20-wid(c,full,size)/2
                for q in d['w']:
                    text(c,x,1330,q[0],size,GOLD if q[1]-.03<=t<q[2]+.02 or (q is d['w'][-1] and t>=q[1]) else WH); x+=wid(c,q[0]+' ',size)
                break
        for a,b,ls,ly in st.LABELS:
            if a<=t<b:
                used=True; al=min(1,(t-a)/.2+(.99 if a==0 else 0),(b-t)/.2 if b<st.END-.1 else 1); y=ly
                for i,x in enumerate(ls):
                    eq=len(ls)>3; z=42 if eq else 50 if i==0 else 38; ww=wid(c,x,z); text(c,70,y,x,z,WH if i==0 or eq else GOLD,al,.14); y+=58
                break
        if t>st.SOURCE[0]:
            used=True; text(c,70,1580,st.SOURCE[1],27,WH,min(1,(t-st.SOURCE[0])/.3)*.95,.14)
        if not used: return None
        s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).copy(); return a
    yy,xx=np.mgrid[0:H//8,0:W//8]; vg=1-.30*np.clip(((xx/(W/8)-.5)**2*1.5+(yy/(H/8)-.47)**2*1.7),0,1); VG=cv2.resize((vg*255).astype(np.uint8),(W,H)); VG=cv2.merge([VG]*3)
    import cards as insert_cards; CARDS=insert_cards.bake(st,WD); HITS=getattr(st,'HITS',[]); assert len(HITS)<=3,'at most 3 full-picture hits in a film'
    GL=getattr(st,'GLOW',0 if getattr(st,'REAL',False) else .55)   # REAL stories bloom in the render
    def glow(img):   # light spilling off fire, lamps and the sun: strong red, little blue
        s=cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA); m=((s[:,:,2]>=249)&(s[:,:,0]<176)&~((s[:,:,0]>=92)&(s[:,:,1]<218))).astype(np.uint8)   # second test: a sunset horizon is not a lamp
        if not GL or m.sum()<20: return img
        s=cv2.multiply(s,cv2.merge([m]*3)); b=cv2.addWeighted(cv2.GaussianBlur(s,(0,0),7),.6,cv2.GaussianBlur(s,(0,0),26),.7,0); return cv2.addWeighted(img,1,cv2.resize(b,(W,H)),GL,0)
    def held(i):     # hit-stop: the picture freezes 2 to 4 frames on contact, then catches up; sound keeps running
        for h in HITS:
            a=round(h[0]*FPS); n=1+h[1]; d=i-a
            if 0<=d<n: return a
            if n<=d<3*n: return a+(d-n)*3//2+(1 if d>n else 0)
        return i
    def punch(i,img):
        for h in HITS:
            d=i-round(h[0]*FPS)
            if 0<=d<14:
                z=1+.022*h[1]*math.exp(-d/4); return cv2.warpAffine(img,np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H*.42]]),(W,H),flags=cv2.INTER_LINEAR)
        return img
    def frame(i,img):
        t=i/FPS; img=cv2.multiply(punch(i,glow(img)),VG,scale=1/255)
        for a,b,d in CARDS:
            q=f'{d}/{round((t-a)*FPS)+1:04d}.png'
            if a<=t<b and os.path.exists(q):
                c=cv2.imread(q,cv2.IMREAD_UNCHANGED); al=cv2.merge([c[:,:,3]]*3); img=cv2.add(cv2.multiply(img,255-al,scale=1/255),cv2.multiply(c[:,:,:3],al,scale=1/255))
        o=overlay(t)
        if o is not None:
            r=np.where(o[:,:,3].any(1))[0]
            if len(r):
                a,b=r[0],r[-1]+1; al=255-cv2.merge([o[a:b,:,3]]*3); img[a:b]=cv2.add(cv2.multiply(img[a:b],al,scale=1/255),np.ascontiguousarray(o[a:b,:,:3]))
        for a,d in st.FLASHES:
            if 0<=t-a<d: img=cv2.addWeighted(img,1-.75*(1-(t-a)/d),np.full_like(img,(205,240,255)),.75*(1-(t-a)/d),0)
        return img
    def src(i):
        for n,(a,b) in T.items():
            if round(a*FPS)<=i<round(b*FPS): return n,i-round(a*FPS)
    def path(i):
        n,k=src(i); j=held(i); m=src(j) if j!=i else (n,k); return '%s/frames/%s/%04d.jpg'%((WD,)+(m if m and m[0]==n else (n,k)))
    if preview:
        o=[cv2.resize(frame(round(float(x)*FPS),load(path(round(float(x)*FPS)))),(432,768),interpolation=cv2.INTER_AREA) for x in preview.split(',')]
        while len(o)%4: o.append(o[0]*0)
        cv2.imwrite(WD+'/preview.jpg',np.vstack([np.hstack(o[j:j+4]) for j in range(0,len(o),4)])); print(WD+'/preview.jpg'); return
    N=round(st.END*FPS); miss=[i for i in range(N) if not os.path.exists(path(i))]; assert not miss,f'{len(miss)} frames missing, first at {miss[0]}'
    tmp=WD+'/tmp.mp4'; os.makedirs(ROOT+'/videos',exist_ok=True)
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {WD}/mix.wav -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 19 -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest {tmp}'.split(),stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(cv2.cvtColor(frame(i,load(path(i))),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f'{ROOT}/videos/{st.SLUG}.mp4'); print(f'{ROOT}/videos/{st.SLUG}.mp4')
