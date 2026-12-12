// A directed integer enclosure of the actual upper disk before any radial compression.
// All endpoints carry the common denominator 10^9. Node.js and native BigInt suffice.
function certifyInitialDisk(options={}, goal=1300000000n){
  const O=k=>BigInt(Math.round(options[k]*1e9)),tube=options.tube?O("tube"):290000000n,flat=options.flat?O("flat"):790000000n,spread=options.spread?O("spread"):0n,width=options.width?O("width"):95000000n,twcore=options.twcore?O("twcore"):50000000n;
  const T=1000000000n, P=[3141592653n,3141592654n], zero=[0n,0n], one=[T,T];
  const C=n=>[n,n], min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
  const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), ceil=(a,b)=>-floor(-a,b);
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
  function mul(a,b){const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    return [floor(t.reduce(min),T),ceil(t.reduce(max),T)];}
  const div=(a,b)=>{if(b[0]<=0n) throw Error('denominator');return mul(a,[floor(T*T,b[1]),ceil(T*T,b[0])]);};
  const rat=(a,n,d)=>[floor(a[0]*n,d),ceil(a[1]*n,d)];
  const pointRange=(a,f)=>[f(a[0])[0],f(a[1])[1]], clamp=(a,lo,hi)=>[min(max(lo,a[0]),hi),min(max(lo,a[1]),hi)];
  const absMax=a=>max(a[1],-a[0]), sq=a=>a[0]>=0n?mul(a,a):a[1]<=0n?mul([-a[1],-a[0]],[-a[1],-a[0]]):[0n,ceil(absMax(a)**2n,T)];
  function root(n){if(n<1n)return 0n;let q=1n<<BigInt((n.toString(2).length+1)>>1);
    for(;;){let v=(q+n/q)>>1n;if(v>=q)return q;q=v;}}
  const sqrt=a=>[root(a[0]*T),root(a[1]*T)+1n];
  const sm=t=>{const x=C(min(max(0n,t),T));return clamp(mul(mul(sq(x),x),
    add(C(10n*T),mul(x,sub(rat(x,6n,1n),C(15n*T))))),0n,T);};
  const smooth=a=>pointRange(a,sm);
  function tay(x,j){let w=one,q=one,z=sq(C(x));for(let k=1;k<=9;k++){
    w=rat(mul(w,z),1n,BigInt((2*k+j)*(2*k+j-1)));
    q=k%2?sub(q,w):add(q,w);}
    // Alternating series, 0 <= x <= 1.571, first omitted term < 10^-9.
    return [q[0]-1n,q[1]+1n];}
  function cs(x){const a=clamp(x,0n,1570796327n);
    const l=a[1]>=1570796326n?0n:max(0n,tay(a[1],0)[0]);
    return [l,min(T,tay(a[0],0)[1])];}
  function sinc(x){const a=clamp(x,0n,1570796327n);return [max(0n,tay(a[1],1)[0]),min(T,tay(a[0],1)[1])];}
  function sn(x){const a=clamp(x,0n,1570796327n);
    const l=max(0n,mul(C(a[0]),tay(a[0],1))[0]-1n);
    return [l,a[1]>=1570796326n?T:min(T,mul(C(a[1]),tay(a[1],1))[1])];}
  // sinh u >= u gives tanh u >= u/sqrt(1+u^2). tanh u <= min(u,1).
  const sat=y=>pointRange(y,v=>{let p=C(v<0n?-v:v),b=C(tube);
    const h=div(mul(b,p),sqrt(add(sq(p),sq(b))))[0],k=min(p[0],tube);
    return v<0n?[-k,-h]:[h,k];});
  const E=1025000000n,A=790000000n,rho=C(310000000n),W=C(12000000n),h=C(915000000n);
  const p0=sub(rat(mul(P,rho),1n,2n),rat(W,1n,2n));
  // t = tan(theta/2), horizontal x >= 0. Reflection in x gives the other half.
  const circ=t=>{const den=add(one,sq(C(t)));return [
    div(sub(one,sq(C(t))),den),div(C(2n*t),den)];};
  const pos=(r,t)=>{
    const l=circ(t[0]),u=circ(t[1]);let ca=[min(l[0][0],u[0][0]),t[0]<=0n&&t[1]>=0n?T:max(l[0][1],u[0][1])];
    let x=mul(r,clamp(ca,0n,T)),y=mul(r,[l[1][0],u[1][1]]);
    let z=add(C(315000000n),mul(C(600000000n),sub(one,smooth(div(sub(r,C(flat)),C(E-flat))))));
    if(options.heightBudgetBillionths){const error=BigInt(options.heightBudgetBillionths);z=[z[0]-error,z[1]+error];}
    const gate=z=>smooth(div(sub(z,C(319000000n)),C(301000000n)));
    const g=gate(z);x=mul(x,add(one,rat(g,1n,2n)));const grow=mul(C(spread),smooth(div(sub(r,C(A)),C(width))));
    y=mul(y,add(sub(one,rat(g,96n,100n)),mul(g,grow)));
    const dz=sub(z,h),rr=add(sq(y),sq(dz)),tw=rat(mul(P,sub(one,smooth(div(sub(rr,sq(C(twcore))),sub(C(280900000n),sq(C(twcore))))))),1n,2n);
    const co=cs(tw),si=sn(tw),ny=sub(mul(y,co),mul(dz,si));z=add(h,add(mul(y,si),mul(dz,co)));y=ny;
    const alpha=rat(gate(z),997n,1000n),f=[min(x[0],p0[0]),min(x[1],p0[1])],v=clamp(div(sub(x,p0),W),0n,T);
    const q=div(mul(alpha,f),rho),half=rat(q,1n,2n), tail=clamp(sub(sub(x,p0),W),0n,2n*T);
    const ramp=pointRange(v,u=>{let s=C(u),cube=mul(s,sq(s));return add(sub(s,cube),rat(sq(sq(s)),1n,2n));});
    const phi=div(mul(alpha,add(f,mul(W,ramp))),rho),top=rat(mul(alpha,P),1n,2n),bot=div(mul(alpha,p0),rho);
    const cw=mul(W,v),xc=add(add(mul(f,sinc(q)),mul(cw,[cs(top)[0],cs(bot)[1]])),mul(tail,cs(top)));
    const yc=add(add(rat(mul(div(mul(alpha,sq(f)),rho),sq(sinc(half))),1n,2n),mul(cw,[sn(bot)[0],sn(top)[1]])),mul(tail,sn(top)));
    const b=sat(y);return [sub(xc,mul(b,sn(phi))),sub(add(add(y,yc),mul(b,sub(cs(phi),one))),rat(alpha,1n,2n)),z];};
  const stack=[[0n,E,-T,T,0]];let count=0,depth=0,largest=0n;
  while(stack.length){const [a,b,c,d,k]=stack.pop(),p=pos([a,b],[c,d]);
    const rr=p.reduce((s,v)=>s+absMax(v)**2n,0n);
    if(rr<goal**2n){count++;depth=Math.max(k,depth);largest=max(largest,rr);continue;}
    if(k>=36)throw Error('initial disk unresolved '+[a,b,c,d,k,root(rr)]);
    if((b-a)*2n>d-c){const m=(a+b)/2n;stack.push([a,m,c,d,k+1],[m,b,c,d,k+1]);}
    else{const m=(c+d)>>1n;stack.push([a,b,c,m,k+1],[a,b,m,d,k+1]);}}
  return {leaves:count,depth,upperBillionths:(root(largest)+1n).toString()};
}

