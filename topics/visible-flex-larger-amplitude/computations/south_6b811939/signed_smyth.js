'use strict';
function smythHit(k,mu,pR,N=340,keep=false){const rhs=(x,h,v)=>{if(x===0)return [0,k===2?-(1-mu*mu)/2:-.5,1];const e=Math.exp(h),J=mu*x**(k-2)/(e*e);return [v,-v/x-e*e*(1-J*J),e];},step=(x,s,h)=>{let a=rhs(x,s[0],s[1]),b=rhs(x+h/2,s[0]+h*a[0]/2,s[1]+h*a[1]/2),c=rhs(x+h/2,s[0]+h*b[0]/2,s[1]+h*b[1]/2),d=rhs(x+h,s[0]+h*c[0],s[1]+h*c[1]);return s.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);};const value=(x,s)=>{const e=Math.exp(s[0]),y=x*e,p=1+x*s[1],J=mu*x**(k-2)/(e*e);return {x,H:s[0],dH:s[1],s:s[2],y,p,J,E:y*y*(1-J*J)};};let x=0,s=[0,0,0],rows=keep?[value(x,s)]:[],found=false;for(let i=0;i<800*N;i++){const h=(1+x)/N,w=step(x,s,h),g=value(x+h,w);if(!Number.isFinite(g.E))throw Error('nonfinite Smyth trajectory');if(g.p<pR)found=true;if(g.J>1.001&&!found&&g.p>pR+.001)return null;
 if(found&&g.p>=pR){let a=0,b=h;for(let j=0;j<44;j++){let d=(a+b)/2,v=step(x,s,d);if(1+(x+d)*v[1]>pR)b=d;else a=d;}const q=value(x+(a+b)/2,step(x,s,(a+b)/2));if(keep)rows.push(q);return {...q,mu,rows};}x+=h;s=w;if(keep)rows.push(g);}return null;}
function signedSmyth(k,R,p,K,N=340){
 const target=R*R*K, value=t=>smythHit(k,Math.exp(t),p,N);
 let lo=-4,L=value(lo);
 for(let i=0;(!L||L.E>=target)&&i<100;i++){lo-=1;L=value(lo);}
 if(!L||L.E>=target)throw Error('failed to bracket the negative endpoint at this precision');
 let hi=lo+1,U=value(hi);
 for(let i=0;U&&U.E<target&&i<80;i++){hi+=1;U=value(hi);}
 if(U&&U.E<target)throw Error('failed to bracket the critical turn');
 for(let j=0;j<52;j++){const c=(lo+hi)/2,z=value(c);if(z&&z.E<target)lo=c;else hi=c;}
 const hit=smythHit(k,Math.exp((lo+hi)/2),p,N,true);
 if(!hit||Math.abs(hit.E-target)>2e-8*(1+Math.abs(target)))throw Error('return unresolved at this refinement');
 const c=hit.y/R;return [{...hit,c,A:c*hit.J,Cmax:c*(1+Math.max(...hit.rows.map(v=>v.J))),R,p,K}];
}
module.exports={smythHit,signedSmyth};
if(require.main===module){const args=process.argv.slice(2).map(Number),[k,P,p,K,N]=args.length?args:[4,1.1357441081785002,-.45842567013277175,-.9087666768710696,500];if(!(Number.isInteger(k)&&k>=4&&!(k%2)&&P>0&&p>-1&&p<0&&K<0&&P*P*K>(k-p)**2-(k+1)**2))throw Error('parameters outside signed-return theorem');console.log(JSON.stringify(signedSmyth(k,P,p,K,N||500).map(({rows,...z})=>({...z,s:z.s/z.c}))));}

