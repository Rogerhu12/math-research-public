# R1081：普通Frob真两轨与唯一混合单点

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 实际辅助CRT使gcd(p−1,q−1)=2；普通ν的真两轨和同负号把完整v_p精确化为U(β(A+C))_p的单位次幂。坏迫同一单值p²幂；全16标仍保留。一般局部幂不推K^ab全域根，指定mixed非幂仍缺。

[真实有限射线U](R1081-cm7-finite-ray-determinant-and-two-first-derivatives.md)、[垂直位及p²读数](R1081-cm7-vertical-digit-and-second-horizontal-finite-field.md)、[相对全包](R1081-cm7-relative-packet-and-single-period-polynomial.md)。

Use $K=\mathbf Q(\sqrt{-7})$, $B=X_0(49)^{(5)}$, $E=B^{(2)}$, the finite characters $\epsilon_B=(\cdot/7)(\chi_5\circ N)$ and $\vartheta=\chi_8\circ N$, and the normalized physical functions $V,U$ of (U1)–(W4). The function $U$ incorporates the whole primitive $8$ packet with its actual signs and is odd in multiplicative notation, $U(-Z)=U(Z)^{-1}$. Let $p=\pi\beta$ be a sufficiently large prime in the original ray. In particular $p=1\bmod 8$. Write $A$ for a generator of $B[\pi]$. The assertion below only uses the bad implication for the second slot and the single-axis integral elliptic-unit determinant; no quadratic circular-coordinate condition on the auxiliary prime is needed.

## Choice of the auxiliary CM prime

Choose a degree-one auxiliary prime $(\alpha)=\lambda$ of rational prime norm $q$ as follows. At $\sqrt{-7}$ put $\alpha=3\bmod\sqrt{-7}$, so its quadratic sign is $-1$ and $N\alpha=2\bmod7$. At $5$ choose a unit of norm $4\bmod5$ in the residue field $\mathbf F_{25}$. At the two places above $2$ impose norm $7\bmod8$, for instance by prescribing $1,7$ on their two components. At each of $\pi,\beta$ take $\alpha=1\bmod p$, choosing the first principal digits to give $p\parallel N\alpha-1$. For each remaining odd rational prime $r\mid p-1$ choose an invertible residue of norm $-1\bmod r$. The split product map and the norm of the quadratic finite field are both surjective. The finitely many local prescriptions are compatible by CRT. The prime ideal theorem in the chosen principal ray class, with degree-one primes of $K$, realizes them. One chooses the associate $\alpha$ fixed by the odd finite congruence. Thus
$$
q=7\bmod8,\qquad \gcd(p-1,q-1)=2,\qquad
\epsilon_B(\alpha)=-1,\quad\vartheta(\lambda)=1,\quad
\psi_B(\lambda)=-\alpha.
$$
Put $m=(q-1)/p$, $H'=(\mathbf F_q^\times)^p$. Then $m=2\bmod4$.

