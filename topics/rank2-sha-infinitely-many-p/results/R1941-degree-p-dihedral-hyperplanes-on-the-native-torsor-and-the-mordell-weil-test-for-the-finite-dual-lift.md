# R1941 — Degree-p dihedral hyperplanes on the original torsor and the Mordell–Weil test for the finite dual lift

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-degree-p-dihedral-hyperplanes-on-the-native-torsor-and-the-mordell-weil-test-for-the-finite-dual-lift.md)。以下保留全部证明正文。

# Degree-p dihedral hyperplanes on the original torsor and the Mordell–Weil test for the finite dual lift

Let $p$ be an eligible odd study prime inert in one of the two fixed imaginary quadratic fields $F_i$. Fix the corresponding curve $E_i=E\otimes\chi_i$, where $E:y^2=x^3+225$. We work at depth one. Let $q$ be an eligible reflection prime, $\eta_i$ the primitive marked ray from $F_i$, and $y$ a strict class in $\operatorname{Sel}_p(E/\mathbf Q)$ trivial at $q$. Suppose that the image of $y$ in $\Sha(E/\mathbf Q)[p]$ has order $p$. Thus the torsor $C$ associated to $y$ has period $p$. Its native rational degree-$p$ line bundle $\mathcal L$ is specified by the full Selmer class, as in [the marked torsor construction](../notes/2026-12-11-a-degree-b-marked-torsor-isogeny-and-the-finite-norm-one-evaluation-of-every-strict-selmer-row.md). A geometric flex $U$ satisfies $p[U]=\mathcal L$ in the Picard group and represents $y$ by $gU-U$. A translation of $U$ by $E[p]$ changes this representative by a coboundary.

Write $L$ for the ray splitting field, $\langle\sigma\rangle=\operatorname{Gal}(L/F_i)$, with additive ray coordinate $\eta_i(\sigma)=1$. Choose a reflection $c$ fixing the affine origin and put $M=L^{\langle c\rangle}$. The notation $c$ here denotes an element of $\operatorname{Gal}(L/\mathbf Q)$. In particular $[M:\mathbf Q]=p$ and $q$ is totally ramified in $M$. For each rational local flex $O$ at $q$ let $W_M(y;O)\in\operatorname{Sel}_p(E_i/M)$ be the uniquely descended class of [the finite dual ray lift](../notes/2026-12-11-the-unique-finite-dual-ray-lift-and-the-two-study-prime-points-of-every-original-secondary-reading.md), with the other local splittings fixed. Equivalently it is obtained by imposing the usual finite condition on the elliptic coordinates at $p,q$ and the fixed old places, then restricting the dual extension to the subgroup on which the additive ray cocycle is zero. These local flexes form a torsor under $E[p](\mathbf Q_q)$, which has order $p$.

The following two conditions are equivalent.

1. There is $T\in C(M)$ such that $\sum_{a=0}^{p-1}[\sigma^aT]$ belongs to $|\mathcal L|$.
2. For some $q$-flex $O$ the actual class $W_M(y;O)$ lies in the image of $E_i(M)/p$.

The divisor in the first condition is one closed point of degree $p$ with residue field isomorphic to $M$. In fact a repeated orbit in this sum would give a rational point of $C$, contradicting its period. The assertion about its complete linear system keeps track of the original Kummer class, even when several Selmer classes give the same underlying torsor.

## From the finite Selmer class to a divisor with the exact class

Suppose that the second condition holds. Identify a representative in $E_i(M)$ with $R\in E(L)$ satisfying $cR=-R$. The dual ray cocycle gives
$$
     \operatorname{Kum}_L((\sigma-1)R)=\pm\operatorname{res}_L y.
