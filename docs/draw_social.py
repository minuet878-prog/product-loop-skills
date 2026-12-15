import cairocffi as cairo, sys
W,H=1280,640; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
c.set_source_rgb(1,1,1); c.paint()
c.set_source_rgb(0x0F/255,0x6E/255,0x56/255); c.rectangle(0,0,W,10); c.fill()
F="Noto Sans CJK TC"
def t(txt,y,size,bold,rgb):
    c.select_font_face(F,0,1 if bold else 0); c.set_font_size(size); e=c.text_extents(txt)
    c.move_to((W-e[4])/2,y); c.set_source_rgb(*rgb); c.show_text(txt)
t("product-loop-skills",88,54,True,(0.17,0.17,0.16))
t("從找點子、想清楚、上線回顧，到整理成作品集的 AI 產品開發迴圈",138,26,False,(0.37,0.37,0.35))
img=cairo.ImageSurface.create_from_png(sys.argv[1]); iw,ih=img.get_width(),img.get_height()
sc=min((W-80)/iw,(H-190)/ih); c.save(); c.translate((W-iw*sc)/2,170); c.scale(sc,sc); c.set_source_surface(img,0,0); c.paint(); c.restore()
s.write_to_png(sys.argv[2])
