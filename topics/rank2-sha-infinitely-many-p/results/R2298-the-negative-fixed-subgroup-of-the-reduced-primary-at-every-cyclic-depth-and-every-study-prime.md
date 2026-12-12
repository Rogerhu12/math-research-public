# R2298 — The negative fixed subgroup of the reduced primary at every cyclic depth and every study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-negative-fixed-subgroup-of-the-reduced-primary-at-every-cyclic-depth-and-every-study-prime.md)。以下保留全部证明正文。

# The negative fixed subgroup of the reduced primary at every cyclic depth and every study prime

Use $E:y^2=x^3+225$, $F$ of discriminant $-11,-71$ or $-239$, and $p$ sufficiently large. In particular no splitting assumption on the **study prime** is made. Over $F$ the old negative twist has rank one and vanishing primary, by the [negative-eleven derivative](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md) and [the other two negative rows](R1633-two-forced-zero-rows-and-two-rank-one-negative-rows.md). Write
$$
       T=\Sha(E/\mathbf Q)[p^\infty],\qquad
       \delta=\operatorname{corank}T,\qquad d=2+\dim T[p].
$$
Let $D/F$ be a cyclic ring class field quotient of degree $q=p^m>1$, with squarefree conductor supported on good primes $l\ne p$ split in $F$, with $p\mid l-1$ and $a_l\not\equiv2\bmod p$. Put $G=\langle\sigma\rangle$, $z=(\sigma-\sigma^{-1})/2$ and $N=\sum_{g\in G}g$. Superscripts $\pm$ refer to a reflection. Write
$$
     B=\Sha(E/D)[p^\infty],\quad \bar B=B/B_{\rm div},\qquad
     I=(B^G)^-,\quad J=(\bar B^G)^- .
$$
Thus $J$ is a particular part of the finite reduced group, even when the whole new primary has a divisible summand. We use $K_A$ for the compact Selmer lattice and $M_A$ for completed points over a field $A$. Set
$$
             V=K_F^+,\quad W=M_F^+,\quad
             N_K=\operatorname{Tr}_{D/F}K_D^+,\quad
             N_M=\operatorname{Tr}_{D/F}M_D^+ .
$$
These two traces contain $qV,qW$ respectively. Write $\rho_i$ for the multiplicity of a character of exact order $p^i$ in $K_D\otimes\overline{\mathbf Q}_p$. It is the same for every character of that order.

**Theorem.** There is one integral linear functional $\beta:V\to\mathbf Z/q$ given by the first mixed coefficient of a signed Selmer presentation, such that
$$
     J\simeq\ker(\beta:V\to\mathbf Z/q)/N_K,\qquad
     (\delta+2)m-\ell J=\ell\beta(V)+\ell(N_K/qV)
                         \ \le\ m+\sum_{i=1}^m\rho_i .              \tag{1}
$$
Here $\ell$ is length over $\mathbf Z_p$. In particular, if all $\rho_i=1$, then
$$
                  \delta m\le\ell J\le(\delta+2)m.                \tag{2}
$$
Unless $\ell J$ is an even multiple of $m$, (2) alone determines $\delta$ by rounding $\ell J/m$ down to the nearest even integer. In particular $\ell J<2m$ suffices for finiteness of $T$. This uses only the rotation-fixed part of one sign, with no upper bound on the rest of the reduced group.

If the nontrivial character spaces of $K_D$ are all occupied in full by points, then $B^-$ is finite and
$$
 \begin{gathered}
     I\simeq\ker(\beta:W\to\mathbf Z/q)/N_M\ \subseteq\ J,\\
     \ell(J/I)=\delta m-k-\ell\big(\beta(V)/\beta(W)\big),\qquad
     k=\ell\ker\big(T_{\rm div}\to B\big).
                                                                    \tag{3}
 \end{gathered}
$$
In this case with $\rho_i=1$ and $\beta(W)=\mathbf Z/q$, **any** one of these fields gives
$$
      \delta=2\left\lfloor\frac{\ell(J/I)+m}{2m}\right\rfloor .
                                                                    \tag{4}
$$
In particular $I=J$ is then equivalent to finiteness. This extends [the minimum-field computation](../notes/2026-12-10-the-entire-negative-primary-of-a-minimum-split-field-and-the-two-different-fixed-groups.md) to arbitrary depths, with a formula for the possible additional loss when the point row is imprimitive.

## Dividing by the rotation difference in the integral graph

Let $\Lambda=\mathbf Z_p[G]$. Use the [integral graph](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md), and denote its signed matrix by
$$
   A=\begin{pmatrix}A_0+z^2 C&z b\\-z b^{\rm t}&0\end{pmatrix}.
