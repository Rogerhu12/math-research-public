# R1 — Four exact new large-study-prime certificates on both original curves

**已证明，中间结果（有限素数，不能完成主目标）。** With the repo's already registered private MT R88 and public #55 R35 rational supplement as inputs, the usual primary groups of BOTH original curves over Q are zero at p=30269,60083,100043,200033. This is an exact modular-symbol calculation (integer-only), not a numerical p-adic height or modified Selmer calculation. No assertion of an infinite safe-prime supply is made.

## 1. The actual absolute cycles, without the unused old conductor

Let t=137 or 219, D=137 or -219 respectively, and eta=(D/·). For a prime p>3 not dividing 2t, with q=2p+1 prime, q not dividing 2t, put m=tq. Choose a primitive root g modulo q and write k(a)=log_g(a mod q) mod p. Work on X=X_0(32). Define the same primitive-conductor summand as in [#52 R31 absolute-cycle supplement](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md), before adding its unused old Euler factors:
$$
 C(t,q)=\sum_{1\le a<m,\ (a,m)=1}\eta(a)\binom{k(a)}2\{\infty,a/m\}\ \in H_1(X,\mathbf F_p).
$$
The integer lift with k in [0,p-1] is absolute: all endpoints are cusp 0, and for each a mod q the CRT sum of eta over the old t-coordinate is zero. Conjugation sends a to -a; k is unchanged and eta(-1) is its sign. Thus the cycle lies in the appropriate single sign line.

The proof of (3) in the cited R31 supplement **before applying the extra old Euler factors** gives the exact group-ring relation between the t q sum of normalized E1 symbols and the original E_t q sum. Its scalar is eta(q) times the Gauss sum tau_t(eta) times the real/imaginary Néron period ratio, followed by translation [t]. The same relation also holds at the trivial character since the rank-two central value is zero. We only need that this scalar and the homology normalization introduce no odd p denominators or zeros. Here this can be checked explicitly, rather than leaving an unspecified sufficiently-large exception: X_0(32) with cusp infinity as origin is y²=x³+4x (Ye Tian, Congruent numbers and Heegner points, Prop. 2.1). Quotient by (0,0) gives y²=x³-16x and scaling x/4,y/8 gives E1:y²=x³-x, a degree-two isogeny. At odd p it induces an isomorphism of integral Betti lattices after localization at p. The E1 period lattice is square and the two conjugation lines have rank one. For t positive, scaling the real equation gives dx/(2y) periods equal to 1/sqrt(t) times those of E1. These integral models are minimal at every odd prime (at odd primes dividing squarefree t the discriminant exponent is 6; at the others it is 0), so replacing differentials by global minimal differentials contributes only powers of 2. The imaginary sign uses i times the real lattice generator, up to the conventional factor 2. Since tau_137=±sqrt(137) and tau_-219=±i sqrt(219), the combined scalar is a signed power of 2, hence a p-unit (the sign, inverse generator, and half-real convention do not affect nonvanishing). This proves that a nonzero C(t,q) gives a nonzero original coefficient in I²/I³ of the degree-p real q cyclotomic Mazur–Tate element. More explicitly, by MT R88 (1.1) the original theta is in I^s, s the original usual Selmer corank, and s>=2; on I²/I³ translation acts as 1. The standard binomial coefficient map I²/I³ -> F_p sends (g-1)² to 1. If s>=3 the cycle would vanish. This already proves usual primary finiteness, with no unidentified exceptional constant, using R88.

For the stronger zero conclusion use [#55 R35 rational supplement](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md), identities (1)-(2) and last paragraph. Its proof for the degree-p cyclotomic field has the following hypotheses, checked here: p>3 good, q inert in Q(i), q≡1 mod p and #E_t(F_q)=q+1≡2 mod p, #E_t(F_{q²})=(q+1)²≡4 mod p; old bad components have order at most 4 and finite potential-good inertia image has order dividing 24 (automorphism group of the geometric good elliptic special fiber), all prime to p. E_t(Q(i))[p]=0 by good reduction at 7, where the residue field has 49 elements and #E_t(F_49)=64; use p≠7 and injectivity of prime-to-7 torsion. Thus both the original and the relative local component/torsion checks in that supplement apply. The integral denominator D of the real q-symbols is prime to p: R88 includes integrality in Z_(p) at M=q, and since q=2p+1 the full real group itself has order p, so each original coefficient is one ± orbit symbol (up to a power of 2). There is no hidden aggregation over a larger Hall subgroup. The period check in R35 is a unit here by the minimal model/period comparison above and the unramified normal integral basis at p in the q extension. Centering the original polynomial does not change its I²/I³ coefficient. The nonzero coefficient forces valuation precisely 2 at ζ_p−1 (p>3) and in particular all faithful central values nonzero by conjugation. R35 (1) therefore gives length two for the usual relative Sha, and the actual usual p-Selmer identifies with its augmentation torsion. Its dimension is at most 2 and at least the original rank 2. Hence the original Sha[p]=0, equivalently Sha[p∞]=0. This uses the registered BF/period proof as authorized by the topic, not an assumed full original BSD formula.

## 2. Exact Manin-symbol functional

Represent P¹(Z/32) by pairs (c,d) with at least one odd coordinate, modulo multiplication by an odd unit. Take lexicographically least residue pair in [0,31]². Define a single integer functional f on these classes by +1 on
(1,6),(1,10),(1,11),(1,13),(1,14),(1,18),(4,1)
and -1 on
(1,27),(1,28),(1,29),(2,3),(2,5),(2,7),(2,9),
zero otherwise. The short verifier below checks the two exact Manin relations on ALL primitive pairs:
$$
 f(c,d)+f(d,-c)=0,\quad
 f(c,d)+f(d,-c-d)+f(-c-d,c)=0 .
$$
These are the S,U triangle relations for the relative path {g0,g∞} with bottom row (c,d) of g in SL₂(Z); they present relative modular symbols (Manin's continued-fraction tessellation, with no elliptic fixed points at level 32). Thus f is an integral functional on H_1(X,cusps;Z). Its restriction to any absolute class modulo p is well-defined; a nonzero evaluation proves the actual absolute class is nonzero, regardless of whether f itself has a boundary component.

For a/m=[a0;...;ar] write successive convergents P_j/D_j with P_-2=0,P_-1=1,D_-2=1,D_-1=0. The path from infinity to a/m is the sum of paths from P_(j-1)/D_(j-1) to P_j/D_j. Their determinants Δ_j=P_j D_(j-1)-P_(j-1)D_j are ±1. Multiplying the first column by Δ_j gives an SL₂(Z) representative with bottom row (Δ_j D_j,D_(j-1)). Thus the exact scalar is the sum of f on these bottom rows. This is not an approximation of a complex integral. The verifier enumerates every a with nonzero eta and a mod q≠0, and accumulates exactly the original weight times that scalar.

## 3. Certificate values

| p | q | g | f(C(137,q)) mod p | f(C(219,q)) mod p |
|---:|---:|---:|---:|---:|
|30269|60539|2|4249|24329|
|60083|120167|5|9380|25929|
|100043|200087|5|56021|50609|
|200033|400067|2|181470|78942|

All eight entries are nonzero. Two integer implementations were executed locally: one accumulated 48 Manin-symbol coefficients, then paired against the third integer nullspace vector of the Manin relations; the other uses the explicit f above and independently computes full convergent numerators and denominators, checking every determinant and endpoint. The latter returned exactly these eight values. Primality is checked by trial division and the generator by the two prime divisors of q−1. These are finite proofs for both original curves (both ordinary and supersingular p), not samples of other curves.

For comparison with the original common-conductor C_q, the unused Euler constants have magnitudes 2 and 4 or 8 at 3,73 and 20 or 24 at 137, respectively, and are units for every displayed p. Consequently both sign coordinates of the SAME original C_q are nonzero at all four q. Since n_q=p, ord(C_q)=p in these four cases. This supplies actual support at four specified large study primes, not an unbounded-support theorem.

## 4. Self-contained verifier (C++17)

Save this block as verify.cpp and run g++ -O3 -std=c++17 verify.cpp -o verify && ./verify. No library, network, floating point, or unverified numerical period is used in the computation. The sums fit signed 64-bit: M<=219*400067<9e7, each continued fraction has fewer than 50 terms (successive Fibonacci lower bound), each weight <200033; even the crude total bound <9e14 suffices. Products of modular exponentiation fit 64-bit. The displayed p,q,t are within the range checked.

~~~cpp
#include <array>
#include <cassert>
#include <cstdio>
#include <numeric>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
using I=int64_t;
int mod(I a,int m){int r=a%m;return r<0?r+m:r;}
int mp(I a,int n,int m){I b=1;for(;n;n/=2,a=a*a%m)if(n&1)b=b*a%m;return b;}
bool prime(int n){if(n<2)return false;for(int i=2;i<=n/i;i++)if(n%i==0)return false;return true;}
int leg(int a,int r){int z=mp(a%r,(r-1)/2,r);assert(z==0||z==1||z==r-1);return z==r-1?-1:z;}
int f[32][32];
void init(){for(int c=0;c<32;c++)for(int d=0;d<32;d++){
 if(!((c|d)&1))continue; pair<int,int> k={32,32};
 for(int u=1;u<32;u+=2)k=min(k,{u*c%32,u*d%32});
 for(auto z: {pair{1,6}, {1,10}, {1,11}, {1,13}, {1,14}, {1,18}, {4,1}}) if(k==z)f[c][d]=1;
 for(auto z: {pair{1,27}, {1,28}, {1,29}, {2,3}, {2,5}, {2,7}, {2,9}}) if(k==z)f[c][d]=-1;
 }
 for(int c=0;c<32;c++)for(int d=0;d<32;d++)if((c|d)&1){
  int e=mod(-c-d,32);assert(f[c][d]+f[d][mod(-c,32)]==0);assert(f[c][d]+f[d][e]+f[e][c]==0);
 }
}
int run(int p,int q,int g,int t){
 assert(prime(p)&&prime(q)&&q==2*p+1);
 assert(mp(g,2,q)!=1&&mp(g,p,q)!=1);assert(t==137||t==219);
 vector<int>w(q,-1),ch(t);I u=1;
 for(int k=0;k<q-1;k++,u=u*g%q){
  int j=k%p;int v=(I)j*(j-1)/2%p;assert(w[u]==-1);w[u]=v;
 }
 assert(u==1);for(int i=1;i<q;i++)assert(w[i]>=0&&w[i]==w[q-i]);
 for(int a=0;a<t;a++)ch[a]=t==137?leg(a,137):leg(a,73)*(a%3==0?0:a%3==1?1:-1);
 int M=t*q;I ans=0;
 for(int a=1;a<M;a++){
  int z=ch[a%t];if(!z||a%q==0)continue;
  int x=a,y=M,val=0;I P0=0,P1=1,D0=1,D1=0;
  while(y){
   int k=x/y,r=x%y;I P=k*P1+P0,D=k*D1+D0;
   I det=P*D1-P1*D;assert(det==1||det==-1);
   val+=f[mod(det*D,32)][D1%32];P0=P1;P1=P;D0=D1;D1=D;x=y;y=r;
  }
  assert(P1==a&&D1==M);ans+=(I)val*z*w[a%q];
 }
 return mod(ans,p);
}
int main(){init();for(auto a: {array{30269,60539,2,4249,24329},array{60083,120167,5,9380,25929},array{100043,200087,5,56021,50609},array{200033,400067,2,181470,78942}}){
 int x=run(a[0],a[1],a[2],137),y=run(a[0],a[1],a[2],219);
 assert(x==a[3]&&y==a[4]);printf("%d %d %d\n",a[0],x,y);fflush(stdout);
}}
~~~

## 5. Limitation and direction

The four successful p are fixed, so even simultaneous Frobenius realization via #84 R4/R5 gives only a fixed lower bound on the number of distinct factors in a single actual C_q. There is no proof here that the safe-prime family is infinite or that even an infinite such family would give nonzero coefficients at all or infinitely many members. Further repeated finite computation is not a substitute for a lower bound on the complete horizontal sum. This proof records actual arithmetic seeds, and leaves the main quantifier gap open.
