"use strict";
// Real interval cover of the native shaped eight-packet Gram defect.
// U encloses the two normalized spectral branches throughout all taper and flat cells.
const fs=typeof require==="function"?require("fs"):undefined;
function bound(core,subX=6,subY=320){
 let code=core.replace("if(typeof require===","if(false&&typeof require===");
 const api=Function("module","require",code+"\nreturn {q,z,one,add,ng,sub,mul,div,sc,sum,sq,pow,rt,D,bigN,conv,integ,evalP,ajet,phasebasis,moments};")({},undefined);
 const {q,z,one,add,ng,sub,mul,div,sc,sum,sq,pow,rt,D,bigN,conv,integ,evalP,ajet,phasebasis,moments}=api;
 const zero=z,abs=v=>[0n,-v[0]>v[1]?-v[0]:v[1]],up=v=>[v[1],v[1]],min=(a,b)=>a[1]<b[1]?a:b,max=(a,b)=>a[1]>b[1]?a:b,around=r=>[-r[1],r[1]],L=q(133,500),T=q(83,2000),W=q(1,100);
 const [m,qq]=moments();
 function rem(scale,d1,d2){
 const t=mul(T,scale),u=sq(t),v=sq(u),w=sc(W,4),c=sub(one,sc(u,1,2)),cs=div(mul(u,m[2]),sc(qq[0],4)),d=div(mul(u,qq[2]),sc(qq[0],4));
 const nr=[24,6,2].map(n=>div(mul(v,m[4]),sc(qq[0],2*n))),r0=div(add(nr[0],mul(cs,d)),c);
 const r1=div(add(nr[1],mul(add(sc(cs,4),sc(r0,2)),d)),c),r2=div(add(nr[2],mul(sum([sc(cs,12),sc(r1,4),sc(r0,2)]),d)),c);
 const b=add(cs,r0),ba=add(sc(cs,2),r1),baa=add(sc(cs,2),r2),avg=q(71,100);
 const y1m=add(mul(ba,qq[0]),sc(mul(u,add(m[2],mul(b,qq[2]))),1,2));
 const y2m=add(mul(baa,qq[0]),sc(mul(u,sum([mul(sc(ba,2),qq[2]),m[2],mul(b,qq[2])])),1,2)),y1=mul(w,y1m),y2=mul(w,y2m);
 const rY1=mul(w,sum([mul(r1,qq[0]),sc(mul(mul(add(cs,b),u),qq[2]),1,2),sc(mul(v,m[4]),1,12)]));
 const rY2=mul(w,sum([mul(r2,qq[0]),sc(mul(mul(sum([cs,sc(ba,2),b]),u),qq[2]),1,2),sc(mul(v,m[4]),1,4)]));
 const A=mul(mul(mul(q(1571,1000),t),W),m[1]),mz=mul(mul(t,avg),add(m[1],mul(b,qq[1]))),mz1=add(mz,mul(mul(mul(t,ba),avg),qq[1]));
 const rZ1=mul(w,add(mul(mul(mul(add(ba,b),t),avg),qq[1]),sc(mul(pow(t,3),m[3]),1,4)));
 const z2=mul(w,add(mul(mul(mul(add(baa,sc(ba,2)),t),avg),qq[1]),sc(mul(pow(t,3),add(m[3],mul(b,qq[3]))),1,2))),z1=add(A,rZ1);
 const my=add(mul(b,qq[0]),sc(mul(u,m[2]),1,4)),rz=add(mul(mul(mul(b,t),avg),qq[1]),sc(mul(pow(t,3),m[3]),1,12));
 const ru=mul(w,sum([rY1,mul(y1,my),mul(rZ1,mz),mul(A,rz)])),rua=mul(w,sum([rY2,mul(y2,my),mul(y1,y1m),mul(z2,mz),mul(rZ1,mz1),mul(A,div(rZ1,w))]));
 const U=mul(w,add(mul(y1,add(one,mul(b,qq[0]))),mul(z1,mz))),Ua=mul(w,sum([mul(y2,add(one,mul(b,qq[0]))),mul(z2,mz),mul(y1,y1m),mul(z1,mz1)]));
 const dx=add(mul(d2,U),mul(sq(d1),Ua)),dy=mul(mul(d1,add(one,b)),add(y1,mul(t,z1)));
 const re=sum([sc(add(mul(d2,ru),mul(sq(d1),rua)),2),sq(dx),mul(sq(d1),sum([sq(y1),sc(mul(A,rZ1),2),sq(rZ1)]))]);
 const osc=div(add(sc(mul(v,add(m[4],mul(b,qq[4]))),1,96),sc(mul(pow(t,6),add(m[6],mul(b,qq[6]))),1,360)),mul(qq[0],c));
 return [sc(re,2),sc(mul(dx,dy),2),add(sc(mul(add(one,b),osc),2),sq(dy)),sub(sq(sub(one,dx)),mul(dx,dy))]
 }
 function choose(n,k){let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v}
 function inv(n){let a=[];for(let i=0;i<=n;i++){let u=q(2*i+1,2*(n+1));a.push([...Array.from({length:n+1},(_,j)=>sc(mul(pow(u,j),pow(sub(one,u),n-j)),choose(n,j))),...Array.from({length:n+1},(_,j)=>q(Number(i===j)))])}
 for(let i=0;i<=n;i++){let p=a[i][i];if(p[0]<=0n)throw Error("Bernstein pivot");a[i]=a[i].map(t=>div(t,p));for(let j=0;j<=n;j++)if(i!==j){let u=a[j][i];a[j]=a[j].map((v,k)=>sub(v,mul(u,a[i][k])))}}
 return a.map(r=>r.slice(n+1))}
 const inverses=[7,6,5].map(inv),edges=[0,8,25,50,75,92,100,108,125,150,175,192,200].map(n=>q(n,200));
 function hull(points){return [points.map(p=>p[0]).reduce((a,b)=>a<b?a:b),points.map(p=>p[1]).reduce((a,b)=>a>b?a:b)]}
 function spline(lo,hi,d){let n=7-d;let f=Array.from({length:n+1},(_,i)=>ajet(add(q(27,250),mul(L,add(lo,sc(sub(hi,lo),2*i+1,2*(n+1))))))[d]);return hull(inverses[d].map(row=>sum(row.map((v,j)=>mul(v,f[j])))))}
 const p0=[z,z,z,q(1,24),q(-1,48)],p1=[q(1,48),q(23,24)],p2=p0.map(ng);p2[0]=one;
 function reverse(p){let a=[z];for(let j=p.length-1;j>=0;j--){a=conv(a,[one,q(-1)]);a[0]=add(a[0],p[j])}return a}
 const polys=[p0,p1,reverse(p2),[one],p2,reverse(p1),reverse(p0)];
 const knots=[0,47*4,47*96,4700,5300,10000-47*96,10000-47*4,10000].map(n=>q(n,10000));
 const polys3=polys.map((p,j)=>{let b=knots[j],d=sub(knots[j+1],b),p2=conv(p,p);return [p,p2,conv([b,d],p2)].map(integ)});
 function primitive(u){let out=[z,z,z];for(let k=0;k<7;k++){let a=knots[k],b=knots[k+1],d=sub(b,a);if(u[0]>=b[1])continue;let vv=u[1]<=a[0]?z:div(sub(u,a),d);
 for(let j=0;j<3;j++){let f=polys3[k][j];out[j]=add(out[j],mul(d,sub(sum(f),evalP(f,vv))))}}
 return out}
 const phase=phasebasis(),phase2=phase.map(([r,i])=>[sub(sq(r),sq(i)),sc(mul(r,i),2)]),total=primitive(z);
 const wA=around(sc(mul(T,W),2,subY)),wD=around(sc(mul(sq(mul(T,W)),total[1]),4,subY)),Y=[];
 for(let i=0;i<subY;i++){let U=q(2*(2*i+1),subY),ar=z,ai=z,dr=z,di=z;
 for(let k=0;k<4;k++){if(U[0]>=q(k+1)[1])continue;let [pp,gg,mm]=U[1]<=q(k)[0]?total:primitive(sub(U,q(k)));
 let val=add(mul(sub(q(k),U),gg),mm),a=mul(mul(T,W),pp),dd=mul(sq(mul(T,W)),val);ar=sub(ar,mul(phase[k][0],a));ai=sub(ai,mul(phase[k][1],a));dr=add(dr,mul(phase2[k][0],dd));di=add(di,mul(phase2[k][1],dd))}
 ar=add(ar,wA);ai=add(ai,wA);Y.push([add(dr,wD),add(di,wD),sub(sq(ar),sq(ai)),sc(mul(ar,ai),2)])}
 let best=0n,worst=[];
 for(let i=0;i<edges.length-1;i++)for(let k=0;k<subX;k++){let l=edges[i],dt=sub(edges[i+1],l),lo=add(l,sc(dt,k,subX)),hi=add(l,sc(dt,k+1,subX)),[a,ap,app]=[0,1,2].map(d=>spline(lo,hi,d));
 let ax=mul(a,app),g=add(ax,sq(ap)),h=sc(ax,-1,2),scale=up(a),[ee,ff,gg,lam]=rem(scale,div(up(abs(ap)),scale),div(up(abs(app)),scale));let maxsq=0n,iy=0;
 Y.forEach(([dr,di,rr,ri],j)=>{let xx=up(abs(add(mul(g,dr),mul(h,rr)))),yy=up(abs(add(mul(g,di),mul(h,ri)))),v=add(sq(xx),sq(yy))[1];if(v>maxsq){maxsq=v;iy=j}});
 let amp=rt([0n,maxsq]),u=div(max(sum([amp,ee,ff]),add(gg,ff)),lam);
 if(u[1]>best){best=u[1];worst=[i,k,iy,...[amp,ee,ff,gg,lam].map(v=>bigN(v[1]))]}}
 let [ee,ff,gg,lam]=rem(one,z,z);best=max([best,best],div(max(add(ee,ff),add(gg,ff)),lam))[1];
 return {taper:12*subX,transverse:subY,units:String(D),upper:String(best),approxUpper:bigN(best),worst}
}
if(typeof require==="function"&&require.main===module)console.log(JSON.stringify(bound(fs.readFileSync(require('path').join(__dirname,'3f95_strong_eight_packet_boundary_point.cjs'),'utf8'),Number(process.argv[2]||6),Number(process.argv[3]||320))));
if(typeof module!=="undefined")module.exports={bound};
