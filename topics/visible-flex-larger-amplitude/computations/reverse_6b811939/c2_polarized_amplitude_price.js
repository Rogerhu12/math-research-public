'use strict';
const V=require('./c2_polarized_continuation'),R=require('./c2_polarized_radius'),Q=require('./c2_polarized_quadratic_rotation'),M=require('./c2_polarized_rotation_price');
const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],labels=['X','U','W','A','M','N'];
function derive(a,t,i){let x=t[i],s=Math.min(a.length-5,Math.max(0,i-2)),d=0,e=0;for(let k=s;k<s+5;k++){let v=1,w=0,z=0;for(let j=s;j<s+5;j++)if(k!==j){let h=t[k]-t[j],a=(x-t[j])/h;z=z*a+2*w/h;w=w*a+v/h;v*=a;}d+=w*(a[k]-a[i]);e+=z*(a[k]-a[i]);}return [d,e];}
function solve(w,n){const sol=Q.solve(w,n),{g,z,N}=sol,S=g.map(y=>y.s),P=Array(N).fill(0),Z=Array(N).fill(0),der=Array(N).fill(0);
 for(let i=1;i<N-1;i++){let y=g[i];P[i]=(9*y.B*y.B+4*y.f*y.f)/(4*y.r);}
 for(let i=1;i<N-1;i++){let y=g[i],p=y.dir*y.p/y.w;der[i]=y.T*y.T*(4*(1+p*p)+1)/4-p*derive(P,z,i)[0];}
 der[0]=der[1];der[N-1]=der[N-2];for(let i=1;i<N;i++)Z[i]=Z[i-1]+(z[i]-z[i-1])*(der[i]+der[i-1])/2;
 sol.mean=[P,Z].map((x,h)=>x.map((v,i)=>[v,...derive(x,S,i)]));return sol;
}
function field(data,i,q){const P=data.sol[0][i],Q=data.sol[1][i],Z=data.sol[2][i],rr=data.mean[0][i],zz=data.mean[1][i],c=Math.cos(4*q),s=Math.sin(4*q);
 const y=k=>[rr[k]-P[k]*c,-Q[k]*s,zz[k]-Z[k]*c],p=k=>[(4*P[k]+Q[k])*s,rr[k]-(P[k]+4*Q[k])*c,4*Z[k]*s];
 return [y(0),y(1),p(0),y(2),p(1),[-rr[0]+(17*P[0]+8*Q[0])*c,(17*Q[0]+8*P[0])*s,16*Z[0]*c]];
}
function price(w,n,nq=16,sol=null){const a=sol||solve(w,n);let ans=0,wabs=0,parts=[0,0,0,0],mean=0;
 for(let i=1;i<a.N-1;i++){const z=a.g[i],p=z.dir*z.p/z.w,psip=z.dir*z.T,v=-z.K/(z.r*z.w**3),psi=z.B,d=(a.z[i+1]-a.z[i-1])/2,md={...z,zbias:z.dir>0?0:a.m.w.H};let rhs=[0,0,0],rhs0=[0,0,0];
 for(let j=0;j<nq;j++){const q=pi*j/nq,c=Math.cos(2*q),s=Math.sin(2*q),g=R.geom(md,1,q,1),h=R.geom(md,0,q,1),az=g.U.map((t,k)=>(t-h.U[k])/z.w),aq=g.W.map((t,k)=>t-h.W[k]),y=field(a,i,q),yz=y[1].map(t=>t/z.w),yp=y[2],d0=a.mean[0][i],d1=a.mean[1][i];
 for(let [b,zv,pv] of [[rhs,yz,yp],[rhs0,[d0[1]/z.w,0,d1[1]/z.w],[0,d0[0],0]]]){b[0]-=2/nq*c*dot(aq,pv)/z.r;b[1]-=2/nq*c*dot(az,zv);b[2]-=2/nq*s*(dot(az,pv)+dot(aq,zv));}}
 function work(a){return d*(2*v*psi*a[0]+2*psi*a[1]/z.r+(p*psi/(z.r*z.r)-psip/z.r)*a[2]);}
 let wq=work(rhs);ans+=wq;mean+=work(rhs0);wabs+=Math.abs(wq);parts[Math.min(3,Math.floor(i/n))]+=wq;
 }return {n,nq,price:ans,motherMean:mean,mode4:ans-mean,abs:wabs,parts,shift:a.mean[1].at(-1)[0]};
}
function audit(w,n,sc,nq=24,nt=16){const a=solve(w,n),b=w.b*sc;let G=0,C=0,norm=0,at,cAt;
 for(let i=1;i<a.N-1;i++){const z=a.g[i],m={...z,zbias:z.dir>0?0:a.m.w.H};for(let j=0;j<nq;j++){const q=pi*j/nq,ref=R.geom(m,b,q,1),E=dot(ref.U,ref.U),F=dot(ref.U,ref.W),H=dot(ref.W,ref.W),D=E*H-F*F,y=field(a,i,q);
 for(let k=1;k<nt;k++){const u=Math.cos(pi*k/nt),f=R.geom(m,b,q,u),t=b*b*(1-u*u),J=labels.map((v,h)=>f[v].map((z,i)=>z+t*y[h][i])),[,U,V,A,M,N]=J,e=dot(U,U),ff=dot(U,V),g=dot(V,V),aa=e-E,bb=ff-F,cc=g-H,mid=(H*aa+E*cc-2*F*bb)/(2*D),err=Math.abs(mid)+Math.sqrt(Math.max(0,mid*mid-(aa*cc-bb*bb)/D)),raw=cross(U,V),de=dot(raw,raw),no=raw.map(t=>t/Math.sqrt(de)),l=dot(A,no),v2=dot(M,no),nn=dot(N,no),hh=(e*nn+g*l-2*ff*v2)/(2*de),kk=(l*nn-v2*v2)/de,cv=Math.abs(hh)+Math.sqrt(Math.max(0,hh*hh-kk));if(!(de>0&&Number.isFinite(cv+err)))throw Error('invalid immersion');if(err>G){G=err;at=[z.s,q,u];}if(cv>C){C=cv;cAt=[z.s,q,u];}
 }}}
 return {n,sc,nq,nt,G,C,at,cAt};}
module.exports={field,price,solve,audit};