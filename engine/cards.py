"""Manim cards that sit over the 3D picture. In a story: INSERTS=[(start,end,'men',dict(total=10,lost=3))]
men(total,lost,label)   a row of figures; the lost ones dim one by one
years(points,at)        [(1943,'SHOT DOWN'),...] a line that travels to point number `at`
number(to,label)        counts up to a figure from facts.md
Only numbers and dates that are in facts.md. One or two cards a film, never over a face, never in the hook."""
import os,sys,json,subprocess,glob
GOLD='#FFCC38'; INK='#0D0A0F'; WHITE_='#FFFFFF'
def bake(st,W):
    """[(start,end,folder)] of transparent PNG frames"""
    out=[]
    for i,(a,b,kind,kw) in enumerate(getattr(st,'INSERTS',[])):
        key=json.dumps([a,b,kind,kw]); d=f'{W}/cards/{i}'
        if not(os.path.exists(d+'/key') and open(d+'/key').read()==key):
            subprocess.run(['rm','-rf',d]); os.makedirs(d); env={**os.environ,'CARD':json.dumps([kind,kw,b-a])}
            subprocess.run([sys.executable,'-m','manim','render','-t','--format','mov','-r','1080,1920','--fps','30','--disable_caching','--media_dir',d+'/m','-v','ERROR','--progress_bar','none',os.path.abspath(__file__),'Card'],check=True,env=env)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i',glob.glob(d+'/m/videos/**/Card.mov',recursive=True)[0],'-pix_fmt','rgba',d+'/%04d.png'],check=True); open(d+'/key','w').write(key)
        out.append((a,b,d))
    return out
if 'CARD' in os.environ:
    from manim import *
    GOLD='#FFCC38'   # manim has its own GOLD
    config.frame_width=9; config.frame_height=16
    kind,kw,D=json.loads(os.environ['CARD'])
    def T(s,size,c=WHITE_):
        t=Text(s,font='Anton',font_size=size,color=c,stroke_width=0).set_stroke(INK,width=size/9,background=True)
        for m in t.family_members_with_points(): m.joint_type=LineJointType.ROUND   # no spikes on a 4 or an M
        return t
    class Card(Scene):
        def construct(self): self.left=D; getattr(self,kind)(**kw); self.hold(.3); self.play(*[FadeOut(m) for m in self.mobjects],run_time=.3)
        def play(self,*a,**k): super().play(*a,**k); self.left-=k.get('run_time',1)
        def hold(self,keep):
            if self.left-keep>.04: self.wait(self.left-keep); self.left=keep
        def man(self,c): return VGroup(Circle(.17),RoundedRectangle(.12,width=.42,height=.62).shift(DOWN*.54)).set_fill(c,1).set_stroke(INK,3)
        def men(self,total,lost=0,label=None):
            n=min(total,5 if total>5 else total); g=VGroup(*[self.man(WHITE_) for _ in range(total)]).arrange_in_grid(cols=n,buff=(.38,.35)).move_to(UP*4.6)
            self.play(LaggedStart(*[GrowFromEdge(m,DOWN) for m in g],lag_ratio=.12),run_time=min(.8,D*.25))
            if label: self.play(FadeIn(T(label,44,GOLD).next_to(g,DOWN,buff=.4),shift=UP*.15),run_time=.25)
            if lost:
                self.play(LaggedStart(*[m.animate.set_fill('#3a3440',.75).shift(DOWN*.06) for m in g[total-lost:]],lag_ratio=.5),run_time=min(1.2,.45*lost,D*.35))
        def years(self,points,at):
            xs=[-3+6*i/max(1,len(points)-1) for i in range(len(points))]; y=4.9; self.add(Line([xs[0],y,0],[xs[-1],y,0],color=INK,stroke_width=16),Line([xs[0],y,0],[xs[-1],y,0],color='#cfc8bd',stroke_width=7))
            for x,(yr,_) in zip(xs,points): self.add(Dot([x,y,0],.13,color=WHITE_).set_stroke(INK,3),T(str(yr),44).move_to([x,y+.55,0]))
            d=Dot([xs[0],y,0],.2,color=GOLD).set_stroke(INK,4); l=Line([xs[0],y,0],[xs[0]+.001,y,0],color=GOLD,stroke_width=9); self.add(l,d)
            self.play(d.animate.move_to([xs[at],y,0]),l.animate.put_start_and_end_on([xs[0],y,0],[xs[at]+.001,y,0]),run_time=min(1.1,D*.35),rate_func=rate_functions.ease_in_out_cubic)
            t=T(points[at][1],52,GOLD); t.move_to([max(-4+t.width/2,min(4-t.width/2,xs[at])),y-.75,0]); self.play(FadeIn(t,scale=1.15),run_time=.25)
        def number(self,to,label,prefix='',start=0,run=None):   # run: seconds of counting at an even pace, label shown from the start
            v=ValueTracker(start); t=always_redraw(lambda:T(prefix+f'{round(v.get_value()):,}',150,GOLD).move_to(UP*4.9)); self.add(t)
            if run: self.add(T(label,46).move_to(UP*3.3)); self.play(v.animate.set_value(to),run_time=run,rate_func=rate_functions.linear); return
            self.play(v.animate.set_value(to),run_time=min(1.3,D*.4),rate_func=rate_functions.ease_out_cubic); self.play(FadeIn(T(label,46).move_to(UP*3.3),shift=UP*.15),run_time=.25)
