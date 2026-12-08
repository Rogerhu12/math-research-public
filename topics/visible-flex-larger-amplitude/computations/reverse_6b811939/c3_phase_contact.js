'use strict';
// Pair two measured first forms at a common material latitude. The optimizer
// differentiates the active simple generalized eigenvalue at fixed materials.
const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
function setup(M,o){const Q=M.rows[0].e.length,d=M.model.d,n=M.model.n,angles=Array.from({length:Q},(_,i)=>M.model.angular(2*Math.PI*i/Q)),L=M.rows.at(-1).s;
 const selected=Array.from({length:o.phaseRings||32},(_,j)=>M.rows.reduce((x,v)=>Math.abs(v.s-(j+.5)*L/(o.phaseRings||32))<Math.abs(x.s-(j+.5)*L/(o.phaseRings||32))?v:x));
 function evaluate(z,jac=false){let max=0,at,ss=0;const terms=[];
 for(const r of selected){const p=r.e.map((t,j)=>{const U=t.base[0].slice(),V=t.base[1].slice(),a=angles[j];for(const [st,f,df] of r.rad)for(let k=0;k<d-2;k++){const w=z[st+k],v=a[k];for(let i=0;i<3;i++){U[i]+=w*df*v[i];V[i]+=w*f*v[3+i];}}
 const u=U.map((v,k)=>v-t.ds*V[k]),v=V.map(x=>x*t.dq),E=dot(u,u),F=dot(u,v),G=dot(v,v);return {u,v,j,t,E,F,G,D:E*G-F*F};});
 let best=1,lo,hi;for(let i=0;i<Q;i++)for(let j=0;j<i;j++){const a=p[i],b=p[j],T=a.E*b.G+a.G*b.E-2*a.F*b.F,root=Math.sqrt(Math.max(0,T*T-4*a.D*b.D)),rev=a.D>b.D,lambda=(T+root)/(2*(rev?b.D:a.D));if(lambda>best){best=lambda;lo=rev?b:a;hi=rev?a:b;}}
 const err=(best-1)/(best+1),val=Math.max(0,err-(o.phaseGoal||.025)),grad=jac?new Float64Array(n):null;ss+=val*val/selected.length;if(err>max){max=err;at=[r.s,lo?.j,hi?.j,Q];}
 if(jac&&val>0){const e=hi.E-best*lo.E,f=hi.F-best*lo.F,g=hi.G-best*lo.G;
 let [x,y]=Math.abs(e)>Math.abs(g)?[f,-e]:[g,-f];const l=Math.hypot(x,y);if(l<1e-16){x=1;y=0;}else{x/=l;y/=l;}
 const base=lo.E*x*x+2*lo.F*x*y+lo.G*y*y,coeff=4/((1+best)**2*base);
 for(const [a,w] of [[hi,1],[lo,-best]]){const u=a.u.map((v,k)=>x*v+y*a.v[k]),c=y*a.t.dq-x*a.t.ds;
 for(const [st,f,df] of r.rad)for(let j=0;j<d-2;j++){const b=angles[a.j][j];let v=0;for(let k=0;k<3;k++)v+=u[k]*(x*df*b[k]+c*f*b[k+3]);grad[st+j]+=coeff*w*v;}}}
 terms.push({value:val,scale:1/Math.sqrt(selected.length),a:grad});}
 return {terms,max,at,sq:ss};
 }return {evaluate};
}module.exports={setup};