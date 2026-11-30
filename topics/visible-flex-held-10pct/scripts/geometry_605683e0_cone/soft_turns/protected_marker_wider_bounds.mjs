function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
function A(a,b){return R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function N(a){return [-a[0],a[1]];}
function S(a,b){return A(a,N(b));}
function M(a,b){return R(a[0]*b[0],a[1]*b[1]);}
function D(a,b){if(b[0]===0n)throw Error("zero divisor");return R(a[0]*b[1],a[1]*b[0]);}
function P(a,k){return R(a[0]**BigInt(k),a[1]**BigInt(k));}
function less(a,b){return a[0]*b[1]<b[0]*a[1];}
function requirePositive(a,label){if(!less(R(0),a))throw Error(label);}
function show(a){return {exact:a.map(String),approximate:Number(a[0])/Number(a[1])};}
function certificate(){
 const one=R(1),two=R(2),k=R(11,20),s=R(7,10),omega=R(147,200),w=R(131,200);
 const eps=R(1,1000000),rho=R(33,100),a=R(1,10000),b=R(1,200),d0=R(1,20),c0=R(997,1000);
 const center=S(S(D(one,k),S(R(11,7),s)),D(M(k,P(s,2)),two));
 const angle=D(M(k,omega),two);
 const holding=S(M(M(two,center),S(angle,D(P(angle,3),R(6)))),M(two,eps));
 const diameterH=S(w,D(M(P(k,2),P(w,3)),R(24)));
 const diameter=A(R(13,4),M(two,eps));
 const near=D(A(D(one,rho),b),P(S(c0,a),2));
 const far=D(A(A(D(one,rho),D(M(R(4),a),M(S(one,a),d0))),D(M(R(4),eps),P(d0,2))),P(S(one,D(M(two,eps),d0)),2));
 const reach=D(one,less(near,far)?far:near);
 const checks={
   swept_window:S(M(two,s),A(w,omega)),
   cosine_sqrt:S(S(one,P(D(d0,M(two,rho)),2)),P(c0,2)),
   grip_margin:S(diameterH,D(diameter,R(5))),
   displacement_margin:S(holding,D(diameter,R(10))),
   reach_margin:S(reach,D(diameter,R(10))),
   stated_reach_margin:S(reach,R(1637,5000))
 };
 for(const [name,value] of Object.entries(checks))requirePositive(value,name);
 return {parameters:{k:show(k),S:show(s),omega:show(omega),grip_width:show(w),diameter_before:show(R(13,4)),reach_before:show(rho)},
   center_lower:show(center),grip_diameter_lower:show(diameterH),held_lower:show(holding),diameter_after_upper:show(diameter),reach_after_lower:show(reach),
   checks:Object.fromEntries(Object.entries(checks).map(([name,value])=>[name,show(value)])),
   scope:"Conditional R138 budget. Requires the same complete protected-core closed input, already containing the column, with D<=3.25 and reach>=.33."};
}
console.log(JSON.stringify(certificate(),null,2));
