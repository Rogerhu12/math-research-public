"use strict";
// Directed midpoint development of a unit-speed Frenet frame. Each numerical
// row is recentered; skew-adjoint evolution carries its accumulated norm error.
const path=require('node:path');
const {Q,q,fl,dec,SCALE,trig}=require(path.resolve(process.argv[2]));
const N=4096,T=4*N,zero=q(0),one=q(1),w=q(7,100),eps=q(1,25);
const pt=x=>Q.box(x,x),ball=(x,e)=>Q.box(x-e,x+e),neg=x=>zero.sub(x);
function atanInv(k){
 let v=zero;
 for(let j=0;j<22;j++)v=v.add(q(j%2?-1:1,BigInt(2*j+1)*BigInt(k)**BigInt(2*j+1)));
 const err=q(1,45n*BigInt(k)**45n);return v.add(ball(0n,err.h));
}
const pi=q(16).mul(atanInv(5)).sub(q(4).mul(atanInv(239)));
const whole=pi.div(q(2)),step=whole.div(q(N)),tbl=trig(T),trigError=dec('.000000000000001').h;
const tr=(j,s)=>fl((s?tbl.B:tbl.C)[j%T]).add(ball(0n,trigError));
function expSmall(x){
 if(x.abs().h>dec('.021').h)throw Error('Taylor radius');
 let a=one,v=one;for(let j=1;j<=9;j++){a=a.mul(x).div(q(j));v=v.add(a);}
 // exp(.021)*(.021)^10/10! is less than 10^-22.
 return v.add(ball(0n,q(1,10n**22n).h));
}
const coefficients=[];
for(let i=0;i<N;i++){
 const t=2*i+1,h=q(1403,1000).mul(tr(t,0)).sub(q(72,1000).mul(tr(3*t,0))),
 hp=q(-2806,1000).mul(tr(t,1)).add(q(432,1000).mul(tr(3*t,1))),
 c=expSmall(q(-13,1000).mul(tr(2*t,0)).sub(q(7,1000).mul(tr(4*t,0)))),
 b=one.sub(w.mul(eps.pow(2).add(hp.pow(2)).sqrt())).mul(c).div(one.add(h.pow(2)));
 coefficients.push([b,b.mul(h)]);
}
function intervalRun(parameter,geometry){
 let row=[0,-1,0,0,1,0,0,0,0,0,1,0].map(x=>q(x).l);
 const nodes=[row];let roundR=zero,roundX=zero;
 const max=(a,b)=>a>b?a:b;
 for(const [k,t] of coefficients){
   const K=k.mul(parameter).mul(step),H=t.mul(parameter).mul(step),y=row.map(pt),sum=y.slice();let v=y;
   for(let j=1;j<=4;j++){
    const u=[];
    for(let i=0;i<12;i+=4){
      u.push(K.mul(v[i+1]),H.mul(v[i+2]).sub(K.mul(v[i])),neg(H.mul(v[i+1])),step.mul(v[i]));
    }
    v=u.map(x=>x.div(q(j)));for(let i=0;i<12;i++)sum[i]=sum[i].add(v[i]);
   }
   row=sum.map(x=>(x.l+x.h)/2n);let er=0n,ex=0n;
   for(let i=0;i<12;i++){const e=max(row[i]-sum[i].l,sum[i].h-row[i]);if(i%4===3)ex=max(ex,e);else er=max(er,e);}
   roundR=roundR.add(q(7,4).mul(pt(er)));roundX=roundX.add(pt(ex));
   if(geometry)nodes.push(row);
   if(row.some(x=>x>4n*SCALE||x< -4n*SCALE))throw Error('Unexpected developed component');
 }
 // M=6, M'=30, M''=950. Bound center-row norm by 8 using the previous component gate.
 const orientLocal=q(70).mul(step.pow(3)).add(q(16).mul(q(6).mul(step).pow(5)).div(q(120)));
 const orient=roundR.add(q(N).mul(orientLocal));
 const posLocal=q(15,2).mul(step.pow(3)).add(q(16).mul(step).mul(q(6).mul(step).pow(4)).div(q(120)));
 const pos=roundX.add(q(N).mul(posLocal)).add(whole.mul(orient));
 const enc=r=>r.map((x,i)=>ball(x,i%4===3?pos.h:orient.h)),final=enc(row),gate=final[1];
 const result={root_scalar:gate,orientation_error:orient,position_error:pos};
 if(!geometry)return result;
 const norm=final[5].pow(2).add(final[9].pow(2)).sqrt(),ay=neg(final[5]).div(norm),az=neg(final[9]).div(norm);
 const xyz=(r,j)=>[r[j],ay.mul(r[j+4]).add(az.mul(r[j+8])),ay.mul(r[j+8]).sub(az.mul(r[j+4]))];
 const dot=(a,b)=>a.reduce((v,t,j)=>v.add(t.mul(b[j])),zero),wedge=(a,b)=>a[0].mul(b[1]).sub(a[1].mul(b[0]));
 let wind=null,supp=null,side=null,minX=null,minY=null;
 for(let i=0;i<nodes.length;i++){
  const r=enc(nodes[i]),P=xyz(r,3),G=xyz(r,0),B=xyz(r,2),Nor=xyz(r,1).map(neg);P[0]=P[0].sub(final[3]);
  const h=q(1403,1000).mul(tr(2*i,0)).sub(q(72,1000).mul(tr(6*i,0)));
  const omega=wedge(P,G).sub(w.mul(wedge(B,G).abs())),support=dot(P,Nor),
    cyl=P[0].mul(Nor[0]).add(P[1].mul(Nor[1])).sub(w.mul(B[2].add(h.mul(G[2])).mul(Nor[2]).abs()));
  wind=wind===null?omega.l:wind<omega.l?wind:omega.l;supp=supp===null?support.l:supp<support.l?supp:support.l;side=side===null?cyl.l:side<cyl.l?side:cyl.l;
  if(i===N/2)result.height=P[2];if(i===0)minX=P[0];if(i===N)minY=P[1];
 }
 const qhalf=step.div(q(2));result.winding=pt(wind).sub(q(11).mul(qhalf));result.support=pt(supp).sub(q(20).mul(qhalf));result.cylindrical=pt(side).sub(q(25).mul(qhalf));result.axis_x=minX;result.axis_y=minY;
 return result;
}
const l=intervalRun(q(2838,1000),false),u=intervalRun(q(2842,1000),false),all=intervalRun(Q.box(q(2838,1000).l,q(2842,1000).h),true);
const cur=q(2842,1000).mul(expSmall(q(2,100))),J=one.sub(w.mul(q(3238,1000))),H=all.height.abs(),a=q(4,5),macro=q(2).mul(a).mul(pt(H.l)).div(a.pow(2).add(pt(H.l).pow(2)).sqrt());
function bounds(x){const L=x.l*10n**12n,U=x.h*10n**12n;const floor=z=>z/SCALE-(z<0n&&z%SCALE?1n:0n);return [floor(L).toString(),(-floor(-U)).toString()];}
if(!(l.root_scalar.h<0n&&u.root_scalar.l>0n&&all.support.l>q(1,2).h&&all.winding.l>q(1,2).h&&all.cylindrical.l>q(1,10).h&&all.axis_x.l>0n&&all.axis_y.l>0n&&macro.l>q(67,100).h&&cur.h<q(29,10).l))throw Error('One of the Frenet closure or material margins failed '+[l.root_scalar,u.root_scalar,all.support,all.winding,macro,cur].map(x=>bounds(x).join(':')).join(' '));
const out={N,scale:'1000000000000',left_scalar:bounds(l.root_scalar),right_scalar:bounds(u.root_scalar),all:Object.fromEntries(Object.entries(all).map(([k,v])=>[k,bounds(v)])),curvature:bounds(cur),minimum_J:bounds(J),material_at_a_point_eight:bounds(macro)};
console.log(JSON.stringify(out));
