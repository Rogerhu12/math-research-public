'use strict';
// Complete reference and sleeve positions. The angle a labels the native initial spine.
// All numerical integrations below are diagnostics; rigorous cuff bounds are separate.
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function combo(x,a,y,b,z,c){return [x*a[0]+y*b[0]+z*c[0],x*a[1]+y*b[1]+z*c[1],x*a[2]+y*b[2]+z*c[2]];}
const gq=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const gw=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function integrate(f,a,b){
  let out=null;
  for(let i=0;i<4;i++)for(const q of [-gq[i],gq[i]]){
    const v=f((a+b+(b-a)*q)/2);
    if(!out)out=new Float64Array(v.length);
    for(let j=0;j<v.length;j++)out[j]+=(b-a)*gw[i]*v[j]/2;
  }
  return out;
}
const PI=Math.PI, TAU=2*PI, lo=PI/2, d=.15, e=.02, zrim=.30;
function smooth(v){return v<=0?0:v>=1?1:v**3*(10-15*v+6*v*v);}
function angle(s){
 if(s>.5)return PI-angle(1-s);
 const q=s/e;
 return PI*(s<e?e*(2.5*q**4-3*q**5+q**6):s-e/2)/(1-e);
}
function meridian(s){
 const k=PI/(1-e)*smooth(Math.min(s,1-s)/e);
 const x=angle(s),cv=Math.cos(x),sv=Math.sin(x);
 let r=width,z=zrim;
 const div=[s,...[e,.5,1-e].filter(v=>s<v&&v<1),1];
 for(let j=1;j<div.length;j++){
  const p=integrate(t=>[Math.sin(angle(t)),Math.cos(angle(t))],div[j-1],div[j]);
  r-=p[0];z-=p[1];
 }
 return {r,z,rs:sv,zs:cv,rss:k*cv,zss:-k*sv};
}
const width=integrate(t=>[Math.sin(angle(t))],0,e)[0]+integrate(t=>[Math.sin(angle(t))],e,.5)[0];
function frame(x,alpha){
 const ex=[Math.cos(x),Math.sin(x),0],et=[-ex[1],ex[0],0],ez=[0,0,1];
 const b=alpha*Math.sin(2*x),bd=2*alpha*Math.cos(2*x),bdd=-4*b,bddd=-4*bd;
 const c=Math.cos(b),s=Math.sin(b),T=combo(c,et,s,ez,0,ex);
 const t=combo(-c,ex,-s*bd,et,c*bd,ez);
 const tt=combo(2*s*bd,ex,-c*(1+bd*bd)-s*bdd,et,-s*bd*bd+c*bdd,ez);
 const ttt=combo(c*(1+3*bd*bd)+3*s*bdd,ex,s*bd*(3+bd*bd)-3*c*bd*bdd-s*bddd,et,-c*bd**3-3*s*bd*bdd+c*bddd,ez);
 const K=Math.sqrt(dot(t,t)),N=t.map(v=>v/K),B=cross(T,N),h=dot(B,tt)/(K*K);
 const hp=dot(B,ttt)/(K*K)-3*h*dot(t,tt)/(K*K);return {T,N,B,K,h,hp};
}
const pa=.245,pb=.805,pc=1.295,pe=.025;
const km=integrate(x=>[15/16*(1-x*x)**2*Math.cos(pe*x)],-1,1)[0];
const pr=(Math.cos(pa)-Math.cos(pb))/Math.cos(pc);
const pp=1/(km*(Math.sin(pb)-Math.sin(pa))-pr*(1-km*Math.sin(pc))),pn=pp*pr;
function pulse(x){
 const c=Math.cos(x),v=Math.asin(Math.min(1,Math.abs(c)));
 const F=z=>{const y=(v-z)/pe;return y<=-1?0:y>=1?1:.5+15/16*(y-2*y**3/3+y**5/5);};
 return Math.sign(c)*(pp*(F(pa)-F(pb))-pn*F(pc));
}
function qcut(x){const c=Math.cos(x);return Math.sign(c)*Math.max(0,Math.abs(c)-1/32)**4;}
class ActualSpine {
 constructor(n,alpha){
  this.alpha=alpha;
  const cuts=[0,TAU];
  for(let i=1;i<n;i++)cuts.push(TAU*i/n);
  for(let j=-1;j<=3;j++)for(const sign of [-1,1]){
   for(const y of [pa-pe,pa+pe,pb-pe,pb+pe,pc-pe,pc+pe,Math.asin(1/32)])
    {const z=j*PI+sign*y;if(z>0&&z<TAU)cuts.push(z);}
  }
  this.cuts=[...new Set(cuts)].sort((a,b)=>a-b);
  let up=0,down=0;
  for(let i=1;i<this.cuts.length;i++){
   const z=integrate(v=>{const x=v+lo,la=alpha*Math.sin(2*x),c=Math.cos(x);return [pulse(x)*c*(-2*Math.sin(la/2)**2),qcut(x)*c*Math.cos(la)];},this.cuts[i-1],this.cuts[i]);up+=z[0];down+=z[1];
  }
  this.xi=up/down;
  this.table=[new Float64Array(9)];
  for(let i=1;i<this.cuts.length;i++){
   const z=integrate(v=>this.integrand(v),this.cuts[i-1],this.cuts[i]),last=this.table.at(-1);
   this.table.push(z.map((a,j)=>a+last[j]));
  }
  this.kbar=this.table.at(-1)[0]/TAU;
 }
 integrand(v){
  const x=v+lo,f=frame(x,this.alpha),p=pulse(x)-this.xi*qcut(x);
  return [f.K,f.h*f.K,p,...f.T,...f.T.map(a=>a*p)];
 }
 primitive(v){
  let l=0,r=this.cuts.length-1;while(r-l>1){const m=(l+r)>>1;if(this.cuts[m]<=v)l=m;else r=m;}
  const a=this.table[l],z=integrate(y=>this.integrand(y),this.cuts[l],v);return z.map((b,j)=>b+a[j]);
 }
 initData(a,t){
  const af=frame(a+lo,this.alpha),ap=this.primitive(a);
  const target=a+(zrim-width*ap[1])*af.h-width*ap[0];let v=a;
  if(a>0&&a<TAU) for(let i=0;i<14;i++){
   const q=this.primitive(v),f=frame(v+lo,this.alpha),p=pulse(v+lo)-this.xi*qcut(v+lo);
   const m=1+d*t*p+(zrim-width*q[1])*f.hp-width*f.K*(1+f.h*f.h);
   const change=(v+d*t*q[2]+(zrim-width*q[1])*f.h-width*q[0]-target)/m;
   v=Math.max(0,Math.min(TAU,v-change));if(Math.abs(change)<5e-15)break;
  }
  const f=frame(v+lo,this.alpha),q=this.primitive(v),Z=zrim-width*q[1];
  const p=combo(width,f.N,Z,f.B,Z*f.h,f.T).map((x,i)=>x+q[i+3]+d*t*q[i+6]+(i===1?1:0));
  const V=combo(-1,f.B,-af.h,f.T,0,f.N);
  return {p,V,a,v,af,ap};
 }
}
function rot(v,g){const c=Math.cos(g),s=Math.sin(g);return [c*v[0]-s*v[1],s*v[0]+c*v[1],v[2]];}
function jz(v){return [-v[1],v[0],0];}
function plus3(a,b,c){return [a[0]+b[0]+c[0],a[1]+b[1]+c[1],a[2]+b[2]+c[2]];}
function wshape(x,a,e){
 const v=(x-a)/e, den=1-a-e/2;
 if(v<=0)return [0,0,0];
 if(v>=1)return [(x-a-e/2)/den,1/den,0];
 return [e*(2.5*v**4-3*v**5+v**6)/den,smooth(v)/den,30*v*v*(1-v)*(1-v)/(den*e)];
}
function secondFrame(x,alpha){
 const f=frame(x,alpha),ex=[Math.cos(x),Math.sin(x),0],et=[-ex[1],ex[0],0],ez=[0,0,1],dirs=[et,ex.map(v=>-v),et.map(v=>-v),ex,et];
 const ff=[1,1,2,6,24],la=[0,1,2,3,4].map(j=>alpha*2**j*Math.sin(2*x+j*PI/2)/ff[j]);
 const C=[Math.cos(la[0])],S=[Math.sin(la[0])];
 for(let j=1;j<=4;j++){let cc=0,ss=0;for(let i=1;i<=j;i++){cc-=i*la[i]*S[j-i];ss+=i*la[i]*C[j-i];}C.push(cc/j);S.push(ss/j);}
 const der=j=>[0,1,2].map(k=>ff[j]*(S[j]*ez[k]+C.slice(0,j+1).reduce((z,c,i)=>z+c*dirs[j-i][k]/ff[j-i],0)));
 const t=der(1),tt=der(2),ttt=der(3),tttt=der(4),K=f.K,h=f.h,g=dot(t,tt)/(K*K);
 const A=dot(f.B,ttt)/(K*K),gp=(dot(tt,tt)+dot(t,ttt))/(K*K)-2*g*g;
 const hpp=(-h*K*dot(f.N,ttt)+dot(f.B,tttt))/(K*K)-2*g*A-3*f.hp*g-3*h*gp;
 return {kp:K*g,hpp,ex,et};
}
function dpulse(x){
 const v=Math.asin(Math.min(1,Math.abs(Math.cos(x)))),k=a=>Math.abs(v-a)<pe?(15/(16*pe))*(1-((v-a)/pe)**2)**2:0;
 return -Math.sign(Math.sin(x))*(pp*(k(pa)-k(pb))-pn*k(pc));
}
function table(n){
 const curve=new ActualSpine(n,2**-19),items=[];
 for(let j=0;j<n;j++){
  const a=TAU*j/n,q=curve.primitive(a),f=frame(a+lo,curve.alpha);
  items.push({a,q,f,...secondFrame(a+lo,curve.alpha),amp:pulse(a+lo)-curve.xi*qcut(a+lo),ap:dpulse(a+lo)+4*curve.xi*Math.sin(a+lo)*Math.max(0,Math.abs(Math.cos(a+lo))-1/32)**3});
 }
 return {curve,items};
}
function morph(spec,ref,met,item,t,rigidLower=false){
 const [p,omega,k0,k1,start,width0,flat=0,cut=.14,vert=0,skew=0]=spec,{r,z,rs,zs,rss,zss}=met,{a,q,f,amp}=item;
 const {T,N,B,K,h,hp}=f,J=q[1],S=q[2],I=q[0],kb=ref.kbar,F=1-r*kb,Z=z-r*J,c=zs-rs*J,cpp=zss-rss*J;
 const v=(width-r)/(2*width),vx=-rs/(2*width),vxx=-rss/(2*width);
 const [w,wx,wxx]=wshape(v,start,width0);
 const ws=wx*vx,wss=wxx*vx*vx+wx*vxx;
 const k=w*(1-w)*(k0+k1*(2*w-1));
 const ks=ws*((1-2*w)*(k0+k1*(2*w-1))+2*k1*w*(1-w));
 const g=omega*t*(1-w),gs=-omega*t*ws,gss=-omega*t*wss;
 const m=1+d*t*w*amp+Z*hp-r*K*(1+h*h);
 const ms=d*t*ws*amp+c*hp-rs*K*(1+h*h);
 const mat=(a+d*t*w*S+Z*h-r*I-d*t*k)/F;
 const ths=(rs*(I-kb*mat)-c*h+d*t*(ks-ws*S))/m;
 const height=Math.max(0,Math.abs(z)-zrim-cut), zsign=Math.sign(z), zd=Math.max(.01,meridianHeight-cut);
 let z0=-flat*t*zsign*height**3/(3*zd**2), z1=-flat*t*height**2*zs/zd**2;
 let z2=-flat*t*(height**2*zss+2*zsign*height*zs*zs)/zd**2;
 const scaleR=(1-2*v)*vert+skew,svr=-2*vx*vert,svrr=-2*vxx*vert,poly=w*(1-w);
 const H=poly*scaleR,Hs=ws*(1-2*w)*scaleR+poly*svr,Hss=(wss*(1-2*w)-2*ws*ws)*scaleR+2*ws*(1-2*w)*svr+poly*svrr;
 const delta=[q[6]-p,q[7],q[8]],av=dot(delta,item.ex),ad=dot(delta,item.et),add=amp*Math.cos(ref.alpha*Math.sin(2*(a+lo)))-av;
 z0+=d*t*zsign*H*av;z1+=d*t*zsign*Hs*av;z2+=d*t*zsign*Hss*av;
 const za=d*t*zsign*H*ad,zaa=d*t*zsign*H*add,zsa=d*t*zsign*Hs*ad;
 const P=combo(r,N,Z,B,Z*h,T).map((x,j)=>x+q[j+3]+d*t*w*q[j+6]+(j===1?1:0)+(j===2?z0:0));
 const W=combo(rs,N,c,B,c*h,T).map((x,j)=>x+d*t*ws*q[j+6]+(j===2?z1:0));
 const W2=combo(rss,N,cpp,B,cpp*h,T).map((x,j)=>x+d*t*wss*q[j+6]+(j===2?z2:0));
 const trans=rot([1,0,0],-g);
 const nat=combo(1,W,gs,jz(P),-d*t*p*ws,trans);
 const ez=[0,0,1],U=combo(m,T,za,ez,0,N),unit=U.map(x=>x/m),inn=combo(1,nat,ths,U,0,N);
 const a0=combo(1,W2,2*gs,jz(W),gss,jz(P));
 const A=combo(1,a0,gs*gs,jz(jz(P)),-d*t*p*wss,trans);
 const N0=cross(U,nat),ar=Math.sqrt(dot(N0,N0)),no=N0.map(x=>x/ar);
 const E=dot(nat,nat),G=dot(U,U),Fl=dot(nat,U),det=ar*ar;
 const ma=d*t*w*item.ap+Z*item.hpp-r*h*K*hp-r*item.kp*(1+h*h)-2*r*K*h*hp;
 const L=dot(no,A),M=gs*m*dot(no,jz(T))+ms*dot(no,T)+zsa*no[2],C=m*K*dot(no,N)+ma*dot(no,T)+zaa*no[2];
 const tr=(L*G+C*E-2*M*Fl)/det,dg=(L*C-M*M)/det;
 const kp=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*dg)))/2;
 const s11=dot(inn,inn)-1,s12=dot(inn,unit),s22=dot(unit,unit)-1,score=(Math.abs(s11+s22)+Math.sqrt((s11-s22)**2+4*s12*s12))/2;
 const Pa=rot(U,g),Ps=rot(nat,g),Pun=rot(A,g),PSa=rot(combo(ms,T,gs*m,jz(T),zsa,ez),g),Paa=rot(combo(ma,T,m*K,N,zaa,ez),g);return {raw:[Ps,Pa,Pun,PSa,Paa],ths,score,kp,mat,inn,T:unit,F,ar,w,m,P:rot(P,g).map((x,j)=>x+(j===0?d*t*p*(1-w):0))};
}
function measure(base,params,ns,times,bothsides,original){
 const st={gram:0,K:0,lowerRigidGram:0};
 const slist=new Set(Array.from({length:ns+1},(_,i)=>i/ns));
 for(const fr of [.0625,.125,.25,.375,.5,.625,.75,.875,.9375]){
  const target=params[4]+params[5]*fr;let a=0,b=1;
  for(let k=0;k<30;k++){let x=(a+b)/2;if((width-meridian(x).r)/(2*width)>target)a=x;else b=x;}
  slist.add((a+b)/2);
 }
 for(const s of [...slist].sort((a,b)=>a-b)){
  const mm=meridian(s);
  for(const sign of (bothsides?[-1,1]:[1])){
   const z={...mm,z:mm.z*sign,zs:mm.zs*sign,zss:mm.zss*sign};
   for(const t of times)for(const row of base.items){
    const l=morph(params,base.curve,z,row,t);
    if(l.kp>st.K){st.K=l.kp;st.Kat=[s,row.a,t,sign];}
    let score=l.score;
    if(original){
      // At time zero the original material point is solved against the true I,J,h.
      const f0=base.curve.kbar;
      let v=((l.mat%TAU)+TAU)%TAU;
      for(let it=0;it<3;it++){
        const q=base.curve.primitive(v),f=frame(v+lo,base.curve.alpha),Z=z.z-z.r*q[1];
        const m=1+Z*f.hp-z.r*f.K*(1+f.h*f.h);
        const dv=(v+Z*f.h-z.r*q[0]-l.F*((l.mat%TAU+TAU)%TAU))/m;
        v=Math.max(0,Math.min(TAU,v-dv));if(Math.abs(dv)<3e-14)break;
      }
      const q=base.curve.primitive(v);
      const ap=z.rs*(q[0]-f0*((l.mat%TAU+TAU)%TAU)),c=z.zs-z.rs*q[1],kn=z.rs*z.rs+c*c;
      const uu=dot(l.T,l.T),cc=uu-1,b=(dot(l.inn,l.T)-ap*uu)/Math.sqrt(kn),a=(dot(l.inn,l.inn)-(2*ap*dot(l.inn,l.T))+ap*ap*uu)/kn-1;
      score=(Math.abs(a+cc)+Math.sqrt((a-cc)**2+4*b*b))/2;
    }
    if(score>st.gram){st.gram=score;st.Gat=[s,row.a,t,sign];}
    if(l.w===0)st.lowerRigidGram=Math.max(st.lowerRigidGram,score);
   }
  }
 }
 return st;
}
const meridianHeight=meridian(.5).z-zrim;

