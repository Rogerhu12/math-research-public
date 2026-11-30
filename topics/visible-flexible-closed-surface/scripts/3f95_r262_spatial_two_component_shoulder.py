"""Continuous metric and full normal tube for new R399 meridional displacements."""
import hashlib, importlib.util, argparse
from pathlib import Path
import numpy as np
src=Path(__file__).with_name('3f95_r262_spatial_corrected_shoulder_proof.py')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='5f41ef949faa7f5a0fb36971268a0b7f15e5d126b46fb46c4428a73cc11d9b77'
def module(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
base=module('registered_base',src)
from fractions import Fraction as Q
I=base.I;dn=base.dn;up=base.up;src_ranges=base.src_ranges;tensor=base.tensor;ivbox=base.ivbox;interval_pos_pow=base.interval_pos_pow
def gram_cover(c,ns,na,nt,ij,goal):
 
 assert ns%2==0 and na%4==0 and c.shape[0]==3 and c.shape[1]==9
 nm=(c.shape[2]-1)//2
 nodes,r,sinp,cosp,k,P,S,dP,Z,kp,tr,dt=src_ranges(ns,na,nm)
 if ij is None:
  ii,jj=np.indices((ns,na));ii,jj=ii.ravel(),jj.ravel()
 else:ii,jj=ij
 take=lambda x,ix:I(x.l[ix],x.h[ix])
 outer=lambda x,y:take(x,ii)*take(y,jj)
 blob=[[],[],[]]
 for i in range(3):
  out=[I(0),I(0),I(0)]
  for j,center in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
   half=min(.17,center,1-center)
   y=tensor([I(I(a).l,I(b).h) for a,b in zip(nodes,nodes[1:])]);u=(y-center)/half;v=I(1)-u.sq()
   B=interval_pos_pow(v,4);Bs=(I(-8)/half)*u*interval_pos_pow(v,3)
   f=I(0);d=I(0)
   for x,a,b in zip(c[i,j],tr,dt):
    f=f+x*a;d=d+x*b
   for h,(rad,an) in enumerate([(B,f),(Bs,f),(B,d)]):out[h]=out[h]+outer(rad,an)
  blob[i]=out
 R=take(r,ii);F=1-R;rs=take(sinp,ii);zs=take(cosp,ii);k=take(k,ii)
 P=take(P,jj);S=take(S,jj);peak=0;allmax=np.zeros(len(ii))
 # Conservative uniform spatial frame errors; source of each constant is
 # explained and independently checked in the signed-input geometry module.
 J=I(Q(84,10**6)).h;klo=(1-I(J));khi=(1+I(J));k2=I(klo.l,khi.h).sq()
 al=I(-.00001243,.00001243);merr=I(-.00002421,.00002421);Fe=F+I(-1e-10,1e-10)
 W0=I(-.00002578,.00002578)
 for j in range(nt):
  t=I(I(Q(j,nt)).l,I(Q(j+1,nt)).h)
  b,bs,ba=(t*v for v in blob[0]);ph,phs,pha=(t*v for v in blob[1])
  d,ds,da=(t*v for v in blob[2])
  w=(I(-Q(3,20))*t*rs*(S+Q(159,250))/F)+W0
  m=(F+Q(3,20)*t*P)+merr;den=m+Fe*pha
  if np.min(den.l)<=.28:raise ValueError('nonpositive chart')
  g=(zs*b-rs*d-Fe*pha)/den;A=1+g;B=ba/den;C=da/den
  assert np.max((m/den).h)<2 and np.max((A.sq()+B.sq()+C.sq()).h)<1.44
  W=w-Fe*phs-al
  f=bs-k*d+W*B;e0=k*b+ds+W*C;h=W*A
  E=(2*e0+e0.sq()+f.sq()+h.sq()-(k2-1))/k2
  Fm=((1+e0)*C+f*B+h*A)/I(klo.l,khi.h)
  G=2*g+g.sq()+B.sq()+C.sq()
  extraV=I(Q(17,100000));extraU=I(Q(4,10**6))
  if max((1+e0).absup().max(),f.absup().max(),h.absup().max())>1.1:raise ValueError('uniform tangent transfer')
  ve=extraV+extraU*float(W.absup().max());vu=extraU;vnorm=I(Q(2));unorm=I(Q(6,5))
  de=(2*vnorm*ve+ve.sq()).h;dg=(2*unorm*vu+vu.sq()).h;df=(vnorm*vu+unorm*ve+vu*ve).h
  ee=E+I(-de,de);ff=Fm+I(-df,df);gg=G+I(-dg,dg)
  ss=(ee-gg).sq()+4*ff.sq()
  # sqrt is correctly rounded by IEEE-754 on the supported host.
  v=up(up((ee+gg).absup()+up(np.sqrt(ss.h)))*.5);allmax=np.maximum(allmax,v);peak=max(peak,float(v.max()))
 bad=(allmax>=goal);print('WHOLE',ns,na,nt,len(ii),int(bad.sum()),peak,'passed',allmax[~bad].max(initial=0),flush=True);return (ii[bad],jj[bad]),allmax[~bad].max(initial=0)

def geometry_cover(c,ns,na,nt,ij,goal):
 
 assert ns%2==0 and na%4==0 and c.shape[0]==3 and c.shape[1]==9
 nm=(c.shape[2]-1)//2
 nodes,r,sinp,cosp,k,P,S,dP,Z,kp,tr,dt=src_ranges(ns,na,nm)
 if ij is None:
  ii,jj=np.indices((ns,na));ii,jj=ii.ravel(),jj.ravel()
 else:ii,jj=ij
 take=lambda x,ix:I(x.l[ix],x.h[ix])
 outer=lambda x,y:take(x,ii)*take(y,jj)
 blob=[[],[],[]]
 for i in range(3):
  out=[I(0) for _ in range(6)]
  for j,center in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
   half=min(.17,center,1-center)
   y=tensor([I(I(a).l,I(b).h) for a,b in zip(nodes,nodes[1:])]);u=(y-center)/half;v=I(1)-u.sq()
   B=interval_pos_pow(v,4);Bs=(I(-8)/half)*u*interval_pos_pow(v,3)
   Bss=(-8*interval_pos_pow(v,3)+48*u.sq()*interval_pos_pow(v,2))/(I(half).sq())
   f=I(0);d=I(0);dd=I(0)
   for l,(x,a,b) in enumerate(zip(c[i,j],tr,dt)):
    mode=l if l<=nm else l-nm
    f=f+x*a;d=d+x*b;dd=dd-(I(x)*(mode*mode))*a
   for h,(rad,an) in enumerate([(B,f),(Bs,f),(B,d),(Bss,f),(Bs,d),(B,dd)]):out[h]=out[h]+outer(rad,an)
  blob[i]=out
 R=take(r,ii);F=1-R;rs=take(sinp,ii);zs=take(cosp,ii);k=take(k,ii)
 P=take(P,jj);dP=take(dP,jj);Z=take(Z,ii);kp=take(kp,ii);peak=0;allmax=np.zeros(len(ii));support=2.;ratio=0.
 I0=lambda o:I(0,o)
 sqrth=lambda v:I(dn(np.sqrt(np.maximum(v.l,0.))),up(np.sqrt(v.h)))
 norm=lambda *vec:sqrth(sum((v.sq() for v in vec),I(0)))
 BUD=I(Q(1000,273));RAD=I(Q(273,1000));rp=I(Q(652,1000));Rp=I(Q(1348,1000))
 dx=I(Q(71,10**6));ev=I(Q(138,10**6));eu=I(Q(60,10**6));eaa=I(Q(2,1000));esa=I(Q(1,1000));ess=I(Q(5,10000))
 for j in range(nt):
  t=I(I(Q(j,nt)).l,I(Q(j+1,nt)).h)
  b,bs,ba,bss,bsa,baa=(t*v for v in blob[0]);m=F+Q(3,20)*t*P;ma=Q(3,20)*t*dP
  d,ds,da,dss,dsa,daa=(t*v for v in blob[2]);vn0=bs-k*d
  # Adjacent exact E_m and N_0 gather the two independent physical coefficients.
  v0=1+k*b+ds;ut=m+zs*b-rs*d
  if np.min(v0.l)<=0 or np.min(ut.l)<=0:raise ValueError('nonpositive natural factors')
  ne=-vn0/v0;na0=-(ba+ne*da)/ut;div=norm(I(1),ne,na0);ne=ne/div;nn=I(1)/div;na0=na0/div
  cn=v0*ut;vn=norm(v0,vn0);un=norm(ut,ba,da)
  dc=un*ev+vn*eu+eu*ev
  en=2*dc/(cn-dc);en=I(0,en.h)
  vv=v0.sq()+vn0.sq();uu=ut.sq()+ba.sq()+da.sq();vu=v0*da+vn0*ba
  ey=2*vn*ev+ev.sq();gy=2*un*eu+eu.sq();fy=vn*eu+un*ev+ev*eu
  raw=[(kp*b+2*k*bs+dss-k.sq()*d,bss-k*(1+k*b)-kp*d-2*k*ds,I(0),ess),
       (k*ba+dsa,bsa-k*da,-rs*v0+zs*vn0,esa),
       (daa+ut*rs,baa-ut*zs,ma+2*zs*ba-2*rs*da,eaa)]
  II=[]
  for aa,bb,cc,err in raw:
   pad=err+en*norm(aa,bb,cc)
   II.append(aa*ne+bb*nn+cc*na0+I(-pad.h,pad.h))
  es=vv+I(-ey.h,ey.h);gs=uu+I(-gy.h,gy.h);fs=vu+I(-fy.h,fy.h)
  bad=np.zeros(len(ii),bool)
  for sign in [-1,1]:
   x=BUD*es+sign*II[0];y=BUD*gs+sign*II[2];z=BUD*fs+sign*II[1];sd=x*y-z.sq()
   bad|=(x.l<=0)|(y.l<=0)|(sd.l<=0)
  # Curved spine C(theta) has true radius-of-curvature in [rp,Rp].
  # Correct normal projection foot under a Cartesian tangential perturbation.
  extent=norm(b,d)
  if np.max(extent.h)>=.016:raise ValueError("Physical image moved past quotient reserve")
  dh0=I(0,R.absup())+extent+dx
  foot0=dx/(rp-dh0)
  supp=(R*rs+Z*zs+d)*ne+(-R*zs+Z*rs+b)*nn
  val=supp-dx-en*(norm(R,Z)+extent)-Rp*foot0
  D=dh0+RAD;gap=rp-D
  if np.min(gap.l)<=0:raise ValueError('planar projection radius')
  nt0=I(0,na0.absup())+en
  tang=nt0+(dx+RAD*nt0)/gap
  scale=rp*tang.sq()/gap
  bad|=(val.l<=RAD.h)|(scale.h>=2)
  support=min(support,float(np.min(val.l)));ratio=max(ratio,float(np.max(scale.h)))
  allmax=np.maximum(allmax,bad)
 bad=(allmax>0)
 print('GEOMETRY',ns,na,nt,len(ii),int(bad.sum()),'support',support,'offset derivative deficit',ratio,flush=True)
 return (ii[bad],jj[bad]),0.


M=base
from mpmath import iv
def lower(s=Q(47,74),aopi=Q(1,15)):
    a=M.rat(aopi)*iv.pi
    # Throughout this exact native angular interval before v=.245-.025,
    # the planar pulse and its planar increasing primitive both vanish.
    assert a.a>0 and a.b<M.rat(Q(11,50)).a
    assert Q(1,50)<s<1-Q(1,50)
    k=iv.pi/M.rat(Q(49,50));beta=k*M.rat(s-Q(1,100))
    rs=M.ivbox(iv.sin(beta));zs=M.ivbox(iv.cos(beta));R=M.ivbox(-iv.cos(beta)/k);k=M.ivbox(k)
    vals=[]
    for C in M.COEFFICIENTS:
        pos=I(0);dr=I(0);da=I(0)
        for j,c in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
            h=min(.17,c,1-c);y=(I(s)-c)/h;v=I(1)-y.sq()
            f=M.interval_pos_pow(v,4);fs=I(-8)*y*M.interval_pos_pow(v,3)/h
            ac=I(0);acs=I(0)
            for l,c0 in enumerate(C[j]):
                freq=l if l<=6 else l-6
                co=M.ivbox((iv.cos if l<=6 else iv.sin)(freq*a))
                dco=M.ivbox(-freq*iv.sin(freq*a) if l<=6 else freq*iv.cos(freq*a))
                ac=ac+c0*co;acs=acs+c0*dco
            pos=pos+f*ac;dr=dr+fs*ac;da=da+f*acs
        vals.append((pos,dr,da))
    (b,bs,ba),(ph,phs,pha)=vals;Fp=1-R
    def err(value):return I(-I(Q(value)).h,I(Q(value)).h)
    F=Fp+err('1e-10');m=Fp+err('.00002421');den=m+F*pha
    W=-I(Q(3,20))*rs*Q(159,250)/Fp+err('.00002578')-F*phs+err('.00001243')
    g=(zs*b-F*pha)/den;A=1+g;B=ba/den;f=bs+W*B;e0=k*b;hn=W*A
    kr=I(1)+err('.000084')
    E=(2*e0+e0.sq()+f.sq()+hn.sq()-(kr.sq()-1))/kr.sq();G=2*g+g.sq()+B.sq();F1=(f*B+hn*A)/kr
    # These are norms of the omitted Cartesian frame parts before taking scalar products.
    eu=I(Q('.000004'));ev=I(Q('.00017'))+eu*I(0,W.absup())
    E=E+I(-1,1)*(4*ev+ev.sq());G=G+I(-1,1)*(I(Q('2.4'))*eu+eu.sq())
    F1=F1+I(-1,1)*(2*eu+I(Q('1.2'))*ev+ev*eu)
    best=0.;arg=None
    for j in range(-192,193):
        y=I(Q(j,128));ray=(E+2*y*F1+y.sq()*G)/(1+y.sq())
        for sig in (-1,1):
            v=(sig*ray).l
            if v>best:best=float(v);arg=(sig,j,128)
    print('TRUE_PARENT_POINT',s,aopi,'component boxes',[(float(v.l),float(v.h)) for v in (E,F1,G)],'witness',arg,'lower',best)
    return best

def point(root,phase,s,material,sign):
 """Evaluate the cap position at fixed material coordinates; sign is +1 for the upper cap."""
 from scipy.optimize import brentq
 import math
 if not (0<=s<=1 and 0<=phase<=1 and sign in (-1,1)):raise ValueError('cap coordinates')
 path=Path(root)/'3f95_r262_spatial_pulse_jets.py';sp=importlib.util.spec_from_file_location('real_R394',path)
 module=importlib.util.module_from_spec(sp);sp.loader.exec_module(module);body=module.PulseCapsule()
 q,zu,qs,zs=body.body.meridian(.6+s);r=-q;rs=-qs
 F=1-r*body.kbar;FH=1-body.body.width*body.kbar;k=(-159/250)*(1-F/FH)
 def local(angle):
  value=[0.,0.,0.]
  for j,c in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
   h=min(.17,c,1-c);b=max(0.,1-((s-c)/h)**2)**4
   for group in (0,1,2):
    a=POSITION_CONTROLS[group,j];m=6
    val=sum(a[k]*math.cos(k*angle) for k in range(m+1))+sum(a[m+k]*math.sin(k*angle) for k in range(1,m+1))
    value[group]+=phase*b*val
  return value
 def data(angle):
  theta=angle+body.lo;I0,J,S,*rest=body.primitive(theta);T,N,B,K,h,hp=body.frame(theta)
  amp,phi,shift=local(angle);Z=sign*zu-r*J
  chart=(angle+.15*phase*(S-k)+Z*h-r*I0)/F+phi
  center=body.anchor+rest[:3]+.15*phase*np.array(rest[3:6])
  normal=np.array([zs*math.cos(theta),zs*math.sin(theta),sign*rs])
  tangent=np.array([-rs*math.cos(theta),-rs*math.sin(theta),sign*zs])
  return chart,center+r*N+Z*(B+h*T)+amp*normal+shift*tangent
 lo=data(0.)[0];tau=2*math.pi;target=(material-lo)%tau+lo
 a=0. if abs(lo-target)<1e-15 else brentq(lambda v:data(v)[0]-target,0,tau,xtol=1e-14)
 return data(a)[1]

import json
POSITION_CONTROLS=np.array([[[0.00003763949876407048,0.000022831678581250004,-0.000002790689693024995,-0.0000014876330755035918,-0.00003948302709613853,0.0000274753481057713,0.00004670521292254469,-0.000009284034433383034,0.00003813616972439802,0.000005980481319895621,0.000019392396298646853,0.00001914481644173912,0.00003970890532248705],[0.00019768065646125736,0.00012530337312096748,-0.000038695656496167014,0.000008885179502607101,-0.00006293102622977631,0.00009556373213124122,0.0000641254835988296,0.00006640802303755491,0.00004120257798729065,-0.00008504335169823288,-0.00001644930807069866,0.00017655460630400826,0.00006536770619994259],[0.000019719489761643464,0.000022112593314313347,-0.000006727766118285968,-0.000014041367484164264,-0.00001815678434029895,0.00006605064436935076,0.000037062040620127825,0.00006563896003442672,0.000022672681989183262,-0.0003613379703144571,0.000019621110667787977,0.00016275138896925824,0.00003430982437742546],[-0.00016777428110698376,0.0000683253644141761,-0.000007639552891795514,0.00003935968798551791,-0.000005747906094344125,0.000009218904127521229,0.00012365822241531315,-4.1966785443391216e-7,-0.000046498863591846445,-0.0006189701320428475,-0.000004204941530800687,0.0001633340692458404,-0.00003439545555221803],[-0.0004199068463297037,0.000058132350670347556,-0.000011064189560722162,0.00004645586529245129,-0.0000220382499341402,0.00003720091134298274,0.000034523103274998696,0.000010542988890706318,-0.000013512180768932706,-0.0005031302572219205,0.000031004807867477196,0.00020536815181910133,-0.000047078778711513016],[-0.00042462906157612066,0.000010771671581431043,-0.00001202046748858427,0.0000020083351920317227,-0.00007031479319063374,0.000007643172705034767,-0.000039401706090496284,0.00002742018865405674,0.00002785172957014922,-0.00002900812344795452,0.000011426152427839013,0.00010082820820639164,0.000035519820695409814],[-0.00026172701937263615,-0.000022247363305895383,0.00004164381363248348,0.00003503282976682682,-0.00000387268305866533,0.000002135037263534726,0.0000805067989103156,-0.0000691427441108866,-0.000040635948764293176,0.0006537381477521684,-0.000012969042216640484,0.00005760295070391289,0.0000774092830987295],[-0.00004960213577302791,-0.00010279511887723315,0.0000340378510684509,0.00011250246111807401,0.000030032475514003186,0.000031397816388323586,0.00004729363395859963,-0.0000571424237084554,-0.00004810303569349525,0.0004323490532087616,-0.00001241473029896469,0.000051430772358159485,0.00003775273312279232],[0.00003062565696712408,-0.000022027600323235707,0.000028134430754996192,0.000026578923799778236,-0.000015416483239179523,-0.0000020059995402921408,0.000022961576055004773,0.00001511431994615283,-0.000003380801861525136,0.00005251886038596465,-0.000003564148961593749,0.000017890950881356395,0.000016658160304486054]],[[-0.0002477760155425494,-0.000249559293821303,-0.00025484509349142203,-0.00026344355313087523,-0.00027504564006701287,-0.0002892339872591803,-0.00030549753895221365,-0.000325238436599054,-0.0003074021120181712,-0.0002908923322492895,-0.00027631336828966107,-0.0002642009869248574,-0.0002550033609592855],[-0.00010082164555844424,-0.00008734216788376889,-0.00008273093315793638,0.000013597394879433933,-0.00013590101372237953,-0.0001508950765665768,-0.0001781075762834831,-0.00014502432559607782,-0.00013988530197078493,-0.00012704369793731414,-0.00008400408731302608,-0.00008139804206144311,0.00007249632474552864],[-0.000024909570071400887,-0.00001583530349628942,-0.00007818743204239634,0.0013378578913284397,-0.00006354689862760763,-0.00009799564018738299,-0.00010816895136962616,0.0000619370037394701,-0.00008813649184444593,0.00012200256585067245,-0.000048855627789910354,0.00009183612856221774,0.0002725360987488724],[-0.00003606826027979564,-0.00007385362605486938,-0.00001655800594146191,0.0019660400690590905,-0.00003947588057677306,-0.00011560436139510202,0.000015346279834644994,0.0000013549775134087584,-0.000023463051417131422,0.000046072684032099614,-0.000009994143335736265,0.00001810084451605172,0.00008314865485243919],[-0.000042902901043548574,-0.000034541644018691275,-0.000019690197933511513,0.001517821598858565,-0.00004193082340981508,-0.0000799565711367667,0.000049888114235153096,0.00001687427567346359,-0.00001978300920173979,0.0000461184714561108,0.000008655554431209911,0.00004284534794703237,0.0001862501333185022],[-0.000023673888960708405,-0.000016641971407452722,-0.000023977714437343484,-0.000039496354151081,-0.00003229856662942388,-0.0000577560758692693,0.000002498833281624165,0.00003061038889345558,-0.0000040072107722464544,0.00006700694770105304,0.000015262633067001586,0.00003656649657099031,0.0002473687753425655],[-0.000017095670270913233,-0.0000032225874188587815,-0.000047661249571479276,-0.0019605744134468996,-0.000013914374422401022,-0.00004617281755217107,-0.000006334418341419399,0.00006188517517726977,0.000012756819980684062,0.000057484379619253886,0.000011054886392507,0.00003385953210538014,0.0004018039603057769],[-0.000032821858296237715,0.000020231487890078293,-0.00008417717997605721,-0.0021256049069137287,0.0000032458501411695895,-0.00005162620469241317,-0.000011986977976163062,0.00007662375931867131,-0.000019178617000696084,0.00006362020670855014,-0.000014264732788143493,0.0000308109233125159,0.0006049791064206515],[-0.000413056636407121,-0.0004573783919358931,-0.0004938353081106496,-0.0005014916881364372,-0.0004460140801144747,-0.0004372983104631309,-0.00047874618751059456,-0.0004542759576117373,-0.00046231541707751346,-0.0005134000089561348,-0.000505515071527648,-0.0004648797681456769,-0.0004162356462028982]],[[0.00007319179179119104,0.00007144341483676151,0.00006692952336130404,0.000060713380209435116,0.00005246131106204033,0.00004130288710439965,0.000028690589127365267,0.000013503344881277661,0.000027604095391997743,0.000040342152301127873,0.000050850943567434285,0.00005957422178989149,0.00006690611872136504],[0.00022115708392142502,0.00009231316581809766,0.00008627372939835578,0.00006556150715592734,0.000045261311238545826,0.000039329334698564615,0.00002979579785119788,0.000035926317592796376,0.00004382358195537254,0.00014884699188160848,0.00009269712783282631,0.00008770370648991435,0.00008357043061241725],[0.0003796859760163592,-0.000027068756527314964,0.000041464969021209304,-0.000055316366179677174,0.0000502745598145829,-0.000027586146287221824,-0.0002114210506335191,-0.000037276510805070076,0.00002412571863879762,0.000740283046941413,0.00003904440228514507,-0.000029525736861678783,0.00006269132560175292],[0.0002629317590177388,0.00003166917389337604,0.000017616343344952454,0.000019888154409142925,-0.0000455485275436285,-0.000005655330171916119,-0.00019739499307775088,-0.000014716463589977214,-0.000008292079992765036,0.0008719697467637525,-0.000015915123027141804,0.00002918712203717914,0.00005554485192916581],[0.00013008327748066222,-0.000005628119349582323,0.00001079309618407788,0.000013151155070213713,-0.00002367730882958621,-3.0768359005656815e-7,-0.00016094851452996844,0.000003303832206998277,0.000001763717378593803,0.0004672823055039734,0.0000028262523986294262,0.000009493896352227135,0.00005815404352510042],[0.00003354361749442057,-0.00001615374422248143,0.000009689724566122926,0.00002782329828886487,-0.00000420240902584796,0.00000936942355182258,-0.000048551138882579594,-0.0000021027351729980093,0.000003066676950501128,0.0003492266964677546,0.000006848565202530173,-0.000018508005268831906,0.00004147539873829177],[-0.00012005776863641769,-0.000015277310434503197,0.000005364338869970097,0.000050129432576226176,0.0000024808939238749913,0.00001652084254918466,0.000017200142917665266,0.00000664326726034561,0.00002258346428927256,0.0009510764997289129,0.00003479839202571629,-0.000008714092527603745,0.0000473292157715819],[-0.00016716515225642306,0.00003537319209092592,-0.0000017253516839185943,0.00003472421169907993,0.000013512522669807454,0.00008367059253740246,0.0001788364149959426,0.00004053561037779128,0.000056154158007413636,0.0012262838850671599,0.0000026183216666892523,-0.000004833100028479148,0.00005589262503059057],[-0.00004440590135147449,0.00001632509155419341,0.0000629691187501855,0.00006842925270351392,-0.000014850974497748763,-0.000035021240706391656,0.000011253314983432937,-0.00004948221141828633,-0.000024893520034374328,0.000058577382011950195,0.00005740589434748225,0.000011104415712357252,-0.00004736719624554622]]],dtype='<f8')
def main():
    p=argparse.ArgumentParser();p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--point',type=float,nargs=4,metavar=('PHASE','CAP_S','ANGLE','SIGN'));p.add_argument('--mode',choices=['both','gram','geometry'],default='both');p.add_argument('--goal',type=float,default=.0898);p.add_argument('--max-level',type=int,default=6)
    a=p.parse_args()
    c=POSITION_CONTROLS
    field=hashlib.sha256(c.tobytes()).hexdigest()
    assert field=='5f23226977799075e164c1e94e9962971934758545b74ba7f0ab5daa7555318b'
    if a.point:
        t,s,u,sign=a.point;print(json.dumps(point(a.scripts,t,s,u,sign).tolist()));return
    assert c.shape==(3,9,13) and np.any(c[2])
    parent=lower()
    assert parent>a.goal and a.goal<=.0955
    print('TRUE_FIELD',hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),base.spatial_frame_checks(a.scripts),flush=True)
    for tag,fn,tstart in [('gram',gram_cover,24),('geometry',geometry_cover,12)]:
        if a.mode not in ['both',tag]:continue
        ns,na,nt=128,192,tstart;xy=None;bound=0
        for depth in range(a.max_level):
            xy,curr=fn(c,ns,na,nt,xy,a.goal);bound=max(bound,curr)
            if not len(xy[0]):break
            i,j=xy;xy=np.r_[2*i,2*i,2*i+1,2*i+1],np.r_[2*j,2*j+1,2*j,2*j+1]
            ns*=2;na*=2;nt*=2
        if len(xy[0]):raise ValueError('still unresolved')
        print('COMPLETE',tag,bound,flush=True)
if __name__=='__main__':main()
