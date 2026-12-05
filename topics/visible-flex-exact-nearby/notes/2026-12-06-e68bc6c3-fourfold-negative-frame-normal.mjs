/* True vertical normal over the six R436 slabs, with interval frame propagation. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const path=new URL("./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs",import.meta.url);
const primary=readFileSync(path,"utf8");
if(createHash("sha256").update(primary).digest("hex")!=="29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add"){
 throw Error("R436 kernel digest changed");
}
const cut=primary.indexOf("function need(c,m)");
const {rgen,rutil,rshape2}=new Function(primary.slice(0,cut)+";return {rgen,rutil,rshape2};")();
const begin=rshape2.indexOf("  for(let i=0;i<N;i++){\n   let a=intervals");
const end=rshape2.indexOf("\n }\n return",begin);
if(begin<0 || end<begin) throw Error("R436 spacetime-box interface");
const loop=(rshape2.slice(0,begin)+"  observe(intervals,l);"+rshape2.slice(end))
 .replace("function shortShapes(rows,N=8192,nt=32,slab=0)","function shortShapes(rows,N,nt,slab,observe)")
 .replace("for(let l=0;l<nt;l++)","for(let l=nt-1;l>=0;l--)");
const frameProof=String.raw`function monitor(allRows, ray, N, nt) {
 const initialRoots=roots(65536), timeRoots=roots(4*nt);
 const subunit=x=>I(mx(-Q,x[0]),mn(Q,x[1]));
 const positive=x=>I(mx(0n,x[0]),mn(Q,x[1]));
 const sqnormal=c=>sub(sub(sub(one,div(sq(a),E)),mul(rat(16),sq(f))),
        sub(mul(div(mul(rat(2),mul(a,b)),E),c),mul(sub(mul(rat(16),sq(f)),div(sq(b),E)),sq(c))));
 if(div(mul(a,b),E)[0]<=magn(sub(mul(rat(16),sq(f)),div(sq(b),E)))) throw Error("normal monotonicity");
 const min0=sqrt(sub(one,div(sq(add(a,b)),E)))[0];
 const data=[]; let allMin=Q, minEnd=[];
 for(let i=0;i<N;i++){
  let lo=0,hi=2*Math.PI,target=2*Math.PI*i/N;
  for(let j=0;j<44;j++){let mid=(lo+hi)/2;if(ray(mid)[0]<target)lo=mid;else hi=mid}
  let z=Math.round((lo+hi)/(4*Math.PI)*65536),iz=z%65536;
  let cc=wid(I(initialRoots[0][iz]),initialRoots[2]),ss=wid(I(initialRoots[1][iz]),initialRoots[2]);
  const disp=add(sector(cc,ss)[0],mul(twopi,rat(BigInt(z*N-i*65536),BigInt(65536*N))));
  const footError=div(add(I(magn(disp)),I(ce(4n*Q,BigInt(N)))),rat(222,1000))[1];
  cc=subunit(wid(cc,footError));ss=subunit(wid(ss,footError));
  const A=div(a,E),W=sub(div(b,E),mul(rat(16),f)),B=div(mul(rat(4),sub(b,f)),g);
  const D=add(A,mul(W,cc)),den=add(sq(D),sq(mul(B,ss))),cb=div(D,sqrt(den)),sb=div(mul(B,ss),sqrt(den));
  const cb1=div(sqrt(sub(add(sq(cb),sq(w)),one)),w),ell=mul(g,sub(mul(w,cb1),cb));
  const t=div(mul(ell,sb),add(g,mul(ell,cb))),cn=div(one,sqrt(add(one,sq(t)))),sn=mul(t,cn);
  const ui=div(add(a,mul(b,cc)),g),vi=neg(mul(rat(4),mul(f,ss)));
  const uz=subunit(add(mul(cn,ui),mul(sn,vi))),vz=subunit(sub(mul(cn,vi),mul(sn,ui)));
  const nz=I(mx(min0,sqrt(sqnormal(I(cc[1])))[0]),sqrt(sqnormal(I(cc[0])))[1]);
  data.push([uz,vz,nz]);allMin=mn(allMin,nz[0]);
 }
 const bound01=t=>I(0n,t[1]), hull=x=>I(-magn(x),magn(x));
 for(let j=0;j<allRows.length;j++){
  shortShapes(allRows[j],N,nt,j,(intervals,l)=>{
   const tc=i=>wid(I(timeRoots[0][2*i]),timeRoots[2]);
   const h=mul(rat(11,4000),sub(tc(l),tc(l+1)));
   if(h[0]<=0n)throw Error("time width");
   for(let i=0;i<N;i++){
    const av=intervals[i],bv=neg(intervals[(N-i)%N]),gap=sub(av,bv);
    if(gap[0]<=0n)throw Error("angular gap");
    const p=div(mul(kap,add(av,bv)),gap),s=div(mul(mul(rat(2),kap),mul(av,bv)),gap);
    const [z1,z2,z3]=data[i],ht=bound01(h);
    const e1=subunit(add(z1,mul(h,hull(s)))),e2=subunit(add(z2,mul(h,hull(p))));
    const e3=positive(wid(z3,ce(h[1]*(magn(s)+magn(p)),Q)));
    const nrhs=neg(add(mul(s,e1),mul(p,e2)));
    allMin=mn(allMin,add(z3,mul(ht,nrhs))[0]);
    data[i]=[subunit(add(z1,mul(h,mul(s,e3)))),subunit(add(z2,mul(h,mul(p,e3)))),positive(add(z3,mul(h,nrhs)))];
   }
  });
  minEnd.push(num(data.reduce((z,v)=>mn(z,v[2][0]),Q)));
 }
 if(allMin<=rat(39430094,100000000)[1]) throw Error("whole strip lower normal " + num(allMin));
 return {angularCells:N,slabTimeCells:nt,initialMinimum:num(min0),wholeStripMinimum:num(allMin),slabEnds:minEnd};
}`;
const g=new Function(rgen+"return {generate,ray};")();
const prove=new Function(rutil+loop+frameProof+"return monitor;")();
console.log(JSON.stringify(prove(g.generate(),g.ray,1024,8)));
