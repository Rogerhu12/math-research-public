'use strict';
class R {
 constructor(n,d=1n){if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}let a=n<0n?-n:n,b=d;while(b){const c=a%b;a=b;b=c;}this.n=n/a;this.d=d/a;}
 add(q){return new R(this.n*q.d+q.n*this.d,this.d*q.d);}
 mul(q){return new R(this.n*q.n,this.d*q.d);}
 neg(){return new R(-this.n,this.d);}
 sub(q){return this.add(q.neg());}
 div(q){return new R(this.n*q.d,this.d*q.n);}
 abs(){return this.n<0n?this.neg():this;}
 cmp(q){const a=this.n*q.d-q.n*this.d;return a<0n?-1:a>0n?1:0;}
}
const exact=x=>{if(x===0)return new R(0n);const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,x);const v=b.getBigUint64(0),e=Number((v>>52n)&2047n),m=(v&((1n<<52n)-1n))|(e?1n<<52n:0n),p=(e||1)-1023-52,z=v>>63n?-m:m;return p>=0?new R(z<<BigInt(p)):new R(z,1n<<BigInt(-p));};
const num=n=>new R(BigInt(n));
const greater=(p,q)=>p.cmp(q)>0?p:q,less=(p,q)=>p.cmp(q)<0?p:q;
function decimalBounds(x,n=14) {const b=10n**BigInt(n),v=x.n*b;let k=v/x.d;if(v<0n&&v%x.d)k--;return [k.toString(),(k+1n).toString()];}
function flatJacobian(chart) {
 const speed=new R(3n,25n),zero=num(0),one=num(1),five=num(5);let lo=num(1000),M=zero,N=zero,wide=zero;
 for(let i=0;i<chart.knots.length-1;i++){
   const a=exact(chart.knots[i]),b=exact(chart.knots[i+1]),h=b.sub(a),h2=h.mul(h),
     r0=one.add(speed.mul(a)),r1=one.add(speed.mul(b));let dv=zero,du=zero,dx=zero;
   for(let k=0;k<41;k++){
     let maxP=zero,maxV=zero;
     for(let q=0;q<2;q++){
       const left=chart.rows[i][q],right=chart.rows[i+1][q],ref=k===1;
       const p=exact(left[0][k]).sub(ref?r0:zero),P=exact(right[0][k]).sub(ref?r1:zero),
             v=exact(left[1][k]).sub(ref?speed:zero),V=exact(right[1][k]).sub(ref?speed:zero);
       const d=h.mul(v).div(five),D=h.mul(V).div(five),
             w=h2.mul(exact(left[2][k])).div(num(20)),W=h2.mul(exact(right[2][k])).div(num(20));
       const B=[p,p.add(d),p.add(d.mul(num(2))).add(w),P.sub(D.mul(num(2))).add(W),P.sub(D),P];
       for(let j=0;j<6;j++){maxP=greater(maxP,B[j].abs());if(j)maxV=greater(maxV,five.div(h).mul(B[j].sub(B[j-1])).abs());}
     }
     dx=dx.add(maxP);dv=dv.add(maxV);du=du.add(num(k).mul(maxP));
   }
   const det=speed.mul(r0).sub(speed.mul(du)).sub(r1.mul(dv)).sub(dv.mul(du));
   lo=less(lo,det);M=greater(M,dv);N=greater(N,du);wide=greater(wide,r1.add(dx));
 }
 return {pieces:chart.knots.length-1,scale:'1e-14',horizontal_jacobian_lower:decimalBounds(lo)[0],
   tangent_error_upper:decimalBounds(M)[1],azimuth_error_upper:decimalBounds(N)[1],horizontal_radius_upper:decimalBounds(wide)[1]};
}
module.exports={flatJacobian,R,exact,num,greater,decimalBounds};
