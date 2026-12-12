# Pairwise gcd heights and finite support on totally split primes at high original height

Use the retained profiles, modular curve and notation of [the horizontal theta theorem](R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor.md). Let $\mu$ be the $j$-degree and write $B_{\rm prod}$ for the explicit right side of its (1), with a sufficiently large absolute constant. Define
$$
      \delta_p=C/r+C B_{\rm prod}/\mu .
$$
This tends to zero for all retained profiles and is $p^{-1/2+o(1)}$ for $r\asymp\sqrt p$. At the original rational point let $W_m=s_m/\Delta_E^2$ in the weight normalization of [the individual theta evaluations](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md), defined over $F=K\mathbf Q(E[2])$. This definition and the following theorem apply also to nonintegral $j(E)$. A place over $q$ uses $v(q)=1$ and $d_v=[F_v:\mathbf Q_q]/[F:\mathbf Q]$. At infinity use normalized real or complex local degree. Set $H=h(j(E))\gg p$.

**Theorem (proved).** For any two distinct even marks $m,n$, the sum of all their common positive finite valuations times $d_v\log q$, plus all the common positive archimedean quantities $\min(\log^+|W_m|_v^{-1},\log^+|W_n|_v^{-1})d_v$, is at most
$$
                 \delta_p H+O\big(p^2\sqrt{(H+1)\log(2p)}\big).       \tag{1}
$$
For every free mark $m$, and its swapped partner $Sm$, the positive finite valuation mass of $R=W_m/W_{Sm}$ over rational primes totally split in $F$ is at least
$$
                 2H-O\big(\delta_p H+p^2\sqrt{(H+1)\log(2p)}\big).    \tag{2}
$$
This includes $2$ if it splits completely. All contributing places are of potential good reduction for the original $E$. The entire height $h(R)$ is at most $2H+O(\log p)$, so (2) captures all but $o(H)$ when $H/(p^4\log p)\longrightarrow\infty$. The polynomial error follows from a norm of the actual marked values over the $j$-line and Habegger's quantitative quasi-equivalence theorem. The statements concern weighted finite valuations. High multiplicity at a fully split prime of product reduction with a single especially deep mark is allowed.

## 1. Two arithmetic bounds without a new modular model

At *every* elliptic complex point on the modular curve with finite $j$, including in every cusp chart used to choose the elliptic fundamental domain, the Fourier series gives
$$
             \log^+ |W_m| \le 2\log^+|j|+O(\log(2p)).                 \tag{3}
$$
Indeed if $Q=\exp(2\pi i t)$ with $\Im t\ge\sqrt3/2$, then $L=p^{-1}\log|Q|^{-1}\gg1/p$. The positive quadratic $D=k^2+(k-i)^2+ni^2+l_1(i-j)^2+l_2j^2$ dominates $c(k^2+i^2+j^2)$. Hence each theta constant at the origin has absolute value $O((1+L^{-1/2})^3)$ by the Gaussian sum, uniformly in all phases and half-characteristics. The angular change-of-frame determinant is the constant $\pm2$. The modular discriminant in this elliptic frame has absolute size comparable to $|Q|$, and $\log|Q|^{-1}\le\log^+|j|+O(1)$ by its usual Fourier expansion and compactness off the cusp.

At potentially good places the model calculation in [the individual theta evaluations](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md) gives $v(W_m)\ge-C v(2)$ also for an elliptic source over an arbitrary number field. At a potential multiplicative place of residue characteristic prime to $2p$ the leading cusp terms of [the Tate calculation](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) give
$$
         -2h\le v(W_m)\le(-2+C/r)h,\qquad h=-v(j)>0,              \tag{4}
$$
since $\theta_m^{16}$ has a unit leading coefficient and exponent between zero and $C/r$ in $Q$. The angular comparison factors are units. All genuine poles of the actual source have $q\ge2p-1$. Consequently
$$
 h([1:W_m:W_n])\le 2H+O(\log(2p)),\qquad h(W_m/W_n)\le 2H+O(\log(2p)). \tag{5}
$$
The second follows by dropping the coordinate $1$ from the projective height's local maxima. There are analogous bounds for any fixed tuple. For interpolation below we need (5) also for algebraic source points with $j$ a root of unity, where there are no finite poles. Equation (3) and the potentially good Hodge argument give $O(\log(2p))$ uniformly on all those points and embeddings.

## 2. Quasi-equivalence for each scalar ratio

Let $f=s_m/s_n$ for distinct even marks. As a map to $\mathbf P^1$ on the complex auxiliary modular curve, its degree is $2\mu-d_{mn}$, where $d_{mn}$ is the degree of the common divisor of the two weight-24 elliptic sections. On the interior a simultaneous zero must be a product point since a smooth hyperelliptic genus-three Jacobian has only one vanishing even mark. The cusp and interior results of the horizontal theorem therefore imply
$$
                   0\le d_{mn}\le \delta_p\mu .
$$
In particular $f$ is nonconstant. The same argument applies with $f=W_m$, now using $\Delta_E^2$ for the other section: it has no interior zeros, so the common degree is only $O(\mu/r)$. These are statements about morphisms on the normalized modular curve.

Let $P(X,Y)$ be an absolutely irreducible polynomial for the image of $(j,f)$ on the affine plane over $\overline{\mathbf Q}$. Write $a=\deg_X P$, $b=\deg_Y P$ and $e$ for the degree to that plane image. Thus $be=\mu$ and $ae=\deg f$, in particular $a/b=2-O(\delta_p)$ and $a,b\ll p^2$. The projective coefficient height satisfies
$$
                   h_{\rm proj}(P)\ll \mu\log(2p).                 \tag{6}
