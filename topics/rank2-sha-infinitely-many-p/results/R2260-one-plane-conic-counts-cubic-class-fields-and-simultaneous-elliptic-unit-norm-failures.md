# R2260 — One plane conic counts cubic class fields and simultaneous elliptic-unit norm failures

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-plane-conic-counts-cubic-class-fields-and-simultaneous-elliptic-unit-norm-failures.md)。以下保留全部证明正文。

# One plane conic counts cubic class fields and simultaneous elliptic-unit norm failures

Take the fixed $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and all sufficiently large $p$ splitting completely in $K(E[20])$. Work in one residual CM character $T=k(\beta)$ with $k=\mathbf F_p$ and put $A_j=T^{\otimes j}$. Write $F=K(T)$, $\Delta=\operatorname{Gal}(F/K)$, and let $S$ consist of the places over $2,3,5,p,\infty$. Denote by $D=H^1_c(K,S,T)$ the original strict space, and by $\kappa_2$ its alternating pairing with values in the line $H^2_c(K,S,A_2)$. For a nonzero $x\in D$ use its unramified cyclic extension $M_x/F$, choose $\sigma$ generating its group $C$, and write $P_x=\mathrm{Cl}(M_x)[p^\infty]$, $I=(\sigma-1)$. The integer
$$
               g(x)=\dim_k e_{\beta^3}(I^2P_x/I^3P_x)
$$
of [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md) is independent of the generator of the projective line $kx$.

Suppose first that $\dim D=3$ and $\kappa_2$ has rank two. Let $a$ generate its radical. There is a homogeneous quadratic polynomial $f_a$ on $D$ with values in the line $H^2_c(K,S,A_3)$ such that, for every projective point $[x]\ne[a]$,
$$
          g(x)=\begin{cases}1& f_a(x)=0,\\0& f_a(x)\ne0.\end{cases}          \tag{1}
$$
Moreover $f_a(a)=0$ and
$$
        g(a)=2-\operatorname{rank}(d f_a|_a).                                 \tag{2}
$$
The rank in (2) is zero or one. Thus every projective zero, including $[a]$, is a distinct unramified cyclic field of degree $p$ over the *same* $F$ with a genuinely new ordinary cubic class. If the conic is smooth at $[a]$, there are exactly $p+1$ or $2p+1$ such fields. In the singular case $M_a$ itself has two independent cubic characters. No classification of towers of larger nilpotence class is assumed.

Fix one actual elliptic unit of $F$ with primitive cubic projection modulo $p$, as in R2256. If the quadratic polynomial is nonzero then this same projected unit fails to be a norm of global units in **at least $p^2-p$ different extensions $M_x/F$**, and in every one of these extensions the ordinary ideal capitulation kernel has order at least $p^2$. If $f_a$ is the zero polynomial, all $p^2+p+1$ lines carry cubic characters. Thus more than $2p+1$ unit-norm lines force the latter conclusion. The projected class can be represented once by a global unit, independently of $x$.

More generally, nonzero $\Sha(E/\mathbf Q)[p]$ forces the following alternative at every prime under consideration. Either all the strict lines carry cubic characters, or the single primitive cubic elliptic unit fails to be a unit norm in at least $p^2-p$ of their extensions. In the latter case at least one line still carries cubic characters. This is a restriction on the joint ideal and unit data of the entire family of cyclic fields; it cannot be read off from independent size bounds over $F$.

## Recognition at the third translation difference

We use the first-layer facts established in R2256 and [R2249](../notes/2026-12-12-a-single-wild-character-and-the-square-character-class-groups-of-unramified-strict-lines.md). The local $H^0(K_v,A_j)$ vanish at the finite places of $S$ for $j=1,2,3$. The $S$-strict square and cubic coefficient groups are zero by the adjoint and critical Hecke-character Selmer theorems, so
$$
       H_c^1(K,S,A_j)=0,\qquad \dim H_c^2(K,S,A_j)=1
                  \quad(j=2,3).                                             \tag{3}
$$
For the dimension in degree two use the compact Euler characteristic $1$ over the imaginary quadratic field, with Tate modification at the infinite place. Its degree zero vanishes and its degree three is dual to $H^0(K,A_j^*(1))=0$ since the two residual CM characters are independent. The whole cubic class group of $F$ also vanishes in the cubic character, and over $M_x$ the dual of $e_{\beta^3}(I^2P_x/I^3P_x)$ identifies, after the scalar twist, with *all* $\Delta$-equivariant characters to $A_3$ killed by $I^3$. They automatically split above $S$ and none of them is nonzero and killed by $I^2$, by (3) of R2256.