// A material two-jet has the order value, x, y, xx, xy, yy.
function makeWorld(){
  const J=(v,x=0,y=0)=>[v,x,y,0,0,0];
  const add=(a,b)=>a.map((u,i)=>u+b[i]),scale=(a,c)=>a.map(u=>u*c);
  const sub=(a,b)=>a.map((u,i)=>u-b[i]);
  function mul(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
    a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
    a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]];}
  const sq=a=>mul(a,a),plus=(a,c)=>add(a,J(c));
  const unary=(a,f,d,dd)=>[f,d*a[1],d*a[2],d*a[3]+dd*a[1]**2,
    d*a[4]+dd*a[1]*a[2],d*a[5]+dd*a[2]**2];
  const sin=a=>unary(a,Math.sin(a[0]),Math.cos(a[0]),-Math.sin(a[0]));
  const cos=a=>unary(a,Math.cos(a[0]),-Math.sin(a[0]),-Math.cos(a[0]));
  const hyp=a=>{const t=Math.tanh(a[0]),d=1-t*t;return unary(a,t,d,-2*t*d);};
  const sqrt=a=>{const r=Math.sqrt(a[0]);return unary(a,r,.5/r,-.25/r**3);};
  const sm=a=>{const v=a[0];if(v<=0||v>=1)return J(v>=1?1:0);
    return unary(a,v**3*(10+v*(-15+6*v)),30*v*v*(1-v)**2,60*v*(1-v)*(1-2*v));};
  const sinc=a=>{let w=J(1),q=J(1),z=sq(a);
    for(let k=1;k<=11;k++){w=scale(mul(w,z),-1/((2*k)*(2*k+1)));q=add(q,w);}return q;};
  const clamp=(a,l,h)=>a[0]<=l?J(l):a[0]>=h?J(h):a;
  const nodes=[.0052995325041750,.0277124884633837,.0671843988060841,.122297795822499,
    .191061877798678,.270991611171386,.359198224610371,.452493745081182,
    .547506254918818,.640801775389629,.729008388828614,.808938122201322,
    .877702204177501,.932815601193916,.972287511536616,.994700467495825];
  const weights=[.0135762297058770,.0311267619693239,.0475792558412464,.0623144856277670,
    .0747979944082884,.0845782596975013,.0913017075224618,.0947253052275342,
    .0947253052275342,.0913017075224618,.0845782596975013,.0747979944082884,
    .0623144856277670,.0475792558412464,.0311267619693239,.0135762297058770];
  const ramp=x=>add(sub(x,mul(sq(x),x)),scale(sq(sq(x)),.5));
  function curve(x,alpha){
    const w=.012,rho=.31,p0=rho*Math.PI/2-w/2,sg=x[0]>=0?1:-1,p=scale(x,sg);
    const first=p[0]<p0?p:J(p0),v=clamp(scale(plus(p,-p0),1/w),0,1);
    const angle=scale(mul(alpha,first),1/rho),half=scale(angle,.5);
    let X=mul(first,sinc(angle)),Y=scale(mul(mul(alpha,sq(first)),sq(sinc(half))),.5/rho);
    if(v[0]>0){let cx=J(0),sy=J(0);
      for(let i=0;i<nodes.length;i++){let q=scale(mul(alpha,plus(scale(ramp(scale(v,nodes[i])),w),p0)),1/rho);
        cx=add(cx,scale(cos(q),weights[i]));sy=add(sy,scale(sin(q),weights[i]));}
      X=add(X,scale(mul(v,cx),w));Y=add(Y,scale(mul(v,sy),w));}
    const top=scale(alpha,Math.PI/2),tail=p[0]>p0+w?plus(p,-p0-w):J(0);
    X=add(X,mul(tail,cos(top)));Y=add(Y,mul(tail,sin(top)));
    const phi=scale(mul(alpha,add(first,scale(ramp(v),w))),sg/rho);
    return [scale(X,sg),Y,phi];
  }
  function world(t,x0,y0,opt={}){
    const tube=opt.tube||.29,twist=opt.twist||.53,lower=opt.lower||.319,upper=opt.upper||.62;
    const inner=opt.flat||.79,twcore=opt.twcore||.05,spread=opt.spread||0,width=opt.width||.095;
    const h=.915+.135*sm(J(3*t))[0],alpha=.997*(1-sm(J(3*t-1))[0]),beta=Math.PI/2*sm(J(3*t-2))[0];
    let x=J(x0,opt.heightProbe?0:1),y=J(y0,0,opt.heightProbe?0:1),rs=sq(x);rs=add(rs,sq(y));
    let f=rs[0]<=inner**2?J(1):sub(J(1),sm(scale(plus(sqrt(rs),-inner),1/(1.025-inner))));
    let z=plus(scale(f,h-.315),.315);if(opt.heightProbe)z[1]=1;
    if(opt.lift)z=add(z,opt.lift(x0,y0));const gate=z=>sm(scale(plus(z,-lower),1/(upper-lower)));
    let g=gate(z);x=mul(x,plus(scale(g,.5),1));const ext=rs[0]<=.79**2?J(0):sm(scale(plus(sqrt(rs),-.79),1/width));
    y=mul(y,add(plus(scale(g,-.96),1),scale(mul(g,ext),spread)));
    let dz=plus(z,-h),rr=add(sq(y),sq(dz)),tw=scale(sub(J(1),sm(scale(plus(rr,-(twcore**2)),1/(twist**2-twcore**2)))),Math.PI/2-beta);
    const ct=cos(tw),st=sin(tw),ny=sub(mul(y,ct),mul(dz,st));z=plus(add(mul(y,st),mul(dz,ct)),h);y=ny;
    const aa=scale(gate(z),alpha),[xx,yy,phi]=curve(x,aa),b=scale(hyp(scale(y,1/tube)),tube);
    x=sub(xx,mul(b,sin(phi)));y=add(sub(add(y,yy),scale(aa,.5)),mul(b,plus(cos(phi),-1)));
    return [x,y,z];
  }
  return world;
}

