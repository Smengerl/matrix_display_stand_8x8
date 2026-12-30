"""Renders the pictures in print/gallery: the display lit with the motif of the ESPHome example
(battery 60 %, grid export), open views and an exploded view.

Runs inside Fusion with WS2812_Single open, read-only and unchanged. It lights the diffuser cells with
emissive appearances and moves parts for the exploded view: close the design without saving afterwards."""
import os, math, time
import adsk.core, adsk.fusion

REPO = '~/Coding/matrix_display_stand_8x8'  # where this repository is checked out
SIZE, QUALITY = (1600, 1200), 75
# az/el: camera direction in degrees, width: visible width in cm, explode: offset in cm
SHOTS = [
    {'name': 'hero', 'az': -36, 'el': 20, 'width': 16.5},
    {'name': 'back', 'az': 145, 'el': 24, 'width': 20},
    {'name': 'matrix', 'az': -28, 'el': 22, 'width': 17, 'hide': ['display_cover', 'display_diffusor', 'display_grid']},
    {'name': 'base', 'az': 150, 'el': -48, 'width': 17, 'hide': ['base_box_cover', 'cover_screws'], 'ground': False},
    {'name': 'exploded', 'az': -55, 'el': 20, 'width': 28, 'window': True, 'ground': False, 'explode': {'_LED_Matrix': 2.5, '_Cylinder head screw': 4, 'display_diffusor': 5.5, 'display_grid': 7, 'frame_window': 8.5, 'display_cover': 10.5, 'base_cover': 3}},
]


def run(_context: str):
    app=adsk.core.Application.get()
    d=app.activeDocument
    assert d.name.startswith('WS2812_Single') and d.dataFile.isReadOnly and not d.isModified
    des=adsk.fusion.Design.cast(d.products.itemByProductType('DesignProductType'))
    out=os.path.join(os.path.expanduser(REPO),'print','gallery')
    lib=app.materialLibraries.itemByName('Fusion-Darstellungsbibliothek').appearances
    base=lib.itemByName('LED - SMD 5050 - 20 lm (Weiß)')
    def app_(name,rgb,lum):
        a=des.appearances.itemByName(name) or des.appearances.addByCopy(base,name)
        for p in a.appearanceProperties:
            if p.id=='opaque_luminance': p.value=lum
            elif p.id in ('opaque_albedo','opaque_luminance_modifier','surface_albedo'):
                p.value=adsk.core.Color.create(*rgb,255)
        return a
    white=app_('LED an weiss',(215,225,255),300.0)
    blue=app_('LED an blau',(10,120,255),300.0)
    off=lib.itemByName('Kunststoff - matt (Schwarz)') or des.appearances.itemByName('Kunststoff - matt (Schwarz)')
    W={(1,0),(2,0)}|{(0,y) for y in range(1,7)}|{(3,y) for y in range(1,7)}|{(x,7) for x in range(4)}|{(x,y) for x in (1,2) for y in range(3,7)}
    B={(5,2),(5,3),(6,3),(5,4),(6,4),(7,4),(5,5),(6,5),(5,6)}
    occ={o.component.name:o for o in des.rootComponent.allOccurrences}
    body=occ['display_diffusor'].bRepBodies.item(0)
    u=adsk.core.Vector3D.create(0,0.5,0.866025); n=adsk.core.Vector3D.create(0,-0.866025,0.5)
    cells=[]
    for f in body.faces:
        if f.geometry.surfaceType!=0 or not 0.3<f.area<0.5: continue
        ok,v=f.evaluator.getNormalAtPoint(f.pointOnFace)
        if v.dotProduct(n)>0.99: cells.append((f.centroid.x,f.centroid.asVector().dotProduct(u),f))
    assert len(cells)==64
    x0=min(c[0] for c in cells); h1=max(c[1] for c in cells); seen=set()
    for x,h,f in cells:
        k=(round((x-x0)/0.814),round((h1-h)/0.85)); seen.add(k)
        f.appearance=white if k in W else blue if k in B else off
    assert len(seen)==64 and max(a for a,b in seen)==7 and max(b for a,b in seen)==7, sorted(seen)
    occ['frame_window'].isLightBulbOn=False
    s=des.renderManager.sceneSettings
    s.backgroundSolidColor=adsk.core.Color.create(34,40,54,255)
    s.isGroundDisplayed=True; s.isGroundReflections=True; s.groundRoughness=0.3
    vp=app.activeViewport; r=des.renderManager.rendering; s=des.renderManager.sceneSettings
    r.aspectRatio=adsk.fusion.RenderAspectRatios.CustomRenderAspectRatio
    W,H=SIZE; r.resolutionWidth=W; r.resolutionHeight=H
    r.renderQuality=QUALITY; r.isBackgroundTransparent=False
    occs={o.fullPathName:o for o in des.rootComponent.allOccurrences}
    def find(prefix): return [o for o in des.rootComponent.allOccurrences if o.component.name.startswith(prefix)]
    def light(name,on):
        for o in find(name): o.isLightBulbOn=on
    for shot in SHOTS:
        name=shot['name']
        for o in des.rootComponent.allOccurrences: o.isLightBulbOn=True
        hide=list(shot.get('hide',[]))+([] if shot.get('window') else ['frame_window'])
        for h in hide:
            if h=='cover_screws':
                for i in (8,9,10,11): occs['base:1+_Button head screw M3x8:%d'%i].isLightBulbOn=False
            else: light(h,False)
        n=(0,-0.866025,0.5)
        for prefix,dist in shot.get('explode',{}).items():
            if prefix=='base_cover':
                tg=find('base_box_cover')+[occs['base:1+_Button head screw M3x8:%d'%i] for i in (8,9,10,11)]
                vec=(0,0,-dist)
            else: tg=find(prefix); vec=(n[0]*dist,n[1]*dist,n[2]*dist)
            for o in tg:
                m=o.transform2; t=m.translation
                m.translation=adsk.core.Vector3D.create(t.x+vec[0],t.y+vec[1],t.z+vec[2]); o.transform2=m
        adsk.doEvents()
        s.isGroundDisplayed=shot.get('ground',True)
        pts=[]
        for o in des.rootComponent.allOccurrences:
            if o.isVisible:
                for b in o.bRepBodies: pts.append(b.boundingBox)
        t=adsk.core.Point3D.create(*[(min(getattr(p.minPoint,k) for p in pts)+max(getattr(p.maxPoint,k) for p in pts))/2 for k in 'xyz'])
        a,e=math.radians(shot['az']),math.radians(shot['el'])
        dirv=adsk.core.Vector3D.create(math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))
        angle=0.3; field=shot['width']*min(vp.width,vp.height)/vp.width
        dirv.scaleBy(field/2/math.tan(angle/2))
        eye=t.copy(); eye.translateBy(dirv)
        c=adsk.core.Camera.create(); c.cameraType=adsk.core.CameraTypes.PerspectiveCameraType
        c.target=t; c.eye=eye; c.upVector=adsk.core.Vector3D.create(0,0,1); c.perspectiveAngle=angle
        fu=r.startLocalRender(os.path.join(out,name+'.jpg'),c)
        while fu.renderState in (adsk.fusion.LocalRenderStates.QueuedLocalRenderState,adsk.fusion.LocalRenderStates.ProcessingLocalRenderState):
            adsk.doEvents(); time.sleep(0.2)
        print(name,fu.renderState,flush=True)
