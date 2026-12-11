# The multiplicative first differences in the noncyclic bad second field

Use the exceptional pair and the simple sibling inputs of [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md). Assume $E$ has bad reduction at $p$ with no good quadratic twist. Put
$$
       n=p+1,\qquad K=K_0(p^{1/n}),\qquad L=K(\mathbf P E[p^2]),
       \qquad H_i=\mathbf Q(\mathbf P E[p^i],\mathbf P E[r^N])
$$
with $K_0$ a sufficiently large finite unramified base. Suppose the local extension $L/K$ is noncyclic. We may enlarge the unramified field so that the indicated local Galois group is the inertia image, and the noncyclic hypothesis refers to that image.

The group $G=\operatorname{Gal}(L/K)$ is then the entire three-dimensional first projective congruence group. It has an invariant axis for tame inertia and an irreducible plane. Take $\tau$ a generator of the axis and put $T=\tau-1$. For each initial $p$-line $x$ choose a second vertex above it, with multiplicative class $\beta_{2,x}$ as in [the multiplicative sphere relations](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md). Use the leading residues $a_x$ of initial generators in §2 of rooted independence, in the same common special coordinate. Their powers $a_x^{p-1}$ form a common multiple of the $n$-th roots of unity.

**Theorem.** On each of the indicated sibling multiplicities the combination
$$
                      \sum_x c_x T^{p-2}\beta_{2,x},\qquad c_x\in\mathbf F_p,
$$
is $h$-finite at every place of $H_2$ above $p$ if and only if
$$
                                 \sum_x c_x a_x^{p-1}=0 .                    \tag{1}
$$
Here $h$ is the degree-$p$ isogeny with kernel $\mu_p$ on the fundamental factor, and the condition is imposed on the full sibling copy. In particular the whole sum with all $c_x=1$ passes the test. In the subspace obtained by adding the first sphere these finite combinations have multiplicity $2p$, one larger than the entire good-case finite multiplicity $2p-1$ at $m=2$. The theorem treats these first differences only. It makes no assertion of finiteness for a lift to full residual cohomology.

## 1. The ramification of the second field

Embed the first projective group in $\mathfrak{sl}_2(\mathbf F_p)$. The three tame weights under conjugation in §1 of rooted independence are $0,\pm h_*$ modulo $n$ where $h_*=1+n/2$ or $1\pm n/3$. The two latter weights form an irreducible pair for large $p$. For each $x$ the field $F_x$ of one second leaf above $x$ is cyclic of degree $p$ over $K$, with jump $n$, by [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md), §1. Indeed the action on the $p$ children is by the linear functional $\ell_x(A)=\det(P_x,AP_x)$ in a normalized basis. These functionals span the dual on $G$, since a matrix preserving all lines is scalar. Thus the last upper jump of $G$ is $n$.

By local reciprocity, the characters of positive jump $a$ modulo lower jumps inject into the dual of the $a$-th unit grade over $K$. Its tame weights are contained in the pair $\pm a\bmod n$. In particular the last grade at $n$ lies on the invariant axis. The noncyclic assumption now forces all three dimensions. The plane has one upper jump $j$ with $j\equiv\pm h_*\bmod n$, so for sufficiently large $p$ we have
$$
       3\le j<n,\qquad p(n-j)>2n .
$$
Put $t=p^2$. The lower jump of $\tau$ is
$$
                            B=j+(n-j)t .                                   \tag{2}
$$
Every element outside the axis except the identity has lower jump $j$. The axis acts transitively on the children of every $x$, since it is the trace-zero axis of a nonsplit Cartan and its generator has no rational eigenline. Thus $L/F_x$ has degree $t$ and unique lower jump $j$. The absolute indices of $F_x,L$ are $pn,pnt$ respectively. We use integer valuations with field subscripts.

The subspace of first-sphere values is finite over $H_2$, by actual evaluation of their marked points there. In particular the choice of leaf in the theorem is immaterial since $T^{p-1}\beta_{2,x}=\gamma_x=\beta_{1,x}-\beta_0$. The first-sphere subspace has dimension $n$. The $n$ indicated first differences are independent modulo it: the sphere-two permutation space has just the constant relation by the multiplicative sphere theorem, and the first-sphere differences occupy the $T^{p-1}$ part there, while $\beta_0$ is independent of sphere two. This also follows from the boundary function description in [the elementary-divisor theorem](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md), §1.

