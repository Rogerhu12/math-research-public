'use strict';

function temporalVariance(interval,A,B,R,M,lenLo,fLo,sigLo,n=512){
 const I=interval,{up,down,c,sub,add,scale,mul,um,ua,abs}=I,nc=3*M+2;
 if(!Number.isInteger(R)||!Number.isInteger(M)||A.length!==(R-1)*nc||A.length!==B.length||lenLo<=0||fLo<=0||sigLo<=0)throw Error('incompatible nodal positions');
 const tr=I.trig(n),loss=um(.5,um(um(M,M),um(up(Math.PI/n),up(Math.PI/n)))),kappa=up(1/down(1-loss));
 if(!(loss<1))throw Error('angular mesh too coarse');
 const bank=new Map();
 for(let i=-2;i<=R;i++){const co=[];
  for(let ax=0,j=0;ax<3;ax++)for(let k=ax===1?1:0;k<=M;k++,j++){
   if(Math.abs(i)>R-2||(i===0&&k%2===0)){co.push(I.zero);continue;}
   const z=sub(c(B[Math.abs(i)*nc+j]),c(A[Math.abs(i)*nc+j]));co.push(i<0&&k%2===0?[-z[1],-z[0]]:z);
  }bank.set(i,co);
 }
 const highs=[];let largest=0;
 for(let i=-1;i<=R;i++){let du=0,dq=0;
  for(let j=0;j<n;j++){
   const v=[I.zero,I.zero,I.zero],w=v.slice();
   for(let ax=0,z=0;ax<3;ax++)for(let k=ax===1?1:0;k<=M;k++,z++){
    const [cos,sin]=tr[k*j%n],a=bank.get(i)[z],prev=bank.get(i-1)[z];v[ax]=add(v[ax],mul(sub(a,prev),ax===1?sin:cos));w[ax]=add(w[ax],scale(ax===1?k:-k,mul(a,ax===1?cos:sin)));
   }
   dq=Math.max(dq,I.norm(v.map(abs)));du=Math.max(du,I.norm(w.map(abs)));
  }
  highs.push({i,dq:um(up(R/lenLo),um(kappa,dq)),du:um(kappa,du)});
 }
 for(let j=0;j<R;j++){
  const dr=Math.max(...highs.filter(z=>j<=z.i&&z.i<=j+2).map(z=>z.dq));
  const da=Math.max(...highs.filter(z=>j-1<=z.i&&z.i<=j+2).map(z=>z.du));
  largest=Math.max(largest,ua(um(dr,dr),um(up(1/down(fLo*fLo)),um(da,da))));
 }
 return {angular:n,R,M,lenLo,fLo,sigLo,largest,extra:um(.25,um(up(1/down(sigLo*sigLo)),largest)),highs};
}
module.exports={temporalVariance};
