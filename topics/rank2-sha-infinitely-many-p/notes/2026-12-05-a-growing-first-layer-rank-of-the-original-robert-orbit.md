# A growing first-layer rank of the original Robert orbit

Let $E:y^2=x^3+17$ and retain the actual $g\in\mathbf Q(E)$ of [R1139](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), $dA=Mg\varpi$, $A=e_1\log U$, and $\varpi(D)=1$. Let $d$ be the number of geometric poles of $g$. They are simple, with nonzero residues. At every sufficiently large ordinary split prime $p$ the reductions remain distinct and simple, $M$ is a unit, and the good elliptic curve is ordinary. Put
$$
 J_p=\{0\le n<p: D^n g(O)\not\equiv0\bmod p\},\qquad r_p=|J_p|.
$$
Then
$$
 p\le d(r_p+1)+r_p+2d\,r_p(r_p+1).
$$
In particular $r_p\gg_g\sqrt p$. Moreover the $\mathbf F_p$-linear span of the actual $A([a]T)\bmod p$ inside $\mathcal O_{K_\mathfrak p(T)}/p$ has dimension at least $r_p-2$. These are genuine eigendirections of the original Robert-translate orbit. The estimate does not force an indicated eigencharacter, in particular the single $\omega_p$-character used for the usual Sha criterion.

**A multiplicity bound in the ordinary special fibre.** Work over $\overline{\mathbf F}_p$, and consider the smooth projective surface $X=E\times\mathbf P^1_W$. The vector field $\mathscr D=D+\partial_W$ is regular on $X$, since the usual affine derivation $\partial_W$ extends to $\mathbf P^1$ with a double zero at infinity. On the affine $W$ chart its $p$th iterate is $hD$ for a nonzero scalar $h$: the two summands commute, $\partial_W^p=0$, and the $p$th power of an invariant vector field is an invariant vector field, nonzero for an ordinary elliptic curve. In this example one can see nonvanishing directly from the $p$-series or the Cartier operator on $\varpi$, whose scalar is the ordinary Hasse invariant. A reduced irreducible curve meeting this affine chart cannot be invariant under $\mathscr D$. Otherwise its ideal at the generic point would be preserved under both $\mathscr D$ and $\mathscr D^p$, hence under $D$ and $\partial_W$. The latter vectors are independent there and cannot both be tangent to a smooth curve at its generic point.

Use an integral parameter $t$ of $E$ at $O$, write $\varpi=B(t)\,dt$, and set $W_0(t)=\sum_{1\le j<p}b_{j-1}t^j/j$ where $B(t)=\sum b_{j-1}t^{j-1}$. The graph $\Gamma:t\mapsto (t,W_0(t))$ has tangent derivation $B(t)^{-1}d/dt$ agreeing with $\mathscr D$ along the graph modulo $t^{p-1}$. Multiplication by $W_0$ improves this to agreement modulo $t^p$ with the Euler operator in $W_0$, since $W_0(0)=0$, $W_0'(0)$ is a unit and $W_0'=B+O(t^{p-1})$. In that coordinate the coefficients of $g$ through degree $p-1$ are $(D^n g)(O)/n!$, by differentiation up to degree strictly below $p$.

If $r_p=p$ there is nothing to show. Otherwise form the rational function
$$
 F(P,W)=\prod_{n\in J_p}(W\mathscr D-n)\,g(P).
$$
The factors commute because each is a polynomial in the same operator. Its restriction to the graph has order at least $p$: the Euler factors kill every surviving monomial modulo $W_0^p$. The function $F$ is nonzero, since its coefficient of $W^{r_p}$ is $D^{r_p}g$, which has a nonzero polar term of order $r_p+1$ at every simple pole of $g$; the factor $r_p!$ is a unit. It has $W$-degree $r_p$ and its poles on $E$ have order at most $r_p+1$ at each old pole. Therefore its zero divisor has bidegrees at most $A_0=d(r_p+1)$ and $B_0=r_p$, counting multiplicities. This follows equally by realizing $F$ as a section of the corresponding external-product line bundle; this changes no zero multiplicity at $(O,0)$.

For an irreducible component $C$ through $(O,0)$, take a local equation $f_C$. The value $\mathscr D f_C$ restricted to $C$ defines a global section of $\mathcal O_X(C)|_C$: changing the local equation by a unit multiplies its restricted derivative by the same unit. This section is nonzero by non-invariance. Its zero divisor on $C$ has degree $C^2=2a_C b_C$ for the two bidegrees $a_C,b_C$; the product formula for self-intersection holds since the Picard group of $E\times\mathbf P^1$ is the sum of the two pullbacks. At the center put $\nu_C=\operatorname{ord}_t(f_C|_\Gamma)$, allowing infinity. Along $\Gamma$, both $f_C$ and $\mathscr D f_C$ vanish modulo $t^{\min(\nu_C,p)-1}$, by the tangent agreement. The local ring of $X$ maps surjectively to $\overline{\mathbf F}_p[[t]]/(t^{\min(\nu_C,p)-1})$ after completion, with $f_C$ and its derivative in the kernel. Thus the local intersection length, hence the degree of the section's zero divisor, is at least $\min(\nu_C,p)-1$. Consequently $\min(\nu_C,p)\le1+2a_C b_C$, also when $\nu_C\ge p$.

Sum over the components with their multiplicities $m_C$. All bidegrees are nonnegative and $a_C+b_C\ge1$ for nonzero curves. Since the graph order of $F$ is at least $p$,
$$
 p\le\sum_Cm_C\min(\nu_C,p)
 \le A_0+B_0+2A_0B_0 .
$$
This proves the asserted quantitative bound, including repeated components without an assumption of squarefreeness.

**The actual local orbit.** Let $e=p-1$, let $T$ generate the formal $E[\pi]$, and identify the primitive integer order modulo $p$ with $\mathbf F_p[t]/(t^e)$ by $t=t(T)$, an Eisenstein uniformizer. Its regular parameter $\bar W=W_0(t)$ gives the same truncated ring. For each $a\in\mathbf F_p^\times$ one has $W_0([a]T)\equiv a\bar W\bmod p$: the integral formal multiplication by an integer representative has this identity through degree $p-2$, by the characteristic-zero formal logarithm. In evaluating $A=e_1\log U$ modulo $p$ on the primitive layer only its integral low terms contribute. Indeed $U-1$ has integral contact five and every summand $(U-1)^j/j$ with $p\mid j$ has valuation at least $5j/e-v_p(j)>1$. The rest are convergent integral series there. Therefore
$$
 A([a]T)\equiv M\sum_{0\le n\le p-3}
 \frac{(D^n g)(O)}{(n+1)!}\,a^{n+1}\bar W^{n+1}\pmod p .
$$
The exponents $1,\ldots,p-2$ are pairwise distinct modulo $p-1$. Finite Fourier inversion over $\mathbf F_p^\times$ separates every nonzero displayed monomial, yielding precisely $|J_p\cap[0,p-3]|$ independent local dimensions. Each $A([a]T)$ belongs to the completed span of the logarithms of the fixed original Robert units by the $\mu_6$ projection. The bound is on this actual local span. A lower bound for its dimension alone gives no valuation upper bound on the one prescribed complete eigensum.

## Sources

- [R1139, the fixed rational unit and its projected logarithmic differential](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md).
- [R1142, the complete original ramified logarithmic eigensum](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md).
