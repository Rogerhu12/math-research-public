# Exact cancellation at each pole in the full-precision angular condition

**Theorem (proved).** The integral identities of [the angular Hilbert measure theorem](R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md) and [its extension up to the scalar directions](R2119-full-precision-hilbert-identities-arbitrarily-close-to-the-scalar-directions.md) hold for arbitrary denominators of $j$. Retain the good supersingular reduction after at most a quadratic twist at $p$ and full residual nonsplit normalizer image. At each rational prime $l\ne p$ the total Hilbert exponent over its places in the full division field vanishes separately. This includes every pole, with no additional hypothesis on its order.

Put $N=p^d$, $P=P_d$, $Q=\alpha P$ using the fixed local Cartan identification at $p$. Let $\alpha\in\mathcal O^\times$, $k=v_p(\alpha-\bar\alpha)<d$. Write $\alpha=a+p^k\tau$ with $a\in\mathbf Z_p$ and $1,\tau$ a $\mathbf Z_p$-basis of $\mathcal O$. Then $P,R=\tau P$ are a basis of global torsion points and $Q=[a]P+[p^k]R$. Take inputs $f_m(P),f_n(Q)$ with $m(m^2-1),n(n^2-1)$ both $p$-units. Choose positive representatives $m,n\ge2$ modulo $N$. Put $H=\mathbf Q(E[N])=K(E[N])$, since the outer sign already occurs modulo $p$, and $G=\operatorname{Gal}(H/\mathbf Q)$.

## 1. An integer slope identity

For $t\bmod N$ put $|t|_N$ equal to the absolute value of its centred representative and set
$$
        A_{m,d}(t)=N-6\min(|t|_N,|mt|_N).
$$
At nonzero classes take $s_{m,d}(t)$ to be the slope of this piecewise linear function on $\mathbf R/N\mathbf Z$. There are no ties as $m\pm1$ are units, and no half-period issue since $N$ is odd. The slope is odd and takes values in $\{\pm6,\pm6m\}$. Set $s_{m,d}(0)=0$ and let $s_{m,0}=0$ on the one-element group. Then
$$
 A_{m,d}(t)\equiv t s_{m,d}(t)\pmod N,\quad
 s_{m,d}(pt)=s_{m,d-1}(t),\quad
 \sum_{t\bmod p^d,\ t\equiv u\bmod p^j}s_{m,d}(t)=s_{m,j}(u)
                              \quad(0\le j\le d).                   \tag{1}
$$
The first two follow from the centred representatives. For the last use $B_1(x)=\{x\}-1/2$ off the integers and zero there, and $B_2(x)=\{x\}^2-\{x\}+1/6$. At $x=t/N$ the slope is $-6$ times
$$
  (m+1)B_1((m+1)x)+(m-1)B_1((m-1)x)-2B_1(x)-2mB_1(mx).
$$
Indeed $B_2(x+y)+B_2(x-y)-2B_2(x)-2B_2(y)=2\min(\|x\|,\|y\|)-1/3$, where the norm denotes distance to the nearest integer. Expand on $0\le y\le x\le1/2$ and use symmetry and periodicity. Differentiate after substituting $y=mx$ at the nonzero classes. At zero the expression with $B_1$ vanishes. Summation gives (1) by the distribution of $B_1$, since $1,m,m+1,m-1$ all permute the relevant lifts.

It follows, **in the integers**, that
$$
     \sum_{\substack{b,c\bmod p^d\\ (b,c)\ {\rm primitive}}}
              s_{m,d}(b)s_{n,d}(ab+p^kc)=0.                        \tag{2}
$$
In the unrestricted sum at fixed $b$ each second argument congruent to $ab$ modulo $p^k$ occurs $p^k$ times. Applying (1) twice gives $p^k\sum_{u\bmod p^k}s_{m,k}(u)s_{n,k}(au)$. The sum over rows divisible by $p$ equals the unrestricted sum at depth $d-1$, by (1) again. Its value is identical since $k\le d-1$. Subtract to obtain (2).

## 2. Two nonhorizontal labels

If $j$ is integral at $l$, the two inputs are units by §4 of the angular theorem. Otherwise fix a local embedding at $l$ with decomposition group $D\subset G$. All places above this rational prime, including both Cartan-field places when it splits, correspond to $D\backslash G$. Adjoin to the local completion a splitting field for the Tate equation of degree at most two and call the resulting field $M$. Restriction multiplies Hilbert exponents by the same unit modulo $N$. Write $q_T$ for the Tate parameter, $T^N=q_T$ and $\zeta$ for a primitive $N$th root of unity. They lie in $M$ since it contains all $N$-torsion on the split Tate equation. Let $v$ be the integral valuation of $M$.

