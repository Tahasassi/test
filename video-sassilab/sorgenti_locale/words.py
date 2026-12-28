import bpy,math,sys,random,os
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
FR=a[0];OUT=a[1];SPP=int(a[2]);PCT=int(a[3]);SCREEN=a[4] if len(a)>4 else '';TH=int(a[5]) if len(a)>5 else 4
FPS=24;TOT=15.5;random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=bpy.context.collection
def mat(n,c,r=.6,e=0,m=0,spec=.4):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Specular IOR Level'].default_value=spec
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    return x
def noisy(x,s,amt,sc=(1,1,1)):
    t=x.node_tree;b=t.nodes['Principled BSDF'];c=b.inputs['Base Color'].default_value[:];n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=3
    o=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;t.links.new(o.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector'])
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(*[v*(1-amt) for v in c[:3]],1);r.color_ramp.elements[1].color=(*[min(1,v*(1+amt)) for v in c[:3]],1)
    t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);return x
def add(me,n,M,loc=(0,0,0),rot=0):
    o=bpy.data.objects.new(n,me);o.location=loc;o.rotation_euler[2]=rot;C.objects.link(o)
    if M and not me.materials:me.materials.append(M)
    return o
def mesh(n,v,f,M):me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.materials.append(M);return me
def box(x0,x1,y0,y1,z0,z1,M,bev=0):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];o=add(mesh('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],M),'b',None)
    if bev:d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=3
    return o
def lathe(prof,M,n=40):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)];f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)]
    me=mesh('l',v,f,M)
    for p in me.polygons:p.use_smooth=True
    return me
wall_out=noisy(mat('wo',(.045,.085,.085),.9),1.2,.3);wood_red=noisy(mat('wr',(.16,.022,.014),.42),3,.35,(1,1,6));stone=noisy(mat('st',(.075,.085,.095),.75),2.2,.4);far=noisy(mat('far',(.018,.035,.045),.95),.8,.3)
yel=noisy(mat('y',(.80,.56,.20),.85),1.5,.09);cream=mat('cr',(.82,.72,.48),.9);floor=noisy(mat('fl',(.20,.075,.03),.38),2,.4,(8,.6,1));linen=mat('li',(.86,.84,.78),.85);china=mat('ch',(.88,.87,.83),.18);dark=mat('dk',(.012,.012,.014),.25);chairM=noisy(mat('chr',(.13,.035,.015),.4),4,.3);brass=mat('br',(.7,.42,.13),.3,0,.9);green=mat('gr',(.02,.09,.06),.15);amber=mat('am',(.25,.07,.015),.12);wax=mat('wx',(.9,.8,.6),.5);flame=mat('fm',(1,.55,.16),.5,28);bulb=mat('bu',(1,.80,.45),.5,14);shade=mat('sh',(.03,.12,.09),.35);coffee=mat('cf',(.03,.012,.006),.08);sugar=noisy(mat('su',(.9,.88,.84),.6),300,.15)
def thin(n,fac,tint):
    x=bpy.data.materials.new(n);x.use_nodes=True;t=x.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');m=t.nodes.new('ShaderNodeMixShader');g=t.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.06;tr=t.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*tint,1);f=t.nodes.new('ShaderNodeLayerWeight');f.inputs[0].default_value=fac;t.links.new(f.outputs['Facing'],m.inputs[0]);t.links.new(tr.outputs[0],m.inputs[1]);t.links.new(g.outputs[0],m.inputs[2]);t.links.new(m.outputs[0],o.inputs[0]);return x
glass=thin('g',.32,(.93,.96,.95))
# --- street
box(-14,14,-20,0,-.3,0,stone);box(-14,14,-1.7,0,0,.14,stone,.02)
for i in range(-14,14):
    for j in range(0,9): 
        if random.random()<.55:box(i+random.uniform(0,.1),i+.94,-2.75-j*.62,-2.2-j*.62,-.05,.006+random.random()*.014,stone,.012)
