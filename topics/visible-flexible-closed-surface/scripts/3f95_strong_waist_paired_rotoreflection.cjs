'use strict';
const turn=2*Math.PI;
function key(j,x,u){
 const modulus=10000000000;
 const angle=((Math.round(u/turn*modulus)%modulus)+modulus)%modulus;
 return [j,Math.round(x*modulus),angle].join('/');
}
function symmetryGrid(g){
 const indices=new Map();
 for(let i=0;i<g.pos.length;i++){
  const p=g.pos[i],k=key(...p);
  if(!indices.has(k))indices.set(k,i);
 }
 const orbit=g.pos.map(([j,x,u])=>Array.from({length:4},(_,l)=>{
  const jj=l%2?5-j:j,xx=l%2?1-x:x,uu=u-l*Math.PI/2;
  const index=indices.get(key(jj,xx,uu));
  if(index===undefined)throw Error('grid lacks rotated or reflected sample');
  const stored=g.pos[index],du=(stored[2]-uu)/turn;
  if(Math.abs(stored[1]-xx)>2e-14||Math.abs(du-Math.round(du))>2e-14)throw Error('sample key collision');
  return index;
 }));
 const y=g.y.map(rows=>{
  const buf=new Float64Array(rows.length*18);
  return orbit.map((idx,i)=>{
   const out=buf.subarray(18*i,18*i+18);
   for(let l=0;l<4;l++){
    const a=rows[idx[l]];
    for(let d=0;d<6;d++){
     const k=d*3,f=l%2&&(d===1||d===4)?-.25:.25;
     const x=a[k],y=a[k+1],z=a[k+2];
     if(l===0){out[k]+=f*x;out[k+1]+=f*y;out[k+2]+=f*z;}
     if(l===1){out[k]-=f*y;out[k+1]+=f*x;out[k+2]-=f*z;}
     if(l===2){out[k]-=f*x;out[k+1]-=f*y;out[k+2]+=f*z;}
     if(l===3){out[k]+=f*y;out[k+1]-=f*x;out[k+2]-=f*z;}
    }
   }
   return out;
  });
 });
 return {...g,y};
}
// Project the complete true world coefficient field. The axisymmetric return and
// moving Cauchy inputs must separately receive the same position projection.
function controls(c,nr,mu,nt){
 const n=(2*nr+1)*(2*mu+1);
 if(c.length!==3*nt*n)throw Error('coefficient dimensions');
 const out=new Float64Array(c.length);
 for(let h=0;h<nt;h++)for(let r=0;r<=2*nr;r++)for(let a=0;a<=2*mu;a++)for(let l=0;l<4;l++){
  const m=Math.ceil(a/2),angle=(m*l)%4,cos=[1,0,-1,0][angle],sin=[0,1,0,-1][angle];
  const k=3*(h*n+r*(2*mu+1)+a),x=c[k],y=c[k+1],z=c[k+2];
  const world=[[x,y,z],[-y,x,-z],[-x,-y,z],[y,-x,-z]][l];
  const sign=l%2&&r>0&&r%2===0?-1:1;
  const ac=m?2*m-1:0,as=2*m;
  const pieces=a===0?[[0,1]]:a%2?[[ac,cos],[as,sin]]:[[ac,-sin],[as,cos]];
  for(const [mode,f] of pieces)for(let j=0;j<3;j++)out[3*(h*n+r*(2*mu+1)+mode)+j]+=.25*sign*f*world[j];
 }
 return out;
}
function projectedMaterial(z0Lower,z0Upper,z1Lower,z1Upper,DupperNanounits){
 const Q=1n<<112n,billion=1000000000n;
 if(z0Lower>z0Upper||z1Lower>z1Upper||z0Upper>=0n||z1Lower<=0n||DupperNanounits<=0n)throw Error('endpoint intervals or diameter');
 const material=z1Lower+z0Lower;
 if(material<=0n)throw Error('support transfer did not produce positive separation');
 return {numerator:String(material),denominator:String(Q),materialAtto:String(material*10n**18n/Q),
  ratioAtto:String(material*10n**18n*billion/(Q*DupperNanounits)),
  exceedsFivePercent:20n*material*billion>Q*DupperNanounits};
}
module.exports={symmetryGrid,controls,projectedMaterial};
