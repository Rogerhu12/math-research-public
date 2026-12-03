# R9 supplement — Two nonzero étale realizations of the fixed cross correspondence

**已证明的中间结论；不是原通常群的有限性结论。**

Use the fixed $H,C,P,Q,R,B_0$ and $\Gamma$ from [the explicit genus-three correspondence](R9-a-fixed-pure-angular-genus-three-correspondence.md). In particular $(\Gamma)_*([R]-[B_0])=2z(P,Q)$ with rational coefficients. For $p=7$ and $11$ separately, the integral étale Abel–Jacobi class of this **same** cycle is nonzero modulo $p$, and its image in
\[
 H^1\!\left(\mathbf Q,\,
 V_p(C)\otimes (V_p(E_{137})\otimes V_p(E_{219}))_{\rm angular}(-1)\right)
\]
is nonzero. Consequently $\Gamma$ has infinite order in $\mathrm {CH}^2((C\times E_{137}\times E_{219})_{\overline{\mathbf Q}})$. This statement concerns the correspondence itself. It does not determine its image on the specified rational divisor of $C$, the marked compact pairing, either first Hall derivative, or finiteness of either usual primary group.

## The specialized correspondence

Write $A=x(P), B=x(Q), L=(672/5)^3$, $r=137/A$, $s=219/B$. Use $q=47,79$. The six branch values of the double covers are distinct modulo each $q$, apart from the prescribed shared $0,\infty$. The tame biquadratic normalization has good reduction: locally at each branch it is a tame square root of a local parameter, after an unramified étale cover that splits the unit factors. All curves, maps and pointed Chow projectors used in $\Gamma$ extend at these primes. A pointed elliptic projector is $\pi_1=\Delta-O\times E-E\times O$, defined integrally. The angular projector uses only $1/2$. The involution on $C$ from the global calculation takes $B_0$ to the 2-torsion branch point $(-r,0)$, so it preserves the chosen base class after inverting 2. Thus at both coefficient primes $p$ the projected class lies in the angular lattice.

Put $m=219/137$ in $\mathbf F_q$. At both primes it is a square. Choose $\delta^2=m$ in $\mathbf F_q$, and write $\phi(X,Y)=(mX,m\delta Y)$ for the resulting isomorphism from the first original reduction to the second. On $E_{137}\times E_{219}$ intersect with the graph of $\phi\circ\mathrm{Fr}_q$, where $\mathrm{Fr}_q$ is the $q$-power endomorphism. This graph and the whole contraction are defined over $\mathbf F_q$; no quadratic trace is taken. Replacing $\delta$ by $-\delta$ negates the odd part of the shadow.

The contracted degree-zero divisor on $C$ is calculated by pulling the graph back to $H$ and pushing along $\rho:H\to C$, followed by the pointed projections. Applying $\pi_1(E_{137})\boxtimes\pi_1(E_{219})$ to the graph changes it by axis divisors. Indeed a pointed elliptic Hom graph has these corrections with coefficients its two projection degrees, as follows by restricting its two factors to their origins. Their pullbacks are supported over $t=\infty$. The $\pi_1(C)$ projection just centers the resulting divisor at $B_0$. The points of $C$ over $0,\infty$ are all killed by 4 for origin $B_0$: they are fixed by $(t,w)\mapsto(-t,w)$, whose action on the pointed elliptic group is $T\mapsto(-r,0)-T$. Thus these corrections and the two branch fibers may be discarded in the odd primary calculation.

Off $0,\infty$ the graph gives $Bt=m(At)^q$, hence $t^{q-1}=k=r/s$. Here $k\ne1$, so none of these points lies over $\pm r,\pm s$. The second equation gives $v=m\delta u^q$. Each of the $q-1$ distinct $t$-values lifts to precisely two graph points on $H$ with signs $(u,v)$ and $(-u,-v)$. Both map to the same point of $C$. Each intersection multiplicity is one: the $q$-power map has zero differential and the map $H\to E_{219}$ is unramified away from $t=\pm r$. Therefore the odd part of the shadow is the odd part of $2S$, with group origin $B_0$ and
\[
 S=\sum_{t^{q-1}=k} (t,h(t)),\qquad
 h(t)=\frac{m\delta\,A^{3(q+1)/2}}{L}\,
          t^{(q-1)/2}(t^2-r^2)^{(q+1)/2}.
\]
The formula uses $u^{q+1}=(A^3t(t^2-r^2))^{(q+1)/2}$. The sum is Frobenius-invariant.

## Exact finite-field calculation

Put $x=1/(t-r)$, $y=x^2w$, so $B_0$ is the point at infinity on
\[
 y^2=f(x)=(1+2rx)(1+(r-s)x)(1+(r+s)x).
\]
Write $c$ for the coefficient of $x^3$. The monic Weierstrass coordinates are $X=cx$, $Y=cy$. The table uses these coordinates for $S$.

