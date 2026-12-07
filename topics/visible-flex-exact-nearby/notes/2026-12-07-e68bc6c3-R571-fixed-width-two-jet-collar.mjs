import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function computePatch(){
const eps=I(1/32768),mu=I('1.002'),s=log(I('1.01')),gap=[I('1.372e-8'),I('6.372e-9')],ww=[I('.01831566'),I('.00973332')],w2=ww.map(sq),ff=['.000011005','.000006486'].map(I),b=['2.07','1.31'].map(I),N=8192;
const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),hi=x=>toFloat(x)[1];
function absmax(rows){let top=0n;for(const [a,b] of rows){if(-a>top)top=-a;if(b>top)top=b;}return [0n,top];}
function comb(n,k){let c=1;for(let j=0;j<k;j++)c=c*(n-j)/(j+1);return c}
const grad=a=>a.slice(1).map((z,i)=>mul(z,I(i+1)));
function sup(a){let n=a.length-1,B=[a.map((_,i)=>sum(...a.slice(0,i+1).map((z,j)=>div(mul(z,I(comb(i,j))),I(comb(n,j))))))];for(let j=0;j<7;j++)B=B.flatMap(b=>{let left=[b[0]],right=[b[n]];while(b.length>1){b=b.slice(1).map((z,k)=>div(add(z,b[k]),I(2)));left.push(b[0]);right.unshift(b.at(-1));}return [left,right]});return absmax(B.flat());}
function l2(a){return sqrt(sum(...a.flatMap((z,i)=>a.map((v,j)=>div(mul(z,v),I(i+j+1))))));}
const f=[0,1,0,-15,40,-45,24,-5].map(I),g=[0,0,.5,-2.5,5,-5,2.5,-.5].map(I),F=[f,grad(f),grad(grad(f))].map(sup),G=[g,grad(g),grad(grad(g))].map(sup),fl=[l2(f),l2(grad(f))],gl=[l2(g),l2(grad(g))];
const hs1=div(I(3),mul(exp(U),s)),hs2=sq(mul(I(2),hs1)),ss=I('.009'),tail0=exp(mul(I(-N-1),ss)),u=exp(mul(I(-1),ss)),du=sub(U,u);
const hT=gap.map(h=>mul(h,hs1)),hTT=gap.map(h=>mul(h,hs2));
const acc=gap.map((h,i)=>add(mul(mu,h),div(sum(ff[i],prod(I('2.284'),hT[i]),sq(hT[i]),prod(I('2.51'),sum(prod(I('3.03'),ww[i]),mul(h,w2[i])),h),prod(I('8.153'),mu,h)),b[i])));
const tail1=prod(I(600),tail0,add(div(I(N+1),du),div(u,sq(du)))),tail2=prod(I(1800),tail0,sum(div(sq(I(N+1)),du),div(prod(I(2*N+2),u),sq(du)),div(mul(u,add(U,u)),prod(du,du,du))));
const aT2=acc.map(a=>add(mul(I(3*N),a),tail1)),aT=acc.map(a=>add(prod(I(3*N),sqrt(I(2*N+1)),a),tail1)),aTT=acc.map(a=>add(prod(sq(I(3*N)),sqrt(I(2*N+1)),a),tail2));
const growth=exp(prod(I('2.01'),eps)),hess=gap.map((h,i)=>{const rad=sum(mul(div(F[2],eps),h),mul(G[2],acc[i])),first=sum(mul(F[1],h),prod(eps,G[1],acc[i])),mixed=sum(mul(F[1],hT[i]),prod(eps,G[1],aT[i]),prod(mu,eps,F[0],hT[i]),prod(mu,sq(eps),G[0],aT[i])),angular=sum(prod(eps,F[0],hTT[i]),prod(sq(eps),G[0],aTT[i]),mul(mu,first));return [mul(growth,add(rad,mul(mu,first))),mul(growth,mixed),mul(growth,angular)].map(hi)});
const two=a=>sqrt(sum(...a.map(sq))),view=(h,k,l,r,i)=>prod(w2[i],sqrt(eps),sum(mul(h,l),prod(eps,k,r)));
const L=two(gap.map((h,i)=>mul(eps,view(h,acc[i],fl[0],gl[0],i)))),Lt=two(gap.map((h,i)=>view(h,acc[i],fl[1],gl[1],i))),La=two(hT.map((h,i)=>mul(eps,view(h,aT2[i],fl[0],gl[0],i)))),E=two([Lt,La]),weak=sum(mul(I('4.1'),E),mul(I(80),L));
const capWeak=sum(mul(I('.71'),E),L);return {capWeak:hi(capWeak),capResponse:hi(mul(I('2420.841'),capWeak)),capFoot:hi(prod(I('18.262551'),I('2420.841'),capWeak)),fSup:F.map(hi),gSup:G.map(hi),fL2:fl.map(hi),gL2:gl.map(hi),acceleration:acc.map(hi),angularFirst:aT.map(hi),angularSecond:aTT.map(hi),hessian:hess,gradient:hi(E),value:hi(L),weak:hi(weak),linear:hi(mul(I('2420.841'),weak)),foot:hi(prod(I('18.262551'),I('2420.841'),weak))};
}
console.log(JSON.stringify(computePatch(),null,2));
