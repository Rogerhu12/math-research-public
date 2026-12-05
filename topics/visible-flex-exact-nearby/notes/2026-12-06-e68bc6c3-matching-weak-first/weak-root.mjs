export function rootProjected(rows,L,tab,M=16){
 const {add,sub,mul,div,rational:R,square,interval:I,fi}=L;
 function atHermite(c,x){return c.reduceRight((a,b)=>add(b,mul(x,a)),I(0));}
 function metric(c,x){const p=c.r.map(a=>R(a[0],L.unit)),z=atHermite(p,x),e=fi(c.err)[1];return [z[0]-e,z[1]+e];}
 let J=I(0),Wlo=L.S*100n,Whi=-Wlo,minA=L.S*100n;
 for(let i=0;i<rows.length-1;i++){
 const [y,q,qy]=rows[i],[Y,Q,Qy]=rows[i+1],l=fi(y),r=fi(Y),h=sub(r,l),c=L.shortjet(fi(q),fi(Q),fi(qy),fi(Qy),h),mt=L.metricLocal(tab,l,r),dy=div(h,M);
 for(let k=0;k<M;k++){const u=[R(k,M)[0],R(k+1,M)[1]],x=sub(mul(2,u),1),a=metric(mt.a,x),v=metric(mt.v,x),K=metric(mt.K,x),a2=square(a),w=add(square(v),mul(a2,K));
 if(w[0]<Wlo)Wlo=w[0];if(w[1]>Whi)Whi=w[1];if(a[0]<minA)minA=a[0];J=add(J,mul(dy,div(mul(sub(4,w),atHermite(c,u)),mul(2,a2))));}}
 const [a,v]=tab[0],b=div(v,a),J0=div(mul(b,fi(rows[0][1])),2);return {M,cells:rows.length-1,y1:rows.at(-1)[0],J:J.map(String),J0:J0.map(String),a0:a.map(String),b0:b.map(String),minimumA:String(minA),W:[String(Wlo),String(Whi)],S:String(L.S)};
}
