# R3273 — A fixed inert prime and the relative density of minimal rank-zero central values in the entire split raising progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-fixed-inert-prime-and-the-relative-density-of-minimal-rank-zero-central-values-in-the-entire-split-raising-progression.md)。以下保留全部证明正文。

# A fixed inert prime and the relative density of minimal rank-zero central values in the entire split raising progression

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large split study prime $p$. Fix $a\ge1$. Call a good inert $r$ eligible if $p^a\Vert r+1$ and its row of finite mod-$p$ evaluations on the two marked rational points is nonzero. Such primes have positive density by the residual translation argument of the [double-raising theorem](../notes/2026-12-13-arbitrarily-deep-strong-double-level-raising-with-rational-p-adic-coefficients-exact-tame-depths-and-the-entire-original-truncated-usual-sha.md).

Fix **any** eligible $r$. The comparison set for $q$ is the entire set of split good primes subject to
$$
            q\not\equiv\pm1\bmod p,\qquad p^a\Vert q+1-a_q(E).
$$
Inside this set a Chebotarev subset of relative density at least
$$
                     (1-1/p)^2(1-2/p)(1-2/(p-1))                      \tag{1}
$$
has the following simultaneous properties. There is a unique congruent positive double Steinberg branch at the indicated residual place and signs, with completed coefficient order $\mathbf Z_p$ and exact inertia valuations $a,a$. Its entire usual discrete Selmer group is $\Sha(E/\mathbf Q)[p^a]$. For $a>\mu_E$, in particular $a\ge2$, its genuine central value is nonzero of the minimum valuation
$$
                         2a+\ell\Sha(E/\mathbf Q)[p^a].                 \tag{2}
$$
The bound is uniform in the number and lengths of the old elementary divisors and in the chosen $r,a$. It is a statement about density as $q$ varies after fixing these data, with no effective cutoff for $q$.

## Both trace equations with the inert place fixed first

Keep the positive inertia classes $z_r,z_q$ and linear traces $D_v$ from the [two-place attainment argument](../notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md). Work conditionally on an old Frobenius element in the division field of level $p^{a+1}$ satisfying the displayed conditions on $q$. Orient the first CM line by residual eigenvalue one. We claim that
$$
                   U=D_q(z_r),\qquad V'=D_r(z_q)
$$
are independent uniform scalars in $\mathbf F_p$, independently of all first-level old Selmer translations. Here $z_r$ has any fixed nonzero root normalization, and the $q$-root is normalized by the ordered CM lines and the tame generator using a fixed primitive $p$th root of unity as in the two-place argument.

For the second reading take the adjoint dual class $y_r$ of the [reciprocity calculation on the signed level](../notes/2026-12-13-simultaneous-rank-one-modular-visibility-over-the-rationals-of-the-entire-original-usual-sha-at-any-finite-depth.md). Its singular part represents $D_r$ on unramified adjoint cohomology, and at old places it satisfies the dual local conditions. The old adjoint Selmer and its dual vanish, giving existence and uniqueness by Poitou–Tate. Global reciprocity on $z_q\cup y_r$ expresses $V'$ by the negative pairing at $q$ of the normalized positive root with the unramified $y_r(F_q)$. Thus both readings depend on classes fixed before choosing $q$.

In a CM basis where residual $F_r$ is the swapping involution $c$, the tame matrix of $z_r$ is a nonzero multiple of
$$
 \begin{pmatrix}1&1\\-1&-1\end{pmatrix},
$$
whereas that of $y_r$ under the trace pairing and trivialization of the twist is a nonzero multiple of $c$. On translations over $\mathbf Q(E[p])$, inertia at $r$ therefore changes the first reading by a nonzero multiple of $1-q$ (up to choice of order of the lines). It changes the second by a nonzero scalar since a single off-diagonal root pairs nontrivially with $c$. Multiplying the chosen Frobenius on the left by that inertia element realizes these additions. Conjugating the inertia by a lift of a residual scalar $zI$ fixes the adjoint translation and multiplies the dual one by $z^2$. Choose $z^2\ne1$. These two translations span the pair and fix the entire old division data and the old Selmer readings, unramified at $r$. This proves the claim, with the same conclusion for any choice of the CM scales on the two lines. The two marked point readings are themselves uniform by the independent translation calculation over the higher division field.

The probability that the marked row at $q$ is independent of the one at $r$ is $1-1/p$. Put $n=(q+1-a_q(E))/p^a\bmod p$, $\delta=(r+1)/p^a\bmod p$, $w=D_r(z_r)$. The lifting equations are
$$
                   B=n/U,\qquad A=(\delta-wB)/V'.
