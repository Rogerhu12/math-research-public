# The first correction to the parent isogeny and the fixed moments of the complete marked primitive

Fix a sufficiently large inert prime $p$ and write $h=(p+1)/3$, $M=ph$, $n=h-2$. Use $v=-4t^3/27$ on $E_t:y^2=x^3+tx+1$. For a cyclic subgroup $C$ of $E_0[p^2]$ of order $p^2$, write $b=v(E_0/C)$ and $b_1=v(E_0/pC)$. The period-zero identification gives $L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b)$, with degrees $h,M$ over $\mathbf Q_p$. The two elements are uniformizers. The child and parent are related by an actual cyclic $p$-isogeny. They are zeros of the first two period factors $B,A$ respectively. We use the fixed periods $A(0)=B(0)=1$ and the fixed functions
$$
 W=(1-v)^{-1},\quad U=A/B,\quad H=W/B^2=(1-3\theta)U,\quad
 C_0=H/U,\qquad \theta=v\,d/dv .
$$
Let $c$ denote the residual unit $p[v^h]A\bmod p$. The identity for $H$ gives $H_h=-c\bmod p$ since $1-3h=-p$ and $pU_h\equiv c\bmod p$. Here and below subscripts on fixed functions denote Taylor coefficients. The original marked source has $F_2=t^6f_2(v)$ with all six terms and the full conductor-90 orbit. Put $R=f_2WA/B^2$, $T=(3\theta+5)^{-1}R$, $\mathfrak P=C_0T$. The prior identification gives $\mathfrak P_n=\tau_p N_p(0)^2\bmod p$ with its specified unit $\tau_p$. The construction and both normalizations are in [the exact period-zero tower](2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md) and [the single coefficient of the complete marked primitive](2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md).

We compute the first correction to $b^p$ in $b_1$ and use it to express an entire reverse Hankel matrix of $\mathfrak P$ by the same degree-$p$ trace on each parent. Its original entry has Taylor index $(p-5)/3$.

## The parent coordinate from the integral isogeny correspondence

Let $P(V)\in\mathbf Z_p[V]$ of degree $<M$ satisfy $P(b)=b_1$. The prior calculation of the two differents shows that its reduction belongs to $\mathbf F_p[V^p]$ and starts in degree $p$. Write $d=1728$, $j(V)=-dV/(1-V)$, and form the symmetric polynomial
$$
 \Psi(V,Y)=d^{-(p+1)}(1-V)^{p+1}(1-Y)^{p+1}
               \Phi_p(j(V),j(Y)).
$$
Its coefficients lie in $\mathbf Z_p$. Kronecker's congruence gives
$$
                \Psi(V,Y)\equiv(Y-V^p)(Y^p-V)\pmod p .
 \tag{1}
