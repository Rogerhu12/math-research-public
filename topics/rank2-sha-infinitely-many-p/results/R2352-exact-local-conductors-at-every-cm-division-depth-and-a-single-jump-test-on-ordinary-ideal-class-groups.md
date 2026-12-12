# R2352 — Exact local conductors at every CM division depth and a single-jump test on ordinary ideal class groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-local-conductors-at-every-cm-division-depth-and-a-single-jump-test-on-ordinary-ideal-class-groups.md)。以下保留全部证明正文。

# Exact local conductors at every CM division depth and a single-jump test on ordinary ideal class groups

Let the CM curve $E/\mathbf Q$, its CM field $K$, $r=\operatorname{rk}E(\mathbf Q)\ge1$, and the sufficiently large nonanomalous split prime $p=\pi\bar\pi$ be as in [R2348](../notes/2026-12-12-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md). For $e\ge1$ put
$$
 F_e=K(E[\pi^e]),\quad R_e=\mathbf Z/p^e,\quad
 \Delta_e=\operatorname{Gal}(F_e/K),\quad
 \psi_e:\Delta_e\overset{\sim}{\longrightarrow}R_e^\times .
$$
Write $\mathfrak P_e$ for its unique prime above $\pi$. For $m\ge0$ put
$$
 B_e(m)=\mathrm{Cl}_{\mathfrak P_e^m}(F_e)/
       (p^e,\ \delta-\psi_e(\delta)\ :\ \delta\in\Delta_e)
                   \mathrm{Cl}_{\mathfrak P_e^m}(F_e).
$$
Thus $B_e(0)$ uses the full ordinary ideal class group. We take a **quotient** imposing the actual finite character, including its wild part. No idempotent for a group of order divisible by $p$ is involved. Let $S_e^\pi=\operatorname{Sel}_{\pi^e}(E/K)$ be the ordinary one-sided Selmer group, which identifies with the ordinary rational $p^e$-Selmer group by restriction and projection as in R2348.

The $\psi_e$-equivariant evaluation gives
$$
 \operatorname{Hom}(B_e(2p^{e-1}),E[\pi^e])\simeq S_e^\pi,\qquad
 \operatorname{Hom}(B_e(0),E[\pi^e])
          \simeq \ker\big(S_e^\pi\to E(K_\pi)/\pi^e\big).             \tag{1}
$$
Here $E[\pi^e]$ is a cyclic group of order $p^e$, and equivariance of maps from the displayed quotient is automatic. In fact if a global class has local order $p^j$ at $\pi$ in its local Kummer group, $1\le j\le e$, its restriction to $F_{e,\mathfrak P_e}$ as a homomorphism of the local absolute Galois group has **exact conductor exponent**
$$
                              2p^{j-1}.                               \tag{2}
$$
Local order one corresponds to a trivial local homomorphism. Accordingly (1) describes a ray-modulus filtration with possible growth only at $2,2p,\ldots,2p^{e-1}$, by at most a factor $p$ at each step.

Put $h_e=\log_p|B_e(0)|$, $s=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. Then
$$
                  h_{e+1}-h_e\ \ge\ r-1+s
                \quad\text{for every }e\ge1,\qquad
                  h_{e+1}-h_e=r-1+s\quad(e\gg_{E,p}1).              \tag{3}
$$
In particular for a fixed rank-two, root-number-$+1$ curve the following are each equivalent to ordinary $p$-primary finiteness:
$$
               h_e<3e\quad\text{for some }e\ge1,\qquad
               h_{e+1}-h_e\le2\quad\text{for some }e\ge1.            \tag{4}
$$
When finite, eventually every ratio $|B_{e+1}(0)|/|B_e(0)|$ equals $p$; when infinite, every such ratio is at least $p^3$. These criteria involve ordinary class group quotients of actual single-sided division fields, with no unknown finite primary part in either threshold.