$$
To have $U\ne0$ and $\delta-wB\ne0$ excludes at most two values of $U$. Requiring $V'\ne0$ then gives the remaining first-stage probability at least $(1-2/p)(1-1/p)$. As in the double-raising theorem the cross matrix is invertible, the two signed conditions admit the actual positive characteristic-zero point, and $A,B\ne0$ give precisely the two exact inertia valuations. No self reading at the variable $q$ needs to be controlled, since the split self term is zero.

## The last obstruction for arbitrary marked rows

Fix the division data, the old first translations (for a basis of $U_a(T_0)$), and the two linear readings, subject to the preceding conditions. The surviving space $U_a(T_g)$ is the kernel of the two rows on $U_a(T_0)$, of even dimension $e$. Indeed the two-point plane maps isomorphically onto the local product at depth $a$, and one corrects lifts of kernel vectors by $p$ times marked classes. Choose a basis of this kernel and representatives $x_i$ on the old group, as well as center cochains $h_{ij}$ from the [last obstruction formula](../notes/2026-12-13-a-two-step-galois-extension-and-the-exact-change-of-the-last-selmer-lifting-obstruction-under-genuine-steinberg-raising.md). One can include center cochains for every possible choice in a single finite Galois problem, since the residual space is finite.

The residual cocycles at $v=q,r$ now need only be coboundaries, $x_j=dw_{j,v}$. Use the corrected local unramified cocycles
$$
                        H_{ij,v}=h_{ij}+x_i\cup_\odot w_{j,v}.
$$
In fact $dH_{ij,v}=0$ by the sign in the Leibniz rule, and changing $w_{j,v}$ by an invariant changes $H_{ij,v}$ by a coboundary since $x_i$ too is locally exact. In formula (1) of the last obstruction calculation use $H_{ij,v}$ instead of $h_{ij}$. To verify this directly, its correction cochain satisfies $dz_v=-t\cup x_i$, hence
$$
 z_v\cup x_j=-(t\cup x_i)\cup w_{j,v}-d(z_v\cup w_{j,v}).
$$
This is precisely the claimed replacement. The diagonal and opposite corrected entries are zero and negatives in cohomology by expanding $d(w_{i,v}\odot w_{j,v})$.

The classes $z_r,y_r$ restrict to homomorphisms over $\mathbf Q(E[p])$, and the old division field is abelian there. Thus the independent commutators in the last obstruction calculation leave all the fixed readings unchanged. At $q$ they translate each $H_{ij,q}(F_q)$ independently for $i<j$, with $w_{j,q}$ fixed since the first translations are unchanged. The $r$ values are fixed. Consequently the actual obstruction matrix in this conditional fiber is distributed as
$$
                                D+J,                                   \tag{3}
$$
where $D$ is fixed and $J$ is a uniform alternating matrix of size $e$. This uses $A\ne0$ and nondegeneracy of the pairing of a nontrivial tame root with unramified dual cohomology. All statements about uniformity here are counting assertions on finite Frobenius fibers: the independent translations act transitively on the listed free data.

## A uniform nonsingularity bound and density

For $e=0$ the matrix is nonsingular. Otherwise for any nonzero $x\in\mathbf F_p^e$ the vector $Jx$ is uniform on $x^\perp$, by extending $x$ to a basis. Thus $\Pr((D+J)x=0)$ is zero unless $x^t D x=0$, in which case it is $p^{1-e}$. If the quadratic form is nonzero it has at most $2p^{e-1}$ zeros by the elementary polynomial root bound, and a singular matrix has at least $p-1$ nonzero kernel vectors. Its probability is at most $2/(p-1)$. If the quadratic form vanishes identically, the matrix is alternating, hence singularity in even dimension gives at least $p^2-1$ nonzero kernel vectors. Its probability is at most $(p^e-1)p^{1-e}/(p^2-1)<2/(p-1)$ as well.

Nonsingularity forces the whole new group to stop at depth $a$ by the last obstruction theorem. The true finite group identification and the integral specialization in the two-place attainment argument give (2). The choices of Frobenius elements in the finite counting argument can be made in a common finite normal extension. Taking the union of conjugacy classes of the successful elements can only increase their proportion, and each gives the stated intrinsic conclusion using a corresponding choice of decomposition embedding. The comparison condition is itself conjugacy invariant. Chebotarev therefore proves (1). In particular a generic auxiliary rank-zero central value at fixed $p,a$ has the original exact arithmetic length, including when this length is at least $4a$.
