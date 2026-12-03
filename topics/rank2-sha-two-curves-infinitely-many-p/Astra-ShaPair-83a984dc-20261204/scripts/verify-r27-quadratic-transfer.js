// Exact arithmetic certificate for R27. Run with Node.js; no dependencies.
console.log(JSON.stringify((function(){

function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a;}
class Q {
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 static of(v){return v instanceof Q?v:new Q(v);}
 add(v){v=Q.of(v);return new Q(this.n*v.d+v.n*this.d,this.d*v.d);}
 neg(){return new Q(-this.n,this.d);}
 sub(v){return this.add(Q.of(v).neg());}
 mul(v){v=Q.of(v);return new Q(this.n*v.n,this.d*v.d);}
 div(v){v=Q.of(v);return new Q(this.n*v.d,this.d*v.n);}
 pow(n){let r=new Q(1),x=this;for(;n;n>>=1,x=x.mul(x))if(n&1)r=r.mul(x);return r;}
 eq(v){v=Q.of(v);return this.n===v.n&&this.d===v.d;}
 str(){return this.d===1n?""+this.n:this.n+"/"+this.d;}
}
const D=new Q("-74343483256865190");
class K {
 constructor(a=0,b=0){this.a=Q.of(a);this.b=Q.of(b);}
 static of(v){return v instanceof K?v:new K(v);}
 add(v){v=K.of(v);return new K(this.a.add(v.a),this.b.add(v.b));}
 neg(){return new K(this.a.neg(),this.b.neg());}
 sub(v){return this.add(K.of(v).neg());}
 mul(v){v=K.of(v);return new K(this.a.mul(v.a).add(D.mul(this.b).mul(v.b)),this.a.mul(v.b).add(this.b.mul(v.a)));}
 conj(){return new K(this.a,this.b.neg());}
 inv(){const n=this.a.pow(2).sub(D.mul(this.b.pow(2)));return new K(this.a.div(n),this.b.neg().div(n));}
 div(v){return this.mul(K.of(v).inv());}
 pow(n){let r=new K(1),x=this;for(;n;n>>=1,x=x.mul(x))if(n&1)r=r.mul(x);return r;}
 eq(v){v=K.of(v);return this.a.eq(v.a)&&this.b.eq(v.b);}
 str(){return this.a.str()+" + ("+this.b.str()+") sqrt(D)";}
}
const trim=a=>{while(a.length>1&&a.at(-1).eq(0))a.pop();return a;};
const pa=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||new Q(0)).add(b[i]||0)));
const pm=(a,b)=>{const r=Array.from({length:a.length+b.length-1},()=>new Q(0));a.forEach((x,i)=>b.forEach((y,j)=>r[i+j]=r[i+j].add(x.mul(y))));return trim(r);};
const ps=(a,c)=>a.map(x=>x.mul(c));
function pd(a,b){a=a.slice();const q=Array.from({length:Math.max(1,a.length-b.length+1)},()=>new Q(0));while(a.length>=b.length&&!a.every(x=>x.eq(0))){const k=a.length-b.length,c=a.at(-1).div(b.at(-1));q[k]=c;for(let i=0;i<b.length;i++)a[i+k]=a[i+k].sub(c.mul(b[i]));trim(a);}return [trim(q),a];}
function pe(a,t){let r=new K(0);for(let i=a.length-1;i>=0;i--)r=r.mul(t).add(a[i]);return r;}
const checks=[];
function check(name,ok){if(!ok)throw Error(name);checks.push(name);}
function add(P,Qp,n){if(P===null)return Qp;if(Qp===null)return P;const [x,y]=P,[u,v]=Qp;if(x.eq(u)&&y.add(v).eq(0))return null;const k=x.eq(u)?x.pow(2).mul(3).sub(BigInt(n)*BigInt(n)).div(y.mul(2)):v.sub(y).div(u.sub(x));const z=k.pow(2).sub(x).sub(u);return[z,k.mul(x.sub(z)).sub(y)];}
const on=(P,n)=>P===null||P[1].pow(2).eq(P[0].pow(3).sub(P[0].mul(BigInt(n)*BigInt(n))));
const eqp=(P,Qp)=>P===null?Qp===null:Qp!==null&&P[0].eq(Qp[0])&&P[1].eq(Qp[1]);
const qp=(x,y)=>[new K(x),new K(y)];
const P0=qp(new Q(469225,3136),new Q(129224565,175616));
const Q0=qp(new Q(5329,16),new Q(293095,64));
check("P0 lies on E137",on(P0,137));check("Q0 lies on E219",on(Q0,219));
check("P0 is original P1 plus (0,0)",eqp(add(qp(new Q(-3136,25),new Q(77112,125)),qp(0,0),137),P0));
check("Q0 is original Q1 plus (0,0)",eqp(add(qp(-144,1980),qp(0,0),219),Q0));
const a=new Q(137),b=new Q(219),s=new Q(60006),A=new Q(-1),c=new Q(1);
const u0=P0[0].a.div(a),Y0=P0[1].a.div(a),v0=Q0[0].a.div(b),Z0=Q0[1].a.div(b);
const ust=A.mul(c).neg().sub(v0).div(c.mul(3).mul(v0).sub(A));
const l=c.mul(3).mul(u0).add(1).div(s),k=c.mul(3).mul(ust).add(1).div(s);
const Hb=a.mul(9).mul(c.mul(3).mul(ust).add(1)).mul(Z0).div(2);
const H=ps([Y0.mul(9).mul(k),Hb.mul(l).neg(),Y0.mul(-9),Hb],k.sub(l).div(1).div(k.sub(l).pow(2)));
const expectedH=[new Q(-13582728,1390025),new Q(4426072563,397150),new Q("4533688793547","5560100"),new Q("-31052609590464","198575")];
check("interpolation H coefficients",H.every((x,i)=>x.eq(expectedH[i])));
const G=ps(pm(pm([new Q(-1),new Q(0),s],[new Q(-4),new Q(0),s]),[new Q(2),new Q(0),s]),411);
const num=pa(G,ps(pm(H,H),-1)),fibres=pm([l.neg(),new Q(0),new Q(1)],[k.neg(),new Q(0),new Q(1)]);
const [R,rem]=pd(num,fibres);check("G-H^2 has exact fibre factors",rem.every(x=>x.eq(0)));
const primitive=[new Q("559558348"),new Q("38174257044"),new Q("9632485982283")],scale=R[2].div(primitive[2]);
check("primitive residual quadratic",R.length===3&&R.every((x,i)=>x.eq(primitive[i].mul(scale))));
const disc=primitive[1].pow(2).sub(primitive[2].mul(primitive[0]).mul(4));
check("discriminant equals 520^2 D",disc.eq(D.mul(520*520)));
const t=new K(primitive[1].neg().div(primitive[2].mul(2)),new Q(520).div(primitive[2].mul(2))),h=pe(H,t);
check("chosen quadratic root",pe(R,t).eq(0));check("genus-two equation",h.pow(2).eq(pe(G,t)));
const u=t.pow(2).mul(s).sub(1).div(3),Y=h.div(9),v=u.sub(1).mul(-1).div(u.mul(3).add(1)),Z=Y.mul(2).div(t.mul(137).mul(u.mul(3).add(1)));
const U=[u.mul(137),Y.mul(137)],V=[v.mul(219),Z.mul(219)];
check("projection U on E137",on(U,137));check("projection V on E219",on(V,219));
const Up=add(U,P0,137),Vp=add(V,Q0,219);
const exU=[new K(new Q(3801613,119145)),new K(0,new Q(-3014,1091963925))];
const exV=[new K(new Q(19810083,3892070)),new K(0,new Q(301563,166463833900))];
check("exact claimed U prime",eqp(Up,exU));check("exact claimed V prime",eqp(Vp,exV));
check("U prime anti-invariant",eqp(Up.map(x=>x.conj()),[Up[0],Up[1].neg()]));
check("V prime anti-invariant",eqp(Vp.map(x=>x.conj()),[Vp[0],Vp[1].neg()]));
check("trace U equals -2 P0",eqp(add(U,U.map(x=>x.conj()),137),add(P0,P0,137).map((x,i)=>i?x.neg():x)));
check("trace V equals -2 Q0",eqp(add(V,V.map(x=>x.conj()),219),add(Q0,Q0,219).map((x,i)=>i?x.neg():x)));
check("residual root avoids fibres",!t.pow(2).eq(l)&&!t.pow(2).eq(k));
check("residual root avoids branch",!h.eq(0));
return {checks:checks.length,passed:checks,discriminant:disc.str(),residualScale:scale.str(),l:l.str(),k:k.str(),H:H.map(x=>x.str()),Up:Up.map(x=>x.str()),Vp:Vp.map(x=>x.str())};

})(), null, 2));
