"use strict";
const A=require("./common_annular_signed_transport_first_order.cjs"),P=require("./certified_signed_polynomial.cjs"),G=require("./joint_positive_annulus_guard.cjs");
// Independent exact Hessian and directed full curvature test.
function audit(){

const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){const z=a%b;a=b;b=z;}return a;};
class R{
 constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}const d=gcd(a,b);this.n=a/d;this.d=b/d;}
 add(o){return new R(this.n*o.d+o.n*this.d,this.d*o.d);}sub(o){return new R(this.n*o.d-o.n*this.d,this.d*o.d);}
 mul(o){return new R(this.n*o.n,this.d*o.d);}div(o){return new R(this.n*o.d,this.d*o.n);}
 pow(n){if(n<0)return new R(this.d,this.n).pow(-n);let a=this,b=new R(1);while(n){if(n&1)b=b.mul(a);a=a.mul(a);n>>=1;}return b;}
 abs(){return new R(abs(this.n),this.d);}cmp(o){const d=this.n*o.d-o.n*this.d;return d<0n?-1:d>0n?1:0;}
}
const r=(a,b=1)=>new R(a,b),zero=r(0),one=r(1),fromNumber=x=>new R(...P.binary64(x));
const w={radial:[[3,128],[49,2048]],jets:[
[[-(2**(-12)),2**-15,-(2**(-19))],[-(2**(-7)),2**-11,-(2**(-15))],[-(2**(-2)),2**-6,-(2**(-11))]],
[[-(2**(-12))-(2**(-16)),2**-15+2**-20,-(2**(-19))+2**-24],[-(2**(-7))+2**-12,2**-11-(2**(-16)),-(2**(-15))+2**-21],[-(2**(-2))+2**-8,2**-6+2**-12,-(2**(-11))-(2**(-17))]]
]};
const raw={R_hex:"0x1.0p+0",W_hex:"0x1.0p-4"},geo={coefficients_hex:Array(13).fill("0x0.0p+0")};geo.coefficients_hex[3]="0x1.0p-12";
const cell=A.cell(w,0,raw,geo),basis=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,1,-3,3,-1],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,1,-2,1]];
const a=r(3,128),h=r(1,2048),checks=[];
function height(mode,d,t){
 let sum=zero;for(let end=0;end<2;end++)for(let j=0;j<3;j++){
  let f=zero;for(let k=d;k<6;k++){let c=basis[3*end+j][k];for(let v=0;v<d;v++)c*=k-v;f=f.add(r(c,j===2?2:1).mul(t.pow(k-d)));}
  sum=sum.add(fromNumber(w.jets[end][j][mode]).mul(h.pow(j-d)).mul(f));
 }return sum;
}
for(const t of [r(0),r(1,3),r(1)])for(const quarter of [0,1,2]){
 const radius=a.add(h.mul(t)),cs=k=>[1,0,-1,0][(k*quarter)%4],sn=k=>[0,1,0,-1][(k*quarter)%4];
 let s=zero,aa=zero,zt=zero,tt=zero,st=zero;
 for(let k=0;k<3;k++){s=s.add(height(k,1,t).mul(r(cs(k))));aa=aa.add(height(k,2,t).mul(r(cs(k))));zt=zt.sub(height(k,0,t).mul(r(2*k*sn(k))));tt=tt.sub(height(k,0,t).mul(r(4*k*k*cs(k))));st=st.sub(height(k,1,t).mul(r(2*k*sn(k))));}
 const u=radius.sub(r(9,500)).div(r(41,500)),um=one.sub(u),c=r(1,4096),wb=r(15,128);
 const ww=wb.mul(radius).mul(one.sub(r(2,3).mul(radius.pow(2))).add(r(1,5).mul(radius.pow(4)))).add(c.mul(r(64)).mul(u.pow(3)).mul(um.pow(3)));
 const wp=wb.mul(one.sub(radius.pow(2)).pow(2)).add(c.mul(r(192)).mul(u.pow(2)).mul(um.pow(2)).mul(one.sub(r(2).mul(u))).div(r(41,500)));
 const E=one.add(ww.pow(2)),p=radius.mul(ww).mul(wp),D=one.sub(s.pow(2).div(E)).sub(zt.pow(2).div(radius.pow(2)));
 const Hrr=aa.sub(p.mul(s).div(radius.mul(E))),Htt=tt.add(radius.mul(s).div(E)),Hrt=st.sub(zt.div(radius));
 const exact=radius.pow(2).mul(E.mul(Hrr.mul(Htt).sub(Hrt.pow(2))).sub(p.mul(D)));
 const poly=cell.N,width=2*poly.order+1;let center=zero;
 for(let j=0;j<=poly.degree;j++)for(let k=-poly.order;k<=poly.order;k++){
  const cosine=[1,0,-1,0][((k*quarter)%4+4)%4];if(cosine)center=center.add(r(poly.a[j*width+k+poly.order]*BigInt(cosine),P.SCALE).mul(t.pow(j)));
 }
 const err=r(poly.error,P.SCALE),gap=exact.sub(center).abs();if(gap.cmp(err)>0)throw Error("Independent Hessian determinant check failed");
 
 const kPoly=cell.K,kWidth=2*kPoly.order+1;let kCenter=zero;
 for(let j=0;j<=kPoly.degree;j++)for(let k=-kPoly.order;k<=kPoly.order;k++){const co=[1,0,-1,0][((k*quarter)%4+4)%4];if(co)kCenter=kCenter.add(r(kPoly.a[j*kWidth+k+kPoly.order]*BigInt(co),P.SCALE).mul(t.pow(j)));}
 const toQ=v=>G.q(v.n,v.d),ed=toQ(E.mul(D)),truth=toQ(exact).mul(G.q(-1)).div(toQ(radius.pow(3))).div(ed.mul(ed.sqrt()));
 const allowance=r(kPoly.error+cell.error.h,P.SCALE);
 if(kCenter.sub(allowance).cmp(r(truth.l,P.SCALE))>0||kCenter.add(allowance).cmp(r(truth.h,P.SCALE))<0)throw Error("Exact curvature outside the first-order denominator ball");
 checks.push({t:t.n.toString()+"/"+t.d,quarter_pi:quarter,passed:true,gap_to_allowed:Number(gap.n*err.d*1000000n/(gap.d*err.n))/1e6,curvature_interval_passed:true});
}
return {checks,polynomial_degree:cell.N.degree,angular_order:cell.N.order,ED_error:Number(cell.ED_error.h)/Number(G.SCALE)};

}
module.exports={audit};
if(require.main===module)console.log(JSON.stringify(audit()));
