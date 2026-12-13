"use strict";
const {envelope,plane}=require("./r940_roll_a_rigid_transverse_corner_across_the_new_five_face_waist.js");
const H=2.12,C=2.012,A=2.0142,S=1.001,pi=3.141592653589793,defaultTarget=31.20;
const lo=Math.min,hi=Math.max,rt=Math.sqrt,abs=Math.abs;
function wide(l,h){
  const e=1e-13*(1+hi(abs(l),abs(h)));
  return [l-e,h+e];
}
const I=a=>wide(a,a),add=(x,y)=>wide(x[0]+y[0],x[1]+y[1]),sub=(x,y)=>wide(x[0]-y[1],x[1]-y[0]);
const sc=(x,a)=>a>=0?wide(a*x[0],a*x[1]):wide(a*x[1],a*x[0]);
function mul(x,y){
 const a=x[0]*y[0],b=x[0]*y[1],c=x[1]*y[0],d=x[1]*y[1];
 return wide(lo(a,b,c,d),hi(a,b,c,d));
}
function div(x,y){if(y[0]<=0)throw Error("denom");return mul(x,wide(1/y[1],1/y[0]))}
const ab=x=>hi(-x[0],x[1]),sq=x=>wide(hi(0,x[0],-x[1])**2,ab(x)**2),root=x=>wide(rt(x[0]),rt(x[1]));
const mn=(x,y)=>[lo(x[0],y[0]),lo(x[1],y[1])],mx=(x,y)=>[hi(x[0],y[0]),hi(x[1],y[1])];
const zero=[0,0],one=I(1);
function atan(z) {
  const a=abs(z),b=a>1?1/a:a;
  const x=b>.414?(b-1)/(b+1):b;
  let y=0;
  for(let i=18;i>=0;i--)y=1/(2*i+1)-x*x*y;
  y*=x;if(b>.414)y+=pi/4;if(a>1)y=pi/2-y;
  return z<0?-y:y;
}
function setup(t,T,side) {
  const belt=.12;
  const box=envelope(t,T,side);
  const {x,y,m,M,d,D,c,B,k,K}=box;
  let o=[k,K],u=wide(x.x+.005,x.X+.005);
  ({o,u}=plane(t,T,box,{o,u,wide,sub,add,mul,I}));
  const r=[m,M],b=[c,B],w=[d,D],det=sub(one,mul(o,r));
  function axial(a){
    return {h:wide(a.h,a.g),z:[a.z,a.Z],a:wide(a.a,a.b),f:[a.x,a.X],
     slope:div(wide(a.x-A,a.X-A),wide(H-a.Z,H-a.z))};
  }
  const xx=axial(x),yy=axial(y),qO=root(add(one,sq(o))),qD=root(add(one,sq(r)));
  if(!(o[0]>.035&&o[1]<.64&&det[0]>.58&&m>.47&&M<.54&&ab(w)<.32&&x.X<5.15&&y.X<5.15&&xx.slope[1]<50&&yy.slope[1]<50))throw Error("range");
  function curve(a,j,z) {
    if(!j)return [a.a,zero,1];
    if(j===2)return [add(I(A),mul(sub(I(H),z),a.slope)),sc(a.slope,-1),1];
    const v=mx(zero,sub(z,a.h)),f=root(sub(I(C*C),sq(v)));
    if(!(f[0]>.4))throw Error("arc");
    return [add(a.a,sub(I(C),f)),div(v,f),1-S/C];
  }
  const n=I(.29),l0=wide(y.a+.29*.75,y.b+.29*.75),qL=root(add(one,sq(n)));
  const detL=sub(one,mul(o,n)),gap=sub(r,n),power=I(.22);
  const axes=[one,qO,qD,qL,one],dets=[[null,o,one,one,one],[null,null,det,detL,one],[null,null,null,gap,r],[null,null,null,null,n]];
  const lists=Array.from({length:8},(_,i)=>[0,...[1,2,3].filter(j=>i&(1<<(j-1))),4]);
  function data(j,k,z,flat=false) {
    const [X,P,sX]=curve(xx,j,z),[Y,Q,sY]=curve(yy,k,z);
    const v=flat?zero:sub(z,I(belt)),V=add(b,mul(w,sq(v))),W=sc(mul(w,v),2);
    const L=add(l0,sc(sq(v),.22)),T=sc(v,.44);
    const xo=div(sub(u,X),o),xd=sub(V,mul(r,X)),xl=sub(L,mul(n,X));
    const oy=sub(u,mul(o,Y)),dy=div(sub(V,Y),r),ly=div(sub(L,Y),n);
    const od=div(sub(V,mul(r,u)),det),dd=sub(u,mul(o,od));
    const ol=div(sub(L,mul(n,u)),detL),ll=sub(u,mul(o,ol)),dl=div(sub(V,L),gap);
    const widths=[mn(mn(xo,xd),mn(Y,xl)),sub(mn(mn(od,ol),Y),xo),sub(mn(X,dd),mx(dy,dl)),
          sub(mn(mn(X,ll),dl),ly),mn(mn(X,oy),mn(dy,ly))];
    return {flat,X,Y,V,L,P,Q,sX,sY,W,T,widths};
  }
  function faces(v) {return v.widths.map(z=>mx(zero,z))}
  function modes(v) {
    let fixed=0,maybe=0;
    for(let j=1;j<=3;j++){
      const a=v.widths[j];
      if(a[0]>1e-8)fixed+=1<<(j-1);
      if(a[1]>=-1e-8)maybe+=1<<(j-1);
    }
    if(fixed===maybe)return [fixed];
    const modes=[];
    for(let j=0;j<=7;j++)if((j&fixed)===fixed&&(j&maybe)===j)modes.push(j);
    return modes;
  }
  function evaluate(v,modes) {
    const {P,Q,sX,sY,W,T}=v;
    const [x,p,q,l,y]=faces(v);
    function face(h,g,k) {
      if(v.flat)return h;
      const E=add(sq(h),sq(g));
      return sub(root(E),sc(div(mul(k,sq(h)),E),2*S));
    }
    const F=add(add(sc(mul(x,root(add(one,sq(P)))),sX),sc(mul(y,root(add(one,sq(Q)))),sY)),
      add(mul(p,qO),add(mul(q,face(qD,W,w)),mul(l,face(qL,T,power)))));
    function edge(det,h,sq0){
      const L=root(add(sq(det),sq0)),angle=div(h,L);
      return div(mul(L,wide(pi/2-atan(angle[1]),pi/2-atan(angle[0]))),det);
    }
    function piece(i,j) {
      if(i===0&&j===4)return edge(one,mul(P,Q),add(sq(P),sq(Q)));
      if(i===0&&j===1)return edge(o,one,mul(sq(P),sq(qO)));
      if(i===1&&j===4)return edge(one,o,mul(sq(Q),sq(qO)));
      if(i===2&&j===3)return edge(gap,add(one,add(mul(r,n),mul(W,T))),add(sq(sub(T,W)),sq(sub(mul(r,T),mul(n,W)))));
      const h=(j===2||i===2)?r:n,k=(j===2||i===2)?W:T;
      if(!i)return edge(one,add(h,mul(P,k)),add(sq(P),sq(sub(k,mul(h,P)))));
      if(j===4)return edge(h,add(one,mul(Q,k)),add(sq(sub(Q,k)),sq(mul(h,Q))));
      return edge(j===2?det:detL,add(o,h),mul(sq(qO),sq(k)));
    }
    let low=1e6,high=-1;
    for(const mode of modes) {
      const list=lists[mode];
      let E=zero;
      for(let k=1;k<list.length;k++)E=add(E,piece(list[k-1],list[k]));
      low=lo(low,E[0]);high=hi(high,E[1]);
    }
    return add(F,sc([low,high],S));
  }
  function rim() {
    const top=data(2,2,I(H)),[x,p,q,l,y]=faces(top);
    const area=sc(add(sc(add(x,y),A),add(mul(u,p),add(mul(top.V,q),mul(top.L,l)))),.5);
    function slope(a){return wide(pi/2-atan(a.slope[1]),pi/2-atan(a.slope[0]))}
    const planes=add(mul(x,slope(xx)),mul(y,slope(yy)));
    function topEdge(width,k,H){
      const az=div(k,H);
      return mul(mul(H,width),wide(pi/2+atan(az[0]),pi/2+atan(az[1])));
    }
    const oblique=add(sc(mul(qO,p),pi/2),add(topEdge(q,top.W,qD),topEdge(l,top.T,qL)));
    let corners=zero;
    for(let j=0;j<2;j++){
      const a=j?yy:xx,d=j?[box.y.lo,box.y.hi]:[box.x.lo,box.x.hi];
      const h=a.z,H2=sq(sub(h,I(belt))),V=add(b,mul(w,H2)),L=add(l0,mul(power,H2));
      const other=j?xx:yy;
      let value;
      if(h[1]<other.z[0])value=curve(other,1,h)[0];
      else if(h[0]>other.z[1])value=curve(other,2,h)[0];
      else value=wide(other.f[0]-other.slope[1]*(h[1]-other.z[0])-10*(other.z[1]-h[0]),other.f[1]);
      const widths=j?mn(mn(sub(u,mul(o,a.f)),div(sub(V,a.f),r)),mn(value,div(sub(L,a.f),n))):
                   mn(mn(div(sub(u,a.f),o),sub(V,mul(r,a.f))),mn(value,sub(L,mul(n,a.f))));
      const angle=add(d,wide(atan(a.slope[0]),atan(a.slope[1])));
      corners=add(corners,mul(widths,angle));
    }
    return add(area,sc(add(add(planes,oblique),corners),S));
  }
  function second(v,j,k,mode) {
    const {P,Q,W,T}=v;
    const p=ab(P),q=ab(Q),l=ab(W),m=ab(T),g=1+p*p,h=1+q*q;
    const a=j===1?g*rt(g)/C:0,b=k===1?h*rt(h)/C:0,c=2*ab(w),d=.44;
    const e=j===1?3*p*g*g/(C*C):0,f=k===1?3*q*h*h/(C*C):0;
    const norm=hi(1/o[0],10),dx=norm*(p+q+l+m),ddx=norm*(a+b+c+d);
    let err=5*ddx*(2+hi(p,q,l,m))+5*dx*(a+b+c+d)+13*(a*a+b*b+c*c+d*d+e+f);
    const vals=[p,0,l,m,q],first=[a,0,c,d,b],second=[e,0,0,0,f],list=lists[mode];
    const length=[rt(1+sq(P)[0]),1,1,1,rt(1+sq(Q)[0])];
    for(let id=1;id<list.length;id++){
      const i=list[id-1],j=list[id],D=dets[i][j][0];
      const A=axes[i][1]*first[j]+axes[j][1]*first[i],B=axes[i][1]*second[j]+axes[j][1]*second[i];
      const h1=first[i]*vals[j]+first[j]*vals[i],h2=second[i]*vals[j]+second[j]*vals[i]+2*first[i]*first[j];
      err+=S/D*((pi+1)*(B+A*A/D)+h2+4*(A+h1)**2/(length[i]*length[j]));
    }
    return err;
  }
  let cells=0,mixed=0;
  function integral(precision) {
    const flat=data(0,0,zero,true);
    let acc=add(rim(),sc(evaluate(flat,modes(flat)),belt));
    const xs=[I(belt),xx.h,xx.z,I(H)],ys=[I(belt),yy.h,yy.z,I(H)];
    for(let j=0;j<3;j++)for(let k=0;k<3;k++){
      const l=mx(xs[j],ys[k]),h=mn(xs[j+1],ys[k+1]),length=mx(zero,sub(h,l));
      if(length[1]===0)continue;
      function at(u){return add(sc(l,1-u),sc(h,u))}
      function addRange(u,V) {
        const p=at(u),q=at(V),z=[p[0],q[1]],w=(u+V)/2;
        const v=data(j,k,z),m=modes(v),dt=V-u,dz=length[1]*dt;
        let f;
        if(m.length===1) {
          const error=1e-12+1.000001*second(v,j,k,m[0])*dz*dz/24;
          if(error>precision&&dz>1e-6){addRange(u,w);addRange(w,V);return}
          f=add(evaluate(data(j,k,at(w)),m),[-error,error]);
        } else {
          if(dz>hi(precision*.25,ab(sub(l,l)),ab(sub(h,h)))){addRange(u,w);addRange(w,V);return}
          f=evaluate(v,m);mixed++;
        }
        acc=add(acc,sc(mul(f,length),dt));cells++;
      }
      addRange(0,1);
    }
    return {acc,cells,mixed};
  }
  return integral;
}
function certify(n=1024,first=0,last=n){
  const target=defaultTarget;
  let total=0,mixed=0,smallest=1,leaves=0,maxCells=0,intervals=0;
  const ranges=[[1e9,-1e9],[1e9,-1e9]];
  function bound(t,T,side) {
    intervals++;
    const precision=lo(.025,40*(T-t));
    const {acc:[low,high],cells,mixed:m}=setup(t,T,side)(precision);
    if(!(low>20&&high<45&&cells<20000))throw Error([t,T,side,cells,low,high].join(","));
    if(side===1?high>target-.0001:low<target+.0001) {
      if(T-t<1e-7)throw Error("unresolved");
      const mid=(t+T)/2;
      bound(t,mid,side);bound(mid,T,side);
    } else {
      total+=cells;mixed+=m;maxCells=hi(cells,maxCells);
      smallest=lo(T-t,smallest);leaves++;
      const p=ranges[side-1];
      p[0]=lo(low,p[0]);p[1]=hi(high,p[1]);
    }
  }
  for(let i=first;i<last;i++)for(let side of [1,2])bound(i/n,(i+1)/n,side);
  return {n,total,mixed,maxCells,intervals,leaves,smallest,ranges};
}
if(require.main===module)console.log(JSON.stringify(certify()));
module.exports={setup,certify};