WX,WZ0,WZ1=1.9,.62,3.15;BX=2.75
box(-BX,-WX,-.02,.2,.14,3.5,wood_red);box(WX,BX,-.02,.2,.14,3.5,wood_red);box(-WX,WX,-.02,.2,.14,WZ0,wood_red);box(-BX,BX,-.12,.2,WZ1,3.62,wood_red,.02);box(-BX-.1,BX+.1,-.24,.2,3.62,3.76,wood_red,.02);box(-WX,WX,-.08,.2,WZ0-.06,WZ0,brass)
for x in(-WX,WX):box(x-.04,x+.04,-.06,.12,WZ0,WZ1,wood_red)
box(-BX,BX,0,.2,3.76,11,wall_out);box(-BX,-BX+.2,0,9,0,11,wall_out);box(BX-.2,BX,0,9,0,11,wall_out)
for x in(-1.5,1.5):
    box(x-.62,x+.62,-.06,.02,4.7,6.7,mat('fr',(.10,.12,.10),.8));
    for k in(0,1):
        box(x-.56+k*.57,x-.01+k*.57,-.11,-.05,4.78,6.62,mat('sht',(.02,.055,.045),.7))
        for q in range(16):box(x-.52+k*.57,x-.05+k*.57,-.13,-.1,4.86+q*.108,4.92+q*.108,mat('sl',(.03,.075,.06),.7))
# neighbours
box(-14,-4.1,-1.6,16,0,9.5,far);box(3.75,14,-.9,16,0,10.5,far);box(-6,6,17,18,0,8,far)
for x,z in((-4.9,2),(-4.9,5.4)):box(x-.5,x+.5,-1.66,-1.58,z-.8,z+.9,mat('dw',(.008,.016,.022),.4))
# --- room
RX=2.3;RY=8.9;RZ=3.4
box(-RX,RX,.2,RY,.08,.14,floor);box(-RX,RX,.2,RY,RZ,RZ+.1,cream);box(-RX-.1,-RX,.2,RY,0,RZ,yel);box(RX,RX+.1,.2,RY,0,RZ,yel);box(-RX,RX,RY,RY+.1,0,RZ,yel)
box(-RX,-RX+.04,.2,RY,.14,1.22,wood_red);box(RX-.04,RX,.2,RY,.14,1.22,wood_red);box(-RX,-RX+.07,.2,RY,1.22,1.28,wood_red);box(RX-.07,RX,.2,RY,1.22,1.28,wood_red)
F=.14
def cloth():
    n=96;hw=.40;top=F+.75;v=[];f=[]
    def sq(t,h):
        q=t*4;s=int(q)%4;u=(q%1)*2-1;return[(u*h,-h),(h,u*h),(-u*h,h),(-h,-u*h)][s]
    rings=[(0.02,0,0),(hw*.6,0,0),(hw,0,0),(hw+.012,-.02,.0),(hw+.03,-.16,.012),(hw+.045,-.33,.026)]
    for h,dz,w in rings:
        for i in range(n):x,y=sq(i/n,h);k=1+w/hw*math.sin(i/n*2*math.pi*14);v.append((x*k,y*k,top+dz))
    for r in range(len(rings)-1):
        for i in range(n):f.append((r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))
    me=mesh('cl',v,f,linen)
    for p in me.polygons:p.use_smooth=True
    return me
CL=cloth();leg=lathe([(.03,F),(.03,F+.72)],chairM);foot=lathe([(.24,F),(.24,F+.03),(.04,F+.06)],chairM)
wg=lathe([(.034,0),(.032,.003),(.004,.006),(.004,.085),(.02,.10),(.036,.13),(.037,.16),(.031,.205)],glass,28);plate=lathe([(.001,.004),(.07,.004),(.115,.018),(.118,.018),(.075,0)],china,48);cnd=lathe([(.0001,.07),(.018,.07),(.018,0)],wax,20);cup0=lathe([(.03,0),(.032,.06),(.031,.06)],glass,24);fl=lathe([(.0001,.045),(.004,.03),(.007,.014),(.004,.003),(.0001,0)],flame,14)
CH=[]
def chair(x,y,r):
    p=bpy.data.objects.new('ch',None);p.location=(x,y,F);p.rotation_euler[2]=r;C.objects.link(p)
    for b in[(-.19,.19,-.19,.19,.43,.465),(-.19,-.155,-.19,-.155,0,.43),(.155,.19,-.19,-.155,0,.43),(-.19,-.155,.155,.19,0,.92),(.155,.19,.155,.19,0,.92),(-.19,.19,.16,.185,.80,.92),(-.19,.19,.163,.182,.62,.68)]:o=box(*b,chairM,.006);o.parent=p
