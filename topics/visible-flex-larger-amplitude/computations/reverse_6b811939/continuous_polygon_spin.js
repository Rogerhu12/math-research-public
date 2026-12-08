'use strict';
// Continuous shifts of one literal, half-turn-periodic, affine interpolant of
// l_angular,m_in. All intersection and winding signs use exact IEEE dyadics.
function polygonSpin(rows) {
 const P=rows.length/2, X=rows.slice(0,P).map(r=>-r[1]),Y=rows.slice(0,P).map(r=>r[2]);
 const dv=new DataView(new ArrayBuffer(8));
 function split(v) {dv.setFloat64(0,v,false);const b=dv.getBigUint64(0,false),e=Number((b>>52n)&2047n);
  if(e===2047)throw Error('nonfinite');let n=(b&((1n<<52n)-1n))+(e?1n<<52n:0n);
  return [b>>63n?-n:n,e?e-1075:-1074];}
 const ax=X.map(split),ay=Y.map(split), e=Math.min(...ax.concat(ay).filter(v=>v[0]).map(v=>v[1]));
 const cv=v=>v[0]?v[0]<<BigInt(v[1]-e):0n,x=ax.map(cv),y=ay.map(cv);
 const cross=(a,b,c,d)=>a*d-b*c;
 const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const gcd=(x,y)=>{while(y){let r=x%y;x=y;y=r;}return x<0n?-x:x;};
 function rat(a,b){if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];}
 const stops=[[0n,1n],[BigInt(P),2n]];
 for(let i=0;i<P;i++){const a=(i+P-1)%P,b=(i+1)%P,rx=x[i]-x[a],ry=y[i]-y[a],sx=x[b]-x[i],sy=y[b]-y[i];
  if((!sx&&!sy)||(!cross(rx,ry,sx,sy)&&rx*sx+ry*sy<=0n))throw Error("collapsed or reversing edge");}
 let pairs=0;
 for(let i=0;i<P;i++){const a=(i+1)%P;
  for(let j=i+2;j<P;j++){const b=(j+1)%P;if(b===i)continue;
   if(Math.max(X[i],X[a])<Math.min(X[j],X[b])||Math.max(X[j],X[b])<Math.min(X[i],X[a])||
      Math.max(Y[i],Y[a])<Math.min(Y[j],Y[b])||Math.max(Y[j],Y[b])<Math.min(Y[i],Y[a]))continue;
   const vx=x[j]-x[i],vy=y[j]-y[i],rx=x[a]-x[i],ry=y[a]-y[i],sx=x[b]-x[j],sy=y[b]-y[j];
   let d=cross(rx,ry,sx,sy),aa=cross(vx,vy,sx,sy),bb=cross(vx,vy,rx,ry);
   if(!d){if(!bb)throw Error('nonadjacent collinear bounding boxes');continue;}
   if(d<0n){d=-d;aa=-aa;bb=-bb;}if(aa<0n||bb<0n||aa>d||bb>d)continue;
   let h=BigInt(j-i)*d+bb-aa;if(2n*h>BigInt(P)*d)h=BigInt(P)*d-h;
   if(h<=0n)throw Error('degenerate');stops.push(rat(h,d));pairs++;
  }
 }
 function winding(H){const [n,d]=H,k=Number(n/d),u=n%d,v=d-u;
  let wx=0,prev,first;
  function edge(pt){if(!prev){first=pt;prev=pt;return;}const [a,b]=prev,[c,f]=pt,s=cross(a,b,c,f);
   if(!s && a*c+b*f<=0n)throw Error('zero curve at representative shift');
   if(b<=0n&&f>0n&&s>0n)wx++;if(f<=0n&&b>0n&&s<0n)wx--;prev=pt;}
  for(let i=0;i<P;i++){const j=(i+k)%P,b=(j+1)%P,a=(i+1)%P;
   edge([v*x[j]+u*x[b]-d*x[i],v*y[j]+u*y[b]-d*y[i]]);
   if(u)edge([d*x[b]-u*x[i]-v*x[a],d*y[b]-u*y[i]-v*y[a]]);}
  edge(first);return 2*wx;
 }
 stops.sort(cmp);const S=stops.filter((v,i)=>!i||cmp(v,stops[i-1])!==0);
 const rad=v=>(Number(v[0])/Number(v[1]))*Math.PI/P;
 const chambers=[];
 for(let i=0;i<S.length-1;i++){const [a,b]=S[i],[c,d]=S[i+1];
  chambers.push({from:rad(S[i]),to:rad(S[i+1]),wind:winding(rat(a*d+b*c,2n*b*d))});}
 let final=null;try{final=winding([BigInt(P),2n]);}catch(err){if(!String(err).includes('zero curve'))throw err;}
 return {nodes:P,pairs,chambers,lastShiftWind:final};
}
module.exports={polygonSpin};