function candidateJet(res,s,sign,item,t,coeff){
 if(!coeff)return res;
 const {ex,et}=item,ez=[0,0,sign],a=item.a;
 const q=meridian(s),p=Math.min(s,1-s)/e,V=Math.min(1,Math.max(0,p)),k=PI/(1-e)*smooth(V);
 const kp=PI/(1-e)/e*(p<1?30*V*V*(1-V)**2:0)*Math.sign(.5-s);
 const r3=kp*q.zs-k*k*q.rs,z3=-kp*q.rs-k*k*q.zs;
 const N=combo(q.zs,ex,q.rs,ez,0,et),Ns=combo(q.zss,ex,q.rss,ez,0,et),Na=et.map(v=>q.zs*v),Nss=combo(z3,ex,r3,ez,0,et),Nsa=et.map(v=>q.zss*v),Naa=ex.map(v=>-v*q.zs);
 const all=[];
 for(const group of coeff){
  let J=[0,0,0,0,0,0];
  const centers=[.09,.18,.27,.36,.46,.56,.66,.75,.81];
  for(let j=0;j<group.length;j++){
   const c=centers[j],h=Math.min(.165,c,.86-c),v=(s-c)/h,b=Math.max(0,1-v*v);
   if(b===0)continue;
   const f=b**4,fs=-8*v*b**3/h,fss=(-8*b**3+48*v*v*b*b)/(h*h),nn=(group[j].length-1)/2;
   for(let i=0;i<group[j].length;i++){
    const m=i<=nn?i:i-nn,args=m*a-(i<=nn?0:PI/2),x=Math.cos(args)*group[j][i]*t,
    y=-m*Math.sin(args)*group[j][i]*t,za=-m*m*x;
    [f*x,fs*x,f*y,fss*x,fs*y,f*za].forEach((v,l)=>J[l]+=v);
   }
  }
  all.push(J);
 }
 const [v,vs,va,vss,vsa,vaa]=all[0],chart=all[1];
 const corr=[N.map(p=>v*p),combo(vs,N,v,Ns,0,Na),combo(va,N,v,Na,0,Ns),
 combo(vss,N,2*vs,Ns,v,Nss),combo(vsa,N,vs,Na,va,Ns).map((p,l)=>p+v*Nsa[l]),combo(vaa,N,2*va,Na,v,Naa)];
 const before=res.raw,after=before.map((a,i)=>a.map((v,j)=>v+corr[i+1][j]));
 res.P=res.P.map((p,i)=>p+corr[0][i]);res.raw=after;
 const scale=1+chart[2]*res.F/res.m;
 res.ths=(res.ths-chart[1]*res.F/res.m)/scale;res.m*=scale;res.mat+=chart[0];
 return res;
}


