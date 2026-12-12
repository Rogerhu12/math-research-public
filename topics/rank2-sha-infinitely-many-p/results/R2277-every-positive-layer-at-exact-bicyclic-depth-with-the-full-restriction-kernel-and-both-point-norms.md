# R2277 — Every positive layer at exact bicyclic depth with the full restriction kernel and both point norms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-every-positive-layer-at-exact-bicyclic-depth-with-the-full-restriction-kernel-and-both-point-norms.md)。以下保留全部证明正文。

# Every positive layer at exact bicyclic depth with the full restriction kernel and both point norms

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and let $p$ be sufficiently large split in $F,K$. Write
$$
 T=\Sha(E/\mathbf Q)[p^\infty]=\Sha(E/F)[p^\infty],\qquad
 T/T_{\rm div}\simeq\bigoplus_{j=1}^h(\mathbf Z/p^{a_j})^2,\qquad
 n=2+\operatorname{corank} T,\qquad d=n+2h .
$$
Use $M_L=E(L)^\wedge_p$, with $M^\pm$ the two signs of $M_F$. Fix any $B\ge1$.

**Theorem.** There is a full-spectrum acyclic ring class extension $D/F$ with group $C_{p^B}^2$, split above $p$ and the bad primes. Write $D_m$ for its quotient field at equal depth $m$ and $L_m=D_m^{\langle c\rangle}$ for a reflection. For all $1\le m\le B$ simultaneously, with $q=p^m$, one has the following.

1. Every class of $\operatorname{Sel}_{q}(E/\mathbf Q)$ restricts to the finite Kummer class of a trace-zero point in the saturation of the **one actual conductor Heegner orbit** over $D_m$. The full kernels, without local conditions on their sources, are
$$
 \begin{split}
 \ker(H^1(F,E)\longrightarrow H^1(D_m,E))&=T[q],\\
 \ker(H^1(\mathbf Q,E)\longrightarrow H^1(L_m,E))&=T[q].
 \end{split}                                                       \tag{1}
$$
2. In the nontrivial order of the [determinant formula](../notes/2026-12-12-a-determinant-formula-for-the-full-reduced-primary-and-its-minimal-growth-over-abelian-fields.md) the parameter image and point norm are exactly
$$
       Y_{D_m}=q\,\operatorname{Sel}_{q}(E/\mathbf Q)
                       \ \subset\ \operatorname{Sel}_{q^2}(E/F),
 \qquad
       \operatorname{Tr}_{D_m/F}M_{D_m}=q M^+\oplus q^2 M^- .        \tag{2}
$$
Here $q$ on the first right side means multiply ambient integral coordinates by $q$ in passing from modulus $q$ to $q^2$. This is the coefficient inclusion on Selmer.
3. In a Smith basis of the original positive parameter module, the $d$ directions can be realized on $d$ specified mixed cyclic rows with distinct residual slopes. Use any basis of the integral radical extending a basis of $M^+$. A free coordinate is realized at depth $m$, a coordinate of the $j$th finite pair at depth $\min(m,a_j)$. At its own depth each cyclic parameter image is precisely that line and the cyclic index length is $d-2$ times the depth. In particular there are two degree-$q$ intermediate fields $C/F$ with **zero** restriction kernel, for each of which $D_m/C$ is cyclic everywhere unramified of degree $q$, split above all conductor primes, the bad primes and $p$.

No depth requirement involving the finite pairs remains. The degree $q^2$ is forced for one saturated abelian orbit as soon as $T[q]$ contains two independent elements of order $q$, by the [two-class bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md).

## Enough distinct mixed rows

We first verify $d\le (1/2+o(1))p$, so in particular $d\le p-1$ for all sufficiently large split primes. Choose one CM summand $\beta=E[\pi]$ of $E[p]$ over $K$ and write $H=K(\beta)$. Quadratic descent of finite Selmer and exchange of the two summands by conjugation identify the original Selmer space with the finite Selmer space for this summand over $K$. Indeed the local Kummer conditions split by the CM idempotents and the invariant classes in the direct sum are the graph of conjugation. The degree of $H/K$ is $p-1$, by the action of ordinary connected inertia as in the [single division field calculation](../notes/2026-12-11-an-infinite-hilbert-class-field-tower-over-either-single-ordinary-division-field.md).

