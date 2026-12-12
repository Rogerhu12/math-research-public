// Directed BigInt verification of the two spatial rails. Units are 10^-10.
function encloseRails(){
  const Q=10000000000n,C=x=>[x,x],one=C(Q),zero=C(0n),pi=[31415926535n,31415926536n],min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
  const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),up=(a,b)=>-fl(-a,b),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>{const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(t.reduce(min),Q),up(t.reduce(max),Q)];};
  const rat=(a,n,d)=>[fl(a[0]*n,d),up(a[1]*n,d)],inv=a=>{if(a[0]<=0n&&a[1]>=0n)throw Error('singular interval');if(a[1]<0n)return neg(inv(neg(a)));return [fl(Q*Q,a[1]),up(Q*Q,a[0])];};
  const div=(a,b)=>mul(a,inv(b)),sq=a=>a[0]<=0n&&a[1]>=0n?[0n,up(max(-a[0],a[1])**2n,Q)]:mul(a,a);
  function isqrt(n){if(n<=0n)return 0n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
  const sqrt=x=>[isqrt(x[0]*Q),isqrt(x[1]*Q)+1n],vec=(x,y,fn)=>x.map((v,i)=>fn(v,y[i])),scale=(v,t)=>v.map(x=>mul(x,t)),
    dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(v,b[i])),zero),norm=a=>sqrt(a.reduce((s,v)=>add(s,sq(v)),zero));
  const widen=(v,e)=>[v[0]-e,v[1]+e],R=C(2790000000n),p2=rat(pi,1n,2n),eps=2290000n,atol=880000n;
  function trig(x,kind){let z=sq(C(x)),w=one,s=one;for(let k=1;k<=14;k++){
    w=rat(mul(w,z),1n,BigInt((2*k+kind)*(2*k+kind-1)));s=k%2?sub(s,w):add(s,w);}
    return widen(kind?mul(C(x),s):s,2n);}
  const cos=x=>[max(-Q,trig(x[1],0)[0]),min(Q,trig(x[0],0)[1])];
  const sin=x=>{let a=trig(x[0],1),b=trig(x[1],1);return [max(0n,min(a[0],b[0])),x[0]<=p2[1]&&x[1]>=p2[0]?Q:min(Q,max(a[1],b[1]))];};
  const cache=new Map();function acosPoint(c){if(cache.has(c))return cache.get(c);if(c<=-Q)return pi;if(c>=Q)return zero;
    let lo=0n,hi=pi[1];for(let i=0;i<31;i++){let m=(lo+hi)>>1n,w=trig(m,0);
      if(w[0]>c)lo=m;else if(w[1]<c)hi=m;else break;}const z=[lo,hi];cache.set(c,z);return z;}
  function acos(x){return [acosPoint(x[1])[0],acosPoint(x[0])[1]];}
  const corner=(a,b)=>{const c=dot(a,b),ang=acos(c),coeff=mul(R,sqrt(div(sub(one,c),add(one,c))));
    return {ang,c,dist:scale(vec(a,b,add),coeff).map(x=>widen(x,eps)),len:add(mul(R,ang),[0n,atol])};};
  function inverse(mat){
    const a=Array.from({length:4},(_,j)=>[...mat.map(v=>v[j]),...Array.from({length:4},(_,k)=>k===j?one:zero)]);
    for(let i=0;i<4;i++){let k=i;for(let l=i+1;l<4;l++)if((a[l][i][0]+a[l][i][1])**2n>(a[k][i][0]+a[k][i][1])**2n)k=l;
      [a[i],a[k]]=[a[k],a[i]];const u=inv(a[i][i]);a[i]=a[i].map(z=>mul(z,u));
      for(let l=0;l<4;l++)if(l!==i){const f=a[l][i];a[l]=a[l].map((z,j)=>sub(z,mul(f,a[i][j])));}}
    return a.map(row=>row.slice(4));}
  const inputs=[
    {sg:-1,heads:[[776,-424,467],[-358,-705,-613],[164,914,370],[-327,506,798]],length:3759},
    {sg:1,heads:[[809,588,4],[108,-502,858],[-996,-26,-87],[36,980,196]],length:3749}
  ];
  const mm=n=>C(BigInt(n)*Q/1000n),q=C(316000000n),out=[];
  for(const cfg of inputs){const {sg,heads,length}=cfg,dirs=heads.map(raw=>{const p=raw.map(mm);return scale(p,inv(norm(p)));}),
    M=inverse(dirs.map(z=>[...z,one])),end=[zero,one,zero],L=mm(length),fixed=[corner(dirs[0],dirs[1]),corner(dirs[1],dirs[2]),corner(dirs[2],dirs[3]),corner(dirs[3],end)];
    let badBall=null,minD=100n*Q,maxD=0n,rad=0n,minA=pi[0],maxA=0n,boxes=0;
    function check(h,a,beta,initial=false,terminal=false){
      const sb=sin(beta),cb=cos(beta),sgn=x=>sg===1?x:neg(x),start=[zero,add(neg(sgn(rat(a,1n,2n))),mul(q,sb)),neg(add(h,sgn(mul(q,cb))))];
      const u=[zero,sb,neg(sgn(cb))],d=vec([zero,mm(1060),neg(mm(315))],start,sub),g=[u,...dirs,end],cs=[corner(u,dirs[0]),...fixed];
      const rhs=cs.reduce((b,c)=>vec(b,[...c.dist,c.len],sub),[...d,L]),lens=M.map(row=>dot(row,rhs));
      for(const v of lens){minD=min(minD,v[0]);maxD=max(maxD,v[1]);}
      for(const c of cs){minA=min(minA,c.ang[0]);maxA=max(maxA,c.ang[1]);}
      if(initial){let p=start;for(let k=0;k<5;k++){
        const c=cs[k],e=scale(vec(g[k+1],scale(g[k],c.c),sub),inv(sqrt(sub(one,sq(c.c)))));
        // The smooth and circular turns differ in position by <= eps at equal fractional length.
        // Constant-speed sampling of the ideal circular arc costs <= R*pi/512.
        for(let j=0;j<=256;j++){const a=rat(c.ang,BigInt(j),256n);
          const x=vec(p,scale(vec(scale(g[k],sin(a)),scale(e,sub(one,cos(a))),add),R),add);
          rad=max(rad,norm(x)[1]+eps+17200000n);}
        p=vec(p,c.dist,add);if(k<4){p=vec(p,scale(dirs[k],lens[k]),add);rad=max(rad,norm(p)[1]);}}}
      if(terminal&&sg===-1){
        let p=start;for(let k=0;k<=2;k++){p=vec(p,cs[k].dist,add);if(k<2)p=vec(p,scale(dirs[k],lens[k]),add);}
        const world=[p[0],neg(p[1]),neg(p[2])],ball=[mm(300),mm(20),mm(1320)];
        badBall=norm(vec(world,ball,sub))[1];if(badBall>=2700000000n)throw Error('no true excluded ball');}
      boxes++;}
    check(mm(915),mm(997),zero,true);check(mm(1050),mm(997),zero);check(mm(1050),zero,zero);
    // The first two phases interpolate their right-hand sides affinely. The final phase uses a full angle cover.
    for(let j=0;j<384;j++)check(mm(1050),zero,[rat(p2,BigInt(j),384n)[0],rat(p2,BigInt(j+1),384n)[1]]);
    check(mm(1050),zero,p2,false,true);
    if(minD<=0n||rad>=13512950000n||minA<500000000n||maxA>=31000000000n)throw Error('rail not certified '+[sg,minD,rad,minA,maxA]);
    out.push({side:sg,L:length/1000,boxes,minDwell:Number(minD)/Number(Q),maxDwell:Number(maxD)/Number(Q),
             initialRadius:Number(rad)/Number(Q),terminalCoreBallDistance:badBall===null?null:Number(badBall)/Number(Q),minAngle:Number(minA)/Number(Q),maxAngle:Number(maxA)/Number(Q)});}
  return out;
}

if (typeof module !== 'undefined') { module.exports = {encloseRails}; if (require.main === module) console.log(JSON.stringify(encloseRails(), null, 2)); }
