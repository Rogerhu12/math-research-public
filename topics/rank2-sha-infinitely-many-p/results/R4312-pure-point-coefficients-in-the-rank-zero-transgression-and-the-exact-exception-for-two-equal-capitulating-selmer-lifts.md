# R4312 — Pure point coefficients in the rank-zero transgression and the exact exception for two equal capitulating Selmer lifts

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-pure-point-coefficients-in-the-rank-zero-transgression-and-the-exact-exception-for-two-equal-capitulating-selmer-lifts.md)。以下保留全部证明正文。

# Pure point coefficients in the rank-zero transgression and the exact exception for two equal capitulating Selmer lifts

Use the admissible $389\mathrm a1$ rectangle of [the two Heegner directions](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). Write $M_1=M$, $M_2=H$, $L=M_1M_2$, $J_n=M_{1,n}M_{2,n}$, $N=p^n$ and $G=C_N^2$. The two reflections act through $\Delta=C_2^2$. Use the rank-zero coefficient curve $B=E^{\epsilon_1\epsilon_2}$. All completed point lattices below are for $B$:
$$
 A=B(J_n)\otimes\mathbf Z_p,\quad A_i=B(LM_{i,n})\otimes\mathbf Z_p,\quad
 A_0=B(L)\otimes\mathbf Z_p,\quad A_\Sigma=A_1+A_2,\quad
 A_s=A\cap(A_\Sigma\otimes\mathbf Q_p).
$$
Put $I_i=\gamma_i-1$, $N_i=\sum_{k=0}^{N-1}\gamma_i^k$. The transgression of an actual globally invariant locally trivial $B$-torsor is an element of $H^2(G,A)^\Delta$, and this map is injective by [the rank-zero local and global comparison](../notes/2026-12-14-the-rank-zero-twist-has-a-canonical-mixed-torsor-and-old-point-coefficients-cannot-sustain-its-ambiguous-part.md).

For **all** $n$ the images of $H^2(G,A_i)^\Delta$ in $H^2(G,A)^\Delta$ are zero. The image from $H^2(G,A_\Sigma)^\Delta$ has exponent bounded independently of $n$. These results allow the full point groups at the current depth on both pure towers. They have no hypothesis on capitulation of the original usual primary.

For the saturated lattice, its invariant $H^2$ image in the same target still has uniformly bounded exponent unless both pure towers are in case II for the same original divisible line and their two bottom **Selmer lines** coincide. The distinction between equality in $V_p\Sha$ and equality in the rational Selmer group is essential. In the exceptional configuration the pure saturation itself actually carries classes of order $p^{n-O(1)}$ in $H^2(G,A_s)^\Delta$, detected in $H^2(G,A_s/A_\Sigma)$. Their survival after adjoining all genuinely mixed point components is a further question.

## Each full pure tower

There is no $p$-torsion of elliptic points over $J_n$: choose $p$ large at the fixed bottom $L$ and then use invariants of a finite $p$-group on a nonzero residual vector space. Use the tensor product of the two cyclic periodic resolutions. Coordinates of a degree-two cochain are $(a,c,d)$ in bidegrees $(2,0),(1,1),(0,2)$. Its cocycle equations are
$$
 I_1a=0,\qquad N_1c+I_2a=0,\qquad I_1d-N_2c=0,\qquad I_2d=0.           \tag{1}
$$
For coefficients $A_1$ the second group acts trivially. Restriction to the two cyclic factors identifies
$$
 H^2(G,A_1)=A_0/N_1A_1\ \oplus\ (A_1/N A_1)^{\gamma_1}.
 \tag{2}
$$
Indeed the first component is $a$ modulo norms. In the second $d\bmod N$ determines $c=I_1d/N$, which then has $N_1c=0$ exactly. Changing $d$ by $Nw$ changes $c$ by $I_1w$, a coboundary. Inversion of the cyclic generator gives the customary minus sign on each corresponding cyclic degree-two edge, in addition to the coefficient action.

Consequently the invariant part of the first summand reads the $\epsilon_1$-component of $A_0$. Under the twist identification this is the $\epsilon_2$ point $T_2$ on $E$. Its crossed Heegner lift makes it a genuine norm on the first tower, so this summand vanishes. In the second summand the coefficient character required is $\epsilon_2$. From the multiplication-by-$N$ sequence,
$$
 0\longrightarrow A_0/NA_0\longrightarrow (A_1/NA_1)^{\gamma_1}
       \longrightarrow H^1(\langle\gamma_1\rangle,A_1)[N]\longrightarrow0.
