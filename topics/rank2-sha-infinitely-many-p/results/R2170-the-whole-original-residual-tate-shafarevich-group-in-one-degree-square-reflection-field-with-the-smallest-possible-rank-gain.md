# R2170 — The whole original residual Tate–Shafarevich group in one degree-square reflection field with the smallest possible rank gain

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-whole-original-residual-tate-shafarevich-group-in-one-degree-square-reflection-field-with-the-smallest-possible-rank-gain.md)。以下保留全部证明正文。

# The whole original residual Tate–Shafarevich group in one degree-square reflection field with the smallest possible rank gain

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and let $p$ be a sufficiently large good rational prime split in $K$. Write $A=\Sha(E/\mathbf Q)[p]$, $n=\dim_{\mathbf F_p}A$ and $C(F,F')=\ker(H^1(F,E)\to H^1(F',E))$. The kernel here is taken on the entire ordinary Weil–Châtelet group. The known rational rank is two and $n$ is even.

**Theorem.** For $2\le s\le n$ even, choose any ordered independent classes $a_1,\ldots,a_s$ in $A$. There is an anticyclotomic ring class extension $U/K$ with group $G=\mathbf F_p^2$, ramified over $K$ at precisely $s$ chosen auxiliary inert rational primes. With any fixed reflection $c$, let $B=U^{\langle c\rangle}$, of degree $p^2$ over $\mathbf Q$. Then
$$
 C(\mathbf Q,B)=\bigoplus_{i=1}^s\mathbf F_p a_i,\qquad
 \operatorname{rank}E(B)=2+s(p-1).
$$
Among the $p+1$ degree-$p$ reflection subfields $d\subset B$, there are $s$ distinguished fields $d_i$. The kernels from $\mathbf Q$ to $d_i$ are exactly $\mathbf F_pa_i$. Every other $d$ has zero kernel from $\mathbf Q$. The whole kernel from any $d$ to $B$ is exactly the restriction of the displayed $s$-plane. The completed point lattice over $B$ is the integral direct sum of the old point lattice and the trace-zero lattices on the $s$ distinguished fields. Each has rank $p-1$. Every other $d$ has the old point lattice. On each degree-$p$ edge the point trace is exactly $p$ times the target completed lattice.

In particular, whenever $A\ne0$, taking $s=n$ makes $C(\mathbf Q,B)$ equal to the whole original $A$. Each distinguished quotient has finite usual primary on its new trace variety, and all other quotients have new Selmer corank zero. The auxiliary primes are constructed by finite Frobenius conditions and can avoid any given finite set. The field varies with $p$ and with the specified classes.