const SPEC=[0.7215,0,-0.22749999999999998,-0.4125,0.045,0.063475,0,0.14,0,0.825];
const CONTROLS=[[[0.0000156543891339312,0.00002971555879922623,0.00007280125645088128,-0.00007099298366732544,0.00005835029009624067,0.0000060512881135903264,0.000054552061347108114,0.000007860866970179627,0.0001262183755105006,-0.00005829252708177289,-0.00005710099516426221],[-0.00026276484348993216,-0.000053497937642114064,0.000001082771355665499,-0.00043750000000000017,-0.000035454947393818835,-0.000017323555441388925,-0.000013621341335794452,-0.00007049785848779517,-0.00041928854296590225,-0.00003856336940434033,0.000050341182636238847],[-0.00043750000000000017,-0.00011311590125470387,0.0001290128244828305,-0.00040450016467534836,-0.0001251293849355467,-0.0001329615652718466,0.00008648155320888686,0.000008228063424694692,-0.00043750000000000017,-0.00013163449850215125,0.00023408519711348223],[-0.00043750000000000017,0.0000668227269714978,-0.0000885403477091692,-0.00040445712647467003,-0.00012157085199796964,0.00004911846791282246,0.000012921166993390084,-0.00012711055506987168,-0.00043750000000000017,0.00013415636780112345,0.00014877785266428063],[-0.00035548626116514183,-0.00016736616128233393,-0.00003633198682066253,-0.0003870065254170293,-0.000029348622851091555,0.00013364686653060908,0.00009272167831423254,-0.0002365077534460356,-0.00043750000000000017,-0.00004935852461030612,0.00006204785247571781],[-0.00032105071802697547,0.00010786336515189142,-0.00010542134620828198,-0.00039905725590197927,-0.00015586920620168243,0.00006397607941059646,0.00014665028994825726,-0.00013063711221444533,-0.00043750000000000017,0.00014486842094243934,-0.00011429593477884914],[-0.0003330767376180507,-0.00009026198767174068,0.000039843039003958034,-0.00003424160125962954,-0.00003647819127859633,0.0000016081420983020976,-0.000015177352696413462,-0.0000746491554296213,-0.00043750000000000017,-0.000039769942985954314,0.00007738685240809332],[-0.00011446298769009834,-0.000004323591379105566,-9.213762379210131e-7,-0.0000872226357698619,0.000014711381552473375,0.000026289133083813702,-0.00006614540815385242,0.000003278625108601768,-0.00016250724741118054,-0.00003330075505462085,0.00006492142188320967],[0.000008148842330766617,0.00000653874837559157,-0.000005371025101320772,0.000004272404411480492,-0.0000011329248222608978,0.000043053853826491886,0.000008053065317342883,0.000052094764461223564,-0.00005715448595557426,-0.000009448254898524293,-0.00002379337142671723]],[[0.0001875,0.0000625,0.0000625,0.0001875,0.0001875,0.0000625,0.0000625,0.0001875,0.0001875,0.0000625,0.0000625],[0.0008750000000000003,-0.00004768328351119164,0.000018291137936797026,0.000793443669848916,0.00011961710983807806,0.0002007948419480794,-0.00026720036705610555,-0.0003449039367595073,0.0008235403835577092,0.000019647021349773837,0.00022006872872051727],[0.0008750000000000003,-0.00001355263280182027,0.00004641817308501826,-0.00042264007247187,0.000021069982657465406,0.00010941451972079969,0.000034122451401498404,-0.00011781303275427281,0.0004602212991412486,-0.0001642353699416461,0.00005096600480715033],[0.0004539878603231769,0.00028061489656656073,-0.0005276195602048782,-0.0008527982025088104,-0.00014451131532805384,0.0003078119585582761,0.000002852619664103503,-0.00021404046158965883,0.0006384669348147049,-0.00007825991544585227,0.00013379521523967925],[0.0002475875034144486,0.00011014995697852174,-0.00030842283969384954,-0.0008750000000000003,-0.00018090744215221646,0.00008962153129373911,-0.00009551172922845784,-0.0002613794663444606,0.0006948207268908497,-0.00003923069313337054,0.00022462827877750585],[0.0006529900498261482,0.0002609195717679748,-0.0002600501587829887,-0.0008750000000000003,0.000014042300691389897,0.0001753620823009583,-0.00017266792851990164,-0.0004104165534179691,0.0006194001585604647,-0.00001455903518753303,0.00013338472523178403],[0.0005705877349170968,-0.00047525764064191173,0.0002823180887405845,-0.0008750000000000003,0.00028950790321466267,-0.00023434192651105676,0.00014954754401342451,0.000022003208385350194,0.000598977713302049,0.000050765172300092806,-0.0001593743134417035],[-0.00045114729958263663,-0.00018188813619722288,0.00008789107209836579,-0.0008750000000000003,0.00009238217206886871,-0.00014674608549771227,0.00004660414468704067,0.00010558779279170498,0.00024807567243388673,-0.000008210012647981964,-0.0002348689617975922],[-0.0008750000000000003,-0.00010167697079337823,-0.00025474156804668733,-0.0008750000000000003,0.00025733619136325786,0.0000625,0.000104273762451606,0.000375,0.00008721883167423433,0.00031293192898629974,-0.00016102922340852435]]];
const RADIAL_CENTER=[-0.004704300247346476,0.0454977038992393,0.00037785057875582706,0.016529871187796898,-0.016333972564413074,0.0017849354528321148,0.00018009067473620624,-0.009706112913579925,-0.0013503645788414472,0.0002835195978184391,-0.0006118809243814779,-0.002702268089246148,0.00007191878981480111,-0.00036347636569301645,-0.0015413097863798163];