function inspectWorld(world,nr,na,nt,opt={}){
  const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
  function forms(q){const v=k=>q.map(z=>z[k]),T=v(1),U=v(2),N=cross(T,U),a=Math.hypot(...N),n=N.map(x=>x/a);
    return {g:[dot(T,T),dot(T,U),dot(U,U)],B:[dot(n,v(3)),dot(n,v(4)),dot(n,v(5))],a,n,p:v(0)};}
  function eig(H,g){const d=g[0]*g[2]-g[1]**2,tr=(H[0]*g[2]-2*H[1]*g[1]+H[2]*g[0])/d,pr=(H[0]*H[2]-H[1]**2)/d;
    const delta=Math.sqrt(Math.max(0,tr*tr-4*pr)),large=(tr>=0?tr+delta:tr-delta)/2;return [large,large===0?0:pr/large];}
  const rows=[];for(let i=0;i<nr;i++)for(let j=0;j<na;j++){
    const r=.79+.235*(i+.381)/nr,ang=2*Math.PI*(j+.233)/na,x=r*Math.cos(ang),y=r*Math.sin(ang);
    rows.push({x,y,r,ang,G:forms(world(0,x,y,opt)).g});}
  let G=0,F=0,J=Infinity,ordinary=0,rim=0;const where={};
  for(let k=0;k<nt;k++){
    const t=k/(nt-1),ph=rows.map(row=>forms(world(t,row.x,row.y,opt)));
    ph.forEach((p,j)=>{const row=rows[j],at=[t,row.r,row.ang],g=Math.max(...eig(p.g,row.G).map(z=>Math.abs(z-1))),f=.270259*Math.max(...eig(p.B,p.g).map(Math.abs));
      if(g>G){G=g;where.gram=at;}if(f>F){F=f;where.focus=at;}if(p.a<J){J=p.a;where.area=at;}
      // These pairs lie on the real surfaces; an individual value >1 rejects the true tube.
      for(let z=0;z<8;z++){let i=j+(z+1)*(1+Math.floor((j*17+z*11)%(Math.max(1,nr*na/4))));i%=ph.length;if(i===j)continue;
        const b=ph[i].p,d=b.map((x,h)=>x-p.p[h]),v=2*.270259*Math.abs(dot(p.n,d))/dot(d,d);
        if(v>ordinary){ordinary=v;where.ordinary=[...at,rows[i].r,rows[i].ang];}}
      for(let z=0;z<12;z++){let u=2*Math.PI*z/12,b=[1.06*Math.cos(u),1.06*Math.sin(u),.315],d=b.map((x,h)=>x-p.p[h]);
        let v=2*.270259*Math.max(Math.abs(dot(p.n,d)),Math.abs(d[2]))/dot(d,d);
        if(v>rim){rim=v;where.rim=[...at,u];}}
    });}
  return {gram:G,focus:F,ordinary,rim,minArea:J,where};
}
function auditJets(world){
  const steps=[.00004,.00002,.00001],grids=[];
  for(const e of steps){let e1=0,e2=0;for(let i=0;i<17;i++){
    const t=(i+.3)/18,r=.79+.235*((i*7+3.7)%17)/17,u=2*Math.PI*((i*11+.37)%17)/17;
    const x=r*Math.cos(u),y=r*Math.sin(u),q=world(t,x,y);
    for(let k=0;k<2;k++){let v=world(t,x+(k?0:e),y+(k?e:0)),w=world(t,x-(k?0:e),y-(k?e:0));
      for(let j=0;j<3;j++)for(let l=0;l<3;l++){let z=(v[j][l]-w[j][l])/(2*e), exact=q[j][[k+1,3+k,4+k][l]];
        let error=Math.abs(z-exact)/(1+Math.abs(exact));if(l===0)e1=Math.max(e1,error);else e2=Math.max(e2,error);}}}
    grids.push({step:e,first:e1,second:e2});}
  return grids;
}