| $q$ | $r,s$ | $m,\delta$ | $k$ | $m\delta A^{3(q+1)/2}/L$ | $(x,y)$ of $S$ | $(X,Y)$ of $S$ | order of $S$ | $\#C(\mathbf F_q)$ |
|---:|---|---|---:|---:|---|---|---:|---:|
| 47 | 14,21 | 4,2 | 32 | 31 | (22,18) | (44,36) | 7 | 56 |
| 79 | 67,10 | 46,21 | 62 | 10 | (60,21) | (77,23) | 11 | 88 |

A direct verification is included in [the polynomial calculation](verify_R9_original_angular_shadow.py). The initial divisor is given by
\[
 A_0=(rx+1)^{q-1}-kx^{q-1},\qquad B_0'(x)=x^2h(r+1/x)\bmod A_0 .
\]
Starting from $(A_0,B_0')$ replace $A$ by the monic part of $(f-B^2)/A$, then replace $B$ by $-B\bmod A$. This preserves the degree-zero divisor class because the finite divisor of $y-B$ consists of the represented points and the residual intersections, with its sole pole at the origin. At $q=47$ the final pair is $(x+25,18)$; at $79$ it is $(x+19,21)$. At $47$ the monic model reads $Y^2=X^3+22X^2+18X+4$; the first three multiples of $S$ are $(44,36),(11,24),(35,10)$ and $4S=(35,37)$. The tabulated group orders show that $2S$ is nonzero modulo 7 and 11, respectively. Adding any 2-primary corrections leaves each assertion unchanged.

## From reduction to the global étale class

For $T=T_p(C)\otimes T_p(E_{137})\otimes T_p(E_{219})(-1)$ the geometric tri-$h^1$ piece of the triple has cohomology only in degree three, with lattice $T$ after twist by 2. The Hochschild–Serre spectral sequence on the projected summand thus identifies its arithmetic degree-four cycle class with the integral Abel–Jacobi element in $H^1(G_{\mathbf Q},T)$, and similarly with $T/p$ coefficients. All three geometrical degree-one lattices are free, and Künneth introduces no torsion.

At the good prime $q\ne p$, smooth proper base change identifies the special and generic geometric lattices. The class extending over the good model is unramified, and its localization at $q$ is the inflation of the special-fiber class. The same is true modulo $p$; inflation $H^1(G_{\mathbf F_q},T/p)\to H^1(G_{\mathbf Q_q},T/p)$ is injective since the inertia action on $T/p$ is trivial. Cycle class maps commute with proper pushforward, intersection with the specialized graph, and the pointed projectors. On a degree-zero divisor of $C$ the degree-two cycle class projected to $H^1(G_{\mathbf F_q},C[p])$ is its Kummer class. Consequently the image of the specialized mod-$p$ class under contraction is the mod-$p$ Kummer image of the computed shadow, nonzero by the table. In particular the global mod-$p$ class and the integral class are nonzero. For the functoriality and specialization in this Frobenius-shadow argument see Ellenberg–Logan–Srinivasan, Propositions 2.10–2.11, Remark 7, and the proof of Proposition 3.3 [original paper](https://arxiv.org/pdf/2412.02015). The graph and the triple used here have been calculated for the original nonisomorphic rational factors.

For passage to rational coefficients, use a second good auxiliary prime $b$, taken inert in $\mathbf Q(i)$. At $b$ both original Frobenius polynomials are $X^2+b$. Their tensor after twist by $-1$ has eigenvalues $+1,-1$, each with multiplicity two. Thus $1$ is absent from $T/p$ whenever $p$ divides neither $b+1-a_b(C)$ nor $b+1+a_b(C)$. For $p=7$ choose $b=11$; the orders are $8,16$. For $p=11$ choose $b=19$; the orders are $24,16$. These counts are obtained by summing the quadratic character of the cubic model of $C$. It follows that $H^0(G_{\mathbf Q},T/p)=0$ in each case. Put $V=T\otimes\mathbf Q_p$. Since $(V/T)[p]\simeq T/p$, any nonzero invariant in the $p$-primary torsion module $V/T$ would, on multiplication by a suitable power of $p$, give a nonzero invariant of order $p$. Hence $H^0(G_{\mathbf Q},V/T)=0$. The long exact sequence of $0\to T\to V\to V/T\to0$ therefore makes $H^1(G_{\mathbf Q},T)\to H^1(G_{\mathbf Q},V)$ injective. Thus the computed nonzero integral class has nonzero rational image in both cases; no finite-generation assertion for the global cohomology group is needed.

If the underlying cycle were torsion over $\overline{\mathbf Q}$, a rational equivalence for a nonzero multiple would already be defined over a finite extension. Taking its norm would annihilate a nonzero multiple over $\mathbf Q$, contradicting either rational Abel–Jacobi calculation. This argument does not need a torsion-cycle injection and does not infer a rational Abel–Jacobi value from Chow non-torsion alone.

## Reproducibility

Run `python3 verify_R9_original_angular_shadow.py` in this directory (Python 3 with SymPy). The asserted residues and orders are fixed in the script, and each polynomial reduction verifies exact divisibility. A second rational-arithmetic calculation verifies the original points, the quartic-to-cubic map and the subtraction of the specified origin. The recorded execution and source hash are in the session log; these are local exact calculations, not a claimed GitHub Actions run.