For $g\in G$ write the columns of $gP,gR$ in the fixed Tate basis $(\zeta,T)$ as $(x,b)^t,(y,c)^t$ modulo $N$. Then $gQ$ has column $(z,e)^t=(ax+p^ky,ab+p^kc)^t$. For $b\ne0$ the leading formula modulo principal units is
$$
               f_m(gP)\sim T^{A_{m,d}(b)}\zeta^{\,x s_{m,d}(b)} .    \tag{3}
$$
Indeed after inversion if necessary the positive exponent is $|b|_N<N/2$ and the leading term of the Tate $x$-coordinate is the label itself. For $gP,[m]gP$ the two positive exponents are unequal. The smaller exponent selects the corresponding sign and multiple of $x$ on the root of unity, and $\Delta\sim q_T$. This gives (3), with the analogous formula for $gQ$ if $e\ne0$.

Use the global root $e_N(P,R)$, which at the embedding indexed by $g$ becomes $\zeta^{u(xc-yb)}$ with one fixed unit $u$ by the alternating Weil pairing. For $b,e\ne0$ the tame formula applied to (3) cancels the powers of $T$ and the sign is an $N$th power. Before raising to $(|\kappa_M|-1)/N$ the remaining exponent of $\zeta$, up to a fixed reciprocity convention, is congruent modulo $N$ to
$$
 \begin{aligned}
 v(T)(x s_{m,d}(b) A_{n,d}(e)-z s_{n,d}(e) A_{m,d}(b))
       &\equiv v(T)(xe-zb)s_{m,d}(b)s_{n,d}(e)\\
       &= v(T)p^k(xc-yb)s_{m,d}(b)s_{n,d}(e).
 \end{aligned}
$$
Here $\kappa_M$ is the residue field. Measuring in the transported global root therefore leaves a constant independent of $g$ times $s_{m,d}(b)s_{n,d}(e)$, with $p^k$ retained in the constant.

The integer product of slopes is unchanged on each left $D$-coset, since the local Tate representation acts on the second row by at most a simultaneous sign. Over $G$ this row runs equally often through every primitive row. Indeed the fixed change of basis is right multiplied by $G$ in the basis $P,R$. The local Cartan at $p$ acts transitively on primitive covectors by the perfect trace pairing of the unramified quadratic ring. Hence (2) gives zero over $G$, counting the horizontal cases with slope zero. Dividing the **integer** sum by $|D|$ gives zero on the set of cosets. This does not require $|D|$ to be invertible modulo $p$.

## 3. The two horizontal sets

If $b=0$, $c$ is a unit and $e=p^kc\ne0$. The valuation of $f_m(gP)$ is $Nv(T)$, because the nonidentity roots of unity for the two points remain distinct up to inversion, and the leading coordinate $z/(1-z)^2$ separates these classes. Thus in the tame formula the unit part of the second input has no effect.

Take the actual local reflection at $p$ fixing $P$ and acting on the Cartan labels by $\beta\mapsto\bar\beta$, as in [the scalar generator theorem, §2](R2119-a-single-integral-generator-for-the-entire-scalar-hilbert-measure-test.md). Its restriction $r$ to $H$ has determinant $-1$ and
$$
                rR=[\operatorname{Tr}(\tau)]P-R,\qquad
                rQ=[\operatorname{Tr}(\alpha)]P-Q .
$$
Right multiplication by $r$ permutes the cosets with $b=0$. It keeps $(x,0)$ unchanged, replaces $c$ by $-c$, and takes $(z,e)$ to $(\operatorname{Tr}(\alpha)x-z,-e)$. Thus the first input is fixed and the valuation of the second input is unchanged. The local symbol in the fixed root stays the same and the transported global root is inverted. This cancels every pair of exponents, with any fixed coset giving zero since $N$ is odd.

If $e=0$ then $b\ne0$. Take the reflection $r'$ fixing $Q$, given by $\beta\mapsto(\alpha/\bar\alpha)\bar\beta$. It has determinant $-1$ and
$$
 r'P=[\operatorname{Tr}(\alpha^{-1})]Q-P,\qquad
 r'R=[\operatorname{Tr}(\tau/\alpha)]Q-R .
$$
This keeps $(z,0)$ fixed, changes $c$ to $-c$ and sends $(x,b)$ to $(\operatorname{Tr}(\alpha^{-1})z-x,-b)$. The second input has fixed valuation $Nv(T)$ and the valuation of the first is unchanged, so the same cancellation applies. The two horizontal sets are disjoint since $k<d$.

This proves the theorem at each pole. In particular the right side of (11) in the angular theorem is zero at every depth for the independent directions. For the near-scalar disks use the same calculation at each $d\ge h+k$ and pass to the limit as in the near-scalar theorem. Thus the full family of weighted identities, equivalently the one self-pairing in the scalar generator theorem, is necessary for the actual curve regardless of the denominator.
