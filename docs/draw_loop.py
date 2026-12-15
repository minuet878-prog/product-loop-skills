import math, cairocffi as cairo, sys
S=2; W,H=1250,540
out=sys.argv[1]
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*S,H*S); c=cairo.Context(surf); c.scale(S,S)
c.set_source_rgb(1,1,1); c.paint()
FONT="Noto Sans CJK TC"
def hexrgb(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def rrect(x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def text(s,x,y,size,color="#2C2C2A",bold=False,anchor="middle"):
    c.select_font_face(FONT,0,1 if bold else 0); c.set_font_size(size)
    e=c.text_extents(s); fe=c.font_extents(); adv=e[4]
    tx={"middle":x-adv/2,"start":x,"end":x-adv}[anchor]
    c.move_to(tx,y+(fe[0]-fe[1])/2); c.set_source_rgb(*hexrgb(color)); c.show_text(s)
def box(x,y,w,h,fill,stroke,lines,r=12,lw=1.5,dash=None):
    rrect(x,y,w,h,r); c.set_source_rgb(*hexrgb(fill)); c.fill_preserve()
    c.set_source_rgb(*hexrgb(stroke)); c.set_line_width(lw); c.set_dash(dash or []); c.stroke(); c.set_dash([])
    n=len(lines); 
    for i,(s,size,bold,col) in enumerate(lines):
        text(s,x+w/2,y+h/2+(i-(n-1)/2)*(size+8),size,col,bold)
def arrow(pts,color="#5F5E5A",dash=None,lw=1.8):
    c.set_source_rgb(*hexrgb(color)); c.set_line_width(lw); c.set_dash(dash or [])
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke(); c.set_dash([])
    (x1,y1),(x2,y2)=pts[-2],pts[-1]; a=math.atan2(y2-y1,x2-x1); L=10
    c.move_to(x2,y2); c.line_to(x2-L*math.cos(a-0.4),y2-L*math.sin(a-0.4)); c.line_to(x2-L*math.cos(a+0.4),y2-L*math.sin(a+0.4)); c.close_path(); c.fill()

OURS=("#E1F5EE","#0F6E56"); STORY=("#FAEEDA","#BA7517")
# our boxes
FI=(30,110,200,92); SI=(290,110,200,92); RO=(930,330,240,92); PS=(470,425,260,92)
box(*FI,*OURS,[("find-ideas",19,True,"#085041"),("找點子 / ideate",14,False,"#2C2C2A")])
box(*SI,*OURS,[("shape-idea",19,True,"#085041"),("想清楚 / shape",14,False,"#2C2C2A")])
# build group
GX,GY,GW,GH=550,62,640,212
box(GX,GY,GW,GH,"#F4F3EF","#B4B2A9",[],r=14,lw=1.2,dash=[6,4])
text("mattpocock/skills：開發 / build",GX+16,GY+24,14,"#5F5E5A",True,"start")
pw,ph,gap=134,40,22
row1=["grill-with-docs","to-spec","to-tickets","implement"]; row2=["code-review","pr","retro"]
x0=GX+(GW-(4*pw+3*gap))/2; ya=GY+60; yb=GY+140
pos={}
for i,n in enumerate(row1): pos[n]=(x0+i*(pw+gap),ya)
for i,n in enumerate(row2): pos[n]=(x0+(i+1)*(pw+gap),yb)
for n,(x,y) in pos.items(): box(x,y,pw,ph,"#FFFFFF","#888780",[(n,14,False,"#2C2C2A")],r=8,lw=1.1)
def mid_r(n): x,y=pos[n]; return (x+pw,y+ph/2)
def mid_l(n): x,y=pos[n]; return (x,y+ph/2)
for a,b in zip(row1,row1[1:]): arrow([mid_r(a),(mid_l(b)[0]-2,mid_l(b)[1])],lw=1.4)
for a,b in zip(row2,row2[1:]): arrow([mid_r(a),(mid_l(b)[0]-2,mid_l(b)[1])],lw=1.4)
ix,iy=pos["implement"]; cx,cy=pos["code-review"]
arrow([(ix+pw/2,iy+ph),(ix+pw/2,iy+ph+20),(cx+pw/2,iy+ph+20),(cx+pw/2,cy-2)],lw=1.4)
# main arrows
arrow([(FI[0]+FI[2],FI[1]+FI[3]/2),(SI[0]-2,SI[1]+SI[3]/2)])
arrow([(SI[0]+SI[2],SI[1]+SI[3]/2),(GX-2,SI[1]+SI[3]/2)])
rx,ry=pos["retro"]
arrow([(rx+pw/2,ry+ph),(rx+pw/2,RO[1]-2)])
box(*RO,*OURS,[("review-outcome",19,True,"#085041"),("上線後回顧 / review",14,False,"#2C2C2A")])
# feedback loop over the top
fx=FI[0]+FI[2]/2
FX=GX+GW+30
arrow([(RO[0]+RO[2],RO[1]+RO[3]/2),(FX,RO[1]+RO[3]/2),(FX,26),(fx,26),(fx,FI[1]-2)],color="#0F6E56",lw=2.2)
text("新痛點回到發想 / new pain points feed the next round",(fx+FX)/2,14,14,"#0F6E56",True)
# project story
box(*PS,*STORY,[("project-story",19,True,"#854F0B"),("作品集與面試 / portfolio",14,False,"#2C2C2A")])
arrow([(SI[0]+SI[2]/2,SI[1]+SI[3]),(SI[0]+SI[2]/2,PS[1]+PS[3]/2),(PS[0]-2,PS[1]+PS[3]/2)],color="#BA7517",dash=[6,5],lw=1.6)
arrow([(RO[0]+RO[2]/2,RO[1]+RO[3]),(RO[0]+RO[2]/2,PS[1]+PS[3]/2),(PS[0]+PS[2]+2,PS[1]+PS[3]/2)],color="#BA7517",dash=[6,5],lw=1.6)
text("素材 / material",SI[0]+SI[2]/2+10,(SI[1]+SI[3]+PS[1]+PS[3]/2)/2,13,"#854F0B",False,"start")
text("素材 / material",RO[0]+RO[2]/2-10,(RO[1]+RO[3]+PS[1]+PS[3]/2)/2,13,"#854F0B",False,"end")
surf.write_to_png(out)
