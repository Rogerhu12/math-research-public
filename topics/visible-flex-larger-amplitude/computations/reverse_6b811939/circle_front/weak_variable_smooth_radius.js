'use strict';
function rise(t){if(t<=0)return[0,0,0];if(t>=1)return[1,0,0];const a=1/t,b=1/(1-t),z=-a+b;if(Math.abs(z)>746)return[z<0?0:1,0,0];const g=Math.exp(-Math.abs(z)),x=z<0?g/(1+g):1/(1+g),v=a*a+b*b,w=-2*a**3+2*b**3,d=g/(1+g)**2;return[x,d*v,d*(w+(1-2*x)*v*v)];}
function mul(a,b){return[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];}
function blend(a,b,v){const d=mul(b.map((x,i)=>x-a[i]),v);return a.map((x,i)=>x+d[i]);}
function step(x,d,w){const a=rise((x-d)/w);return[a[0],a[1]/w,a[2]/(w*w)];}
function smoothCubic(x,eps=.12){const a=Math.abs(x),sign=x<0?-1:1,n=[2/3-a*a,-2*a,-2],p=[.5*a**3,1.5*a*a,3*a],b=n.map((v,i)=>v+p[i]),l=2-a,c=[l**3/6,-l*l/2,l];let u;if(a>=2)u=[0,0,0];else if(a<eps)u=blend(n,b,step(a,0,eps));else if(a<1-eps)u=b;else if(a<1+eps)u=blend(b,c,step(a,1-eps,2*eps));else if(a<2-eps)u=c;else u=blend(c,[0,0,0],step(a,2-eps,eps));return[u[0],sign*u[1],u[2]];}
function radial(z,width=.025){const {o,lo,hi}=z,base=z.g,omega=.88*o.nlow,k=Math.sqrt(o.Kp),capProper=2*(o.y-o.y**3/3)/k;
 return{at(s){const g=base.at(s),t=s-lo,v=hi-s;if(t>=width&&v>=width)return g;const A=[g.r,g.p,-g.r*g.K];let B,d,dir;
 if(t<width){const angle=o.v*s,p=omega*Math.sin(angle);B=[o.radius+omega*(1-Math.cos(angle))/o.v,p,omega*o.v*Math.cos(angle)];d=t;dir=1;}
 else{const sp=capProper+v,y=2*Math.sin(Math.asin(3*k*sp/4)/3),j=1-y*y,r=2*y*j/k;B=[r,-(1-3*y*y)/j,-o.Kp*r/j**4];d=v;dir=-1;}
 const h=step(d,width/4,.75*width);h[1]*=dir;const R=blend(B,A,h);return{r:R[0],p:R[1],K:-R[2]/R[0],h:1,dhLog:0};}};}
module.exports={rise,smoothCubic,radial};