## 2. A common leading coefficient for the cyclic equations

Use $v_F=v_{F_x}$ when $x$ is fixed. There exists $Y_x\in F_x$ with
$$
                   v_F(Y_x)=-n,\qquad TY_x=1+O_F(n),                       \tag{3}
$$
where $O_D(a)$ denotes an element of valuation at least $a$ in $D$. Indeed the different exponent of $F_x/K$ is $(p-1)(n+1)$. The trace formula for ideals gives an element $c\in\mathfrak m_{F_x}^{-n(p-1)}$ of trace one. Solve $TY_x=1-pc$ by additive Hilbert 90. Subtracting an element of $K$ we can arrange a leading order prime to $p$, since the residue fields agree and $v_F(K^\times)=p\mathbf Z$. The right side has order zero, so the jump $n$ forces the order of $Y_x$ to be $-n$. After an unramified enlargement choose a uniformizer $z_x$ with $z_x^{-n}=Y_x$.

We record the valuation argument used to compare different $x$. Let $\pi$ be a uniformizer of $L$. Write Laurent expansions with Teichmüller coefficients. If $v_L(Y)\ge-nt$, the terms of exponent divisible by $p$ contribute to $TY$ only at orders at least
$$
                       -nt+\min(pB,B+v_L(p))>nt .
$$
This follows by expanding $(\tau\pi/\pi)^p$, also for negative exponents. For an exponent $a$ prime to $p$ its contribution has order exactly $a+B$. Consequently $v_L(TY)\ge nt$ forces the absence of negative exponents prime to $p$, since $B<nt$. If $v_L(TY)=0$, the first prime-to-$p$ exponent is $-B$. In these low orders the same conclusions hold for the logarithmic weight of $dY$, meaning the order of its coefficient relative to $d\pi/\pi$ in residue-characteristic expansions. We use ordinary differentials of truncated Laurent series in characteristic $p$. For an element of order $\ge-nt$ they are well defined below weight $v_L(p)-nt$, by multiplying through by $\pi^{nt}$ and reducing modulo $p$.

The leading coefficient of $Y_x$ in $L$ is independent of $x$. Indeed for $Y=Y_x-Y_y$ we have $v_L(TY)\ge nt$, and $v_L((\sigma-1)Y)\ge0$ for every $\sigma\in G$, since each $\sigma$ acts on each $F_x$ as a power of $\tau$. If the coefficient at $-nt$ were nonzero, apply all $\sigma$ in the plane. The map
$$
              \gamma(\sigma)=\overline{(\sigma\pi-\pi)/\pi^{j+1}}
$$
is additive and injective on that plane by the lower ramification filtration. The term at $-nt$ contributes at order $-nt+jt<0$ with nonzero coefficient times $\gamma(\sigma)^{p^2}$. All exponents divisible by $p^3$ contribute at positive orders since $pj>n$. For exponents divisible exactly once by $p$, any contribution below $-nt+jt$ would already be impossible by its unique leading term. At that order at most one exponent of this kind contributes, with coefficient times $\gamma(\sigma)^p$. There are no negative prime-to-$p$ exponents by the preceding paragraph. These expansions below order zero can all be made modulo $p$ after clearing the pole. A polynomial $A X^{p^2}+D X^p$ with $A\ne0$ has at most $p$ distinct roots, contrary to the $p^2$ values of $\gamma$. This proves the assertion.

Fix a uniformizer $\pi_K$ of $K$. The residues $d_x=\overline{z_x^p/\pi_K}$ thus have common $(-n)$-th power, since this is the residue of $\pi_K^nY_x^p$. By changing the $n$-th roots in $z_x$ we may arrange
$$
                                     d_x=d_*                               \tag{4}
$$
independent of $x$.

## 3. The unit differential

The $h$-finite subgroup over $L$ is the image of $U_{p^4+1}$ by (2) of [the good multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), a local assertion valid for index $nd$ with $d=p^3$ here. Since $p^4<v_L(p)$ it suffices for a unit to test vanishing of all weights $<p^4$ in its logarithmic differential in $\mathcal O_L/p$. In fact the surviving nonconstant terms below the cutoff must then have exponents divisible by $p$, so can be removed by $p$-th powers using perfection of the residue field. The cutoff itself is divisible by $p$ as well.

