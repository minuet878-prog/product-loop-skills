import math, cairocffi as cairo, sys
N=1024; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s)
def h(x): return tuple(int(x[i:i+2],16)/255 for i in (1,3,5))
r=200
c.new_sub_path(); c.arc(N-r,r,r,-math.pi/2,0); c.arc(N-r,N-r,r,0,math.pi/2); c.arc(r,N-r,r,math.pi/2,math.pi); c.arc(r,r,r,math.pi,1.5*math.pi); c.close_path()
g=cairo.LinearGradient(0,0,N,N); g.add_color_stop_rgb(0,*h("#1D9E75")); g.add_color_stop_rgb(1,*h("#0F6E56")); c.set_source(g); c.fill()
cx=cy=N/2; R=290
c.set_source_rgb(1,1,1); c.set_line_width(56); c.set_line_cap(cairo.LINE_CAP_ROUND)
c.arc(cx,cy,R,math.radians(-60),math.radians(250)); c.stroke()
a=math.radians(250); tx,ty=cx+R*math.cos(a),cy+R*math.sin(a)
ang=a+math.pi/2; L=120
c.move_to(tx+L*0.55*math.cos(ang),ty+L*0.55*math.sin(ang))
c.line_to(tx+L*0.75*math.cos(ang+2.4),ty+L*0.75*math.sin(ang+2.4))
c.line_to(tx+L*0.75*math.cos(ang-2.4),ty+L*0.75*math.sin(ang-2.4)); c.close_path(); c.fill()
for deg,col in [(-90+30,"#FFFFFF"),(30+20,"#FFFFFF"),(150,"#FFFFFF")]:
    pass
dots=[(200,"#FAEEDA"),(-20,"#E1F5EE"),(95,"#FFFFFF")]
for deg,col in [(-20,"#E1F5EE"),(95,"#E1F5EE"),(170,"#E1F5EE")]:
    a=math.radians(deg); x,y=cx+R*math.cos(a),cy+R*math.sin(a)
    c.arc(x,y,62,0,2*math.pi); c.set_source_rgb(*h("#0F6E56")); c.fill()
    c.arc(x,y,46,0,2*math.pi); c.set_source_rgb(*h(col)); c.fill()
c.arc(cx,cy,88,0,2*math.pi); c.set_source_rgb(*h("#FAEEDA")); c.fill()
c.arc(cx,cy,88,0,2*math.pi); c.set_source_rgb(*h("#BA7517")); c.set_line_width(14); c.stroke()
s.write_to_png(sys.argv[1])
