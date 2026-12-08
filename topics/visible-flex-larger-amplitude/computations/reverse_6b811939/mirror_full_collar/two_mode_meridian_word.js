'use strict';
const base={"alpha":[1.2251007759007797,-2.477752708644932,1.407113941709404,-0.010155838790423624],"length":[0.22179297973938703,0.5422414620360092,0.7027520242858909,0.03125634993238226],"w":[0.08,0.12,0.032,0.021]};
function parameters(x,seed=base){const out={alpha:seed.alpha.slice(),length:seed.length.slice(),w:seed.w.slice()};out.length[0]+=x[0]||0;out.length[2]+=x[1]||0;for(let i=0;i<4;i++){out.alpha[i]*=Math.exp((x[2+i]||0)*.35);out.length[i]*=Math.exp((x[6+i]||0)*.3);}return out;}
function profile(g){const cache=new Map();return t=>{if(cache.has(t))return cache.get(t);const v=g.disk(t,0),lam=v.lambda,p=v.pout,u=2*v.lambda_t/lam,K=v.K,n=Math.sqrt(-u*(2+t*u))/lam,l=K/n,sp=v.tau>=g.T?0:(l-n)/(2*t),out=[lam,p,u,K,(l+n)/2,sp];cache.set(t,out);return out;};}
module.exports={base,parameters};