A logarithmic differential of weight $a$ over $F_x$, in the basis $dz_x/z_x$, has weight
$$
                                  ta+j(t-1)                                 \tag{5}
$$
over $L$ whenever this lies below the truncation. To check this, the different exponent of $L/F_x$ is $(j+1)(t-1)$. Differentiate the Eisenstein equation of $\pi$ over $F_x$ in the truncated characteristic-$p$ ring. The coefficient multiplying $dz_x$ is a unit by the Eisenstein constant coefficient, and the coefficient of $d\pi$ has the different order, below $v_L(p)-1$. Thus $dz_x/z_x$ has weight $(j+1)(t-1)+1-t$ in $d\pi/\pi$. This proves (5), with the corresponding lower bound at a cutoff.

For any one sibling input write
$$
                    d\log\beta_{2,x}=\sum_{k\ge1} b_{k,x}z_x^k\,dz_x/z_x .
$$
By (3),
$$
            \tau z_x=z_x(1+z_x^n+O_F(2n))^{-1/n}.
$$
Acting on a term of weight $k$ the operation $T$ therefore produces coefficient $-(k+n)/n$ at weight $k+n$, with error starting at $k+2n$. Iterating $p-2$ times gives
$$
             (-1/n)^{p-2}\prod_{i=1}^{p-2}(k+in)
$$
at weight $k+(p-2)n$, with error starting at $k+(p-1)n$. This coefficient is zero for $2\le k\le p-1$. All terms with $k\ge p$ and all the errors have weights at least $p^2-2$, hence after (5) strictly greater than $p^4$ since $j\ge3$. The one surviving term is a common nonzero constant times
$$
                            b_{1,x} z_x^{p^2}dY_x .
$$
By (4) we may replace $z_x^{p^2}$ by $d_*^p\pi_K^p$: the difference has $F_x$-order at least $p^2+p$ in the truncation, and $dY_x$ has weight $-n$, giving a harmless weight at least $p^2-1$. All computations preceding (5) with nonnegative weights are below the required truncation $pn$ on $F_x$ or used only as lower bounds.

Consequently the low differential for the tested combination is, up to a common unit scalar,
$$
                        \pi_K^p\,dY,\qquad Y=\sum_x [c_x b_{1,x}]Y_x ,
$$
where brackets denote residue lifts from the unramified base. The multiplier has $L$-order $p^4$. Thus only negative weights of $dY$ are needed. If $\sum_x c_x b_{1,x}=0$, (3) gives $v_L(TY)\ge nt$, since the sum of the lifted constants is divisible by $p$. Otherwise $v_L(TY)=0$. By §2 the first case has no negative prime-to-$p$ weight, and the second has first such weight $-B$. The latter gives a nonzero term at $p^4-B$.

Finally $b_{1,x}^p d_*$ is a common scalar times $a_x^{p-1}$, with a nonzero scalar for some sibling input. This is the leading-coefficient comparison of §§1, 3–4 of the multiplicative sphere relations. Explicitly the dual of the second quotient has derivative of $F_x$-order $pn-1$. Modulo that order it factors through relative Frobenius, with a common special isomorphism. The $p$-th power of the second unit thus agrees to first order in $\pi_K$ with the first unit. The leading coefficient of the latter is a common scalar times $a_x^{p-1}$, by evaluation on the primitive point algebra. This comparison also applies to inputs of zero first derivative. A last pair with nonzero derivative exists by the same path test.

The local criterion on every sibling input is therefore (1). It is preserved under transport to all the other places. Indeed the global residual projective image lies in the normalizer of the torus identified by the leading residues: the local tame element has order greater than two and determines that torus. The normalizer acts on the initial $\mu_n$ labels by multiplication and inversion. The two conjugate moments are equivalent for coefficients in $\mathbf F_p$. Conjugation takes the chosen axis generator in the first congruence image to itself or its inverse, and changes of leaves add only finite first-sphere terms. The auxiliary group simply permutes the sibling tests. Finally (1) imposes two independent scalar conditions since the $n$-th roots span $\mathbf F_{p^2}$. This proves the stated dimension $n+(n-2)=2p$.