$$
Here is a direct proof. Write $A=W_m$ and $B=W_n$ (or $B=1$ in the individual case), so $f=A/B$. Take the norm, over the degree-$\mu$ modular function field extension of $\overline{\mathbf Q}(X)$ with $X=j$, of $B Y-A$. This gives a nonzero polynomial $N(X,Y)$ of $Y$-degree $\mu$ whose coefficients have no poles at finite $X$. In fact $A,B$ are regular there, and have pole orders at each cusp at most twice the cusp width by the horizontal theorem. Hence $\deg_X N\le 2\mu$. Equivalently, multiplying $A,B$ by $X^{-2}$ makes both integral at every place over infinity, so $X^{-2\mu}N$ has integral coefficients at infinity.

Specialize at an arbitrary root of unity $X=\zeta$. The norm is the product of $B Y-A$ over the fibre with ramification multiplicity, by the determinant definition of the norm on the integral local algebra. At each finite place over a rational prime $q$, all the individual specializations have $q$-adic absolute value at most $|2|_q^{-C}$ by the potentially good calculation. Here $A,B$ themselves are bounded, which is stronger for this step than just bounding the projective height of their ratio. Thus every coefficient of $N(\zeta,Y)$ has absolute value at most $|2|_q^{-C\mu}$. At a complex embedding (3) instead bounds the coefficient maxima by $\exp(O(\mu\log(2p)))$, including the binomial factors. All these bounds are uniform over the embeddings and the chosen roots of unity.

Recover the individual coefficients in $X$ by finite Fourier inversion on roots of unity of order $M>2\mu$, choosing $q\nmid M$ at a finite place. The factor $1/M$ has absolute value one there, and at infinity one averages. The same bounds hold for the full coefficient vector of $N$. Thus its projective height is $O(\mu\log(2p))$. Finally $P$ divides $N$ in $\overline{\mathbf Q}[X,Y]$ by evaluation on the plane image. At finite places the coefficient Gauss norm is multiplicative. At infinity the logarithm of the maximum coefficient differs from the logarithmic Mahler measure by $O(\deg_X+\deg_Y+1)$, by iterating the univariate Jensen formula and coefficient inequalities (and using the coefficient sum for the opposite direction). The Mahler measure is additive in logarithmic form. Summing over places and using nonnegative projective height for the remaining factor proves (6) since the total bidegree is $O(\mu)$.

P. Habegger, *Quasi-equivalence of heights and Runge's theorem*, [arXiv:1608.04206](https://arxiv.org/abs/1608.04206) (2016 preprint), Theorem 1, gives for every algebraic affine point $(x,y)$ on the absolutely irreducible plane image
$$
 \left|\frac{h(y)}a-\frac{h(x)}b\right|
 \le 5\sqrt{\big(h_{\rm proj}(P)+\log(2^{\min(a,b)}(a+1)(b+1))\big)
                        \max(h(x)/b,h(y)/a)} .
$$
Apply this with $x=j(E)$, $y=f(E)$, using (5), (6), $a\asymp b$, and $a/\sqrt b\ll p$. For $f=s_m/s_n$ it gives
$$
        h(f(E))=(2-d_{mn}/\mu)H+O\big(p^2\sqrt{(H+1)\log(2p)}\big). \tag{7}
$$
For $f=W_m$ the same formula has $d_{mn}/\mu=O(1/r)$.

## 3. The gcd and descent to totally split primes

Exactly, by the product formula,
$$
 h([1:W_m:W_n])-h(W_m/W_n)
  =\sum_v d_v\max(0,-\log\max(|W_m|_v,|W_n|_v)).
$$
Its finite and archimedean contributions are precisely those of (1). Combining (5) and (7) proves (1), including at collision primes of the characteristic-zero product and hyperelliptic loci. No exclusion of residue characteristics by a resultant is needed.

Now fix $m$ in the free orbit and use the decomposition group $D_v\subset\mathrm{Gal}(F/\mathbf Q)$. At every finite place whose rational prime does not split completely, choose $1\ne g\in D_v$. Then $gm\ne m$ and $|W_m|_v=|W_{gm}|_v$ by equivariance. Therefore every positive valuation term of $W_m$ at such a place is part of the common positive contribution for $m,gm$. At an archimedean place the same conclusion holds with complex conjugation: $F$ contains the imaginary quadratic $K$, and the free action on $m$ excludes a fixed mark. Sum (1) for the at most eleven alternatives $gm\ne m$. Since $h(W_m^{-1})=h(W_m)$, (7) for $W_m$ now shows that the positive *finite* valuation mass of $W_m$ over rational primes completely split in $F$ is at least the right hand side of (2). For real numbers $u,v$ one has $(u-v)^+\ge u^+-\min(u^+,v^+)$. At these finite places use that inequality with $u=v_q(W_m)$, $v=v_q(W_{Sm})$ and subtract the bound (1) for their common contribution. This gives (2). The original ratios are units at true poles by [the Tate calculation](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md), consistently with (4). If the completely split primes have product reduction, at least two theta-nulls vanish there. Bound (1) controls the common valuation but does not preclude a large excess for a single mark. At odd $q\nmid p$ the radical of all product primes for a fixed profile is nevertheless bounded by a constant times (1). Each has at least two vanishing marks, their order valuations in $F$ are at least $1/12$, and we may sum over all unordered pairs with the local-degree weights. This estimates unweighted support, without requiring the deep mark to be among any particular pair.