For the target $y^2=x^3+225$ the ordinary quotient and its strict-Selmer interpretation are already established in [the earlier scalar quotient theorem](../notes/2026-12-10-the-scalar-quotient-of-the-bare-cm-division-class-groups-at-every-level-and-its-original-strict-division-field.md) and [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). They identify $B_e(0)=C/p^e C$ with $\operatorname{rank}_{\mathbf Z_p}C=1+s$. Thus the ordinary growth and its single-jump formulation (3)–(4) are already consequences of the earlier structure theorem for this curve. [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md) further removes the rational point direction using one fixed point. The residual ordinary class-group and parity comparison in R2348 is also related to [De–Majumdar–Mondal, Theorem B and its cited earlier work of Rubin](https://arxiv.org/abs/2412.13022). The computation here concerns the ramified side of (1): the exact conductor (2) persists over every higher linear division field, and gives all the intermediate ray quotients in (8). We include the finite-level growth argument to specify how this filtration meets the established ordinary endpoint.

## Discriminants of the two local towers

In this section the base is $k_0=K_\pi=\mathbf Q_p$, normalized by $v(p)=1$. The connected formal group of $E$ has height one, and $[\pi]$ is a formal endomorphism with linear term $\pi$ of valuation one, and with reduction of order $p$ and unit leading coefficient. Indeed the opposite endomorphism is a formal automorphism, and the $p$-multiplication series has this height. The distinguished degrees of $[\pi^j]$ are consequently $p^j$. We work with a formal parameter over the integers of $k_0$. Since the reduction group has order prime to $p$, $E(k_0)/\pi^e$ is cyclic of order $p^e$ and is generated by any formal point $U$ with parameter of valuation one, by the formal logarithm for $p>2$. All local computations concern this actual formal group; no identification with an untwisted multiplicative formal group is needed.

Write $F_j^{\mathrm{loc}}$ for the completion of $F_j$ at $\pi$. The distinguished Weierstrass polynomial of the series
$$
                         [\pi^j](T)/[\pi^{j-1}](T)
$$
has degree $d_j=p^{j-1}(p-1)$ and is Eisenstein: its constant term before preparation is $\pi$, and modulo the maximal ideal the series has initial order $d_j$. A primitive $\pi^j$-torsion parameter $z_j$ is a uniformizer generating $F_j^{\mathrm{loc}}$. The other torsion points are its CM multiples, and the marked single line has degree at most $d_j$ from its character, so the local and global linear degrees both equal $d_j$ and $\mathfrak P_j$ is unique. With integers generated by this uniformizer, the different is given by the derivative of its Eisenstein polynomial. The invariant differential of the formal group gives $v([\pi^j]'(z_j))=j$, since the two invariant-differential factors are units. At $z_j$ the denominator in the quotient is the parameter of a primitive $\pi$-torsion point, of valuation $1/(p-1)$. The unit from Weierstrass preparation does not affect the derivative valuation at a zero. Thus the discriminant exponent over $k_0$ is
$$
                   d(F_j^{\mathrm{loc}}/k_0)
                           =j\,p^{j-1}(p-1)-p^{j-1}.                 \tag{5}
$$

Now take a point in $[\pi^j]^{-1}U$ whose parameter is $t_j$. The distinguished polynomial of $[\pi^j](T)-t(U)$ is Eisenstein of degree $p^j$, for the same reason and $v(t(U))=1$. The field $L_j=k_0(t_j)$ is totally ramified, its integral ring is generated by $t_j$, and the invariant differential gives
$$
                      d(L_j/k_0)=j p^j.                              \tag{6}
$$
Take compatible $t_j$ so $L_{j-1}\subset L_j$. The Galois closure over the linear field has all the Kummer translations of order $p^j$. Indeed the mod-$p$ Kummer class of $U$ on the formal line is nonzero and remains nonzero upon restriction to $F_j^{\mathrm{loc}}$ by inflation–restriction and a central scalar nontrivial modulo $p$ in $\Delta_j$. The translation subgroup of the cyclic line is therefore primitive and equals the whole line. Hence the full affine Galois group at level $j$ is $R_j\rtimes R_j^\times$.

The permutation representation on the roots of (6) is the representation of this affine group on the translation line. Its difference from the permutation representation at level $j-1$ is an actual irreducible representation: after Fourier decomposition of the translation group it is the sum of its characters of exact order $p^j$. The unit group acts simply transitively on these primitive characters. It is therefore induced from any one such character $\theta_j$ over $F_j^{\mathrm{loc}}$. The conductor of the permutation representation of a local field extension equals its discriminant exponent. Artin conductor induction for a one-dimensional character in a totally ramified extension gives $a_{k_0}(\operatorname{Ind}\theta_j)=d(F_j^{\mathrm{loc}}/k_0)+a_{F_j^{\mathrm{loc}}}(\theta_j)$, where $a$ is the multiplicative conductor exponent. By (5) and the difference of the two exponents in (6),
$$
      a_{F_j^{\mathrm{loc}}}(\theta_j)=
       j p^j-(j-1)p^{j-1}
             -\big(jp^{j-1}(p-1)-p^{j-1}\big)=2p^{j-1}.             \tag{7}
$$
For the standard local different, conductor–discriminant, and induction formulas see J.-P. Serre, *Local Fields*, Chapters III, IV and VI. All the representations used here can be taken over characteristic zero of residue characteristic different from $p$.

It is important that (7) does not increase when restricted to $F_e^{\mathrm{loc}}$ for $e>j$. The extension $F_e^{\mathrm{loc}}/F_j^{\mathrm{loc}}$ is cyclic of order a power of $p$. Every nontrivial character of its unique degree-$p$ subextension has conductor $p^j$ over $F_j^{\mathrm{loc}}$: by the discriminant tower formula and (5) the relative discriminant exponent is $p^j(p-1)$, and the $p-1$ nontrivial characters of that subextension have identical conductor. Every nontrivial character $\nu$ of the larger cyclic quotient has conductor at least $p^j$ since a power of it has order $p$. This is greater than $a(\theta_j)=2p^{j-1}$. Hence $a(\theta_j\nu)=a(\nu)$ for all such $\nu$. Apply conductor induction to the restriction of $\theta_j$ to $F_e^{\mathrm{loc}}$ and also decompose its induction as $\bigoplus_\nu\theta_j\nu$. The sum of the conductors of the nontrivial $\nu$ is the relative discriminant exponent and cancels on the two sides. This leaves exactly (7) upstairs. A local Kummer class of order $p^j$ at level $e$ is the image of a primitive level-$j$ Kummer class under the coefficient inclusion, up to a unit: locally it is the Kummer class of a multiple of valuation $e-j$ of a generator of the free point lattice. Its character on $G_{F_e^{\mathrm{loc}}}$ therefore has the conductor just computed. This proves (2).

## Global ray conditions and the ordinary class group

The group $H^1(K,E[\pi^e])$ identifies by restriction with the $\Delta_e$-equivariant continuous homomorphisms $G_{F_e}\to E[\pi^e]$. In fact $H^i(\Delta_e,E[\pi^e])=0$ for positive $i$, since the central Teichmüller scalar $-1$ acts as $-1$ on the coefficients and an inner automorphism is trivial on cohomology. This handles both the kernel and the possible $H^2$ obstruction in restriction–inflation, even though $|\Delta_e|$ is divisible by $p$ at $e>1$.

At $\pi$ the $\pi^e$-Kummer subgroup equals the entire local $H^1(K_\pi,E[\pi^e])$: neither this finite line nor its Cartier dual has local rational invariants, by the two nonanomalous ordinary lines; the local Euler characteristic formula gives cardinality $p^e$, already attained by the point Kummer subgroup. Thus the maximal conductor allowed there is exactly the local bound (2). At $\bar\pi$ the local $\pi^e$-Kummer condition is zero, and an unramified-over-$F_e$ equivariant character is automatically zero there. Indeed $F_e/K$ is unramified at $\bar\pi$ and the $\Delta_e$ decomposition group acts through a scalar nontrivial modulo $p$; conjugation on its unramified quotient fixes the Frobenius value. It must therefore vanish, and inflation from the local unramified linear quotient cannot produce a class because of that scalar. At other good places away from $p$, the usual condition agrees with unramifiedness; the linear field is already unramified there. At the finitely many bad places the local finite $E[\pi^e]$-cohomology is zero for all $e$ when $p$ is sufficiently large, by the local duality argument of R2348. Conversely a class zero there stays zero on restriction. Complex places give no condition.

Consequently global class field theory identifies the dual of $B_e(m)$ with those ordinary $\pi^e$-Selmer classes whose local character over $F_e^{\mathrm{loc}}$ has conductor at most $m$, as soon as one also recognizes that any equivariant ray character gives a global class by the restriction isomorphism and meets the local conditions just verified. This proves (1) at the largest modulus in the statement. For $m=0$, an unramified homomorphism at $\mathfrak P_e$ that is equivariant for the totally ramified $\Delta_e$ has zero Frobenius value by a nontrivial Teichmüller scalar. Restriction on local cohomology to $F_e^{\mathrm{loc}}$ is injective by the same scalar. This proves the ordinary assertion. More precisely, if $j$ is the largest index at most $e$ with $2p^{j-1}\le m$ (take $j=0$ if there is none), and if the local image of $S_e^\pi$ has order $p^{t_e}$, then
$$
                          |B_e(m)|=|B_e(0)|\,p^{\min(j,t_e)}.        \tag{8}
$$
This is precisely the size of the preimage of the order-$p^j$ subgroup in the cyclic local image. In particular the bound is sharp at every realized local order, independently of the wild size of the linear level.

## Reading ordinary primary finiteness from one jump

Let $k_e=e-t_e$. Fix an identification of the local $p$-adic point lattice with $\mathbf Z_p$, so $k_e$ is the logarithmic index of the local Selmer image in its cyclic level-$e$ quotient. Reduction from level $e+1$ into level $e$ sends the Selmer group into the corresponding Selmer group. Therefore $k_{e+1}\ge k_e$: if a smaller index occurred the local subgroup at level $e+1$ would project to a larger one at level $e$. This is valid also when the old image is zero. Moreover $k_e$ is bounded independently of $e$. Indeed any fixed rational point of infinite order has nonzero local formal logarithm after multiplying by the fixed prime-to-$p$ order of the reduction group. Its $\mathbf Z_p$-multiples have finite index in the one-dimensional local lattice and are contained in the local Selmer image at every level. Thus $k_e$ is eventually constant.

By (1), the ordinary quotient has the exact size
$$
                 h_e=(r-1)e+\log_p|\Sha(E/\mathbf Q)[p^e]|+k_e.       \tag{9}
$$
Here we used $|S_e^\pi|=p^{er}|\Sha(E/\mathbf Q)[p^e]|$ via the ordinary restriction and projection, and the image size $p^{e-k_e}$. Writing the $p$-primary usual group as $s$ divisible directions plus a finite group, its logarithmic size increase between successive torsion levels is at least $s$ and eventually equals $s$. Together with monotonicity and stabilization of $k_e$ this proves (3). For a positive-sign rank-two curve $s$ is even by $p$-parity. If $s>0$ then (9) yields $h_e\ge3e$ and (3) gives jump at least three at every step. If $s=0$ then (9) is $e$ plus a bounded term and the jumps eventually equal one. This proves both equivalences in (4).

The local conductor (2) is explicit, while (4) only needs the smaller ordinary quotients and permits an arbitrarily high starting level at each $p$. The remaining task for this approach is an independent arithmetic bound on a single ordinary jump, or on $h_e$ itself, for infinitely many split $p$ of one fixed positive-sign rank-two curve.
