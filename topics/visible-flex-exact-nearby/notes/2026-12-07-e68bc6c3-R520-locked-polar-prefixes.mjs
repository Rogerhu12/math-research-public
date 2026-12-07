// Same directed prefix calculation as R508, collected in one pass rather than recomputed for each stop.
export function lockedPolarConstantPrefixes(model,oracle,root,side,stops){
 const requested=new Set(stops.map(String)),prefix={};
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,prod=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b),max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a;
 const {rows,L,bmin,tiny,zeroTraceReserve:alpha}=model;let t=0n,ca=0n,cd=0n,dmin=U,cmin=null,qmax=0n;
 for(const e of rows){const end=t+e.h;
 const z=side?[root[0]+t,root[1]+end]:[root[0]-end,root[1]-t];
 function positive(z,depth=0){const k=oracle.k(z)[0];if(k>0n)return k;if(depth>30)throw Error('no positive subcell');const m=(z[0]+z[1])/2n,a=positive([z[0],m],depth+1),b=positive([m,z[1]],depth+1);return a<b?a:b;}
 let ck;if(end<U/20000n){const v=oracle.rootSlope(side?[root[0],root[1]+end]:[root[0]-end,root[1]]);ck=side?v[0]:-v[1];}
 else ck=(e.k[0]>0n?e.k[0]:positive(z))*U/end;
 if(t<U/20000n){const r=side?[root[0],root[1]+end]:[root[0]-end,root[1]],kp=oracle.rootSlope(r);
 const ktip=side?kp[0]:-kp[1];if(ktip<=0n)throw Error('root slope sign');
 const u=side?ceil(U*391n,1000n):ceil(U*86n,1000n), hb=side?U*63n/1000n:U*220n/1000n, // the whole first layered A/C bound is below this number in absolute value (receipt).
 wr=div(prod(5n*U,e.k[1]+U/1000000n),bmin[0]);const rate=prod(u,hb)+u+wr+U/1000000n;
 ca=max(ca,prod(e.a[1],rate));cd=max(cd,prod(e.d[1],rate));cmin=cmin===null?ck:ck<cmin?ck:cmin;}
 else {cmin=ck<cmin?ck:cmin;ca=max(ca,div(max(abs(e.a[0]-U),abs(e.a[1]-U)),t));cd=max(cd,div(max(abs(e.d[0]-U),abs(e.d[1]-U)),t));}
 dmin=e.d[0]<dmin?e.d[0]:dmin;qmax=max(qmax,div(2n*prod(e.k[1],e.a[1]),bmin[0])+tiny[1]);t=end;if(requested.has(String(t)))prefix[t]={alpha,ca,cd,dmin,cmin,qmax,L:t};}
 if(cmin<=0n||dmin<=0n||t!==model.L)throw Error('unpaid continuous positive margin');
 for(const stop of requested)if(!prefix[stop])throw Error('stop must be a radial mesh boundary');
 return prefix;
}