"use strict";
const {envelope}=require("./r940_free_a_curved_diagonal_face_through_the_entire_closed_rolling_torus_motion.js");
const H=2.12,C=2.012,A=2.0142,S=1.001,pi=3.141592653589793,defaultTarget=31.065;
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
function setup(t,T,side,plane,model={}) {
  const belt=model.belt??.015;
  const box=(model.envelope??envelope)(t,T,side);
  const {x,y,m,M,d,D,c,B,k,K}=box;
  let o=[k,K],u=wide(x.x+.005,x.X+.005);
  if(plane)({o,u}=plane(t,T,box,{o,u,wide,sub,add,mul,I}));
  const r=[m,M],b=[c,B],w=[d,D],det=sub(one,mul(o,r));
  function axial(a){
    return {h:wide(a.h,a.g),z:[a.z,a.Z],a:wide(a.a,a.b),f:[a.x,a.X],
     slope:div(wide(a.x-A,a.X-A),wide(H-a.Z,H-a.z))};
  }
  const xx=axial(x),yy=axial(y),qO=root(add(one,sq(o))),qD=root(add(one,sq(r)));
  if(!(o[0]>.035&&o[1]<.64&&det[0]>.58&&m>.433&&M<.84&&ab(w)<.32&&x.X<5.15&&y.X<5.15&&xx.slope[1]<50&&yy.slope[1]<50))throw Error("range");
  function curve(a,j,z) {
    if(!j)return [a.a,zero,1];
    if(j===2)return [add(I(A),mul(sub(I(H),z),a.slope)),sc(a.slope,-1),1];
    const v=mx(zero,sub(z,a.h)),f=root(sub(I(C*C),sq(v)));
    if(!(f[0]>.4))throw Error("arc");
    return [add(a.a,sub(I(C),f)),div(v,f),1-S/C];
  }
  function data(j,k,z,flat=false) {
    const [X,P,sX]=curve(xx,j,z),[Y,Q,sY]=curve(yy,k,z),V=flat?b:add(b,mul(w,sq(sub(z,I(belt))))),W=flat?zero:sc(mul(w,sub(z,I(belt))),2);
    const xo=div(sub(u,X),o),xd=sub(V,mul(r,X)),oy=sub(u,mul(o,Y)),dy=div(sub(V,Y),r);
    const od=div(sub(V,mul(r,u)),det),dd=sub(u,mul(o,od));
    return {flat,X,Y,P,Q,sX,sY,W,xo,xd,oy,dy,od,dd};
  }
  // Exact polygonal arrangement over a horizontal slice.
  function faces(v) {
    const {X,Y,xo,xd,oy,dy,od,dd}=v;
    const x=mn(mn(xo,xd),Y),y=mn(mn(oy,dy),X),p=mx(zero,sub(mn(od,Y),xo)),q=mx(zero,sub(mn(dd,X),dy));
    return [x,y,p,q];
  }
  function modes(v) {
    const tol=1e-8, L=(x,y)=>x[0]<y[1]+tol;
    let a=[];
    if(L(v.Y,v.xo)&&L(v.Y,v.xd))a.push(0);
    if(L(v.xo,v.Y)&&L(v.Y,v.od))a.push(1);
    if(L(v.xd,v.Y)&&L(v.X,v.dd))a.push(2);
    if(L(v.dd,v.X)&&L(v.od,v.Y))a.push(3);
    if(!a.length)throw Error("empty");
    return a;
  }
  function evaluate(v,modes) {
    const {X,Y,P,Q,sX,sY,W}=v;
    const [x,y,p,q]=faces(v),nD=add(sq(qD),sq(W));
    // Smooth faces including the first parallel curvature term.
    const faceD=v.flat?qD:sub(root(nD),sc(div(mul(w,sq(qD)),nD),2*S));
    const F=add(add(sc(mul(x,root(add(one,sq(P)))),sX),sc(mul(y,root(add(one,sq(Q)))),sY)),add(mul(p,qO),mul(q,faceD)));
    function edge(det,h,sq0){
      const L=root(add(sq(det),sq0)),angle=div(h,L);
      return div(mul(L,wide(pi/2-atan(angle[1]),pi/2-atan(angle[0]))),det);
    }
    let low=1e6,high=-1;
    for(const mode of modes){
      let E;
      if(!mode) E=edge(one,mul(P,Q),add(sq(P),sq(Q)));
      else {
        const e=mode===1||mode===3?edge(o,one,mul(sq(P),sq(qO))):
              edge(one,add(r,mul(P,W)),add(sq(P),sq(sub(W,mul(r,P)))));
        const f=mode===1?edge(one,o,mul(sq(Q),sq(qO))):
              edge(r,add(one,mul(Q,W)),add(sq(sub(Q,W)),sq(mul(r,Q))));
        E=add(e,f);
        if(mode===3)E=add(E,edge(det,add(o,r),mul(sq(qO),sq(W))));
      }
      low=lo(low,E[0]);high=hi(high,E[1]);
    }
    return add(F,sc([low,high],S));
  }
  function rim() {
    const top=data(2,2,I(H)),[x,y,p,q]=faces(top);
    const area=sc(add(sc(add(x,y),A),add(mul(u,p),mul(add(b,sc(w,(H-belt)**2)),q))),.5);
    function slope(a){return wide(pi/2-atan(a.slope[1]),pi/2-atan(a.slope[0]))}
    const az=div(top.W,qD);
    const planes=add(mul(x,slope(xx)),mul(y,slope(yy)));
    const oblique=add(sc(mul(qO,p),pi/2),mul(mul(qD,q),wide(pi/2+atan(az[0]),pi/2+atan(az[1]))));
    let corners=zero;
    for(let j=0;j<2;j++){
      const a=j?yy:xx,d=j?[box.y.lo,box.y.hi]:[box.x.lo,box.x.hi];
      const h=a.z,V=add(b,mul(w,sq(sub(h,I(belt)))));
      const other=j?xx:yy;
      let value;
      if(h[1]<other.z[0])value=curve(other,1,h)[0];
      else if(h[0]>other.z[1])value=curve(other,2,h)[0];
      else value=wide(other.f[0]-other.slope[1]*(h[1]-other.z[0])-10*(other.z[1]-h[0]),other.f[1]);
      const widths=j?mn(mn(sub(u,mul(o,a.f)),div(sub(V,a.f),r)),value):
                   mn(mn(div(sub(u,a.f),o),sub(V,mul(r,a.f))),value);
      const angle=add(d,wide(atan(a.slope[0]),atan(a.slope[1])));
      corners=add(corners,mul(widths,angle));
    }
    return add(area,sc(add(add(planes,oblique),corners),S));
  }

  function second(v,j,k,mode) {
    const {P,Q,W}=v;
    const p=ab(P),q=ab(Q),l=ab(W),g=1+p*p,h=1+q*q;
    const a=j===1?g*rt(g)/C:0,b=k===1?h*rt(h)/C:0,c=2*ab(w);
    const e=j===1?3*p*g*g/(C*C):0,f=k===1?3*q*h*h/(C*C):0;
    const norm=hi(1/o[0],4),dx=norm*(p+q+l),ddx=norm*(a+b+c);
    let err=4*ddx*(2+hi(p,q,l))+5*dx*(a+b+c)+13*(a*a+b*b+c*c+e+f);
    function edge(D,A,B,h1,h2,R) {
      return S/D*((pi+1)*(B+A*A/D)+h2+4*(A+h1)**2/R);
    }
    const nP=rt(1+sq(P)[0]),nQ=rt(1+sq(Q)[0]);
    if(!mode)err+=edge(1,a+b,e+f,a*q+p*b,e*q+p*f+2*a*b,nP*nQ);
    else {
      if(mode===1||mode===3)err+=edge(o[0],qO[1]*a,qO[1]*e,0,0,nP);
      else err+=edge(1,qD[1]*a+c,qD[1]*e,a*l+p*c,e*l+2*a*c,nP);
      if(mode===1)err+=edge(1,qO[1]*b,qO[1]*f,0,0,nQ);
      else err+=edge(r[0],qD[1]*b+c,qD[1]*f,b*l+q*c,f*l+2*b*c,nQ);
      if(mode===3)err+=edge(det[0],qO[1]*c,0,0,0,1);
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
function certify(n=1024,plane,first=0,model={}){
  const target=model.target??defaultTarget;
  let total=0,mixed=0,smallest=1,leaves=0,maxCells=0,intervals=0;
  const ranges=[[1e9,-1e9],[1e9,-1e9]];
  function bound(t,T,side) {
    intervals++;
    const precision=lo(.025,40*(T-t));
    const {acc:[low,high],cells,mixed:m}=setup(t,T,side,plane,model)(precision);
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
  for(let i=first;i<n;i++)for(let side of [1,2])bound(i/n,(i+1)/n,side);
  return {n,total,mixed,maxCells,intervals,leaves,smallest,ranges};
}
if(require.main===module)console.log(JSON.stringify(certify()));
module.exports={setup,certify};