The input of (U1) at $\lambda$ remains the actual primitive elliptic-unit source over the one research axis and the degree-$p$ quotient of the $\lambda$-ray. The auxiliary local character $e_B\vartheta$ and its Tate dual on Frobenius are both $-1\bmod p$. The proof there by the finite-ray determinant, smoothing at the fixed helper and augmentation Smith therefore applies unchanged. The elementary physical identification uses the full finite-character sum, on which multiplication by $\alpha$ permutes all marks with multiplier $\epsilon_B(\alpha)\vartheta(\lambda)=-1$. Thus $[\alpha]_*U=-U$ in additive notation; oddness and normalization eliminate the constant, or the outer zero-mass inverse weight does. The $\pi$ label of $\alpha$ is $1$. The addition of the complete nonzero $\lambda$-fiber gives the exact norm $Nv=-2Y_0$ for $v=N_{H'}\sum_a\omega(a)^{-1}U(\beta(aA+C))$ and primitive $C\in B[\lambda]$. The $\beta$-fiber and period at the research prime have the original normalizations. The earlier pointwise condition $\alpha=1\bmod8$ was useful for the different first-slot Steinberg test; it is unnecessary for this norm on the actual character eigenspace. In particular under the bad usual hypothesis $j_v=0$ and the unique bottom $t=Y_0/p$ is divisible by $p^2$. The proof of (W3) then gives $v_{(p)}=1$ in any unramified test residue of degree $p$ with base cardinality $1\bmod p$ of exact first depth, whenever Frobenius is a generator of this auxiliary quotient. It does not require splitting the $\pi^2$ frame to evaluate the already divisible $t$.

## The complete Frobenius orbit

Choose an ordinary degree-one prime $\nu$ of $K$, with $Q=N\nu$, fixing the original prime-to-$p$ marks. Prescribe its $\pi$ label to be a generator $c$ of $\mathbf F_p^\times$, its $\beta$ label to be $1$, and its physical $\lambda$ label to be a generator $g$ of $\mathbf F_q^\times$. At the two principal $p^2$ coordinates prescribe
$$
Q=\omega(c)(1+pw)\bmod p^2,\qquad w\ne0\bmod p.
$$
These are again true CM ray CRT conditions: take the generator of $\nu$ equal to one on the fixed conductor and lift its two split $p$ residues with the indicated nonzero sum of principal digits. The norm $Q$ is the product of these two local labels. Let $d=\operatorname{lcm}(p-1,m)$ and $k=\mathbf F_{Q^d}$, $k'=\mathbf F_{Q^{pd}}$. The first marked layers lie over $k$ and the auxiliary $C$ lies over $k'$. The arithmetic $Q^d$-Frobenius induces the generator $g^d$ of the order-$p$ subgroup of $\mathbf F_q^\times$. Moreover $v_p(Q^d-1)=1$ and $v_p(Q^{pd}-1)=2$.

On the $p$-primary projection to $k'^\times_{(p)}$, of order $p^2$, the $p$th power of the $Q$-Frobenius acts as $Q^p=\omega(c)\bmod p^2$. Its action on the pairs $(a,h)\in\mathbf F_p^\times\times H'$ indexing $v$ is $(a,h)\mapsto(ca,g^p h)$. Consequently the *weighted* value
$$
U\bigl(\beta(aA+hC)\bigr)_{(p)}^{\omega(a)^{-1}}
$$
is constant on every orbit. The order of $(c,g^p)$ is $d$, giving exactly two orbits. Simultaneous negation interchanges them: $-1$ is an even power of $c$, whereas $-1$ is an odd power of the generator $g^p$ of $H'$. Oddness of $U$ and of the inverse weight gives equality of the weighted values on these last two representatives as well. This proves the exact formula
$$
v_{(p)}
=U\bigl(\beta(A+C)\bigr)_{(p)}^{(p-1)m}.
$$
Its exponent is prime to $p$. Thus in the bad case a **single value of the fixed rational function $U$ at a single primitive $\pi\lambda$-point** is a $p^2$th power in $k'$. All primitive tame signs stay inside $U$. This formula has neither a sum over $a$ nor a sum over $H'$.

## Exact scope of this residue information

The cyclic subgroup generated by $(c,g^p)$ together with $(-1,-1)$ generates the whole tame product $\mathbf F_p^\times\times H'$. Among its odd characters the only one that acts on these selected residues in the specified angular component is $(a,h)\mapsto\omega(a)$. Indeed it is specified on the cyclic subgroup by $\omega(c)$ and on the other generator by $-1$. Prescribing other primitive generators makes the same conclusion with their actual labels. The order-$p$ auxiliary direction still has the finite difference appearing in (W3). This orbit identity therefore gives no unconditional inference from all these residue powers to a $p^2$th root of $U(\beta(A+C))$ over $K^{\mathrm{ab}}$.

For example take a fixed odd rational function $J(Z)=(y(Z)-b)/(y(Z)+b)$ in short coordinates, with nonzero rational $b$ and avoiding its finitely many zeros and poles. At the point $C$ alone the power $F_\nu^{pm}$ fixes $C$, whereas on $\mu_{p^2}$ it acts as $\omega(c)^m\ne1\bmod p$. Thus $J(C)_{(p)}=1$ for *every* such test. Over varying large $q$ the absolute logarithmic heights of $J(C)$ are bounded by the torsion height bound on the fixed curve. They are not roots of unity for all large $q$: the mesh of $B[\lambda]=\alpha^{-1}\Lambda/\Lambda$ in the complex torus is $O(q^{-1/2})$ and the nonzero points form a single CM orbit. Some conjugate thus belongs to a fixed open disk where $|J|>1$. The positive lower bound for non-roots of unity in $K^{\mathrm{ab}}$ of Amoroso–Zannier excludes a $p$th root there when $p$ is large. This comparison illustrates the gap for a bounded-height value in the same field; it does not identify the original mixed value with the example.

## An independently selectable full-size reference in the same residue field

One can further require the rank-zero $x=\sum_a\omega(a)^{-1}V(aA)$ to have nonzero mod-$p$ evaluation at the prime over $\nu$. Over the frame its Kummer extension has nontrivial $G_{M/K}$-character $e_B$, so its order-$p$ line is disjoint from the abelian CM and cyclotomic coordinate extensions over $K$. At the selected lift $e_B(\mathrm{Fr}_\nu)=1$. Varying the Kummer coordinate of a lift changes the value of its $d$th power by $d$ times that coordinate, a unit. Chebotarev supplies the additional condition. The ordinary orbit argument, now keeping only the $\pi$-labels, gives that $V(\beta A)_{(p)}$ has order $p$. Consequently the true short reference product $R=\prod_{h\in H'}V(\beta A+\beta hC)$ has $p$-primary part of exact order $p^2$: its full norm from $k'$ to $k$ is $V(\beta A)^{-2}$, by the actual $\alpha$-norm and $\alpha A=A$.

The *unweighted* product of these reference factors translated by all sixteen primitive $8$-points has the same maximal order. To verify it, write the primitive sum as $(N_{B[\tau^3]}-N_{B[\tau^2]})(N_{B[\bar\tau^3]}-N_{B[\bar\tau^2]})$, where $\tau=(1+\sqrt{-7})/2$. For $n=\tau^r\bar\tau^s$ with $r,s\in\{2,3\}$ the full norm of $V$ is $(-1)^{r+s}V(nP)$. In the product over $h\in H'$, its $p$-part has exponent $\omega(n_\pi)$ modulo $p$ relative to $R$: lift the $\pi$ action by a power of $F_\nu^p$ (the induced permutation of $H'$ changes no product), then change the $H'$-coset by a power of $F_\nu^d$ (its action on $\mu_{p^2}$ is one mod $p$). Thus the exponent of the full primitive product mod $p$ is
$$
(\tau\bar\tau)^2(\tau+1)(\bar\tau+1)=16 .
$$
It has order $p^2$. If the usual bad hypothesis holds, the two complementary products, each over the eight marks of one $\vartheta$-sign, have equal $p$-parts whose order is $p^2$. Proving that these two actual values differ somewhere, or equivalently producing the specified mixed single-point non-power, remains open.