$$
The indicated character of the last term vanishes. To see the signs, multiply by $\epsilon_1\epsilon_2$ to return to the coefficient curve $E$. The reflection in the second tower now acts trivially, so descent gives the first tower over $M_1$ without adjoining $M_2$. The reflection of the first tower acts by $-1$ on its **cohomology**, including inversion on $\gamma_1$. Inflation–restriction identifies this part with the negative part of the $p$-primary Weil–Châtelet kernel from $M_1$ to $M_{1,n}$. Local restriction is injective at all places on the primary part by the ordinary nonanomalous norm theorem, so this kernel lies in the usual primary. Its negative part is in $\Sha(E^{\epsilon_1}/\mathbf Q)[p^\infty]=0$. Thus the second summand's invariants come from the old $T_1$, a true norm on the second tower. Its image in full cohomology vanishes by cyclic inflation, as in the old-coefficient theorem. Interchanging the indices proves the assertion for $A_2$.

## The integral sum and the actual common norm

The anti-diagonal copy of $A_0$ is the kernel of $A_1\oplus A_2\to A_\Sigma$. Hence a class of $H^2(G,A_\Sigma)^\Delta$ outside the images just treated has a boundary in $H^3(G,A_0)^\Delta$. Over the trivial $G$-lattice $A_0$ the degree-three classes have representatives $(0,P,-P,0)$ in increasing second bidegree, with $P$ read modulo $N$. This follows directly from the periodic differentials: the two outer components must vanish by torsion-freeness, the inner two sum to zero, and a boundary changes $P$ by $N$ times a point. Inversion on either generator changes the sign of this class. Equivalently $H^3(G,\mathbf Z_p)$ is the alternating two-generator character with values in $\mathbf Q_p/\mathbf Z_p$. The invariant $P$ is therefore in the $\epsilon_1\epsilon_2$ coefficient component, which is the original point space $E(\mathbf Q)\otimes\mathbf Z_p$ under the twist.

The degree-three boundary class maps to zero in both pure lattices. In $A_1$ the $(2,1)$-equation for a degree-two primitive is $N_1c+I_2a=P$ and $I_2a=0$. In $A_2$ the $(1,2)$-equation gives $-N_2c'=-P$. Thus $P$ is simultaneously a genuine point norm along both towers, modulo $N$. Multiples of $N$ themselves are point norms. Projection to the second-reflection invariants on the original curve, respectively first-reflection invariants, gives the two pure norm conditions without the extra quadratic base. The integral first-height projection formula then gives
$$
                   \lambda_1(P)\equiv\lambda_2(P)\equiv0\pmod N .
$$
The fixed two rows are independent on the rational point plane. Consequently this boundary has order at most $p^C$ for a constant independent of $n$. Taking $\Delta$-invariants is exact. After multiplication by $p^C$ the class comes from the two individual pure groups previously treated, establishing the bound for the integral sum.

## Saturation detects a common usual line and remembers its point offset

Put $T=A_s/A_\Sigma$. All mixed differences vanish on $A_s$, since they do on the rational sum of the pure spaces. Each single difference $I_iR$ of $R\in A_s$ is therefore an integral point on the $i$th pure tower. In particular $G$ acts trivially on $T$. The canonical point relation identifies $T$ with the common $p$-primary Weil–Châtelet capitulation kernel into both pure fields over $L$; the cocycle on the first factor is $g\mapsto(g-1)R$ and on the second has opposite sign. For the full proof see [the integral saturation formula, (4)](../notes/2026-12-12-integral-point-saturation-independent-abelian-conductor-relations-and-a-uniform-height-threshold.md). Locally injective restriction puts this kernel in $\Sha(B/L)[N]$. Of its four bottom characters only the original $E/\mathbf Q$ can contribute, so $T$ has coefficient character $\epsilon_1\epsilon_2$. Quadratic descent identifies its underlying group with the common original kernel for the two pure towers.

In $H^2(G,T)^\Delta$ only the commutator survives. Indeed the extension-class exact sequence has kernel $\operatorname{Ext}^1_{\mathbf Z}(G,T)=(T/NT)^2$, with the two cyclic signs, and quotient $\operatorname{Hom}(\wedge^2G,T)$. The first term has no invariant part with these coefficients, and $NT=0$. Equivalently the image of the middle cochain $c$ in (1) gives the invariant commutator class in $T$. Equations (1) impose the necessary integral identity
$$
                             N_1N_2c=0.                                 \tag{3}
