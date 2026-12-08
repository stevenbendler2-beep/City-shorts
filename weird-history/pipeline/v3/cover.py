import cairo, math, sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
W,H=1080,1920
def make(photo, label, line1, big, tagline, out, accent=(1,0.82,0.18), focus=0.5):
    im=Image.open(photo).convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x0=int((im.width-W)*focus); im=im.crop((x0,0,x0+W,H))
    im=ImageEnhance.Contrast(im).enhance(1.15); im=ImageEnhance.Color(im).enhance(1.1)
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
    a=np.asarray(im); buf=np.ndarray((H,W,4),np.uint8,buffer=surf.get_data())
    buf[:,:,0]=a[:,:,2];buf[:,:,1]=a[:,:,1];buf[:,:,2]=a[:,:,0];buf[:,:,3]=255; surf.mark_dirty()
    c=cairo.Context(surf)
    # vignette + top/bottom shade
    g=cairo.RadialGradient(W/2,H*0.42,200,W/2,H*0.5,1250); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,0.75)
    c.set_source(g); c.paint()
    g=cairo.LinearGradient(0,H*0.45,0,H); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(0.45,0,0,0,0.82); g.add_color_stop_rgba(1,0,0,0,0.95)
    c.set_source(g); c.rectangle(0,H*0.45,W,H); c.fill()
    g=cairo.LinearGradient(0,0,0,380); g.add_color_stop_rgba(0,0,0,0,0.7); g.add_color_stop_rgba(1,0,0,0,0)
    c.set_source(g); c.rectangle(0,0,W,380); c.fill()
    # thin book-cover frame
    c.set_source_rgba(*accent,0.85); c.set_line_width(4); c.rectangle(40,40,W-80,H-80); c.stroke()
    c.set_source_rgba(1,1,1,0.35); c.set_line_width(1.5); c.rectangle(56,56,W-112,H-112); c.stroke()
    def txt(s,font,size,y,col,spacing=0,weight=cairo.FONT_WEIGHT_NORMAL,slant=cairo.FONT_SLANT_NORMAL,maxw=900,shadow=True):
        c.select_font_face(font,slant,weight); c.set_font_size(size)
        while c.text_extents(s).x_advance+spacing*len(s)>maxw: size-=2; c.set_font_size(size)
        w=c.text_extents(s).x_advance+spacing*(len(s)-1); x=(W-w)/2
        if shadow:
            for dx,dy,al in [(0,6,0.55),(0,3,0.6)]:
                c.set_source_rgba(0,0,0,al); xx=x
                for ch in s:
                    c.move_to(xx+dx,y+dy); c.show_text(ch); xx+=c.text_extents(ch).x_advance+spacing
        c.set_source_rgba(*col); xx=x
        for ch in s:
            c.move_to(xx,y); c.show_text(ch); xx+=c.text_extents(ch).x_advance+spacing
        return size
    # label ribbon
    c.select_font_face('Bebas Neue',0,0); c.set_font_size(46); lw=c.text_extents(label).x_advance+8*len(label)+70
    c.set_source_rgba(0.78,0.08,0.08,0.95); c.rectangle((W-lw)/2,120,lw,72); c.fill()
    txt(label,'Bebas Neue',46,173,(1,1,1,1),spacing=8,shadow=False)
    # title block
    y=1010
    for ln in line1.split('\n'):
        txt(ln,'Anton',104,y,(1,1,1,1)); y+=118
    txt(big,'Anton',250,y+190,(*accent,1),maxw=960); y+=260
    c.set_source_rgba(*accent,0.9); c.rectangle(W/2-120,y+20,240,5); c.fill()
    txt(tagline,'Playfair Display',54,y+100,(1,1,1,0.95),slant=cairo.FONT_SLANT_ITALIC)
    txt('@Slideeevibessss','Bebas Neue',40,H-120,(1,1,1,0.75),spacing=3,shadow=False)
    surf.write_to_png(out)
if __name__=='__main__':
    make('/home/claude/city-shorts/photos/wh-roy-sullivan/05-lightning-strike.jpg','WEIRD HISTORY',
         'HE WAS STRUCK\nBY LIGHTNING','7 TIMES','...and survived every one.','cover_roy.png',focus=0.45)