$$
The entries of $C,b$ are even and $A_0$ is the positive constant block. Indeed the augmentation ideal is $(z)$, division of an odd entry by $z$ allows an even lift by averaging, and an even augmentation-zero entry can first be divided with odd quotient. The first $d$ coordinates have positive sign and the last negative sign before coefficient inversion. Here we only need the finite integral presentation, which has no size bound on $d$. For the two other fields the same construction applies. The tame extensions are unramified above $p$, the finite flat local argument there needs no ordinary condition, and at the ramified split places one has acyclicity. For large $p$ the CM scalar argument supplying the auxiliary coordinates works at both kinds of study prime. Over $FK$ the two split inertia factors, or the inert fundamental character of level two, give the full Cartan and hence the residual scalars, and the extensions of residual translations have weight one as in the integral graph. Passing to compatible finite precisions and projecting to subfields gives the signed presentations with trace equal to coefficient projection.

Identify $V=\ker A_0$ in the old positive lattice, of rank $2+\delta$, and put $\beta(v)=\operatorname{aug}(b)^{\rm t}v\bmod q$. The choice of lift of $b$ is immaterial since $\operatorname{ann}(z)=\mathbf Z_p N$ and $\operatorname{aug}(N)=q$. The reduced group is the $\mathbf Z_p$-torsion of $\operatorname{coker} A$, by sending a finite-kernel representative $u\bmod p^a$ to $Au/p^a\bmod \operatorname{im} A$. The kernel of this map consists precisely of reductions of compact vectors, accounting for the points and the divisible usual subgroup. This identification respects the two signs and rotations.

A representative $y$ of a class of $J$ can be taken negative, with
$$
                           z y=A c,\qquad c\text{ positive}.
$$
Use sign projection on $c$. Its augmentation is $(v,0)$ with $v\in V$. Subtracting this constant from $c$ gives $z$ times a negative vector. Thus one may subtract an image from $y$ to take $c=(v,0)$ constant. The representative now has the form
$$
                   y=(z C v,\,-b^{\rm t}v+\lambda N),\qquad
                       \lambda\in\mathbf Z_p .                    \tag{5}
$$
The first coordinates have no ambiguity since they are odd and $N$ is even. Rationally $y$ lies in the image of $A$ at every nontrivial character, by the equation for $zy$. At augmentation the last component must vanish, and that is also sufficient for torsion of the class. This is precisely $\beta(v)=0$, with unique $\lambda$. The class is zero exactly if $v$ is the augmentation of a positive kernel vector. For if $y=A h$ then $(v,0)-zh$ is such a vector. Conversely subtracting such a kernel vector from $(v,0)$ gives $z h$ with $h$ negative, and $y-Ah$ is killed by $z$ with zero augmentation since the last diagonal entry at zero vanishes. Hence $y=A h$. This proves the isomorphism in (1), including $N_K\subseteq\ker\beta$.

## A norm bound without integral cyclicity of the primitive kernel

Project the compact lattice $K_D$ onto the direct sum of the nontrivial rational character spaces and call the image $H$. It is a $G$-stable lattice. There is a surjection
$$
                 H/zH\ \longrightarrow\
                 \operatorname{Tr}_{D/F}K_D/qK_F .
$$
Indeed a lift to $K_D$ is unique up to old invariants, which are precisely restricted $K_F$ by the graph, and traces of $zK_D$ vanish. Here the right side denotes the image of the traces modulo $qK_F$. Multiplication by $z$ on $H$ has determinant of valuation $\sum_i\rho_i$, since for each primitive cyclotomic field $z$ is a uniformizer with norm of valuation one. Taking the positive part on the right gives the bound of (1). This argument also works if the lattice on the sum of primitive pieces is nonfree over $\Lambda/(N)$. Together with $\ell\beta(V)\le m$ it proves (2).

## Which negative classes are fixed before removing the divisible part?

Assume the point hypothesis of (3). By rational decomposition all divisible usual classes are old and positive. Consequently $B^-\to\bar B^-$ is an isomorphism but one must still test rotation invariance in $B$. View the discrete Selmer group as the kernel of $A$ on $(\Lambda[1/p]/\Lambda)^{d+1}$ by the finite graph at successive precisions. In this model we quotient by the image of $M_D[1/p]$ to obtain the usual group. Take $y$ from (5) and choose $w$ negative over $\Lambda[1/p]$ with $Aw=y$. Its image in $B^-$ is the class under consideration. It is fixed if and only if
$$
             zw\in M_D[1/p]+\Lambda^{d+1},
$$
because $z$ and $\sigma-1$ generate the same ideal. The vector $zw-(v,0)$ belongs to the rational compact kernel. Hence the condition is precisely that this vector lie in $M_D[1/p]+K_D$, by intersection with the integral lattice. On the nontrivial components the whole rational kernel consists of points. On the trivial component its augmentation equals $(-v,0)$, so the condition is equivalent to
$$
                  v\in W[1/p]+N_K,\quad\text{or}\quad
                  v\in W+N_K ,
$$
the latter by saturation. Also $W\cap N_K=N_M$, since a compact vector whose trace is a point is rationally a point by the same decomposition and then integrally a point by saturation. This proves the first line of (3) with the actual inclusion.