function realTarget(curve,s,sign,row,t,controls){
 const m0=meridian(s),z={...m0,z:m0.z*sign,zs:m0.zs*sign,zss:m0.zss*sign};
 const p=candidateJet(morph(SPEC,curve,z,row,t),s,sign,row,t,controls);
 const target=(p.mat%TAU+TAU)%TAU;
 let a=target;
 for(let j=0;j<9;j++){
  const q=curve.primitive(a),f=frame(a+lo,curve.alpha),Z=z.z-z.r*q[1],m=1+Z*f.hp-z.r*f.K*(1+f.h*f.h);
  const delta=(a+Z*f.h-z.r*q[0]-p.F*target)/m;a=Math.min(TAU,Math.max(0,a-delta));if(Math.abs(delta)<1e-14)break;
 }
 const q=curve.primitive(a),ap=z.rs*(q[0]-curve.kbar*target),c=z.zs-z.rs*q[1],kn=Math.hypot(z.rs,c);
 const [V,U,A,B,C]=p.raw,vs=combo(1/kn,V,(p.ths-ap/p.m)/kn,U,0,V),us=U.map(x=>x/p.m);
 const E=dot(vs,vs)-1,F=dot(vs,us),G=dot(us,us)-1,gram=(Math.abs(E+G)+Math.hypot(E-G,2*F))/2;
 const crossVU=cross(U,V),area=Math.sqrt(dot(crossVU,crossVU)),n=crossVU.map(v=>v*sign/area),e0=dot(V,V),f0=dot(U,V),g0=dot(U,U);
 const l=dot(A,n),m=dot(B,n),n2=dot(C,n),tr=(l*g0+n2*e0-2*m*f0)/(area*area),det=(l*n2-m*m)/(area*area);
 const K=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*det)))/2;
 return {P:p.P,n,gram,K,rigid:s>=.86};
}
function observe(angular=256,radial=128){
 const tvals=[0,.25,.5,.75,1],rows=table(angular),svals=new Set(Array.from({length:radial+1},(_,j)=>j/radial));
 for(let j=0;j<=16;j++){
  const target=SPEC[4]+SPEC[5]*j/16;let a=0,b=1;
  for(let n=0;n<52;n++){const x=(a+b)/2;if((width-meridian(x).r)/(2*width)>target)a=x;else b=x;}svals.add((a+b)/2);
 }
 let gram=0,K=0,rigid=0,offset=Infinity,rho=Infinity,num=0;
 for(const t of tvals)for(const sign of [-1,1])for(const s of [...svals])for(const row of rows.items){
  const p=realTarget(rows.curve,s,sign,row,t,CONTROLS);num++;K=Math.max(K,p.K);gram=Math.max(gram,p.gram);
  if(p.rigid)rigid=Math.max(rigid,p.gram);
  for(const f of [-1,-.75,-.375,0,.375,.75,1]){
   const z=p.P.map((x,j)=>x+.273*f*p.n[j]-(j===0?.0541125*t:0)),r=Math.hypot(z[0],z[1]),theta=Math.atan2(z[1],z[0]);
   let g=RADIAL_CENTER[0];for(let k=1;k<=7;k++)g+=RADIAL_CENTER[k]*Math.cos(k*theta)+RADIAL_CENTER[7+k]*Math.sin(k*theta);
   const R=1+t*g;
   offset=Math.min(offset,dot(z,p.n)-R*(z[0]*p.n[0]+z[1]*p.n[1])/r);rho=Math.min(rho,r);
  }
 }
 return {angular,radial,material_points:num,offset_points:7*num,gram,K,rigid,offset,rho,sampled:true,continuous_reach_certificate:false};
}
if(require.main===module)console.log(JSON.stringify(observe(Number(process.argv[2]||256),Number(process.argv[3]||128))));
module.exports={observe,realTarget,table,meridian,CONTROLS,SPEC,RADIAL_CENTER};
