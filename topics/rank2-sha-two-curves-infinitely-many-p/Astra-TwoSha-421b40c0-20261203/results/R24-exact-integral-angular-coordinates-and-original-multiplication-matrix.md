# R24 — Exact integral angular coordinates and the scalar multiplication matrix of the original row

**已证明；中间进展。** Use a sufficiently large inert $p$, the original fine CM chart, $M=p+1$, $s^M=p$, $N=p^2-1$, and the two actual marked sections $F=F_d$. Work over the unramified field $K$ of the markings, enlarged to contain the roots of unity $\mu_M$. Use the parameters $s_C=s u_C$, $u_C\in\mu_M$, in the original normalization, and the exact-period frame $q=1/B$, $X=tU/B$. We prove an integral circle action on the formal disk, its simultaneous weight trivialization and the full matrix identity for the angularly averaged original section. The coordinate and the averaging group depend on the prime. The bad hypothesis means the original rational root satisfies $R_{d,M}\in p^2\mathbf Z_p$, as in [R16](R16-quartic-square-profile-of-the-next-original-central-layer.md) and the [original full radial theorem](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md). The actual nodes, exact multiplier and outer-circle bounds used below are those proved in [R17](R17-actual-first-division-period-roots-and-entrywise-quadrature.md).

### An exact tame action on the actual integral chart

Choose the genuine branch $\mathcal T J=a(t)J(A(t))$ with $\gamma=\bar\alpha/\alpha$ of primitive angular residue $\beta=[\gamma]\in\mu_M$ and infinite order, as in the registered mother calculation. The exact characteristic-zero identities give
$$
 A^n(t)=X^{-1}(\gamma^n X(t)),\qquad
 \bar\alpha^{-n}a_n(t)=q(t)/q(A^n(t)),
$$
where $a_n$ is the multiplier of the iterated branch. Both formal series on the left are integral (the second after the displayed unit normalization). For $\zeta=\beta^j$ choose $n_h=j p^{2h}$ with $0\le j<M$. Then $n_h\equiv j\bmod M$, $\gamma^{n_h}\to\zeta$. Each individual coefficient on the right is a polynomial in $\gamma^{n_h}$ over the characteristic-zero field, since $X$ has nonzero linear term, $q$ is a unit, and the expressions are formal compositions. Thus the coefficientwise limits
$$
 A_\zeta=X^{-1}(\zeta X),\qquad b_\zeta=q/q(A_\zeta)
$$
belong respectively to $t\mathcal O_K[[t]]$ and $\mathcal O_K[[t]]^\times$, with $A_\zeta'(0)=\zeta$, $b_\zeta(0)=1$. The group and cocycle identities follow in characteristic zero. The bounded integral coefficients also give uniform convergence of the original iterates to these limits on $v(t)\ge1/M$: first discard a common high Taylor tail, then take a finite coefficient limit.

The exact isogeny square at the actual nodes gives $A^{n_h}(t_C)=t_{\alpha^{n_h}C}$ and $\lambda_C a_{n_h}(t_C)=\alpha^{n_h}\lambda_{\alpha^{n_h}C}$. The line on the right is the one labeled by $\beta^{n_h}u_C=\zeta u_C$, independent of $h$. Denote it by $\zeta C$. At the limit,
$$
 A_\zeta(t_C)=t_{\zeta C},\qquad
 \lambda_C b_\zeta(t_C)=\zeta^{-1}\lambda_{\zeta C}.             \tag{1}
$$
This proof does not require evaluating $X$ or $q$ at a node.

### Simultaneously linearizing the parameter and the weight

Put
$$
 Z(t)=M^{-1}\sum_{\zeta\in\mu_M}\zeta^{-1}A_\zeta(t),\qquad
 J(t)=M^{-1}\sum_{\zeta\in\mu_M} b_\zeta(t).
$$
Then $Z=t+O(t^2)$ is an integral parameter with integral inverse, and $J=1+O(t)$ is an integral unit. Reindexing the two sums using the group and cocycle identities gives
$$
 Z(A_\xi(t))=\xi Z(t),\qquad b_\xi(t)J(A_\xi(t))=J(t).
$$
In particular $X/Z$ and $q/J$, after the variable change to $Z$, are characteristic-zero formal series in $Z^M$. On the actual nodes (1) gives two constants $d_0,d_1\in\mathcal O_K^\times$:
$$
 Z(t_C)=d_0 s_C,\qquad \lambda_C J(t_C)=d_1 s_C,
 \qquad \bar d_0=D_d^{-1},\quad \bar d_1=-1 .                    \tag{2}
$$
Indeed their ratios with $s_C$ are invariant under all line permutations; they descend to the unramified field by the inertia rule and are units by their linear terms and the original multipliers. The stated residues follow directly. The second equality is compatible with the earlier exact $\lambda_C=L_p t_CU(t_C)$.

Write $f(Z)=F(t(Z))/J(t(Z))\in\mathcal O_K[[Z]]$, and let $\mathcal P_0 f=M^{-1}\sum_{\zeta} f(\zeta Z)$ be its integral angular average. It retains exactly the coefficients in degrees divisible by $M$. On the first disk it takes the same value $A_p$ at every node $Z=d_0s_C$, and (2) gives the exact formula
$$
 A_p=\frac{N}{M d_1}\,H,\qquad
 H=\frac1N\sum_C\frac{\lambda_C}{s_C}F(t_C).                     \tag{3}
$$
There is also a whole-disk divisibility. If the original first square digit is bad, then
$$
                 (\mathcal P_0 f)(eY)\in p^4\mathcal O_{K(e)}[[Y]]
                 \qquad(e^M=p).                                   \tag{4}
