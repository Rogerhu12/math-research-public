# Prescribing every finite local test after fixing the coefficient prime

This strengthens the order of quantifiers in the [global obstruction with local CM comparisons](R2119-a-global-obstruction-with-prescribed-local-comparisons-to-one-cm-curve.md). All its curves, explicit points, exact two-prime denominator and reciprocity exclusion use the same notation below. Its §5 allows the examples to avoid every rational prime-degree isogeny. In the theorem proved there the finite set was chosen first. We now prove that a fixed positive-density set of coefficient primes suffices uniformly for every subsequently chosen finite set; there is still no assertion of simultaneous agreement at all places.

## The fixed auxiliary curve

There is an absolute $P_0$ such that one can first fix any $p>P_0$ in the positive-density Frobenius set of §2 and only then specify an arbitrary finite set $S$, including primes $v\equiv1\bmod p$. The theorem, and the deletion of rational prime-degree isogenies, hold in this order. In particular all primes in an interval of any prescribed finite length depending on $p$ may be tested. One can also request agreement, up to the fixed quadratic twist, on any prescribed finite torsion group at the places in $S\cup\{p\}$, by taking a smaller neighborhood of the same invariant 8000. The conclusions at the two denominator primes are at level $p$.

Here is an absolute auxiliary curve for the primes for which $p$-th powers may not fill the local unit group. Keep $A_0=125/108$ and write $U(h)=(2h^2-3)^3/F(2h^2-3)$. At a prescribed $v$ require $\ell$ close to $4/q$. At the exact value $4/q$ one has

$$
 Z=q^{p-2}(4/q)^p=\frac{L^2}{q^2}
    =\frac{(2h-3)^2}{(2h+3)^2},\qquad z=\frac{12h}{4h^2+9}.

$$
Thus the needed equation on the conic and the $h$-line is

$$
 V(t)=W(h),\qquad
 W(h)=A_0+(U(h)-A_0)\frac{(4h^2+9)^2}{144h^2}.

$$
It is defined over $\mathbf Q$, independently of $p$. Its projective normalization is geometrically integral.

To prove this, write $S_0=t^2$, $X=H_1=1+1/(S_0(S_0+1))$. Equivalently,
$
 V=\frac{(S_0^2+S_0+1)^3}{(S_0-1)^2(S_0+2)^2(2S_0+1)^2}.
$
The map from the conic to the $S_0$-line has geometric degree four and is obtained by adjoining $\sqrt{S_0}$ and $\sqrt{(S_0+1)/2}$. It has index two over $0,-1,\infty$ and is unramified elsewhere. The quadratic map $S_0\mapsto X$ ramifies at $-1/2,\infty$; their images are $-3,1$. Therefore the degree-eight map to $X$ has uniform indices $2,2,4$ over $X=\infty,-3,1$, respectively. Finally $X^3/F(X)$ has a triple zero at $0$, has the fiber $X=1,\infty$ of multiplicities $1,2$ over $1/4$, and has poles $3/2,-3$ of multiplicities $2,1$. There is no other ramification. It follows that the full degree-24 map from the conic by $V$ has uniform ramification indices $3,4,2$ over $0,1/4,\infty$. Its geometric Galois closure has the same indices, the least common multiples of the respective branch cycles. For its group $G$ and genus $g'$, Riemann–Hurwitz gives $2g'-2=-|G|/12$. Consequently $g'=0,\ |G|=24$, and the original degree-24 cover is already geometrically Galois.

The map $W$ has degree ten: its poles at $0,3/2,-3/2,\infty$ have respective orders $4,2,2,2$, as follows from $F(2h^2-3)=2h^2(4h^2-9)^2$ and $A_0\ne1/4$. Since three does not divide ten, some preimage of 0 under $W$ has multiplicity prime to three. Also $W-1/4$ has a simple geometric zero: at $h=2\bmod11$ there is no pole and $W(2)=3=1/4\bmod11,\ W'(2)=4\bmod11$, so Hensel lifting suffices. The geometric monodromy subgroup of the pullback therefore contains an order-three inertia element and an order-four inertia generator. This uses the elementary tame base-change formula $e\mapsto e/\gcd(e,m)$ at a point of multiplicity $m$. Its order is divisible by 12. If it were proper, it would have index two in $G$. The corresponding quadratic intermediate cover of the $V$-line would be unramified over 0 (odd inertia) and over $1/4$ (the subgroup contains a conjugate of an inertia generator and is normal). With at most the single branch place $\infty$, such a connected quadratic cover of the geometric projective line cannot exist. This proves surjectivity of monodromy, and hence geometric integrality of the fiber product.

Remove the finite boundary on this fixed curve where the conic or the rational formulas degenerate, including the zeros and poles of $h(2h-3)(2h+3)(4h^2+9)(U-A_0)(V-A_0)$, and the zeros of $t s$ and of $z(1-z)(1+z)$. All these quantities are nonconstant or generically nonzero; the open curve is nonempty. By spreading out its smooth projective model and the boundary, there is a fixed absolute constant $C$ such that every $v>C$ has a smooth residue point in this open. Precisely, exclude the finite primes of bad reduction and non-geometrically-integral fibers, and use $v+1-2g\sqrt v$ larger than the degree of the removed finite divisor. A smooth residue point lifts to a $\mathbf Q_v$-point $(t_v,s_v,h_v)$ on the auxiliary curve.

For each $v\in S,\ v>C,\ v\ne p$ choose such a point. Impose $(t,s)$ sufficiently close to $(t_v,s_v)$ on the conic and $q$ sufficiently close to $L(2h_v+3)/(2h_v-3)$; the latter is a unit. Once $q$ is fixed, impose $\ell$ sufficiently close to $4/q$, also a unit. Continuity of the formulas approximates 8000 to any prescribed $v$-adic precision. No extraction of a $p$-th root at these places is necessary. The open-curve conditions ensure that $U,V$ are integral there and these places do not add denominator requirements. For the remaining $v\le C$ choose $P_0>\max(C,2000)$, so the explicit local analysis of §2 applies exactly as before. The prescription at $p$ is unchanged. All additional requirements are unit CRT progressions on the same $q,\ell$, and the maximal abelian intersection calculations of §3 continue to apply even if the enlarged cyclotomic modulus has degree divisible by $p$. This proves the stated order of quantifiers.