There is no anomalous reduction here for large split $p$. The point $(0,15)$ has order three, so the Hasse interval and divisibility by three exclude $p\mid\#E(\mathbf F_p)$. Thus at either completion above $p$ the local finite space comes entirely from the formal group, of dimension one modulo $p$. The $\pi$ summand contributes this dimension at the connected place and zero at the other, by the CM action on the formal group. At each fixed old prime the finite space is zero for large $p$ by the finite index formal subgroup of residue characteristic different from $p$. Away from these places classes are unramified. Killing the connected localization therefore leaves at least $d-1$ dimensions unramified on restriction to $H$, where $\beta$ is trivial. Restriction is injective by the degree. Class field theory gives
$$
                   p^{d-1}\le |\mathrm{Cl}(H)|.
$$

We record the discriminant estimate to track the coefficient of $p$. At the connected prime the different exponent is $p-2$ by total tame ramification, and the other prime above $p$ is unramified. At each fixed bad place one fixed local extension gives good reduction, since $j=0$. After that base change the division fields are unramified at this place. Transitivity of differents in the compositum bounds the local different exponent divided by ramification index by the corresponding fixed bound. With the fixed discriminant of $K$ this gives $|\Delta_H|\le C^p p^{p-2}$. Put $N=2(p-1)$ and $X=(4/\pi_{\mathbf R})^{N/2}\sqrt{|\Delta_H|}$, where $\pi_{\mathbf R}$ is the circle constant. Minkowski's bound gives an integral ideal of norm at most $X$ in each class. For $\sigma=1+1/\log p$,
$$
 |\mathrm{Cl}(H)|\le X^\sigma\zeta_H(\sigma)
        \le X^\sigma(1+\log p)^N .
$$
The Euler product comparison with $\zeta(\sigma)^N$ proves the second bound. Taking logarithms gives the claim.

## Independent corrections at both ends of each entry

Fix the [integral prescription with two disjoint supports](../notes/2026-12-12-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md) at depth $B$. Use its single constant positive lattice with alternating matrix $A_0$ in the stated basis $e_1,\ldots,e_d$. The free directions include the first two old points. Set $b_i=B$ on the free directions and $b_i=\min(a_j,B)$ on pair $j$. Thus $A_0e_i$ is divisible by $q_i=p^{b_i}$.

Normalize the mixed rows to $\rho_i=(1,s_i)$ with $s_i$ units distinct modulo $p$. In odd variables $u,v$ write $L_i=v-s_i u$ and $P=\operatorname{diag}(L_i)$. Take $J$ of size $d+1$ alternating with every strict upper entry one. Prescribe the initial positive quadratic block and mixed linear column as in
$$
                \operatorname{diag}(P,1)^{\rm t}
                         J\operatorname{diag}(P,1).                \tag{3}
$$
In particular $l=(L_i)_i$ is the last column above the diagonal. At each row choose a free pivot index $k(i)\ne i$. The value of the mixed column there on the pivot is a unit. Correct every coordinate except the pivot by a multiple of the pivot to lie in the kernel of $l(\rho_i)$. This keeps $e_i$ unchanged. Denote the $d-2$ other corrected basis vectors by $U_i$. The quadratic form restricted to the corrected space has radical $e_i$ modulo $p$. Indeed the signed positive Pfaffians are, up to signs, $\prod_{j\ne i} L_j$ in coordinate $i$ because all even principal Pfaffians of $J$ are one. At $\rho_i$ only the $i$th survives, and splitting off the pivot and last coordinate proves the claim.

For every $i$ take an independent $\gamma_i\in pU_i^\vee$. We can perturb the quadratic block by multiples of $p$ so that at $\rho_i$ its column on $e_i$, restricted to $U_i$, is exactly $\gamma_i$. For each ordered pair $j\ne i$ prescribe the $(j,i)$ entry of the perturbation at $\rho_i$ to be the corresponding component, or zero for $j=k(i)$. For each unordered pair these are just two values of one binary quadratic with the sign at the other end reversed. The forms $uL_j/(s_i-s_j)$ and $uL_i/(s_j-s_i)$ interpolate these two values over $\mathbf Z_p$. The zero pivot value ensures the prescribed values are unchanged by the pivot correction. The wedge ambiguity of the integral prescription vanishes on the kernel of $l(\rho_i)$.