$$
One can see the two factors by reducing the $p+1$ Tate parameters $q^p,\zeta_p^i q^{1/p}$ in the product defining the modular polynomial. The resulting two factors in the $j$-coordinates are $(X^p-Y)(X-Y^p)$. Substitution gives (1), using $d^{p-1}=1\bmod p$. See [Kaneko and Zagier, p. 124](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/17Atkin.pdf#page=28).

The equations $\Psi(b,b_1)=0$ and $P(V)^p=0$ in $\mathbf F_p[V]/V^M$ give $V(P(V)-V^p)=0$ there. The only possible error is supported in degree $M-1$, which is prime to $p$ and absent from $P\bmod p$. Thus $P(V)=V^p+pL(V)$ with $L\in\mathbf Z_p[V]$, $\deg L<M$. Substituting in $\Psi$ once more and dividing by $p$ gives
$$
                 V L(V)=\Psi(V,V^p)/p\pmod{p,V^M}.
 \tag{2}
$$
The numerator on the right is divisible coefficientwise by $p$ over $\mathbf Z_p$, by (1). Indeed the partial derivative in $Y$ on the indicated graph reduces to $V^{p^2}-V=-V$ in this quotient. In particular (2) determines all coefficients of $L\bmod p$ through degree $M-2$.

Let $D_1(V)=V^h+p e(V)$ be the monic polynomial of $b_1$, with $\deg e<h$. We have the exact identity $\Psi(V,0)=c_0D_1(V)^3$, $c_0\in\mathbf Z_p^\times$, $c_0\equiv1\bmod p$. In fact the $p+1$ lines on the central curve give the $h$ distinct parents, each with multiplicity three by the rotations; the leading coefficient and the assertion about $c_0$ follow from (1). Symmetry now gives $\partial_Y\Psi(0,0)\in p^3\mathbf Z_p$. Through degree $p$ the difference $\Psi(V,V^p)-\Psi(V,0)$ has just the possible term $V^p\partial_Y\Psi(0,0)$. Also $3h=p+1$. Hence (2) yields
$$
           L(V)=3V^{2h-1}e(V)\pmod{p,V^p}.
 \tag{3}
$$

It remains to determine $e$ in this whole window. On a closed disk with $v_p(v)\ge1/(8h)$ the quotient $A_*(v)=pA(v)/D_1(v)$ is analytic. The only roots removed are the entire first set of roots of $A$. The Newton edge of $pA$ on the outside circle is the $h$-term with unit coefficient; the Gauss valuation of $D_1$ there is also $1/8$. Thus the Gauss valuation of $A_*$ is zero. Its coefficients through degree $2h$ are integral, since their valuations are integers and are at least $-2h/(8h)$. At degrees $h+j$, $0\le j<h$, the equation $D_1A_*=pA$ then gives $(A_*)_j=c B_j\bmod p$. Indeed in the recurrence for $A_{h+j}/A_h$ the two numerator parameters become $5/12,11/12$ modulo $p$ and the denominator parameters become $1,4/3$. All the latter factors are units through this window. At degrees $j<h$ the very same factorization gives $A_j=(eA_*)_j$ exactly. We obtain
$$
 \boxed{\displaystyle
     \frac{P(V)-V^p}{p}=\frac3c\,V^{2h-1}U(V)\pmod{p,V^p}.}
 \tag{4}
$$
All the needed $U$-coefficients have index $<h$. The precision of (4) includes the coefficients of $V^{2h},\ldots,V^{p-1}$ in the actual wild correction.

## Normalized relative traces of low powers

Decompose $L(V)=\sum_{s=0}^{p-1}V^sL_s(V^p)$. Since $b^p\equiv b_1\bmod p$, the monic minimal polynomial of $b$ over $L_1$ is congruent modulo $p^2$ to
$$
            X^p-b_1+p\sum_{s=0}^{p-1}X^s L_s(b_1).
$$
This congruence holds coefficientwise. Evaluating this monic approximate polynomial at $b$ gives a multiple of $p^2$, and $1,b,\ldots,b^{p-1}$ is an integral basis over $\mathcal O_{L_1}$. The latter follows from $\mathbf Z_p[b]=\mathcal O_{L_2}$ and monic division over $\mathcal O_{L_1}$. Newton's identities, applied successively for $1\le j<p$, therefore give
$$
   \operatorname{Tr}_{2/1}(b^j)/p=-j L_{p-j}(b_1)\pmod {p\mathcal O_{L_1}}.
 \tag{5}
$$
In these identities the intermediate products of a nonleading coefficient and a smaller positive trace are divisible by $p^2$.

For $Q\in\mathbf Z_p[V]$ with $\deg Q<p$ put $\Lambda_p(Q)=\operatorname{Tr}_{2/1}Q(b)/p\bmod b_1$. Formula (5) proves the required integrality before reduction. By (4) it gives
$$
 \Lambda_p(Q)=Q(0)-\frac3c\sum_{j=1}^{h} j Q_j U_{h-j}
              =-\frac1c [v^h]Q(v)H(v).
 \tag{6}
$$
For $j>0$ and $k=h-j\ge0$ we have $3j U_k=H_k+pU_k$ and $U_k$ is integral. The contribution with $j=0$ uses $H_h=-c\bmod p$ separately. In particular the nonintegral $U_h$ is never reduced. Formula (6) also applies to the previous exterior trace's weight after subtracting its constant $1/p$. For $D_p(V)=\sum_{j=0}^n(C_0)_j V^j/(p-3j)$ it gives
$$
          \Lambda_p(D_p-1/p)=c^{-1}\sum_{j=1}^n (C_0)_j U_{h-j}.
$$
The full weighted residue of $R$ involves a further factor depending on the child.

## A fixed moment for the original endpoint

Use the one fixed rational-coefficient germ
$$
       Q_\infty(v)=v^2\,\mathfrak P(v)/H(v)=v^2\,T(v)/U(v)
$$
and let $Q_p$ be its truncation through degree $h$. Its coefficients are integral: $U$ is an integral unit through $n$, and $T$ is integral through $n$, including $T_n=R_n/p$. For $0\le i,j\le n$ we have $\deg V^{i+j}Q_p\le3h-4=p-3$. Applying (6) gives the simultaneous formula
$$
 \boxed{\displaystyle
   \frac1p\,\operatorname{Tr}_{2/1}\!\bigl(b^{i+j}Q_p(b)\bigr)
       \equiv -c^{-1}\mathfrak P_{n-i-j}\pmod {b_1},\qquad
        0\le i,j\le n.}
 \tag{7}
$$
Negative subscripts are read as zero. In particular the $(0,0)$ entry is $-\tau_p N_p(0)^2/c$. The actual full marked source thus gives an integral child weight of degree $h$ reading the native endpoint at index $n=O(p)$. All the shifts use that same weight on the same $p$ children. The reverse diagonal of (7) is the nonzero constant $-c^{-1}\mathfrak P_0=-c^{-1}f_2(0)/5$. Consequently this reverse Hankel matrix retains full residual rank even when the corner vanishes. A rank constraint on fixed near-principal minors would need additional identities involving the higher parent digits or further coefficients of the marked source.