$$
This is stronger than the automatic vanishing of the full norm modulo pure points.

If one pure tower has bounded original capitulation, $T$ has bounded order. The same holds for two different infinite capitulating lines: each pure kernel modulo its one divisible line is bounded and two distinct divisible lines in a fixed cofinitely generated primary group have finite intersection. These statements follow from the point-norm dichotomy. In either situation the exact sequence for $A_\Sigma\subset A_s$, together with the integral-sum bound, gives the asserted bound in full cohomology.

Suppose now both case-II lines in the usual Tate module agree. Use the marked primitive systems of [the normalized trace comparison, (5)–(7)](../notes/2026-12-14-the-normalized-trace-of-an-actual-kummer-point-recovers-the-capitulation-line-and-its-crossed-height-offset.md). In the next formulas identify $B$ with $E$ over $L$, applying the twist character to the reflection action. The systems $s_{i,n}$ have invariant Tate–Shafarevich projections and fixed nonzero common bottom projection, after a fixed integral scaling. Then
$$
 R_n=s_{1,n}-s_{2,n}\in A_s,\qquad
 N_1N_2 R_n=N(s_{1,0}-s_{2,0}).                                        \tag{4}
$$
Restrictions to the common field are implicit. To verify saturation, $NR_n$ is the difference of two pure points and an old point by the actual representatives $V_{i,n}=\operatorname{res}s_{i,0}-Ns_{i,n}$. Its class in $T$ is exactly the common bottom torsor at exponent $N$, with the preceding orientation. Indeed the first cap cocycle is $(g-1)s_{1,n}=-(g-1)V_{1,n}/N$. A Kummer cocycle of $s_{1,0}$ minus the coboundary of an $N$-division point of $V_{1,n}$ factors through the first cyclic group and has precisely that value. Its $N$-multiple determines it in the torsion-free completed point lattice. The normalized system thus gives a class $[R_n]$ of order $p^{n-O(1)}$ and bounded index in $T$, uniformly in $n$.

For a class from $H^2(G,A_s)^\Delta$, multiply once by a fixed $p$-power to arrange that its commutator in $T$ is $m[R_n]$ for some $m\in\mathbf Z_p$. In (3) the commutator representative differs from $mR_n$ by a pure integral sum. The full norm of that sum is $N$ times a sum of the two pure norms. Take the original rational point projection, which is integral at our odd prime. By the actual case-II trace bounds on both sources, (3) and (4) imply
$$
                 m(s_{1,0}-s_{2,0})\in p^{n-C'}W .
$$
Here $W=E(\mathbf Q)\otimes\mathbf Z_p$. If the two bottom Selmer lifts differ, their difference is a fixed nonzero point vector. Then the order of $m[R_n]$ is bounded independently of $n$. Use the bound for the integral pure sum once more. This proves the claimed upper bound after mapping to the full point coefficients, even for a common usual line with different marked Selmer lifts.

Finally assume $s_{1,0}=s_{2,0}=s_0$. Take the integral centered sums
$$
 S_i=\sum_{k=0}^{N-1}\left(k-\frac{N-1}{2}\right)\gamma_i^ks_{i,n}.
$$
The weights sum to zero and the usual Tate–Shafarevich projection of $s_{i,n}$ is invariant. Hence each $S_i$ is an actual pure point, with $I_i S_i=Ns_{i,n}-s_0$. Set $a=S_2$, $c=R_n$, $d=S_1$ in (1). The two inner identities are $N_1R_n=-I_2S_2$ and $N_2R_n=I_1S_1$, and the two outer identities also hold. This gives an actual class over $A_s$ with commutator $[R_n]$. Averaging by the four reflections preserves its invariant commutator. Its order is at least $p^{n-O(1)}$. No assertion of injectivity for the subsequent coefficient map to $A$ is required.

The bounded image over the integral sum applies whether or not the original usual group capitulates. For nonzero original common-radical classes whose mixed torsors have nonzero first difference, the global-invariant transgression in this theorem is not available. Thus it gives a constraint on actual invariant representatives and on their point coefficients, and does not eliminate the original even elementary divisors in the absence of such representatives.