FL=[]
for y in(1.55,3.05,4.55,6.05):
    for x in(-1.0,1.0):
        add(CL,'c',None,(x,y,0));add(leg,'c',None,(x,y,0));add(foot,'c',None,(x,y,0));z=F+.752;s=1 if x>0 else -1
        for d in(-1,1):
            add(plate,'p',None,(x+.0,y+d*.23,z));box(x-.045,x+.045,y+d*.23-.06,y+d*.23+.06,z+.019,z+.034,linen,.006);add(wg,'w',None,(x-s*.19,y+d*.10,z));add(wg,'w',None,(x+s*.21,y+d*.13,z))
        add(cnd,'k',None,(x,y,z)).scale=(1.3,1.3,2.1);f=add(fl,'f',None,(x,y,z+.15));FL.append(f)
        chair(x,y-.62,math.pi);chair(x,y+.62,0)
sh=lathe([(.03,.24),(.05,.22),(.21,0),(.205,0),(.045,.215)],shade);bl=lathe([(.0001,.09),(.04,.07),(.05,.03),(.035,-.01),(.0001,-.02)],bulb,24)
for y in(1.55,3.05,4.55,6.05):
    for x in(-1.0,1.0):
        add(sh,'s',None,(x,y,2.32));add(bl,'s',None,(x,y,2.36));box(x-.006,x+.006,y-.006,y+.006,2.55,RZ,dark)
        l=bpy.data.lights.new('l','POINT');l.energy=23;l.color=(1,.78,.44);l.shadow_soft_size=.09;o=bpy.data.objects.new('l',l);o.location=(x,y,2.28);C.objects.link(o)
def area(loc,rot,sx,sy,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=rot;C.objects.link(o);o.visible_camera=False;return o
area((0,4.2,RZ-.05),(0,0,0),4.2,7,80,(1,.83,.52));area((0,.45,2.2),(math.radians(-58),0,0),3.2,1.3,300,(1,.56,.17));area((0,7.0,2.6),(math.radians(38),0,0),1.2,.5,14,(1,.80,.5))
# counter
CY,CZ=7.32,1.12
box(-1.75,1.75,CY-.16,CY+.55,CZ-.05,CZ,chairM,.012);box(-1.68,1.68,CY-.08,CY+.5,F,CZ-.05,wood_red)
for i in range(6):box(-1.60+i*.54,-1.14+i*.54,CY-.1,CY-.08,F+.14,CZ-.16,chairM,.01)
for z in(1.55,1.98,2.41):box(-1.7,1.7,RY-.28,RY,z,z+.035,chairM)
bot=[lathe([(.0001,0),(.036,0),(.037,.17),(.03,.20),(.013,.235),(.013,.30),(.0001,.30)],m,20) for m in(green,amber,mat('bt',(.12,.01,.012),.12))]
for z in(1.585,2.015,2.445):
    for i in range(23):
        if random.random()<.86:o=add(random.choice(bot),'b',None,(-1.55+i*.14+random.uniform(-.02,.02),RY-.14,z));o.scale=(1,1,random.uniform(.82,1.08))
# hero props on the counter
PY=CY-.02
saucer=lathe([(.0001,.004),(.035,.004),(.062,.013),(.064,.012),(.04,0)],china,64);cup=lathe([(.0001,.012),(.024,.012),(.034,.03),(.038,.062),(.0365,.062),(.032,.03),(.0001,.018)],china,64);cof=lathe([(.0001,.052),(.0352,.052)],coffee,48)
for m in(saucer,cup,cof):add(m,'cup',None,(-.105,PY-.055,CZ))
hd=bpy.data.curves.new('h','CURVE');hd.dimensions='3D';hd.bevel_depth=.0035;sp=hd.splines.new('NURBS');pts=[(-.036,0,.05),(-.062,0,.052),(-.062,0,.026),(-.032,0,.024)];sp.points.add(3)
for p,q in zip(sp.points,pts):p.co=(*q,1)
sp.use_endpoint_u=True;hd.materials.append(china);o=bpy.data.objects.new('h',hd);o.location=(-.105,PY-.055,CZ);C.objects.link(o)
bowl=lathe([(.0001,.005),(.03,.005),(.045,.03),(.048,.06),(.046,.06),(.042,.03),(.0001,.02)],china,64);heap=lathe([(.0001,.072),(.02,.066),(.043,.052)],sugar,40)
for m in(bowl,heap):add(m,'bw',None,(.10,PY+.0,CZ))
for i in range(260):
    r=random.gauss(0,.035);t=random.random()*6.28;s=random.uniform(.0006,.0013);x=.07+r*math.cos(t);y=PY-.075+r*.6*math.sin(t);box(x,x+s,y,y+s,CZ,CZ+s,sugar)
# phone, its screen is exactly 9:16
SW=.0780;SH=SW*16/9;pz=CZ+.006+SH/2;box(-SW/2-.0035,SW/2+.0035,PY+.0005,PY+.009,CZ,CZ+SH+.012,dark,.0025);box(-.03,.03,PY+.009,PY+.045,CZ,CZ+.05,chairM,.004)
me=mesh('scr',[(-SW/2,PY,pz-SH/2),(SW/2,PY,pz-SH/2),(SW/2,PY,pz+SH/2),(-SW/2,PY,pz+SH/2)],[(0,1,2,3)],dark);uv=me.uv_layers.new(name='u')
for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=c
so=add(me,'scr',None)
if SCREEN:
    x=bpy.data.materials.new('sm');x.use_nodes=True;t=x.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(SCREEN));t.links.new(i.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0]);me.materials.clear();me.materials.append(x)