$$
This is the change of the elliptic component under $\sigma$ of the restricted finite dual lift: its quotient evaluated at $\sigma$ is $1$ and the defining extension cocycle is $y$ up to sign. There is no invariant quotient ambiguity over $M$, since $\chi_i$ is nontrivial there. Choose an integer $k$ with $2k\equiv1\bmod p$. The point
$$
     Q=\pm k(1+c)(\sigma-1)R
       =\pm k(\sigma-\sigma^{-1})R\quad\text{lies in }E(M).
$$
Choose the sign so that $\operatorname{Kum}_L Q=-\operatorname{res}_L y$; conjugation fixes the restriction of the original untwisted class $y$. Restriction from $M$ to $L$ is injective in odd-primary cohomology by corestriction, so the equality already holds over $M$. The sum of the $\sigma^a Q$ is zero as an actual point, by cancellation. The torsor of solutions of $p(T-U)=Q$ has class $\operatorname{res}_M y+\operatorname{Kum}_M Q=0$ under the given cocycle convention. Thus it has an $M$-point $T$. Summing the equalities $p[\sigma^aT]-\mathcal L=[\sigma^aQ]$ in the relevant Picard torsors gives
$$
                  p\left(\sum_a[\sigma^aT]-\mathcal L\right)=0 .
$$
The expression in parentheses is a rational point of $E$ and $E(\mathbf Q)[p]=0$ at the eligible primes. This proves the required equality in $\operatorname{Pic}^p(C)$.

## From the divisor to the prescribed finite dual lift

Conversely put $T_a=\sigma^a T$, $D=\sum_a[T_a]$, and regard the labels as elements of $\mathbf F_p$, so that $cT_a=T_{-a}$. In the lattice $N=\operatorname{Div}^0(D_{\overline{\mathbf Q}})$ take
$$
               m=\sum_{a\in\mathbf F_p}\widetilde a[T_a],
       \qquad -(p-1)/2\le\widetilde a\le(p-1)/2 .
$$
The integral representatives sum to zero and $cm=-m$. In $N/pN$ one has $(\sigma-1)m=-v$, with $v$ the vector of ones. Indeed the coefficient difference at each geometric point is $-1$ modulo $p$, and reduction identifies $N/pN$ with the vectors of coordinate sum zero. The class of $m$ modulo $v$, after twisting by $\chi_i$, is invariant. Its connecting class from the dual of the native marked generalized Jacobian furnishes a global lift of $-\eta_i$; one may replace $m$ by $-m$ to use $+\eta_i$.

Here is the calculation on the dual coefficient sequence. The $p$-torsion realization of the dual $1$-motive $[N\stackrel{\mathrm{AJ}}{\longrightarrow}E]$ above a lift $m$ is given by pairs $(m,R_0)$ with $pR_0=\mathrm{AJ}(m)$, modulo $(p n,\mathrm{AJ}(n))$. Quotienting $N/pN$ by the line of $v$ leaves as kernel the dual of the original quotient extension associated to $D$ and $\mathcal L$. Its extension class is the cocycle of the flex $U$, so it is the coefficient sequence of the finite dual ray lift. The identification fixing its end terms is unique here since $E[p](\mathbf Q)=0$. In the twisted connecting cocycle, the quotient coordinate is $(g\cdot_{\chi_i} m-m)\bmod p$ in the line of $v$. On rotations and the chosen reflection these values are $-v$ and $0$, respectively. Thus this is the specified additive dihedral ray with the sign just described. On $G_M$ one has the integral equality $g\cdot_{\chi_i}m=m$. Consequently the elliptic component there is the ordinary Kummer class of the point $\mathrm{AJ}(m)$ under the quadratic twist, with the same possible overall sign. Write this point as $A_m\in E_i(M)$.

It remains to check that the connecting cocycle gives the chosen *finite* dual lift. At the old exceptional places the elliptic local $H^1$ vanishes outside a fixed finite set of study primes. At other good places away from $p,q$ the ray field is unramified. Inertia fixes $m$ there and a $p$-division of its Abel–Jacobi value may be chosen over the maximal unramified extension, by good reduction and the étaleness of $[p]$. The class is therefore unramified. The same conclusion holds if two geometric markings meet after reduction at one of these places.