Use a cocycle representing $x$, and form the upper triangular rank-three module $U_{3,x}=A_3\oplus A_2\oplus T$ with action
$$
   g(z,w,v)=
   \left(gz+x(g)\,gw+\tfrac12 x(g)^2\,gv,\quad
         gw+x(g)\,gv,\quad gv\right).                              \tag{4}
$$
Products denote the canonical tensor multiplication of powers of $T$. This is an action by the cocycle identity and the addition law for the truncated exponential, valid for $p>3$. Write $U_{2,x}=A_2\oplus T$ for its quotient with the last two coordinates. For each $y\in x^\perp=\ker\kappa_2(x,-)$ there is one compact class in $H^1_c(K,S,U_{2,x})$ lifting $y$. Define
$$
      \Theta(x;y)\in H^2_c(K,S,A_3)
$$
to be its connecting class for $0\to A_3\to U_{3,x}\to U_{2,x}\to0$. It is linear in $y$ on $x^\perp$. The successive columns with entries $x(g),x(g)^2/2,x(g)^3/6$ define a full strict lift for $y=x$. Indeed for a local coboundary $x(g)=(g-1)b$ the column is the coboundary of $(b^3/6,-b^2/2,b)$ in (4), by expansion. In particular $\Theta(x;x)=0$.

There is an exact identification
$$
       g(x)=\dim_k\ker\bigl(\Theta(x;-):x^\perp/kx\to H^2_c(K,S,A_3)\bigr).
                                                                    \tag{5}
$$
For one direction take the unique compact lift of an unobstructed $y$ in (4), restrict it to $M_x$ where all three characters and the shear become trivial, and take the top coordinate. This is an $S$-split ideal class character. Complement covariance gives its cubic weight. Transporting the top, middle and bottom projections by $\sigma$ acts by the upper triangular translation exponential (or its inverse for the opposite transport convention). Thus the character is killed by $I^3$. Its second difference, divided by $x(\sigma)^2$, recovers the restriction of $y$. If this is zero then $y|_{G_F}$ factors through $C$ and is a multiple of $x|_{G_F}$, hence $y\in kx$ by prime-to-$p$ restriction. The displayed cubic lift for $x$ shows that this whole line maps to zero.

For the converse take an $S$-split cubic character $b_3$ killed by $I^3$. On its translates use
$$
                 D_\sigma=(\sigma-1)-\tfrac12(\sigma-1)^2 .
$$
Then $D_{\sigma^u}=uD_\sigma$ on this space. Put $t=x(\sigma)$. The entries $b_2=\pm D_\sigma b_3/t$ and $b_1=D_\sigma^2b_3/t^2$ have square and linear weights and are $S$-split. Choose the sign from the transport of (4). Together the three entries form an invariant $U_{3,x}$-valued class on $G_{M_x,S}$. Indeed $\sigma$ acts on the coordinate triple by the truncated exponential of its logarithm, canceled by the shear in (4), and $\Delta$ acts by the respective weights. The lower pair is exactly of the type recognized in R2249, whose residual wild ambiguity is zero. More explicitly $I^2b_2=0$ and its derivative recovers $b_1$. The recognition proof in R2249 gives a global compact $U_{2,x}$ lift restricting to this particular pair, with bottom entry well-defined modulo $kx$.

For $G=\operatorname{Gal}(M_x/K)=C\rtimes\Delta$ we have $H^2(G,A_3)=0$. In $H^2(C,A_3)$ the residual character is $\beta^2$, by the power of a lift of $\sigma$; taking $\Delta$-invariants kills it and $|\Delta|$ is prime to $p$. Thus $H^2(G,U_{3,x})\to H^2(G,U_{2,x})$ is injective. The transgression of the invariant triple maps to zero by the existence of the global lower pair, so it vanishes. Inflation-restriction lifts the triple over $G_{K,S}$. At the finite places of $S$ the restricted triple over $M_x$ is zero, and the local image of $G_{K_v}$ in $G$ is conjugate into $\Delta$. Its order is prime to $p$, so the base local class is zero there as well. The local $H^0$ of (4) vanish by the filtration and those of its three lines. This is a compact lift and recovers $b_3$. This proves (5).