$$
To verify it, consider $J\mathcal P_0 f$, equivalently the average $M^{-1}\sum_\zeta b_\zeta F(A_\zeta)$. In the formal characteristic-zero eigenframe it is exactly $\sum_{j\ge0}\kappa_{jM}qX^{jM}$, with no evaluation of this sum at nodes. Its raw $t$-series is integral. Up to raw degree $4M$ its nonzero terms come from $1\le j\le4$ because $\kappa_0=0$. For each of these, $p^{j-4}\kappa_{jM}$ is integral by the genuine matched central comparison and the bad root block; $q(ey),X(ey)/e$ are integral formal series. Every raw term above degree $4M$ has scaled valuation greater than four by raw integrality. This proves whole-series divisibility after $t=eY$. Since $Z(t)$ and its inverse have integral coefficients and unit tangents, their rescaled substitutions preserve this assertion, and dividing by $J$ preserves it as well. In particular the first three central Taylor coefficients of $f$ have respective valuations at least $3,2,1$.

Let $\mathcal V$ be the $M$-dimensional space of functions on the actual lines over $K(s)$ and let $D_f$ denote multiplication by $C\mapsto f(Z(t_C))$. Write $P_\zeta$ for the permutation of the lines by $\zeta$. Then
$$
    \frac1M\sum_{\zeta\in\mu_M} P_\zeta D_f P_\zeta^{-1}
          = A_p\,\mathrm{id}_{\mathcal V}.                        \tag{5}
$$
Consequently the actual rank-$M$ multiplication matrix in (5) is entrywise divisible by $p^4$ on the natural integral line lattice in the bad case. Its determinant is exactly $(NH/(Md_1))^M$. A monomial $Z^i$ shifts the selected angular sector by $i$ and scales the node function by $(d_0s)^i u_C^i$; the exact formula applies to all such shifts with the displayed scaling. Formula (5) is an average of conjugated multiplication operators on the actual line set. The Fourier coefficient of $F$ in a Hankel matrix of Hecke iterates instead occurs as one rank-one term. Identifying (5), with its varying dimension and prime-dependent averaging, with an appropriate subquotient of a fixed global coefficient matrix remains an additional arithmetic problem.

### The first integral digit of the coordinate in the fixed algebraic chart

The angular factor in (2) admits a separate expression on the actual nodes in terms of a truncation of the fixed period:
$$
 \frac{t_C}{s_C}\equiv D_d^{-1}\frac{B_{<M}(t_C)}{U(t_C)}
  \pmod {p\mathcal O_{K(s)}},\qquad
 \frac{\lambda_C}{s_C}\equiv -B_{<M}(t_C)
  \pmod {p\mathcal O_{K(s)}}.                                     \tag{6}
$$
Here $B_{<M}$ is the Taylor polynomial up to degree $M-1$, and $D_d$ denotes any unit lift of the known element in $\mathbf F_p^\times$.

Let $P(t)=\prod_C(t-t_C)=t^M+pC(t)$. All the lower coefficients are divisible by $p$, since they are unramified and have strictly positive valuation, and $C(0)$ is a unit. The polynomial is even: the Weierstrass-prepared zero set of the fixed even function $B$ is invariant under $t\mapsto-t$. Let $G=p B/P$, analytic on the full disk $v(t)\ge\theta=2/(p^2-1-M)$ by simplicity of the zeros. On the outer circle, the leading term of $P$ dominates, while $v(B)=-1+M\theta$, so $v(G)=0$ there. Thus $v([t^n]G)\ge-n\theta$ and its coefficients through $2M$ are integral for large $p$. From $pB=PG$ in degree $M+n$ it follows that
$$
    [t^n]G\equiv p[t^{M+n}]B\pmod p\qquad(0\le n<M).
$$
For $n=2r$ the ratio of the last coefficient to $[t^M]B$ is given by the two upper hypergeometric parameters shifted by $(p+1)/2$, and the lower parameter and factorial shifted by the same amount. Modulo $p$ these are the upper pair $7/12,11/12$ and lower pair $1,3/2$ of $U$. The argument factor $(-27/(4A^3))^r$ is the same. For $r<(p-1)/2$ the shifted lower progressions are units, so the reduction is exactly $[t^{2r}]U$. At the single endpoint $r=(p-1)/2$ both numerator progressions hit a multiple of $p$ (for $p\equiv7,11\bmod12$ their least roots correspond to multipliers $1,5$ in either order). The shifted lower half-integer progression has exactly one factor of $p$ of valuation one here; the unshifted $U$ denominator has the same property. Both coefficients therefore reduce to zero. Odd degrees are zero. Hence $G\equiv cU\bmod(p,t^M)$ with $c=\overline{p[t^M]B}=-D_d^2$, and the low raw coefficients of $B=CG\bmod t^M$ give
$$
 C(t)\equiv B_{<M}(t)/(cU(t))\bmod(p,t^M),\qquad
 C(0)\equiv1/c\bmod p.
$$
Choose the unramified root $b^M=-C(0)$ with residue $D_d^{-1}$ by Hensel. At each node $(t_C/s_C)^M=-C(t_C)$ and $t_C/s_C$ has the prescribed residue; hence $t_C/s_C=b(C(t_C)/C(0))^{1/M}$ in the principal-unit branch. In $\mathcal O_{K(s)}/p$, $C(t_C)/C(0)=1+O(t_C^2)$ by evenness, so its $p$-th power is one, as $t_C^{2p}\in p\mathcal O_{K(s)}$. Thus its $M=p+1$-th root in the principal-unit branch reduces to itself. The terms divisible by $t_C^M$ vanish modulo $p$. This proves the first congruence of (6), and $\lambda_C=L_p t_CU(t_C)$ with $L_p\equiv-D_d\bmod p$ gives the second.