To compute the length loss, reduction in $V/qV$ followed by projection modulo $W$ carries $N_K/qV$ onto $\ker(T_{\rm div}\to B)$, with kernel $N_M/qW$. In detail, $V/W$ is the Tate module of the old divisible usual group. The kernel modulo $q$ of the inclusion on the corresponding Tate lattices is exactly this capitulation kernel, killed by $q$ by corestriction. A vector $v$ in $V$ represents such an element precisely when its restriction, divided by $q$ rationally, belongs to $K_D+M_D[1/p]$. By the nontrivial point hypothesis this is equivalent to $v\in W+N_K$ as above. This gives the claimed projection, and subtracting the two lengths gives (3). Since $k\le \ell(N_K/qV)\le m$ in the multiplicity-one case, parity gives (4).

## The maps as the degree increases

In compatible presentations on one tower, (1) identifies restriction from degree $p^m$ to $p^j$ with multiplication by $p^{j-m}$ on numerator representatives and corestriction with identity there. Indeed the graph maps on the torsion cokernel are multiplication by the subgroup norm and projection, as follows from the finite-kernel boundary. Apply them to $zy=Ac$ and take augmentation of $c$. When the point hypothesis holds throughout, the same maps operate on (3). In particular for $m<j$ the exact kernel on $J_m$ is
$$
      \frac{\{v\in V:\ \beta_m(v)=0,\quad p^{j-m}v\in N_{K,j}\}}
           {N_{K,m}} .
$$
In the displayed formulas $\beta_m$ denotes the mixed functional at level $m$ and $N_{K,m}$ the corresponding compact norm. No trace of an actual point has been made primitive in deriving these identities.

## Sharpness already in degree $p$ without a point nonvanishing input

For every sufficiently large $p$ we have
$$
          \min_{[D:F]=p,\ \rho_1=1}\ \dim_{\mathbf F_p}J=\delta .    \tag{6}
$$
The minimum can in fact be realized with $\beta$ a unit on the point plane. In particular vanishing of this reduced fixed subgroup in one such degree-$p$ field is equivalent to finiteness of the original primary. There is no required analytic rank statement about the nontrivial characters in this equivalence.

To prove (6), use the first-row and quadratic part of [the arbitrary-block prescription](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md). We recall why the prescription here has no ordinary or dimension restriction. The [linear row](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md) can be chosen nonzero on the reduction of $W$. Fix it, let $L_0$ be its kernel in the positive residual space, and vary the character by directions with zero row. On this affine space the alternating second block on $L_0$ is quadratic. Its every nonzero scalar projection has unbounded rank in the zero-row variables by [mixed normal variation](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md) and the arbitrary-block argument. In those arguments the fresh primes have Frobenius $-1$ on residual elliptic torsion, split in the old abelian conductor fields as required, and the scalar weights on elliptic translations, radicals and abelian coordinates are distinct. Both Cartan types suffice. Replacing the generators of ideals by generators of the class-number powers, when necessary, gives the same prescription for the other two fields since $p$ is prime to those class numbers. No lifting at a wild prime is used. On one finite-dimensional set of directions, take the rank of every nontrivial scalar projection greater than twice the dimension of the target. Such a set exists by taking the span for the finitely many projections. The quadratic sum bound and finite Fourier inversion give every target value, since the sum of the nontrivial normalized bounds is then strictly less than one.

Choose the alternating block on $L_0$ with radical a line in the reduction of $W$ killed by the chosen linear row. This is possible because $L_0$ has odd dimension. At the primitive projection $\mathcal O=\mathbf Z_p[\zeta_p]$ divide the first $d$ rows and columns each by $\pi=z(\zeta_p)$, leaving the last row and column unscaled. The entries remain integral, since $A_0$ is in $p$ and $v_\pi(p)=p-1>2$. The resulting reduction has the prescribed mixed row and prescribed alternating block on its kernel. It has nullity exactly one, by eliminating a mixed pivot, and its kernel vector has positive coordinate part spanning the specified line. Over $\mathcal O$ the same matrix has free kernel of rank one reducing onto this line with its last coordinate determined by the pivot. Indeed a maximal minor is a unit and the odd alternating determinant is zero. Undoing the divisions gives an integral primitive kernel vector for $A(\zeta_p)$ with that same positive residue and last coordinate divisible by $\pi$.

It follows that $\rho_1=1$. Glue this last vector to an old integral vector in $W$ of matching reduction by $\Lambda=\mathbf Z_p\times_{\mathbf F_p}\mathcal O$ and take the positive part. Its trace is a primitive old vector. Thus both terms on the right of (1) have length one at $m=1$. This proves (6). Taking a normed lattice of rational points in place of the compact kernel in this last gluing would require occupancy of the primitive component, which is unnecessary for the reduced formula.

The unresolved issue in (6) is horizontal vanishing of the indicated fixed subgroups. For the actual [large prime factor fields](../notes/2026-12-12-the-two-reflection-groups-at-every-small-content-prime-order-trace-and-their-entire-upper-layers.md) one already has $\rho_1=1$ with point occupancy. It would suffice to have $\dim J\le1$ in one of those fields for each of infinitely many different study primes.
