# R1674 — Prescribed Selmer lines and exact cyclic character support

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-prescribed-selmer-lines-at-every-depth-and-the-exact-character-support-of-the-cyclic-kernel.md)。以下保留全部证明正文。

# Prescribed Selmer lines at every depth and the exact character support of the cyclic kernel

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, and retain the large study primes and admissible conductors of [the all-length calculation](../notes/2026-12-10-all-original-primary-lengths-from-the-actual-heegner-derivatives-in-arbitrary-residual-dimension.md). Put $S_j=\operatorname{Sel}_{p^j}(E/\mathbf Q)$, $d=\dim S_1>2$, $T=\Sha(E/\mathbf Q)[p^\infty]$. Identify $S_j$ with the positive subgroup over $F$ and use coefficient **inclusions** to regard $S_i$ as $S_j[p^i]$ for $i\le j$. Write $C_j=\mathbf Z/p^j$. The negative twist has one primitive point and trivial primary group. Assume only that **one** product of first derivatives is nonzero at some precision. Let $c$ be the finite [stable common order](../notes/2026-12-10-one-nonzero-derivative-stabilizes-the-content-at-all-depths-and-tests-every-initial-conductor.md). We impose no condition on the divisible or finite parts of $T$.

## Assigning every row

Fix $M>c$, $b=M-c$. Given $d-1$ functionals $L_i:S_M\to C_M$ whose restrictions to $S_1$ are independent in $C_M[p]\simeq\mathbf F_p$, we can realize **all** these rows by distinct admissible primes deep to $M$, avoiding any fixed finite set. The associated class $\kappa_{J,M}$ for this tuple has exact order $p^b$, and the switched residual Selmer group has dimension one, entirely positive. The primes can also be required to be deep to any given $B\ge M$.

Indeed, divide the system at level $M$ by its common content and reduce to residual coefficients. Its first nonzero size is $d-1$. At any nonzero tuple of this size its class $X$ is ordinary and strict and spans the switched Selmer group; the finite rows span $X^\perp$. By the replacement argument in the all-length calculation, we may exchange any place $v$ for a fresh one whose row detects $X$, provided it also detects the negative switched line on removing $v$ and the original negative point. The new tuple is again nonzero. We can first clear the excluded primes by such exchanges. The [full finite evaluation prescription](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md) allows the simultaneous negative detections with an exact positive row at level $M$ and depth $B$. In that argument add the negative residual classes via coefficient inclusion to the positive finite module. The two signs have zero intersection, restriction is injective on the full cohomology in question, and a negative functional avoiding at most two proper hyperplanes suffices. The ability to prescribe finite values does not require the negative classes to be ordinary at old places.

Insert the assigned rows in order without changing those already inserted. If the next residual row detects $X$, replace any unassigned place directly. Otherwise the row lies in the present span, and its unique expansion uses some unassigned place $v$ with nonzero coefficient, by independence from the assigned rows. Exchange $v$ first for a spare row detecting $X$. The new span no longer contains the desired row: projecting to the quotient by the old span first forces the spare coefficient to vanish, and the retained old rows omit $v$. The desired row therefore detects the new class. Replace the spare place by a prime with the desired full row. This proves the assertion, including nonvanishing of the divided class modulo $p$. Nonvanishing of that reduction gives exact order $p^b$ before and after the coefficient inclusion.

## Cyclic support

For the chosen tuple use **any** cyclic slope field $D/F$ of degree $p^M$ with every slope a unit. Write $G=\langle\sigma\rangle$, $z=\sigma-1$, $\Lambda=\mathbf Z_p[G]$, $P(L)=E(L)\otimes\mathbf Z_p$, $A=\ker(N:P(D)\to P(F))$, and $\mathcal H=\ker(\operatorname{Res}_{D/F}E\to E)$. Let $W$ be the switched Selmer group over $F$ at precision $M$. Then
$$
 \begin{gathered}
 W\ \text{is cyclic of order } p^w,\qquad b\le h\le w\le M,\\
 A\simeq\Lambda\Big/\Big(\prod_{s\in I}\Phi_{p^s}(\sigma)\Big),
 \qquad I\subseteq\{1,\ldots,M\},\qquad h=|I|,\\
 |\Sha(\mathcal H/F)[z]|=p^{w-h}.
 \end{gathered}                                                     \tag{1}
$$
Here $\Phi$ denotes the cyclotomic polynomial. Thus at most $c$ primitive character layers are missing, each occurring layer has rank exactly one, and the kernel on the usual group in (1) is cyclic. For $c=0$ the **entire** usual primary group of $\mathcal H$ is zero and the normalized complete Heegner trace generates $A$ over $\Lambda$.

