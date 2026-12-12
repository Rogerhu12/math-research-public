# R2680 — Unbounded exceptional inertia with full companion Sha vanishing and exact denominator at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-unbounded-exceptional-inertia-with-full-companion-sha-vanishing-and-exact-denominator-at-every-depth.md)。以下保留全部证明正文。

# Unbounded exceptional inertia with full companion Sha vanishing and exact denominator at every depth

Let $A,B,C$ have coefficients $225,2025,25$ over $K=\mathbf Q(\sqrt{-3})$, and retain the simultaneously regular old field $F/K$, its group $G$, the coefficient ring $R=(\mathcal O_K\otimes\mathbf Z_p)[G]$, the two points $U=\Theta U'$, and the complete point lattice $P=R U'$ of [the exceptional prime-degree theorem](../notes/2026-12-12-the-complete-companion-selmer-group-at-a-fully-exceptional-prime-and-the-exact-gluing-of-the-two-heegner-quotients.md). In particular $r=\operatorname{rank}_{\mathbf Z_p}P=2|G|$ and $\Sha(B/F)[p^\infty]=0$. For every sufficiently large $p$ and every $h\ge1$, put $m=p^h$. One can choose a positive-density set of new split $q$ with the two complete mod-$m$ old point markings, old group Frobenius trivial and cubic action $\delta\ne1$, such that
$$
              \pi_B\equiv 1+p^h\pmod{p^{h+1}\mathcal O_K}.
$$
As in [the complete old point marking](../notes/2026-12-12-the-original-selmer-dimension-as-the-codimension-of-two-disjoint-genuine-heegner-reductions-at-one-new-prime.md), include $B[p^{h+1}]$ in the abelian field before using the depth-$h$ Kummer displacements. The injectivity and residual Kummer surjectivity proof, followed by Nakayama for the depth-$h$ values, works over this larger field. The prescribed scalar on $B[p^{h+1}]$ fixes $B[m]$ and is compatible with the chosen nontrivial cubic action by CM reciprocity. Its norm gives $v_p(q-1)=h$.

Let $F'=FL_{\{q\}}$, $H=\langle\sigma\rangle=C_m$, $N=\sum_{h'\in H}h'$, $\lambda=\sigma-1$, and $\mathcal A=R[H]/(N)$. This order retains all the nontrivial characters together. Write $u_A=(a_q(A)+1)/m$, $u_C=(a_q(C)+1)/m$; both are integers congruent to $-1\bmod p$ by the cubic relation between the roots and the prescribed scalar. Superscript $*$ denotes the new unmodified points.

