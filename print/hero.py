#!/usr/bin/env python3
"""Builds print/hero.jpg from print/rendering/front.png: studio background and the display lit with
the motif of the ESPHome example (battery 60 %, grid export). Needs numpy and Pillow."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
import numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
K=2  # output scale
base=Image.open(R+'print/rendering/front.png').convert('RGBA'); W,H=base.width*K,base.height*K
base=base.resize((W,H),Image.LANCZOS)
# corners of the display opening in the output picture: check them if the view `front` changes
quad=[(598,352),(1184,249),(1392,948),(800,1058)]  # display opening, TL TR BR BL

# motif as in the ESPHome example: battery at 60 % (left), grid export (right)
white=(225,232,255); blue=(25,180,255)
px={}
for x,y in [(1,0),(2,0)]+[(0,y) for y in range(1,7)]+[(3,y) for y in range(1,7)]+[(x,7) for x in range(4)]+[(x,y) for x in (1,2) for y in range(3,7)]:
    px[x,y]=white
exp=Image.open(R+'ha_scripts/images/matrix_lowres/export.gif').convert('RGBA')
for y in range(8):
    for x in range(4,8):
        if exp.getpixel((x,y))[3] and sum(exp.getpixel((x,y))[:3]): px[x,y]=blue

# display face drawn flat, 20 px per mm, then warped into the opening
m=20; fw,fh=int(64.5*m),int(67*m)
face=Image.new('RGB',(fw,fh),(7,8,11)); glow=Image.new('RGB',(fw,fh),(0,0,0))
def cell(x,y,inset=0.55):
    cx=fw/2+(x-3.5)*8.14*m; cy=fh/2+(y-3.5)*8.5*m
    hw=(8.14/2-inset)*m; hh=(8.5/2-inset)*m
    return [cx-hw,cy-hh,cx+hw,cy+hh],(cx,cy)
yy,xx=np.mgrid[0:fh,0:fw]
for y in range(8):
    for x in range(8):
        box,(cx,cy)=cell(x,y)
        d=ImageDraw.Draw(face)
        if (x,y) not in px:
            d.rounded_rectangle(box,radius=18,fill=(22,23,31),outline=(34,35,46),width=4); continue
        c=np.array(px[x,y],float)
        r=np.clip(np.hypot((xx-cx)/(4.2*m),(yy-cy)/(4.4*m)),0,1)[...,None]
        core=c+(255-c)*0.55*(1-r)**1.5
        col=core*(1-0.28*r**2)
        mask=Image.new('L',(fw,fh),0); ImageDraw.Draw(mask).rounded_rectangle(box,radius=18,fill=255)
        face.paste(Image.fromarray(col.clip(0,255).astype(np.uint8)),(0,0),mask)
        ImageDraw.Draw(glow).rounded_rectangle(box,radius=18,fill=px[x,y])
face=ImageChops.screen(face, ImageEnhance.Brightness(glow.filter(ImageFilter.GaussianBlur(70))).enhance(0.55))

def coeffs(dst,src):
    A=[];b=[]
    for (X,Y),(u,v) in zip(dst,src):
        A+=[[X,Y,1,0,0,0,-u*X,-u*Y],[0,0,0,X,Y,1,-v*X,-v*Y]]; b+=[u,v]
    return np.linalg.solve(A,b)
co=coeffs(quad,[(0,0),(fw,0),(fw,fh),(0,fh)])
def warp(im,mode='RGB'):
    return im.transform((W,H),Image.PERSPECTIVE,co,Image.BICUBIC)
mask=Image.new('L',(fw,fh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,fw-1,fh-1],radius=int(2.2*m),fill=255)
mask=warp(mask,'L')

# studio backdrop
Y,X=np.mgrid[0:H,0:W]
t=np.clip(np.hypot((X-W*0.56)/(W*0.75),(Y-H*0.40)/(H*0.85)),0,1)[...,None]
bg=np.array([52,58,72])*(1-t)+np.array([9,10,14])*t
bg=Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
alpha=base.getchannel('A')
sh=Image.new('L',(W,H),0)
ImageDraw.Draw(sh).ellipse([W*0.14,H*0.80,W*0.88,H*0.97],fill=200)
bg.paste((0,0,0,255),(0,0),sh.filter(ImageFilter.GaussianBlur(35)))

# housing: key light from the upper left, rim light along the top
arr=np.array(base).astype(float)
light=1.22-0.45*(X/W)*0.6-0.45*(Y/H)*0.6
arr[...,:3]=(arr[...,:3]*light[...,None]).clip(0,255)
body=Image.fromarray(arr.astype(np.uint8),'RGBA')
rim=ImageChops.subtract(alpha, ImageChops.offset(alpha,3,4))
body.paste((165,185,215,255),(0,0),rim.point(lambda v:v*0.55))
out=Image.alpha_composite(bg,body)
out.paste(warp(face),(0,0),mask)
# light spilling onto the frame
bloom=warp(glow).filter(ImageFilter.GaussianBlur(28))
out=ImageChops.screen(out.convert('RGB'), ImageEnhance.Brightness(bloom).enhance(0.45))
out.save(R+'print/hero.jpg', quality=92)
