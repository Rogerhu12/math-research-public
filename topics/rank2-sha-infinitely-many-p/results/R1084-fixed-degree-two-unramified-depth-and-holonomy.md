# R1084：固定二度对应产生任意长真未分歧层及整闭轨角度

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**真未分歧深度、原导数的最大序读取及每圈单位角和已证明；全有权类和非零及主目标未完成。** 输入为固定E389与固定二度对应；辅助CM域随构造变化。每个固定p有无穷这样的辅助域，不等于已经得到无穷成功的研究素数p。

Keep E=389a1, and take sufficiently large good ordinary study primes p congruent to 7 mod 8 with a_p(E) not congruent to +-1 and full residual image. The degree-two auxiliary correspondence below is fixed across these primes. The same construction works with a split-wanted rational prime r distinct from p,389 for which (r/p)=1. We describe r=2. No squarefreeness sieve or conjecture about the p-class groups of imaginary quadratic fields is required.

1. Discriminants constructed with a primitive unramified ideal in their actual anticyclotomic quotient

For arbitrarily large integers j let n=p^j. Choose an odd integer s with
 |s|<2*2^(n/2), and v_p(s^2-4*2^n)=1.
One can simultaneously require that D=s^2-4*2^n is a nonzero square mod 389, and, if desired, a nonsquare unit mod one prescribed good odd auxiliary l distinct from 389,p. Indeed (2/p)=1, so a chosen nonzero root of s^2=4*2^n mod p admits p lifts mod p^2 of which exactly one still satisfies equality mod p^2. At 389 take s=a+2^n/a for a unit a with a^2 different from 2^n. At l take the trace of an element of F_(l^2) of norm 2^n outside F_l; the norm fiber has l+1 members and at most two of them are scalars. The Chinese-remainder modulus 2*p^2*389*l is fixed in j. The indicated archimedean interval eventually contains a representative for every such system. Additional finitely many local nonramification conditions at fixed primes can be imposed if compatible.

Write D=f^2 D_K with D_K the fundamental discriminant of K=Q(sqrt(D)). Here D equals 1 mod 8, is negative, and p does not divide f. Hence the maximal order has a split 2, split 389, ramified p and, if requested, inert l. The actual algebraic integer
  beta=(s+f sqrt(D_K))/2
has norm 2^n and odd trace s. Its ideal has support at just one of the two primes above 2: if both divided beta, its trace would be even. Thus (beta)=r^n for a degree-one prime r above 2 in the maximal order.

Let G=lim Pic(O_(p^i)) and I_w its wild unit subgroup, normalized by [1+sqrt(D_K)]. The Artin lift of r from its prime-to-p actual ideal satisfies, up to the common convention of inversion,
  n [r]=[beta at p] in I_w .
All other local discrepancies of the principal idele are units already quotiented away; the conductor at each finite stage is supported only at p. The class of beta at the ramified place is represented by 1+(f/s)sqrt(D_K) after dividing by the rational unit s/2. The angular logarithm of this element divided by that of 1+sqrt(D_K) is a p-adic unit, reducing to f/s mod p. In particular n[r] generates the entire wild Z_p in G. The order of r in B=Pic(O_K) is exactly n: it divides n by the displayed principal relation, and if it divided n/p then n[r] would be p times a wild element, contradicting its primitivity.

Let Gamma=G/G_tors, and I_w map onto p^e Gamma. From p^j[r]=unit times the chosen generator of p^e Gamma one obtains e>=j and v_Gamma([r])=e-j. Equivalently, G admits its actual unramified quotient Gamma_e of degree p^e, with r acting there in order exactly p^j. We do not assume e=j or that r generates the full class group, nor that B has no other p-primary cyclic factors. As j grows such K cannot belong to any fixed finite collection: the maximal class group contains elements of unbounded order. This is a construction of infinitely many auxiliary fields for each fixed p; distinct study primes are a separate requirement.

2. Returning finite digits to the genuine maximal-order points

The full-torsion trace X_0 of phi(x_1) is a maximal-order Heegner point over F_e, and Y_e=(1-alpha^-1)X_0. At the complete Gamma direction nu:B -> Z/p^e, the actual finite group identity in the previous result now gives
  -res_(F_e/K) Z_(0,K) = (1-alpha^-1) sum_(d in B) nu(d) phi(x_1^d) mod p^e