## Polarization on isotropic planes

We provide the dependence on $x$ needed in (1). Choose a linear system of global cocycles for $D$ and their local primitives at $S$. This is possible using linearity of cochains and exactness defining the strict subspace. With $a$ in the radical, the lift to $U_{2,x}$ for the bottom class $a$ can be represented by a middle cochain linear in $x$, with its corresponding compact local data also linear. Indeed choose a compact solution once for each basis value of $x$ and extend by linearity: the middle coboundary equation has inhomogeneous term $x(g)\,g a(h)$, linear in $x$. The analogous local equation has term $x(g)\,g b_a$ with $b_a$ a chosen local primitive of $a$. In (4) the top equation then has terms linear in $x$ times that middle solution, and terms quadratic in $x$ times the bottom datum. Both its global part and its compact local part are homogeneous quadratic polynomials. Passing to the one-dimensional cohomology group gives
$$
                           f_a(x)=\Theta(x;a).
$$
A different choice of cochains gives the same obstruction: the compact lower lift is unique by (3), while changing the origin of $x$ conjugates all the truncated translation representations via the exponential, preserving top submodule and bottom quotient.

On any plane $U\subset D$ totally isotropic for $\kappa_2$, the same argument gives $\Theta(x;y)$ homogeneous quadratic in $x$ and linear in $y$ simultaneously for $x,y\in U$. Choose the middle solutions on basis *pairs* and extend bilinearly in their coefficients. For every $x$ the plane spanned by $a,x$ is isotropic. On that plane expand $\Theta(a+t x;a+t x)=0$ in $t$. These are degree-at-most-three polynomials and $p>3$, so the linear coefficient vanishes, giving
$$
                       (d f_a)_a(x)=-\Theta(a;x).                  \tag{6}
$$
This holds for every $x\in D$, including when $\langle a,x\rangle$ has dimension one. Also $f_a(a)=0$.

In dimension three with $\kappa_2$ of rank two, $x^\perp=kx+ka$ at $[x]\ne[a]$, whereas $a^\perp=D$. Equations (5) and (6) now give (1) and (2). If $[a]$ is a smooth rational point of this conic, the conic is nonsingular with $p+1$ rational points or is a union of two distinct rational lines, yielding $2p+1$ points. For the first count one can intersect with the rational lines through $[a]$, counting the tangent at $[a]$ once. In the second case a smooth rational point forces both components to be rational. In all cases any nonzero ternary quadratic has at most $2p+1$ projective rational zeros. Projectively distinct $x$ give distinct fields because their nonzero scalar characters on $G_F$ have distinct kernels, by the injective restriction on $D$.

## One standard unit in many unramified extensions

Every projective point outside the nonzero conic is different from $[a]$, has $q(x)=1$ by R2249, and has $g(x)=0$ by (1). The difference $q(x)-g(x)=1$ forces the nonzero cubic unit-norm defect by the exact ambiguous-ideal formula (4)–(5) of R2256. This is the same elliptic-unit generator modulo $p$ of the same field $F$ for every $x$. There are at least $p^2+p+1-(2p+1)=p^2-p$ such points. In each case $[U_F:N U_{M_x}]\ge p$ for ordinary global units. For the stated capitulation consequence, ambiguous ideals in the unramified extension $M_x/F$ are extended, hence the ordinary capitulation kernel identifies with $H^1(C,U_{M_x})$ by Hilbert 90. The Herbrand quotient of $U_{M_x}$ is $1/p$: rational units have archimedean permutation character minus one, archimedean places of $F$ are complex and split completely, regular summands have Herbrand quotient one, and the trivial lattice has quotient $p$. Finite torsion does not affect the quotient. Therefore the order of the kernel is $p[U_F:N U_{M_x}]$, proving the bound.

Finally nonzero $\Sha[p]$ implies $d\ge3$. If $d\ge4$, or if $d=3$ and $\kappa_2=0$, every line has $q(x)\ge2$ and hence $g(x)\ge1$ by R2256. The remaining case is the conic just proved. This gives the joint alternative and, for example, rules out nonzero primary at a prime where some line has $g=0$ and more than $2p+1$ lines make the single cubic elliptic unit a global unit norm. Neither the incidence of these unit norms nor vanishing of a cubic block upstairs at infinitely many primes follows from the present argument.