The rank in the theorem is minimal even among finite Galois $p$-extensions $U'/K$ stable over $\mathbf Q$ with unrestricted group and ramification, taking $B'$ to be the fixed field of a complex conjugation. In fact,
$$
  (p-1)\log_p|C(\mathbf Q,B')|
  \ \le\ \operatorname{rank}E(B')-\operatorname{rank} E(\mathbf Q).
  \tag{1}
$$
Thus a field with bounded point rank in this family cannot split even one nonzero old class as $p$ tends to infinity. An extension of degree $p^2$ cannot split a class of order exceeding $p^2$, by restriction followed by corestriction. The theorem specifies the stronger exact kernel of exponent $p$ for the fields constructed here.

## The common subspace and its coordinates

Let $S=\operatorname{Sel}_p(E/\mathbf Q)$, with its Kummer exact sequence
$$
 0\longrightarrow W=E(\mathbf Q)/p\longrightarrow S\longrightarrow A
       \longrightarrow0.
$$
Extend $a_1,\ldots,a_s$ to a basis of $A$ and choose lifts $u_1,\ldots,u_n$ of that basis in $S$. Take a basis $w_1,w_2$ of $W$. Define
$$
 V_0=\langle u_s,u_{s+1},\ldots,u_n,w_1\rangle,\qquad
 z_i=u_i\ (1\le i<s),\qquad z_s=w_2 .
$$
Then $S=V_0\oplus\bigoplus_{i=1}^s\mathbf F_pz_i$, $\dim V_0=n-s+2$ is even and at least two, and $u_s\in V_0$ projects onto exactly the requested class $a_s$. Let $L_i$ take the $z_i$ coordinate. Its restrictions at the other $z_j$ and on $V_0$ are zero.

By [R2143](../notes/2026-12-11-a-primitive-relative-class-number-bound-for-the-entire-original-primary-corank.md), $n\le \varphi(p-1)(1/2+O_E(\log\log p/\log p))$ and in particular $n<p$ for all sufficiently large split $p$. Thus one can choose $s$ pairwise distinct lines $\mathbf F_p v_i$ in $G$, represented by nonzero vectors $v_i$, leaving at least one line unchosen. On the dual plane the $s$ distinguished projective characters are $\chi_i$ with $\ker\chi_i=\mathbf F_pv_i$. For all other projective characters every $\chi(v_i)$ is nonzero.

## Simultaneous local conditions and first lifting forms

Put $\dim V_0=2t$. Fix a perfect alternating form $F$ on $V_0$ and an $F$-self-adjoint nilpotent endomorphism $N$ whose kernel is two-dimensional and contains $u_s$. For example identify $V_0=X\oplus X^*$ with its standard form, take $u_s$ as a first basis vector in $X$, and take $N=J\oplus J^*$ for a single nilpotent Jordan block $J$ on $X$ killing that first vector. Put $F_N=F(N\,\cdot,\cdot)$. Choose $\ell\in V_0^*$ whose restriction to $\ker N$ has kernel $\mathbf F_pu_s$. When $t=1$ the endomorphism $N$ is zero and the construction still applies.

On $\ker L_j$ prescribe alternating forms $M_j$ as follows. On $V_0$ take $M_s=F$, $M_1=F_N$ and all other restrictions zero. Make all the coordinates $z_i$ belonging to $\ker L_j$ orthogonal to $V_0$ except for
$$
                      M_1(z_s,x)=\ell(x),\qquad x\in V_0 .
$$
Set all pairings among the $z_i$ equal to zero. These are simultaneous prescriptions on different hyperplanes. The index $s$ is at least two, and $z_s\in\ker L_1$, so the single exceptional pairing is well-defined.

Apply [R1635](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md) $s$ times with common cocycle representatives and governing cochains. At the $j$th distinct inert conductor $q_j$ realize the row $L_j$, with literal zero on its kernel, and the alternating form $M_j$ up to a nonzero scalar. Require splitting over $K$ at $p$ and at all fixed bad and governing places. At the other conductor primes each prime-conductor character splits over $K$, since the corresponding ideal is rational principal. Combine these actual ring class characters using $v_j$ as inertia directions. The map to $G$ is onto by distinct inertia lines. This constructs $U$ with precisely the asserted ramification.

For a projective character $\chi$, let $I_\chi=\{j:\chi(v_j)\ne0\}$. At the primes with index in $I_\chi$ the residual local condition is the genuine transverse line, as in R1635. At other conductors it is the original finite line. The localization of the old ordinary Selmer group onto the direct sum of finite lines for $j\in I_\chi$ is onto, since the corresponding $L_j$ are independent. Thus full relaxation at these primes adds no global classes. Indeed the singular local coordinates of a relaxed global class pair to zero with all the old classes, and the local finite-to-singular dualities and the surjection force every singular coordinate to vanish. Requiring the transverse line now cuts out exactly $\bigcap_{j\in I_\chi}\ker L_j$. This argument uses the full original Selmer group, and so applies to rows vanishing on the old point space. The intersection is $V_0\oplus\mathbf F_pz_i$ at $\chi_i$, and $V_0$ at every other projective character.

On this intersection the first lifting form is
$$
            \sum_{j\in I_\chi} c_j\chi(v_j)M_j,\qquad c_j\ne0 ,
            \tag{2}
$$
up to the common angular normalization. To see this directly use R1635's primitives for the original cup products. On the intersection the original cocycles vanish literally at all active conductor primes. Use zero two-step lifts there, split lifts at all fixed exceptional places, and unramified lifts elsewhere. In the reciprocity formula the contribution at $q_j$ is its own character cup the common primitive. All other angular characters are locally trivial there. Linearity adds these contributions as in the two-place calculation of [R1639](../notes/2026-12-10-a-whole-pencil-of-elementary-finite-sha-groups-realizing-the-original-p-torsion-with-no-rank-correction.md). At an inactive conductor all characters in the combined extension are locally trivial after restricting to $K$, so the same split-lift calculation applies. Independent nonzero $c_j$ do not change any rank assertion below.

If $\chi(v_s)\ne0$ the restriction of (2) to $V_0$ is perfect, because it corresponds under $F$ to a nonzero scalar plus a scalar times $N$. Thus on all nondistinguished characters the first lifting kernel vanishes. At a distinguished $\chi_i$, $i<s$, the only extra vector $z_i$ pairs trivially against $V_0$ and spans the radical. For $\chi_s$, the form on $V_0$ is a nonzero multiple of $F_N$, and $z_s$ pairs against this subspace by a nonzero multiple of $\ell$, since $\chi_s(v_1)\ne0$. Testing first against $\ker N$, and then against $V_0$ and $z_s$, shows that the radical on $V_0\oplus\mathbf F_pz_s$ is exactly $\mathbf F_pu_s$.

## Actual torsors and all point components

Each distinguished residual Selmer group has odd dimension and first lifting image one. [R1636](../notes/2026-12-10-prescribing-capitulation-modulo-divisibles-and-detecting-the-original-divisible-selmer-space-by-traces.md) gives uniformizer corank one and a maximal divisible subgroup whose uniformizer torsion is the prescribed line. Its argument uses the original self-adjoint uniformizer and the alternating Cassels–Tate pairing. The trace variety and these adjoints depend only on the cyclic quotient, so the calculation applies for the present set of conductor primes as well. At every nondistinguished character a zero first lifting image gives corank zero.

For a distinguished quotient the associated weight-two CM theta series is $\theta(\psi_E\chi)$, with trivial nebentype. Its $GL_2$-type modular abelian variety is isogenous to the faithful trace kernel, of dimension $p-1$; the coefficient field is the maximal real subfield of $K(\zeta_p)$. Its completion at the prime over $p$ is $\mathbf Q_p(\zeta_p)$, and the variety has good ordinary reduction because the angular extension is unramified at $p$ and the original curve is good ordinary there. As in [R2168](../notes/2026-12-11-two-prescribed-tate-shafarevich-classes-in-a-single-degree-square-reflection-field.md), apply Burungale–Tian, §4.2.2, Theorem 4.4, after the isogeny giving the full coefficient integer ring. The original trace variety therefore has rank one over its rational coefficient field and finite ordinary primary. Its divisible Selmer subgroup is its actual point subgroup. The theorem requires $p>3$ and good ordinary reduction and allows ramification of $p$ in the coefficient field. [Burungale–Tian, published paper](https://doi.org/10.1007/s00222-019-00929-7). [Authors' text](https://drive.google.com/file/d/1QaGuSqa6j0ty4yUq5zJCVsXAi81KR06E/view).

For the original lattices the comparison of the constant-tuple isogeny $H\to H'=(\operatorname{Res}_{d/\mathbf Q}E)/E$ with the diagonal inclusion $E\to\operatorname{Res}_{d/\mathbf Q}E$ gives $C(\mathbf Q,d)$ as the image in $H^1(\mathbf Q,E)$ of the uniformizer Kummer point line. This is the natural boundary square proved in R2168. The line is generated by $z_i$ for $i<s$ and by $u_s$ for $i=s$, so projects onto exactly $a_i$ in either case. On any nondistinguished quotient the trace variety has point rank zero and no rational uniformizer torsion, so this kernel is zero. The rational group algebra of $G$ now shows that the only new points over $U$ lie on the $s$ specified character orbits, each with multiplicity one in each of the two split CM slots. Taking positive reflection gives $\operatorname{rank}E(B)=2+s(p-1)$.

Choose a nondistinguished degree-$p$ subfield $D/K$. Its completed point lattice is the old one and $C(K,D)=0$, since $E(U)[p]=0$ and cyclic inflation applies. Fix a split CM idempotent $e$, put $\Lambda=e(E(U)\otimes\mathbf Z_p)$, and let $h$ generate $\operatorname{Gal}(U/D)$. The norm-zero lattice $P$ for $h$ in $\Lambda$ is free of rank $s$ over $\mathbf Z_p[\zeta_p]$. The cohomology $P/(h-1)\Lambda$ is a quotient of $P/(h-1)P$, of dimension $s$ over $\mathbf F_p$. The restrictions of $a_1,\ldots,a_s$ to $D$ and then to $e$ remain independent. Indeed quadratic restriction is injective on the odd primary, reflection exchanges the two idempotents, and $C(K,D)=0$. They vanish over $U$ and hence exhaust this cohomology group. It follows by restriction and reflection that $C(\mathbf Q,B)$ is exactly their span, including its exponent.

For the lattice assertion one obtains $(h-1)\Lambda=(h-1)P$ and hence $\Lambda=\Lambda^{\langle h\rangle}\oplus P$. Each of the $s$ original cocycles comes by inflation from its own distinguished cyclic field. Its restricted value at $h$, after completion in the selected slot, lies in the corresponding pure trace-zero lattice $P_i$. These values span $P/(h-1)P$, so Nakayama gives the internal direct sum $P=\bigoplus_iP_i$. Each $P_i$ is the full pure component since the rational subspaces have zero pairwise intersection in their direct sum. Apply reflection to the other slot and descend to $B$ using that $2$ is invertible.

For the upper edge above any distinguished field the cyclic subgroup acts faithfully on $s-1$ of the direct summands, and on all $s$ above a nondistinguished field. The cyclic cohomology in either slot is therefore elementary of the corresponding dimension. The surviving original classes are independent on the rational subfield by the exact bottom-edge calculation. Quadratic restriction and reflection identify the rational upper-edge kernel with the reflection invariants of the two exchanged slots. The old classes fill these invariants, proving its exact description. For the completed point norms sum the $p$ translations on each summand; this gives $p$ on each invariant summand and zero on every moving summand. These are also the traces on the reflection fields, by the embedding representatives in the dihedral extensions.

## Universal rank cost

For any finite $p$-group $G'$ and finite-rank torsion-free $\mathbf Z_p[G']$-module $M$,
$$
  \log_p |H^1(G',M)|\le
             \frac{\operatorname{rank}_{\mathbf Z_p}M-
                         \operatorname{rank}_{\mathbf Z_p}M^{G'}}{p-1}.
$$
Induct on $|G'|$. For nontrivial $G'$ choose a central subgroup $J$ of order $p$. For its generator $h$, the norm-zero lattice is free over $\mathbf Z_p[\zeta_p]$ of rank $(\operatorname{rank}M-\operatorname{rank}M^J)/(p-1)$. Its quotient by $(h-1)M$ is $H^1(J,M)$, so has at most the order given by that rank. Inflation-restriction and induction applied to $M^J$ over $G'/J$ add the two bounds, with the intermediate ranks canceling. This proves the claim, also for nonabelian $G'$.

For $U'$ in (1), the $p$-primary torsion of $E(U')$ is zero, since any nonzero fixed-over-$U'$ space of $p$-torsion has nonzero $G'$-invariants and $E(K)[p]=0$. The restriction kernel over $K$ is $H^1(G',E(U'))$, and cyclically or otherwise the order of $G'$ kills it. Tensoring the finite group cochain complex with $\mathbf Z_p$ and taking the marked CM slot gives $H^1(G',e(E(U')\otimes\mathbf Z_p))$. On the rational kernel, restriction followed by projection into this slot is injective by quadratic transfer and reflection. Its lattice rank upstairs equals $\operatorname{rank}E(B')$, since reflection exchanges the slots and restriction identifies the fixed point lattice with the points of $B'$. Its invariant rank equals $\operatorname{rank}E(\mathbf Q)$ by the same argument over $K$. This proves (1). The constructed fields realize equality for the full order, as well as for the $p$-torsion dimension.

One can also count the conductor primes needed for this particular Selmer parity profile among planes with the same inert transverse local changes and with unchanged conditions elsewhere. A single switch of the two isotropic lines in the residual local plane changes Selmer dimension by one in absolute value, by local duality and Poitou–Tate. Modulo two this residual dimension equals the uniformizer corank, since every length in the finite reduced part occurs an even number of times for the self-adjoint uniformizer. Let $N$ count all these conductor primes, and let $m_i$ count those omitted by the $i$th of the $p+1$ projective characters. The original dimension is even, so the odd directions are exactly those with $N-m_i$ odd. The sum of all $N-m_i$ is $pN$. Thus an even number $s$ of odd directions forces $N$ even, and then each of those $s$ directions must omit at least one prime. Consequently $N\ge s$, with equality here.

The elementary plane gives simultaneous splitting of all the residual classes, including those belonging to the maximal divisible subgroup of the original usual primary. This result supplies a sharp rank cost for that splitting and leaves the dimension of the original divisible subgroup open.