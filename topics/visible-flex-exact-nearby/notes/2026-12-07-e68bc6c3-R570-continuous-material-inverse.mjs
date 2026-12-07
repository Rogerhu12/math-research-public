import { I,U,Z,add,sub,mul,div,sq,sqrt,scale,toFloat } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function radial(gap,bubble,ze,zk) {
 const D=I('.0919088'),eps=I('.00000004283'),s=div(sqrt(I(5185)),I('4549.86')),H2=add(U,sq(s)),H=sqrt(H2),alp=sqrt(div(I(bubble),D)),be=div(add(sqrt(add(sq(div(I(ze),I(16))),sq(I(zk)))),mul(H,eps)),D),L=r=>sqrt(add(U,add(mul(H2,sq(r)),scale(mul(s,r),2)))),t=sub(I(gap),eps);
 if(t[0]<=0n)return null;
 const M=add(div(mul(L(alp),L(sqrt(add(sq(alp),sq(be))))),t),div(H2,D)),d=I('.000032292'),n=sub(U,mul(M,d));return {alpha:toFloat(alp),beta:toFloat(be),gap:toFloat(t),M:toFloat(M),P3:n[0]>0n?toFloat(div(M,n)):null};
}
function originalRaw(){ const m=I(24), n=I(72), rt=sqrt(n), n3=mul(n,rt),wien=mul(mul(I('1.271'),sqrt(scale(m,2))),add(n3,rt)),mult=scale(add(div(I('.0141'),I('.9997')),div(I('.0431'),I(3))),2),DP=add(U, add(rt,mul(mult,wien)));
 function cut(primitive,D,w){const H=div(I(primitive),I(D)),d=div(H,sq(I(w)));return mul(I('1.0000161'),mul(d,add(add(mul(I('.112'),DP),mul(I('.57'),sq(I(w)))),add(mul(I('.00069'),rt),mul(I('.11'),n3)))));}
 const south=cut('8.46263e-13','.225','.0183156'),north=cut('4.828840e-14','.143','.00973327'),field=add(I('1e-8'),south[1]>north[1]?south:north),ext=I('1.6e-7'),whole=sqrt(add(sq(field),sq(ext)));
 return Object.fromEntries(Object.entries({wien,DP,south,north,field,whole}).map(([k,v])=>[k,toFloat(v)[1]]));
}
const reconstructed=radial('.0000401222117903','.01044178175713129','.00338925141340352','.00009031623417039');
const raw=originalRaw(), M=I('28062.982'), change=I('.000001176428');
if (!(raw.whole<.000001176428 && reconstructed.M[1]<28062.982 && reconstructed.P3[1]<299211)) throw Error('Continuum price failed');
console.log(JSON.stringify({reconstructed,raw,originalRawInverse:toFloat(div(M,sub(U,mul(M,change))))[1]}));