In fact at every ramified prime the extension is totally ramified and the local coefficients $E[p^M]$ are constant over the base. The [equal-depth trace and local calculation](../notes/2026-12-10-a-prescribed-primitive-shafarevich-class-as-the-entire-kernel-over-one-dihedral-ring-class-field-of-minimum-degree.md) identifies the $z$-Selmer group with $W$: the local calculation there for three fully ramified conductor primes applies separately at each of our $d-1$ primes. It also gives cartesian conditions. Hence $W[p]$ has dimension one and $w\le M$. The same trace formula with $v=0$ and $s=d-2$ gives an actual $Q\in A$, the slope trace divided by $z^{d-2}$, for which the injection
$$
                 A/zA\ \xrightarrow{\partial_z}\ W
$$
sends $Q$ to a unit times $\kappa_{J,M}$. Its cokernel is exactly $\Sha(\mathcal H/F)[z]$. Consequently $|A/zA|=p^h$ for some $b\le h\le w$. 

The ring $\Lambda$ is local with maximal ideal $(p,z)$, so $A$ is cyclic. After tensoring with $\mathbf Q_p$ the group algebra is a product of fields indexed by $s=0,\ldots,M$; the trivial factor is absent in $A$. Let $I$ index the factors present. The kernel of a surjection $\Lambda\to A$ is saturated since $E(D)[p]=0$. It is the integral intersection of the rational kernel, precisely the ideal of the monic product in (1), by monic polynomial division. Each factor evaluates to $p$ at $1$, giving $h=|I|$. For $c=0$ all inequalities are equalities and $Q$ generates by Nakayama. Vanishing on $z$ implies vanishing of the full primary group since $z$ acts nilpotently on its $p$-torsion. The same argument with $w=h$ gives this last conclusion independently of $c$.

## Prescribing a line, the global kernel and the norm

Take any $x\in S_b$ of exact order $p^b$, with image $\xi\in T$ of order $p^t$ (possibly $t=0$). There are choices above for which
$$
 \partial_z\langle Q\bmod zA\rangle=\langle x\rangle,\qquad
 \langle\operatorname{res}_F\xi\rangle\subseteq
 K_D:=\ker(H^1(F,E)[p^\infty]\to H^1(D,E)[p^\infty]),\qquad
 [K_D:\langle\operatorname{res}_F\xi\rangle]\le p^c.                \tag{2}
$$
All groups in (2) are cyclic. Indeed $C_bx$ is a direct summand of $S_b$ since a coordinate in some factor of maximal length must be a unit. Embed $S_b/C_bx$ in $C_b^{d-1}$ by embedding each cyclic factor, scaling shorter factors. The resulting rows are independent on the socle $S_1$ and extend to $S_M\to C_M$ by finite duality, using $C_b=C_M[p^b]$. The strict ordinary subgroup at level $b$ is precisely the prescribed line. Its inclusion in $W$ is the unique subgroup of order $p^b$, so it equals the image of $Q$ up to generators.

By cyclic inflation the elliptic cohomology map on $\partial_z(A/zA)$ is, up to sign, the quotient $A/zA\to A/zP(D)=K_D$; its kernel corresponds under inverse elliptic Kummer to $NP(D)/p^MP(F)$. Both identities are the split-coordinate calculation in the equal-depth trace proof, valid for any $A$ without a choice of generator. This gives (2) since the index before projection is $p^{h-b}$. It also gives, inside $P(F)/p^M$,
$$
 \langle p^tx\rangle\ \subseteq\ NP(D)/p^MP(F),\qquad
 [K_D:\langle\operatorname{res}_F\xi\rangle]\,
 [NP(D)/p^MP(F):\langle p^tx\rangle]=p^{h-b}.                       \tag{3}
$$
Here $p^tx$ is viewed by inclusion and inverse Kummer. If $t>0$ the norm index in (3) is one: in a cyclic group the kernel of a projection nonzero on the subgroup of order $p^b$ is contained in that subgroup. If $t=0$ and $x$ is rational, the norm may be larger. Both groups are positive under reflection because their common cyclic source has positive socle and $p$ is odd. Thus (2) holds over $\mathbf Q$ for any reflection field of degree $p^M$, by the two prime-to-$p$ quadratic restrictions and descent. The norm statement descends too by averaging a producing point with its reflection.

In particular if $c=0$ then both inclusions are equalities. Every class of exact order $p^b$ in $T$ has a lift of order $p^b$ by ordinary Kummer theory, so is then the **entire cyclic restriction kernel up to generation**, over a field of degree $p^b$ over $\mathbf Q$, which is minimal by corestriction. The same precision also gives any primitive rational norm line with zero restriction kernel. No freeness assumption on $T[p^b]$ is used.

More generally one may start with $y\in S_M$ of order $p^M$ and choose the rows directly for its annihilator. Then $W=\langle y\rangle$ by the order bound and $x=p^cy$. If the image of $y$ in $T$ has order $p^a$, the two groups in (3) have respective orders
$$
          p^{\max(0,a+h-M)},\qquad p^{\min(h,M-a)} .
$$
Indeed the Kummer image of $A/zA$ is exactly $\langle p^{M-h}y\rangle$. This specifies the two actual subgroups as well as their sizes. The number of layers lost in (1) and the common content are not assumed equal.
