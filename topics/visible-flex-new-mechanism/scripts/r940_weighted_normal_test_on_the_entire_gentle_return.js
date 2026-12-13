"use strict";
const R=.272,r=.270,A=.83;
function lo(a,b,c,d){return Math.min(a*c,a*d,b*c,b*d)}
function hi(a,b,c,d){return Math.max(a*c,a*d,b*c,b*d)}
function root(y){
 let x=Math.sqrt(Math.max(0,y));
 if(!(x>=0&&Math.abs(x*x-Math.max(0,y))<1e-13))throw Error();
 return x
}
function profiles(s,t,n){
 let out=[],p0=.354,tail=Math.max(0,t-p0);
 for(let i=0;i<n;i++){
   let a=2.172*i/n,b=2.172*(i+1)/n,x=1+a*a,y=1+b*b;
   let k=root(.3111+a*a),l=root(.3111+b*b);
   let m=1-y*t*t/12,M=1-x*s*s/12+x*x*s**4/360;
   let c=x/12-x*x*t*t/360,C=y/12;
   let Q=k*m,q=l*M,ph=.83*C,pl=.83*c;
   let H=Q,h=q,B=.83*Q/2,F=.83*q/2,V=1-l*l*t*t/2;
   if(t>p0){
     c=Math.max(.082,c-191*tail**4/(12*t**3));ph=.48;pl=0;
     Q=Math.max(.38,Q-191*tail**4/(12*t*t));q=l;
     H=0;h=2.4;
     B=-3.18;F=1.51;V=1-6.68*t*t/2;
   }
   out.push({c,C,pl,ph,Q,q,H,h,B,F,V})
 }
 for(let i=0;i<8;i++){
 let x=.5577+.34*i/8,y=x+.34/8;
 out.push({c:.082,C:Math.max(1.09,.83**2+y*y)/12,pl:0,ph:.88,Q:Math.max(.51,x*(1-.13*t*t)-.646*t*t),q:y+.646*t*t,H:-1.23,h:Math.max(.636,y)+.04*t*t,B:0,F:3.45,V:1-2.60*t*t/2})
 }
 return out
}
function calc(ns=130,nw=200,n=32){
 let worst=[0],board=[],value=0;
 for(let i=0;i<ns;i++){
   let s=.65*i/ns,t=.65*(i+1)/ns,P=profiles(s,t,n);
   for(let side of [-1,1,0])for(let j=0;j<(side==0?1:nw);j++){
     let D=side>0?.012:side<0?.028:0,w=side==0?0:5*j/nw,W=side==0?0:5*(j+1)/nw;
     if(s*w>2*R+1e-10)continue;
     let f=root(1-(t*W/(2*R))**2)-1e-6,g=root(1-(s*w/(2*R))**2)+1e-6;
     f=Math.max(f,0);
     let lm=w*w/(2*R),um=W*W/(2*R);
     let v=D+s*w*f,V=D+t*W*g,vl=side>0?v:side<0?-V:-.028,vh=side>0?V:side<0?-v:.012;
     let y2=w*w+(D/t)**2+2*D/t*w*f;
     let se=side*s*w*f/R,SE=side*t*W*g/R;
     let sn=Math.min(se,SE),SN=Math.max(se,SE);
     let a1=D/R*w*f/t, a2=s>0?D/R*W*g/s:D>0?Infinity:0;
     let excess=-100,base=-100;
     for(let {c,pl,ph,q} of P){let a=-c-lo(vl,vh,pl,ph);excess=Math.max(excess,a+q*um);base=Math.max(base,a+q*lm);}
     for(let {C,pl,ph,Q,q,H,h,B,F,V:N} of P){
       let d=1-t*t*C+y2+lo(vl,vh,.83-t*t*ph,.83-s*s*pl)+s*s*lm*Q;
       let E=Math.max(excess-Q*um,base-Q*lm)+C+hi(vl,vh,pl,ph);
       let Zlo=.5*(H+lo(1-t*t*um/R,1-s*s*lm/R,Q,q)-hi(sn,SN,.83-t*t*ph,.83-s*s*pl))+lo(vl,vh,B,F)-2*um-a2;
       let Zhi=.5*(h+hi(1-t*t*um/R,1-s*s*lm/R,Q,q)-lo(sn,SN,.83-t*t*ph,.83-s*s*pl))+hi(vl,vh,B,F)-(1+N)*lm-a1;
       let amp=Math.max(0,Zlo-1e-6,-Zhi-1e-6);d-=1e-7;E+=1e-7;
       if(!(d>.56&&E>1e-8&&N>-.5))throw Error();
       if(s*s*d>.29161)continue;
       let cost=Math.min(E*s*s,.45*d),L=d+cost,m=Math.min(1,r*amp/L+s*s*L/(12*r*r)),rho=1/48+m*(1+m-m*m)/16+s*s*L/(360*r*r);
       let val=E*r*r/(L*L*rho);
       if(!(val<.895))throw Error();
       let jg=Math.floor(t*10);
       if(val>worst[0]||!board[jg]||val>board[jg][0]){
         let data=[val,t,side,W,C,Q,q,d,E,amp,m,Zlo,Zhi];
         if(val>worst[0])worst=data;
         if(!board[jg]||val>board[jg][0])board[jg]=data
       }
     }
   }
 }
 return {worst,board}
}
function seam(){
 let worst=0;
 for(let i=0;i<130;i++){
  let s=i*.005,t=(i+1)*.005,amp=Math.max(0,.5577*(1-.96*t*t)-.654*t);
  let d=1-.48*t*t,L=d+.40*s*s,m=Math.min(1,r*amp/L+s*s*L/(12*r*r));
  let val=.40*r*r/(L*L*(1/48+m*(1+m-m*m)/16+s*s*L/(360*r*r)));
  worst=Math.max(worst,val);
 }
 return worst
}
console.log(calc().worst,seam())