as Kummer classes at F_e. The full old trace is zero, so the choice of the common angular origin does not alter the expression. Thus at every constructed K at least j digits of the original study-prime derivative are readable entirely at conductor one. The unnormalized old point, every maximal-order class and the original 389 orientation are retained. There is no p-isogeny jet in this formula. Under infinite usual Sha for this p it is zero at the indicated precision, using the all-class-number proof; conversely a genuine nonzero specialization at any one of these digits suffices at this p.

3. A unit-valued sum around each genuine degree-two orbit

There is also an actual local integral normalization along any one of the r-orbits that the preceding construction forces. It is useful to specify its scope. Each maximal-order r-orbit has length n=p^j. Fix a finite wild relative precision b>=1. In the conductor-p^b children of each parent d_i=d r^i choose any one transverse line W_i, periodically in i, using W_n=W_0. Equivalently give each fiber a measure of mass one and use linear first angular means. For each successive genuine degree-two ideal isogeny A_i comparing the two parents, its prime-to-p action transports a transverse line to a transverse line. Take the relative index Delta_i of W_(i+1) against A_i(W_i) in that same target torus fiber, with generator [1+sqrt(D_K)]. This can be evaluated after reduction at the inert l by the true two-line determinant/logarithm ratio: in coordinates (1,theta) two transverse lines 1+s theta and 1+t theta have relative index lambda((t-s)/(1+(-D_K)st))/lambda(1) with lambda(T)=sum_(k>=0)D_K^k T^(2k+1)/(2k+1). The embeddings, markings, p-adic determinants and ramified order in both fibers are related by the actual A_i. There is no additive discrete log at a different prime in this definition.

The sum of the Delta_i is exactly the negative of the angular index of the return map around the entire orbit, since all intermediate starting lines cancel. That map is multiplication by beta up to a unit of the maximal order (only +-1), by (beta)=r^n. Depending on the single Artin convention the common sign is reversed; fixing A_i to be the quotient by r from the ideal lattice Lambda to r^-1 Lambda gives composite lattice beta^-1 Lambda and its canonical identification with Lambda by beta, so that
 sum_(i=0)^(n-1) Delta_i = -lambda(f/s)/lambda(1) mod p^b.
In particular this sum is the same p-adic unit on every r-orbit and at every b. Rescaling the Delta_i by this unit gives genuine total mass one on a cycle of cardinality p^j, without assigning the nonintegral constant 1/p^j to its members. Changing the chosen reference lines adds a telescoping coboundary and does not change the displayed sum. The argument remains valid for the actual angular means of mass-one reference measures because the constant mass is exactly one at every parent.

The unit in section 3 is a holonomy of the explicit ideal relation in the CM source. It is independent of the map phi. An individual degree-two cycle, its unit angular mass, or the existence of large unramified layers does not by itself yield nonvanishing of the full phi-weighted class-group sum in section 2. In particular, when different r-orbits have nonzero phi-mass, their relative initial nu-coordinates cannot be replaced independently. Those contributions remain part of the nonvanishing question.

## Scope of the cycle calculation

The old derivative formula uses [the actual full class-number quotient](R1084-all-class-numbers-horizontal-proper-class-trace.md), including its unramified initial layers and full finite torsion trace. The construction proves \(e\ge j\), not \(e=j\); it proves that the class of the selected degree-two prime has order \(p^j\), not that it generates the entire class group or an index-prime-to-\(p\) subgroup.

The angular identity on each cycle is a source-side holonomy identity. The modular values \(\phi(x_1^d)\) are still present in the complete class-group derivative. An independent change of angular origin on a cycle contributes its actual old \(\phi\)-mass, which need not vanish even though the sum of all old masses vanishes. Summing the first moment over all possible cycle origins instead introduces the cycle length \(p^j\); it cannot recover a primitive first moment modulo \(p^j\). Neither operation supplies the missing complete nonvanishing.

The displayed CRT construction and ideal relation are elementary algebraic proofs; no computation of a growing class group, squarefreeness assumption on \(s^2-4\cdot2^{p^j}\), or numerical class-number evidence is used.