As in the [simultaneous free-line calculation](../notes/2026-12-12-simultaneous-free-lines-and-all-positive-marks-in-one-full-bicyclic-field-without-the-finite-length-loss.md), use one unit Jacobian minor at the residual solution of the successive two support equations, including the wedge variable. The two minors together are block triangular. Fixing the other variables and lifting digit by digit gives exponent rows preserving all congruences of the whole tuple $\gamma=(\gamma_i)_i$. At every such lift the residual positive Pfaffians give a basis of the binary forms of degree $d-1$ by evaluation at the $d$ rows. In every nontrivial character of maximal coordinate order $p^j$ the two odd variables divided by a uniformizer of valuation $1/\varphi(p^j)$ give a nonzero pair modulo that uniformizer. The entries of $A_0$ are in $p$, of valuation strictly larger than $2/\varphi(p^j)$. The initial positive Pfaffians therefore have no simultaneous zero there. This proves full spectrum by the [actual point theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md).

## Simultaneous equations at the individual orders

Along row $i$ put $u=z$, $v=[s_i]z$ with $[s]z=(\sigma^s-\sigma^{-s})/2$ for $\sigma=z+\sqrt{1+z^2}$, and put $t=z^2$. Carry out the pivot correction with the entire mixed column divided by $z$, solving the pivot row for the negative coordinate. The pivot is free, so the positive constant form is unchanged. On $U_i,e_i$ the remaining block has shape
$$
 \begin{pmatrix}
  A_i+t C_i(t)&q_i a_i'+t b_i'(t)\\
  -q_i(a_i')^{\rm t}-t b_i'(t)^{\rm t}&0
 \end{pmatrix},\quad
 A_i\equiv0\bmod p,\quad C_i(0)\ \text{invertible},\quad
 b_i'(0)=\gamma_i .                                                 \tag{4}
$$
Here $a_i'$ is the fixed constant column on $U_i$ divided by $q_i$. Let $\nu_i(t)$ be the symmetric geometric sum of length $q_i$ and put $R_i(t)=(\nu_i-q_i)a_i'/t$. Its constant belongs to $pU_i^\vee$ since $[t]\nu_i=q_i(q_i^2-1)/24$.

The individual construction is the [finite cyclic equation](../notes/2026-12-12-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md). To see simultaneous solvability, let $\partial g=(g-g(0))/t$. For a fixed tuple solve
$$
 Z_i=C_i^{-1}\partial(R_i-b_i')-C_i^{-1} A_i\partial Z_i .
$$
The iteration converges integrally. For two tuples agreeing modulo $p^l$, coefficients of $C_i^{\pm1},b_i'$ of degree $j$ agree to valuation at least $l-\lfloor\log_p(2j+2)\rfloor$, by (5)–(7) of the [compact-line construction](../notes/2026-12-12-a-full-cyclic-heegner-field-of-the-exact-order-for-every-divisible-usual-class.md). Indeed the two exponent rows have the input congruence and composing with the fixed cyclic row preserves it. In the term of the iteration with $k$ occurrences of $A_i$, the constant uses coefficients at most through $k+1$. The $k$ factors pay the full loss since $\lfloor\log_p(2k+4)\rfloor\le k$. Thus $Z_i(0)$ preserves the entire congruence, including dependence on other rows. The equations
$$
                      \gamma_i=R_i(0)-A_i Z_i(0)
$$
give a strict contraction on the product of the $pU_i^\vee$. At its fixed point $(tZ_i,1)$ maps under (4) into $(\nu_i)$, with upper component exactly $\nu_i a_i'$ and the last component forced by alternation. Restoring all coordinates gives a column $y_i(z)$ with constant $e_i$ and an adapted coordinate one. For **every free** $e_i$ we have $a_i'=0$, so the column is in the formal kernel before taking any group relations.

The finite cyclic equation now applies at each $b_i$ and all lower depths. In particular the cyclic image is exactly the claimed line. This argument uses a single pair of exponent rows for all $i$. Along every mixed row the assertion on ramification and splitting follows from the disjoint supports and mutual splitting in the integral prescription.

At depth $m$ take the cyclic representatives at depth $k_i=\min(m,b_i)$. Under coefficient inclusion to level $m$ these finite Kummer representatives are multiplied by $p^{m-k_i}$. Their restrictions to $D_m$ are still trace-zero point classes. They give the basis generators $p^{m-k_i}e_i$ of $\ker(A_0\bmod q)$, hence every positive finite class. Full spectrum puts all these trace-zero points in the saturated actual orbit. One can take honest points at finite precision, since completion commutes with the kernel of trace on finitely generated point groups.

## Cutting out the full parameter image

Write $\Lambda=\mathbf Z_p[\operatorname{Gal}(D_m/F)]$, $N$ for the group sum, $R=\Lambda/(N)$ and $\mathcal A$ for the graph. Thus $Y_{D_m}$ is the augmentation modulo $q^2$ of $\ker(\mathcal A:R^{d+1}\to R^{d+1})$. For each cyclic quotient of degree $q$, specialization maps $R$ to the analogous cyclic order since $N$ maps to $q$ times its norm. Hence $Y_{D_m}$ modulo $q$ is contained in every corresponding cyclic image. The first two free rows have images with zero intersection. Consequently
$$
                    Y_{D_m}\subset q\,\operatorname{Sel}_q(E/F).
                                                                    \tag{5}
$$
Dividing ambient coordinates by $q$ is legitimate because the original condition is the kernel of the constant matrix modulo $q^2$.

A further formal relation removes the negative coordinate completely. Use one free row, say $i=1$. In $\mathbf Z_p[[u,v]]$ let $w=v-[s_1]u$, and extend the formal column from that row by taking $y=y_1(u)$ independent of $v$. Then
$$
                         \lambda=y^{\rm t}\mathcal A/w
$$
is an integral row: its numerator vanishes at $w=0$ by the exact formal kernel. Its constant has last entry one, since the last entry of the numerator has linear term $L_1$, and all its other constants are zero. Indeed the positive block has no linear terms, $y^+(u)=e_1+O(u^2)$, and the negative coordinate is odd. For the full formal signed Pfaffian vector $f$ one has $\lambda f=0$ by cancellation in the formal ring. In the actual order $R$ every kernel vector is on that Pfaffian line rationally at each character by fullness. Therefore $\lambda$ kills the entire kernel integrally by torsion freeness of $R$. Its augmentation shows that the last coordinate of $Y_{D_m}$ is zero modulo $q^2$.

Conversely take an old positive parameter $x\bmod q$ and a trace-zero point representative $X$ over $D_m$ as above, in integral graph coordinates. Thus $X\equiv Nx\bmod q$ for an integral lift $x$, and $\operatorname{aug}X=0$. The column $(Nx-X)/q$ maps into the kernel over $R$ by torsion freeness, and its augmentation is $q x$. This proves the first equality of (2).

By the integral gluing in the determinant formula the usual image of $Y_{D_m}$ is exactly the usual restriction kernel. The coefficient inclusion preserves the underlying usual class, so this kernel is $T[q]$. Any class in the full Weil–Châtelet kernel is killed by $q^2$ by transfer. Locally the old bad places and places over $p$ split. At a conductor place the local finite group modulo $p$ vanishes by acyclicity, so the local Weil–Châtelet $p$-primary vanishes by local duality. Elsewhere an unramified extension at good reduction has zero local restriction kernel, by the unramified local condition for good reduction (equivalently Lang's theorem on reduction and surjectivity of the unramified formal norm). This proves the first equality of (1), and quadratic restriction and transfer prove the second.

Finally the trace of any point has parameter in $Y_{D_m}$ modulo $q^2$, by projecting the integral graph to $R$. The old point lattice is saturated in the free parameter lattice by compact Kummer and kernel saturation. Hence the norm lies in $q M^+\oplus q^2 M^-$. It contains $q^2 M_F$ by transfer. Each of the first two cyclic fields of degree $q$ has its specified old direction in its point norm modulo $q$ by the cyclic trace comparison, with zero usual kernel. Tracing those points from $D_m$ multiplies by $q$, proving the other inclusion of (2).

Thus one unramified cyclic step from a cyclic field with injective restriction already suffices for the entire original layer. The argument controls the fields and the exact kernels, leaving open the boundedness in $m$ of the orders of these kernels for infinitely many different $p$.
