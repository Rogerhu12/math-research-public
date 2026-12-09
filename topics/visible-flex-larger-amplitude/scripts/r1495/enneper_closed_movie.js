'use strict';
// Complete two-chart movie. Exact construction uses a=7/10,Z=47/50,
// dr=3/50,c=6/25,R=71/50 and mathematical pi; Number evaluates it numerically.
const J=require('./enneper_jets'),S=require('./enneper_star_half');
const {con,add,sub,sc,mul,pow,cos,sin}=J;
function state(t,side){if(!(t>=0&&t<=1)||!['north','south'].includes(side))throw Error('material side or time');return {sigma:(side==='north'?3:5)*Math.PI*t/8,sign:side==='north'?1:-1};}
function rotate(v,sigma,sign){const c=Math.cos(sigma),s=Math.sin(sigma);return [sub(sc(v[0],c),sc(v[1],s)),add(sc(v[0],s),sc(v[1],c)),sc(v[2],sign)];}
function capJets(u,v,t,side){const {sigma,sign}=state(t,side),c=Math.cos(sigma),s=Math.sin(sigma),a=sub(sc(u,c),sc(v,s)),b=add(sc(u,s),sc(v,c));
 return rotate([add(sub(a,sc(pow(a,3),1/3)),mul(a,pow(b,2))),add(sub(sc(b,-1),mul(pow(a,2),b)),sc(pow(b,3),1/3)),add(con(47/50),sub(pow(a,2),pow(b,2)))],sigma,sign);}
function disk(u,v,t=0,side='north'){if(u*u+v*v>49/100+1e-14)throw Error('outside hard disk');return capJets([u,1,0,0,0,0],[v,0,1,0,0,0],t,side);}
function shoulder(x,q,t=0,side='north',coeff=[]){if(!(x>=0&&x<=1))throw Error('outside shoulder');const {sigma,sign}=state(t,side);return rotate(S.world(S.prep(x,q+sigma),{},coeff),sigma,sign);}
function capInSeamChart(x,q,t=0,side='north'){const r=[7/10+3*x/50,3/50,0,0,0,0],angle=[q,0,1,0,0,0];return capJets(mul(r,cos(angle)),mul(r,sin(angle)),t,side);}
module.exports={disk,shoulder,capInSeamChart};