At $q$ the inertia rotations act transitively on all labels, and every $T_a$ reduces to the same point $\overline T\in C(\mathbf F_q)$. Use the smooth local torsor model from any rational local point, and extend its degree-$p$ line bundle class. Since $D\in|\mathcal L|$, $p[\overline T]=\overline{\mathcal L}$ on the special fiber. Multiplication by $p$ on the good elliptic scheme is étale here. Thus $\overline T$ lifts to a unique rational flex $O$ in its residue disk. Each $T_a-O$ has a unique $p$-division in the formal group. The map from degree-zero divisors on the labels to these formal divisions, defined by linearity, is Galois equivariant. In the pair model it splits the division of every Abel–Jacobi value and makes the elliptic component of the connecting cocycle zero in the frame of $O$: the cocycle is the image of the lattice cocycle $(g\cdot_{\chi_i}m-m)\bmod p$. The restriction of this splitting to the line of $v$ is precisely the flex frame of $O$, since for the integral representative $D-p[T_0]$ the distinguished formal division is $O-T_0$. Hence the required finite condition is satisfied at $q$.

At $p$ there is a degree-one place of $M$ because the unramified Frobenius is a reflection. Use this embedding into $\mathbf Q_p$. The additive coordinate vanishes on its decomposition group and the restricted elliptic coordinate in $M$ is the Kummer point $A_m$ computed above. The defining cocycle $y$ is locally trivial here; changing the splitting therefore does not alter this elliptic coordinate when the quotient cocycle is zero. This proves the finite condition also at the study place. The local-to-global normalization is unique because the two fixed rank-zero twists have zero usual $\operatorname{Sel}_p$ and the global-to-local singular map is an isomorphism. The constructed connecting class consequently gives $W_M(y;O)=\pm\operatorname{Kum}_M A_m$ with consistent orientation. In particular the study-prime formula reads the logarithm of this actual signed point at the unique degree-one place whenever the indicated divisor exists.

## The single line accounting for all possible local flexes

Choose a generator $X$ of $E[p](\mathbf Q_q)$ and change the frame by $tX$ at $q$, $t\in\mathbf F_p$. In the dual extension this changes the elliptic coordinate by the product of the local additive ray character with $tX$, up to the fixed sign. This follows by applying the two splittings to a vector with specified quotient coordinate. At $q$ the ramified part of $\eta_i$ is primitive. Tensoring with the nonzero $X$ therefore gives a nonzero singular class in $H^1(\mathbf Q_q,E_i[p])/H_f^1$. The other singular coordinates do not change. By the singular-map isomorphism there is a unique $C_{q,i}\in H^1(G_{\mathbf Q,S},E_i[p])$ with these singular data for $t=1$. It is independent of $y$. Its restriction $U_{q,i}$ to $M$ satisfies the usual conditions: restriction kills the ramified quotient at $q$ because inertia has index $p$ and acts trivially on $E_i[p]$, and preserves finite local conditions elsewhere. Moreover $U_{q,i}\ne0$. Restriction further to $L$ is injective on rational $H^1$ by $E_i[p](L)=0$, as in the degree-$p$ descent. The set of actual finite Selmer lifts over $M$ is therefore the full coset
$$
            W_M(y;O)+\mathbf F_p U_{q,i}
                          \ \subset\ \operatorname{Sel}_p(E_i/M).
$$
Its image modulo the Mordell–Weil group contains zero exactly under condition 1. If the native dihedral hyperplane does not exist, every one of the $p$ distinct Selmer classes in this coset has nonzero image in $\Sha(E_i/M)[p]$. Their images in $\Sha$ may coincide when $U_{q,i}$ itself is a Kummer point. The signed orbit sum and the finite study-place condition above identify the exact marked input needed to use this test; it supplies no independent uniform bound on those varying degree-$p$ Tate–Shafarevich groups.