// Exact rational meridional normal-curvature and metric witnesses.
function meridianCertificate(flatMM,spreadMM,rMM,twcoreMM,curvatureBound){
  const gcd=(a,b)=>{while(b){const q=a%b;a=b;b=q;}return a<0n?-a:a;};
  const q=(a,b=1n)=>{if(b===0n)throw Error('zero denominator');if(b<0n){a=-a;b=-b;}
    const d=gcd(a,b);return [a/d,b/d];};
  const add=(a,b)=>q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),sub=(a,b)=>q(a[0]*b[1]-a[1]*b[0],a[1]*b[1]);
  const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a);
  const one=q(1n),I=n=>q(BigInt(n)),mm=n=>q(BigInt(n),1000n),lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
  function step(x,width){
    if(!lt(q(0n),x))return [q(0n),q(0n),q(0n)];if(!lt(x,one))return [one,q(0n),q(0n)];
    const y=sub(one,x),z=sq(x);
    return [mul(mul(x,z),add(I(10),mul(x,sub(mul(I(6),x),I(15))))),
      div(mul(I(30),mul(z,sq(y))),width),
      div(mul(I(60),mul(mul(x,y),sub(one,mul(I(2),x)))),sq(width))];}
  const flat=mm(flatMM),r=mm(rMM),s=mm(spreadMM),fw=sub(mm(1025),flat),w=mm(95);
  const f=step(div(sub(r,flat),fw),fw),e=step(div(sub(r,mm(790)),w),w);
  const qv=mul(r,add(mm(40),mul(s,e[0]))),q1=add(mm(40),mul(s,add(e[0],mul(r,e[1])))),q2=mul(s,add(mul(I(2),e[1]),mul(r,e[2])));
  const witnesses=[];for(const height of [915,1050]){
    const h=mm(height),d=sub(h,mm(315)),Y=f.map(a=>mul(a,d));
    if(!lt(mm(620),sub(h,Y[0]))||!lt(add(sq(qv),sq(Y[0])),sq(mm(twcoreMM)))||!lt(mm(620),add(h,qv)))
       throw Error('the station left the true constant angular and vertical gates');
    const v2=add(sq(q1),sq(Y[1])),det=sub(mul(Y[1],q2),mul(q1,Y[2]));
    witnesses.push({v2,k2:div(sq(det),mul(sq(v2),v2))});}
  const eps=div(sub(witnesses[1].v2,witnesses[0].v2),add(witnesses[1].v2,witnesses[0].v2));
  if(!lt(sq(I(curvatureBound)),witnesses[1].k2))throw Error('curvature lower gate');
  return {atRadius:rMM/1000,kappaSquared:witnesses[1].k2.map(String),lowerCommonMetric:eps.map(String)};
}

function main(){
  const base={},spread={spread:.18,flat:.81,twcore:.18},world=makeWorld();
  console.log(JSON.stringify({initialDisks:[certifyInitialDisk(base),certifyInitialDisk(spread,1349000000n)],
    meridians:[meridianCertificate(790,0,791,50,2000),meridianCertificate(810,180,815,180,5)],
    finiteDifference:auditJets(world),initial:inspectWorld(world,29,42,13,base),
    spread:inspectWorld(world,29,42,13,spread)},null,2));
}
if(typeof module!=='undefined'){module.exports={makeWorld,inspectWorld,certifyInitialDisk,meridianCertificate,auditJets};if(require.main===module)main();}