# clock
add(lathe([(.0001,.03),(.17,.03),(.19,0)],china,64),'ck',None,(0,RY-.01,2.98)).rotation_euler=(math.pi/2,0,0)
for a_,l_,w_ in((.6,.10,.012),(-1.9,.145,.008)):
    o=box(-w_,w_,-.004,.004,0,l_,dark);o.location=(0,RY-.05,2.98);o.rotation_euler=(0,a_,0)
# --- words, inside the room
TX=[]
def text(s,loc,size,it=0,col=(1,.95,.86),e=1.15,al='CENTER',w=(-9,99)):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=bpy.data.fonts.load(os.path.abspath(f"loc/dm-{'italic' if it else 'normal'}.ttf"));c.size=size;c.align_x=al;c.space_character=.97;c.extrude=size*.012
    m=bpy.data.materials.new('tm');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=e;mx=t.nodes.new('ShaderNodeMixShader');tr=t.nodes.new('ShaderNodeBsdfTransparent');t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(em.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);v=t.nodes.new('ShaderNodeOutputAOV');v.aov_name='txt';v.inputs['Value'].default_value=1
    c.materials.append(m);o=bpy.data.objects.new('t',c);TX.append((mx,v,w,o));o.location=loc;o.rotation_euler[0]=math.pi/2;C.objects.link(o);o.visible_diffuse=False;o.visible_glossy=False;o.visible_shadow=False;return o