## The two opposite conjugation signs in the Mordell–Weil lattice

There is a quantitative consequence that allows both finite Mordell–Weil rank and a nonzero Tate–Shafarevich group over $M$. Let $Y$ be any $d$-dimensional space of original strict rows trivial at $q$. Use the linear local frames of the degree-$p$ descent to select $W_M(y)$ linearly on $Y$. The space
$$
               D_Y=W_M(Y)+\mathbf F_p U_{q,i}
                        \ \subset\ \operatorname{Sel}_p(E_i/M)
$$
has dimension $d+1$. Indeed after restriction to $L$, applying $\sigma-1$ gives the injective restriction of $Y$ and kills the independent nonzero class $U_{q,i}$.

Let $A=E(L)\otimes\mathbf Z_p$, $N=1+\sigma+\cdots+\sigma^{p-1}$, and $B=\ker(N:A\to A)$. These lattices are torsion free since $E[p](L)=0$. The action of $\sigma$ on $B$ makes it a finite free module over the discrete valuation ring $\mathcal O=\mathbf Z_p[\zeta_p]$ by $\sigma\mapsto\zeta_p$. Indeed $\Phi_p(\sigma)=N$ annihilates $B$, and after extending scalars to $\mathbf Q_p$ the resulting module is a vector space over $\mathbf Q_p(\zeta_p)$. Set $\pi=\zeta_p-1$ and let $r^+,r^-$ be the two dimensions of the conjugation eigenspaces of $B/\pi B$. In particular $r^++r^-=\operatorname{rank}_{\mathcal O}B$. Under quadratic twist an element of $E_i(M)\otimes\mathbf Z_p$ is a point $R\in A$ with $cR=-R$. Its norm belongs to $A^{\sigma=1,c=-1}=E_i(\mathbf Q)\otimes\mathbf Z_p=0$. Thus every such $R$ belongs to $B$. Moreover $B$ is saturated in $A$, and the natural map $B/pB\to A/pA$ is injective.

Suppose a class $W_M(y)+tU_{q,i}$ is represented by such a point $R$. In $A/pA$ the square $(\sigma-1)^2$ annihilates $R$, by the cocycle relation with $\operatorname{res}_L y$. Therefore $R\in\pi^{p-3}B$, since $pB=\pi^{p-1}B$. Its coefficient in $\pi^{p-3}B/\pi^{p-2}B$ lies in the minus eigenspace of $B/\pi B$: conjugation acts on $\pi^j/\pi^{j+1}$ by $(-1)^j$ and $p-3$ is even. Multiplying by $\pi$ maps this coefficient injectively to the class of $\pm\operatorname{res}_L y$ in $\pi^{p-2}B/pB$. Hence the dimension of the image of $D_Y\cap(E_i(M)/p)$ in $Y$ is at most $r^-$. The possible contribution from its kernel, the line of $U_{q,i}$, uses the opposite sign. If this class comes from a point $R_0$, its restriction has order $p$ and $(\sigma-1)R_0=0\bmod pA$. Consequently $R_0$ has nonzero leading coefficient in $\pi^{p-2}B/pB$. Because $p-2$ is odd, $cR_0=-R_0$ forces this coefficient into the plus eigenspace of $B/\pi B$. In particular this kernel contributes at most $\min(1,r^+)$.

It follows, without assuming finiteness over $M$, that
$$
       \dim_{\mathbf F_p}\Sha(E_i/M)[p]\ \ge\
          d+1-\min(d,r^-)-\min(1,r^+).
$$
For example if both a genuine native degree-$p$ orbit as above and the point representing $U_{q,i}$ exist, then both signs occur in the reduction of $B$ and its cyclotomic rank is at least two. This conclusion distinguishes the two Mordell–Weil contributions even when their respective $p$-Selmer classes both have order $p$.
