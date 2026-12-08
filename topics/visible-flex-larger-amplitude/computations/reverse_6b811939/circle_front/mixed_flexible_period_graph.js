'use strict';
// Complete mixed-curvature graphs; x,y are material coordinates, L is fixed through all a.
function point(a,x,y,L=220) {
  if (!(a>0)) throw Error('a must be positive');
  const i=1/a,c=Math.cos(x),d=Math.cos(y),f=Math.sin(x),g=Math.sin(y);
  const k=L+2*c*d,t=[a*f,i*g],theta=a*c+i*d;
  const W=k-t[0]*t[0]-t[1]*t[1],base=L-a*a-i*i;
  if (!(W>0 && base>0 && k>0)) throw Error('requested chart or the asinh primitive is singular');
  const w=Math.sqrt(W);
  function primitive(v) {return v*Math.hypot(Math.sqrt(base),v)+base*Math.asinh(v/Math.sqrt(base));}
  const F=[(L-a*a)*x+2*f*d+a*a*f*c,
           (L-i*i)*y+2*g*c+i*i*g*d,
           primitive(theta)-primitive(a+i)];
  const X=[],J=[],N=[2*w*t[0]/k,2*w*t[1]/k,1-2*(t[0]**2+t[1]**2)/k],
    tk=[a*c,i*d],dk=[-2*f*d,-2*c*g],dw=t.map(v=>-theta*v/w);
  for(let j=0;j<2;j++){
    X[j]=[k*(j===0)-2*t[0]*t[j],k*(j===1)-2*t[1]*t[j],-2*w*t[j]]; J[j]=[];
    for(let l=0;l<2;l++){
      J[j][l]=[0,1].map(p=>dk[l]*(p===j)-2*tk[l]*((p===l)*t[j]+(j===l)*t[p]));
      J[j][l].push(-2*(dw[l]*t[j]+w*tk[l]*(j===l)));
    }
  }
  const dot=(v,u)=>v.reduce((z,e,j)=>z+e*u[j],0);
  const S=X.map((_,j)=>X.map((__,l)=>-dot(J[j][l],N)/(k*k)));
  const K=4*(L*c*d+c*c+d*d)/k**4;
  const H=(S[0][0]+S[1][1])/2,disp=Math.hypot((S[0][0]-S[1][1])/2,S[0][1]);
  return {F,X,J,N,S,K,k,W,Nz:N[2],principal:[H-disp,H+disp],
    gram:Math.max(...X.flatMap((u,j)=>X.map((v,l)=>Math.abs(dot(u,v)/(k*k)-(j===l))))),
    gauss:Math.abs(S[0][0]*S[1][1]-S[0][1]*S[1][0]-K)};
}
function certificate(A=10,L=220,width=.6){
  if(!(A>=1&&L>3+A*A&&L>2*(A*A+A**-2)&&A/Math.sqrt(L-3)>=1/Math.sqrt(L-3-A*A)))
    throw Error('outside the sufficient simultaneous bounds');
  const curvature=2/(L-2)*(A/Math.sqrt(L-3)+(3*A+1)/((L-2)*Math.sqrt(L-3-A*A)));
  const diameter=(L+2)*Math.hypot(2*Math.PI,2*width);
  const gap=Math.PI*(A*A-A**-2);
  return {curvature,diameter,CD:curvature*diameter,reachAtLeast:1/curvature,gap,ratio:gap/diameter};
}
function scan(n=64,A=10,L=220,width=.6){
  if(!(Number.isInteger(n)&&n>=2)) throw Error('n must be an integer >= 2');
  let C=0,G=0,E=0,Klo=Infinity,Khi=-Infinity,minNz=Infinity,jetFD=0;
  const eps=.00002;
  for(let m=0;m<=8;m++){
    const a=A**(-1+m/4);
    for(let j=0;j<=n;j++)for(let l=0;l<=n;l++){
      const x=2*Math.PI*j/n-Math.PI, y=2*width*l/n-width, p=point(a,x,y,L);
      G=Math.max(G,p.gram);E=Math.max(E,p.gauss);C=Math.max(C,...p.principal.map(Math.abs));
      Klo=Math.min(Klo,p.K);Khi=Math.max(Khi,p.K);minNz=Math.min(minNz,p.Nz);
      if(j%8===0&&l%8===0){
        for(let f=0;f<2;f++){
          const h=point(a,x+(f===0)*eps,y+(f===1)*eps,L),z=point(a,x-(f===0)*eps,y-(f===1)*eps,L);
          for(let k=0;k<3;k++)jetFD=Math.max(jetFD,Math.abs((h.F[k]-z.F[k])/(2*eps)-p.X[f][k])/p.k);
        }
      }
    }
  }
  return {n,A,L,width,C,G,E,Klo,Khi,minNz,relativeFirstJetFD:jetFD,certificate:certificate(A,L,width)};
}
module.exports={point,certificate,scan};
if(require.main===module)console.log(JSON.stringify(scan(...process.argv.slice(2).map(Number))));