RED=(.78,.03,.025)
W1,W2,W3,W4,W5=(-9,2.75),(3.05,4.6),(5.4,7.6),(8.9,12.2),(12.45,99)
text('Hai acceso',(0,-.5,5.05),1.08,w=W1);text('le luci.',(0,-.5,3.98),1.25,1,w=W1)
text('Hai',(0,4.25,2.22),.50,w=W2);text('apparecchiato.',(0,4.25,1.80),.43,1,w=W2)
text('È tutto',(0,6.65,2.12),.48,w=W3);text('pronto.',(0,6.65,1.67),.54,1,w=W3)
TY=7.36
text('Ma là fuori',(0,TY,CZ+.300),.056,w=W4);text('nessuno sa',(0,TY,CZ+.244),.060,w=W4);text('che esisti.',(0,TY,CZ+.180),.068,1,RED,1.3,w=W4)
text('Fatti',(0,TY,CZ+.282),.080,w=W5);text('trovare.',(0,TY,CZ+.208),.086,1,RED,1.3,w=W5);text('@sassilab.it',(0,TY,CZ+.171),.024,w=W5)
# --- night
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.018,.05,.075,1);w.node_tree.nodes['Background'].inputs[1].default_value=.8
area((-5.0,-6.5,6.5),(math.radians(48),0,math.radians(-42)),.5,.5,240,(.55,.80,.85))
# --- camera path
from scipy.interpolate import PchipInterpolator as PI
TF=math.tan(math.radians(31));dend=SH/2/TF
K=[(0,-10.4,2.15),(1.6,-7.3,2.1),(3.1,-1.7,1.85),(4.1,.6,1.55),(5.8,2.35,1.36),(7.6,4.3,1.36),(9.1,6.0,1.40),(10.2,PY-.60,1.34),(13.2,PY-.44,pz+.052),(15.5,PY-dend,pz)]
py=PI([k[0] for k in K],[k[1] for k in K]);pzz=PI([k[0] for k in K],[k[2] for k in K])
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);C.objects.link(cam);S.camera=cam;cd.sensor_fit='VERTICAL';cd.angle=math.radians(62);cd.clip_start=.01;cd.clip_end=80
R=S.render;R.engine='CYCLES';R.resolution_x=1080;R.resolution_y=1920;R.resolution_percentage=PCT;R.use_persistent_data=True;R.threads_mode='FIXED';R.threads=TH
c=S.cycles;c.device='CPU';c.samples=SPP;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=2;c.transparent_max_bounces=12;c.transmission_bounces=2;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=3;c.use_light_tree=True
S.view_settings.view_transform='Standard';S.view_settings.look='None'
vl=S.view_layers[0];av=vl.aovs.add();av.name='txt';av.type='VALUE'
R.image_settings.media_type='MULTI_LAYER_IMAGE';R.image_settings.file_format='OPEN_EXR_MULTILAYER';R.image_settings.color_depth='16';R.image_settings.exr_codec='ZIP'
N=round(TOT*FPS);L=range(N) if FR=='all' else [int(x) for x in FR.split(',')] if ':' not in FR else range(*[int(x) for x in FR.split(':')])
import time
# words only, at full size: keeps small lettering sharp
keep={o.name for _,_,_,o in TX}
for o in bpy.data.objects:
    if o.type in('MESH','CURVE','LIGHT','FONT') and o.name not in keep:o.hide_render=True
S.world=bpy.data.worlds.new('blk');S.world.use_nodes=True
for n in S.world.node_tree.nodes:
    if n.type=='BACKGROUND':n.inputs[1].default_value=0
c.use_denoising=False;c.use_adaptive_sampling=False;c.max_bounces=0
def any_text(t):return any(max(0,min(1,(t-w[0])/.3))*max(0,min(1,(w[1]-t)/.25))>0 for _,_,w,_ in TX)
L=[f for f in L if any_text(f/FPS)]
for fr in L:
    p=f'{OUT}/{fr:04d}.exr'
    if os.path.exists(p):continue
    t=fr/FPS;y=float(py(t));z=float(pzz(t))
    if t>13.2:u=(t-13.2)/(TOT-13.2);q=.75*u*u*(3-2*u)+.25*u;d=.44*(dend/.44)**q;y=PY-d;z=pz+.052*(d-dend)/(.44-dend)
    calm=min(1,max(0,(TOT-t)/3))
    cam.location=(.05*math.sin(t*.9)*max(0,min(1,(9-t)/3))*min(1,t),y,z);pit=(.075*max(0,1-t/3.8));cam.rotation_euler=(math.pi/2+pit,0,0)
    for i,f in enumerate(FL):f.scale=(2,2,1.9+.22*math.sin(t*9+i*2.1)+.12*math.sin(t*17+i))
    for mx,v,w,o in TX:
        k=max(0,min(1,(t-w[0])/.3))*max(0,min(1,(w[1]-t)/.25));mx.inputs[0].default_value=k;v.inputs['Value'].default_value=k;o.hide_render=k<=0
    t0=time.time();R.filepath=os.path.abspath(p)[:-4];bpy.ops.render.render(write_still=True)
    q=R.filepath+'.exr'
    print('F',fr,round(time.time()-t0,1),os.path.exists(q),flush=True)