**Theorem.** The complete new point lattice and usual primary group are
$$
 B(F')\otimes\mathbf Z_p=R U'\ \oplus\
             \mathcal A\,(U'^*-u_AU'),\qquad \Sha(B/F')[p^\infty]=0,     \tag{1}
$$
where the second summand is free over the full order $\mathcal A$. For the unique $\Phi\in\mathcal A$ such that
$$
         U^*-u_CU=\Phi(U'^*-u_AU')
$$
one has
$$
                   \Phi\bmod\lambda=-\Theta\bmod m
                  \quad\text{in }\mathcal A/\lambda=R/m.                \tag{2}
$$
The unique rational $p$-adic quotient of the two new raw points has coordinates $((u_C/u_A)\Theta,\Phi)\in R\times\mathcal A$. Its class in $(R\times\mathcal A)/R[H]=R/m$ generates exactly the old unsquared ideal $(\Theta\bmod m)$. In particular its exact scalar denominator at $p$ is $p^h$ whenever $\Theta\bmod p\ne0$. The choice of $q$ may depend on the depth.

## A single isogeny for the full nontrivial order

Let $W=\operatorname{Res}_{F'/F}B$ and $J=\ker(N:W\to B)$, a connected abelian subvariety. The endomorphism $\lambda$ of $J$ is an isogeny with kernel the diagonal $B[m]$. The determinant of $\lambda$ on the tangent space of $J$ is $\pm m$. Indeed, after splitting the restriction of scalars, $\sigma$ acts as the $m$-cycle on the $m$ tangent coordinates and $J$ is the trace-zero hyperplane. On that hyperplane the determinant of $1-\sigma$ is the norm polynomial evaluated at one.

Use the identification $J[\lambda]=B[m]$. At each place $v$ write $\mathcal F_v$ and $\mathcal J_v$ for the local $m$-Kummer image for $B$ and the local $\lambda$-Kummer image for $J$ in $H^1(F_v,B[m])$. Their intersection under $B(F_v)/m\simeq\mathcal F_v$ is
$$
                 N W(F_v)/m B(F_v).                                    \tag{3}
$$
To verify (3), take $x\in B(F_v)$ with $m y=x$ and $z\in J(\bar F_v)$ with $\lambda z$ a local point. If their Kummer classes agree, change a lift by a kernel point so the two cocycles agree. Then $\operatorname{diag}y-z\in W(F_v)$ has norm $x$. Conversely, if $x=Nw$ with $w\in W(F_v)$, take $z=\operatorname{diag}y-w$. This belongs to $J$, gives the same cocycle as $y$, and $\lambda z=-\lambda w$ is a local point. This proves the equality for arbitrary cyclic $p$-power degree.

The two local conditions have the same order at all finite places. For an endoisogeny of an abelian variety over a nonarchimedean local field the quotient order is its kernel order on local points times the inverse normalized absolute value of its tangent determinant. This follows by comparing Haar measures on a sufficiently small analytic open subgroup and then on its finite set of cosets. Here both kernel groups are $B[m](F_v)$ and both tangent determinants have absolute value $|m|_v$. At complex places the cohomology groups vanish. Off $q$ the norm is onto: at good unramified places use the cyclic degree-$p$ local norm theorem successively in the unramified tower (including over $p$), and at the old bad places the new ring class $p$-extension splits as in the prime-degree theorem. Thus the local conditions coincide there.

At each place over $q$, the extension is totally ramified and the reduction field is unchanged. As $q\ne p$, the formal group is uniquely $m$-divisible and the local $p$-primary torsion is unramified at good reduction. Hence the norm on the local group modulo $m$ has zero image, being multiplication by $m$ on the residue group. By (3) the two conditions meet in zero. The local condition for $B$ has order $m^2$ by full local $m$-torsion. Local duality and the Euler characteristic give total $H^1(F_v,B[m])$ of order $m^4$. The equal-order local conditions therefore sum to the entire local group.

The usual global $\mathcal F$-Selmer group is $P/m$, of length $hr$ over $\mathbf Z_p$. Its map onto either of the two finite half-fibers is an isomorphism by the markings. Its strict kernel at $q$ is zero. If $S_{\rm rel}$ is the group with the original conditions relaxed at every place above $q$, then
$$
         \ell_{\mathbf Z_p}S_{\rm rel}=hr+2hr-hr=2hr .
$$
Indeed the sum of singular local quotients has length $2hr$ and maps onto the dual of the original Selmer group by Poitou–Tate and injective primal localization. The global $\mathcal J$-group has trivial intersection with the original Selmer group by (3) and the strict kernel calculation. Both groups lie in $S_{\rm rel}$, so
$$
                    \ell_{\mathbf Z_p}\operatorname{Sel}_\lambda(J/F)
                              \le hr.                                  \tag{4}
$$

## The matching lower length and integral point generation

Let $P'=B(F')\otimes\mathbf Z_p$, $M=P'/P$ and $D=J(F)\otimes\mathbf Z_p$. There is no point $p$-torsion over these $p$-extensions. The invariant submodule is $P$, which is saturated, so $M$ is $\mathbf Z_p$-free. The two lattices $M,D$ are rationally isomorphic as $H$-modules; rational projection onto the nontrivial summand identifies both. The endomorphism $\lambda$ is injective on both, and
$$
                       |M/\lambda M|=|D/\lambda D|                     \tag{5}
$$
by equality of the absolute determinants on their common rational vector space.

The difference between the two old identifications of the residue half-fibers kills $P$ and $\lambda P'$, since the new inertia group acts trivially on the residue fields. The exchanged raw point $U'^*$ maps to $a(\delta-\bar\delta)U'$ modulo $m$, with $a=(q-1)/m$ a $p$-unit, by the integral horizontal reduction formula before dividing by any exceptional Euler roots. Its translates span the whole old $P/m$. We therefore have
$$
                M/\lambda M\twoheadrightarrow P/m .
$$
This lower length is $hr$. On the other hand $D/\lambda D$ injects into the group bounded in (4) by global Kummer. Thus equality holds in both bounds by (5); the difference map is an isomorphism and $\Sha(J/F)[\lambda]=0$. In $\mathbf Z_p[H]/(N)$ one has $\lambda^{m-1}\in p(\mathbf Z_p[H]/(N))$ since the norm polynomial reduces to $X^{m-1}$ in $X=\sigma-1$. Consequently every $p$-primary element of $\Sha(J/F)$ is killed by a power of $\lambda$. The injectivity of $\lambda$ proves that the whole group $\Sha(J/F)[p^\infty]$ is zero.

The norm kills $M$. Its translates of the class of $U'^*$ generate $M/\lambda M=P/m$ over $R/m$, hence generate $M$ over $\mathcal A$ by Nakayama on each local coefficient component. The resulting surjection $\mathcal A\to M$ is an isomorphism. To see this without supposing that the nonmaximal order is a DVR, let $D_0$ be its kernel. It is $\mathbf Z_p$-free, and rationally a sum of nontrivial cyclic components. Determinants of $\lambda$ multiply in the exact sequence. On $\mathcal A$, the order of its $\lambda$-cokernel is $|R/m|=p^{hr}$, and on $M$ it is the same. Thus the determinant on $D_0$ is a $p$-adic unit. Each nonzero rational irreducible component of $H$ occurring there is $\mathbf Q_p(\zeta_{p^j})$ for $1\le j\le h$, and the determinant of $\zeta_{p^j}-1$ on this component has valuation one. There are no other components available in $\mathcal A$. Hence $D_0=0$.

The trace of $U'^*$ is $m u_AU'$. Accordingly the lifted generator $U'^*-u_AU'$ is killed by $N$ and supplies a splitting of $P'\to M$ over $\mathcal A$ on the primitive summand. Since the norm on $P$ is multiplication by $m$, the summand is exactly $D$. This proves the lattice equality in (1).

As in degree $p$, $\beta=(N,\lambda):W\to B\times J$ is an isogeny with diagonal kernel $B[m]$, and its composition with inclusion plus addition $\alpha:B\times J\to W$ is $\beta\alpha=(m,\lambda)$. Lifting the two direct summands via $\alpha$ identifies the local $\beta$-Kummer condition with $\mathcal F_v+\mathcal J_v$. Thus $\operatorname{Sel}_\beta(W/F)=S_{\rm rel}$ of length $2hr$. On the actual lattice the image of $\beta$ is $mP\oplus\lambda D$ by the splitting. Its target point quotient has length $hr+hr$, exhausting this Selmer group. It follows that $\Sha(W/F)[\beta]=0$, and the entire target $p$-primary of $\Sha(B\times J/F)$ was already shown to vanish. Hence $\Sha(W/F)[p^\infty]=0$; Shapiro proves the group equality in (1).

## The full denominator and every mixed character through the new depth

The point $U^*-u_CU$ has norm zero, hence admits its unique integral coefficient $\Phi$. The difference between the two reductions is $a(\bar\delta-\delta)\Theta$ for this numerator and the opposite unit $a(\delta-\bar\delta)$ for its primitive generator. The difference is $R$-linear and factors through $\lambda=0$. This proves (2) without taking any individual character projection. The rational augmentation and complementary coordinates give the pair in the theorem. A pair in $R\times\mathcal A$ comes from $R[H]$ precisely when its two reductions agree in $R/m$: lift the second coordinate by a polynomial, and use a multiple of $N$ to adjust the first by any multiple of $m$. Thus the obstruction to integral gluing of the raw quotient is $(u_C/u_A+1)\Theta\bmod m$, a unit times $\Theta$. This yields the exact denominator and the assertion on its entire cyclic obstruction submodule.

For the single optimal old axis $|G|=p^n$ take $p^{n-h}>d/2$, where $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$ and $n\ge h$. For every old character $\chi_0$ of full order and every new character $\eta$ of order $p^j$ with $1\le j\le h$,
$$
                    v_{\zeta_{p^n}-1}\Phi(\chi_0,\eta)=d/2 .
$$
Indeed (2) is the congruence $\Phi+\Theta\in\lambda\mathcal A$. The valuation of $\lambda$ at the chosen character is $p^{n-j}$, greater than $d/2$, while $\Theta(\chi_0)$ has valuation exactly $d/2$ by the original Pfaffian calculation. The exchanged generator is nonzero on every joint primitive-new character by (1). The exact valuation makes the original numerator nonzero on all the indicated joint characters. The two genuine height formulas therefore give simultaneous nonvanishing of $L(\psi_A\chi_0\eta,1)$, $L(\psi_C\chi_0\eta,1)$ and $L'(\bar\psi_B\chi_0\eta,1)$. This controls all new inertia orders inside the same field and all depths of its usual companion primary group. Bounding $d$ on the original rational curve is a separate remaining input.
