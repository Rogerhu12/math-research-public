# R1082：惰性研究p的完整准典范轨与两个精确系数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本节补[深四局部格及split两矩](R1082-classical-wild-depth-four-split-two-moments.md)的惰性CM支，始终使用[研究p²的原单位starter](R1082-classical-study-prime-squared-unit-starter.md)。**原完整p+1驯迹的精确两系数判据已付，无穷p的指定系数非零尚未付。**

Keep the fixed oriented CM parent $x_0$ of $K=\mathbb Q(\sqrt{-7})$ on $X_0(389)$, the original optimal map $\phi$ to $E=389\mathrm a1$, and the complete conductor-$p^2$ tame trace $P$. Here $p\ge7$ is supersingular for $E$ and inert in $K$, away from the finitely many primes at which the fixed marking or its coarse integral chart degenerates. The base CM elliptic curve and $E$ are now both supersingular. We use the unramified extension $W=W(\overline{\mathbb F}_p)$ to specify the deformation parameter. All depth conditions are read in the actual ramified local field by unramified descent of ideals.

## Which disk and which tame action

The $p$-divisible group of the CM parent carries its unramified quadratic order $\mathcal O=\mathbb Z_{p^2}$. Serre–Tate's equivalence gives the deformation space over $W$ of its height-two formal group as the completed modular disk. The cyclic subgroup of order $389$ lifts uniquely under prime-to-$p$ étale transport. We use the frame of the *endpoint* of a two-step chain. Modulo the maximal ideal a cyclic order-$p^2$ isogeny of supersingular elliptic curves reduces to a purely inseparable map of degree $p^2$, hence to relative Frobenius squared followed by an isomorphism. This transports the oriented $389$ flag to the twice-Frobenius flag. The central CM lift of this endpoint is the original oriented parent: the parent lies over $K_v$, whose residue field is $\mathbb F_{p^2}$, and the flag is defined there. Equivalently, in the lattice of the formal $\mathcal O$-module the central two-step homothety is by $p$, prime to $389$. In particular the actual central value of $\phi$ is $O$.

Fix a parameter $u_0$ of the universal lift centered at this canonical CM lift. The group $\mathcal O^\times$ acts by change of framing of the special group. On the canonical lift it acts by actual automorphisms; the subgroup $\mathbb Z_p^\times$ acts trivially on the base since scalar multiplication lifts to every formal $\mathbb Z_p$-module. Its finite tame quotient
$$
 \Delta=\mu_{p^2-1}/\mu_{p-1}
$$
therefore acts on the whole disk and fixes its center. Its action on the relative tangent line modulo the residue prime is a faithful character of order $p+1$. Indeed first-order deformations of the height-two BT group move its Hodge line in its rank-two de Rham module. The two lines for the unramified quadratic order have the two residue embeddings $a\mapsto\bar a$ and $a\mapsto\bar a^p$. On the Hom from the Hodge line to its quotient the quotient of these characters is $a^{p-1}$ or its inverse, according to the ordering. Both are faithful on $\Delta$. Equivalently the coefficient of $T^p$ in a $p$-typical universal height-two formal module scales by the same ratio under a linear Teichmüller change of frame, as does its reduction on the tangent. Let $\vartheta$ denote the *cotangent* character, lifted by Teichmüller to $W^\times$. Define
$$
 u=\frac1{p+1}\sum_{d\in\Delta}\vartheta(d)^{-1}d^*u_0 .
$$
Then $d^*u=\vartheta(d)u$ exactly, $u$ is centered at the same lift, and its linear coefficient is a unit. Using the other reciprocity convention inverts both the action and its character. This construction leaves the full tame orbit in the trace.

The level-two quasi-canonical lifts, with the fixed relative framing, are precisely the original cyclic conductor-$p^2$ quotients of the canonical parent. In the Tate lattice they correspond to index-$p^2$ cyclic superlattices with multiplier order $\mathbb Z_p+p^2\mathcal O$. Multiplication by $\mathcal O^\times$ permutes these lattices simply transitively modulo the stabilizer $(\mathbb Z_p+p^2\mathcal O)^\times$. The same action is given by local ring-class reciprocity. More explicitly, for $a\in\mathcal O^\times$, transport of the quotient by $C$ to the quotient by $aC$ induces the marking change by the reduction of $a$ on the endpoint, conjugated by the fixed reduction of the quotient isogeny. The latter is relative Frobenius squared, so on the residue quadratic tame characters it preserves the unordered pair of embeddings. Taking the inverse marking changes all elements by inversion and leaves the full sum unchanged. Parent and endpoint frames can be transported once for the whole orbit. Serre–Tate equivalence then identifies these framed deformations with the original marked elliptic lifts. This action only concerns the formal deformation space; it does not assert an action of $\mathcal O^\times$ on the whole global modular curve.

Let $Q$ be one actual level-two lift and $t=u(Q)$. The maximal unramified base extension of the full local ring field has degree $p(p+1)$. Gross's Proposition 5.3(2) gives the field and the transitive reciprocity action, and 5.3(3) gives valuation one for the formal modulus. In particular $Q$ and the canonical point differ already modulo the square of the full uniformizer, so $t$ is a uniformizer for any centered integral parameter with unit linear part. The tame conjugates of $t$ are exactly $\vartheta(d)t$. It follows that $z=t^{p+1}$ belongs to the tame-fixed degree-$p$ field and has valuation one there. Primary references are Gross, *On canonical and quasi-canonical liftings*, Proposition 5.3 and its proof, and Katz, *Serre–Tate Local Moduli*, Theorem 1.2.1. https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf (the Gross note at the end of the scan); https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf

## The physical coefficient calculation

Take the invariant differential used to normalize $\log_E$. Define the actual power series
$$
 \phi^*\omega_E=g(u)\,du,\qquad G(u)=\log_E(\phi(u))=\sum_{j\ge1}c_j u^j,\qquad
 j c_j=[u^{j-1}]g.
$$
Here $\phi(0)=O$, $g\in W[[u]]$. Supersingularity of the target gives $C(\bar\omega_E)=0$. Cartier commutes with pullback of differentials (also directly by pulling back a local formal primitive in characteristic $p$), whence $p\mid [u^{j-1}]g$ whenever $p\mid j$. Thus
$$
 v_p(c_j)\ge-\max(0,v_p(j)-1).
$$
This estimate gives convergence at $t$, even though the complete tame field has ramification degree $p(p+1)$. The logarithm is additive on the whole open formal group at positive valuation, by convergence and its formal addition law. Summing the $p+1$ conjugates therefore gives the exact convergent expansion
$$
 \log_E P=(p+1)\sum_{k\ge1}c_{k(p+1)}z^k .
$$
There is no division of the trace by its cardinality. In the valuation normalized by $v_L(z)=1$, its $k$th term has valuation at least $k-p\max(0,v_p(k)-1)$. This is at least $4$ for all $k\ge4$: for $v_p(k)\ge2$ use $p^e-p(e-1)\ge4$, and for $v_p(k)\le1$ it is immediate. Hence, including every possibly nonintegral higher logarithm coefficient,
$$
 \log_E P\equiv [u^p]g\,z+\frac{[u^{2p+1}]g}{2}z^2+
 \frac{[u^{3p+2}]g}{3}z^3\pmod{\mathfrak m_L^4}.                 \tag{1}
$$
The norm-zero lattice lemma gives $\log_E P\in\mathfrak m_L^2$ unconditionally, so $[u^p]g\equiv0\bmod p$. The remaining two displayed terms have distinct filtrations and their coefficients are unramified. The local norm-zero point lies in $(\sigma-1)^2\ker N$ if and only if
$$
 [u^{2p+1}]g\equiv [u^{3p+2}]g\equiv0\pmod p.                  \tag{2}
$$
If the first derivative criterion alone is imposed, only $[u^{2p+1}]g=0\bmod p$ is required. Replacing $u$ by another coordinate of the same tame character changes it by $u$ times a unit series in $u^{p+1}$, so the simultaneous criterion is intrinsic. It also follows directly from its equivalence with a valuation. The unit linear coefficient of $\phi$ at the parent enters $[u^0]g$, which is excluded by the complete tame trace. The global bad condition forces both coefficients in (2) to vanish. Failure of (2) suffices for the fixed usual full-Sha conclusion. An infinite set of such failures has not yet been shown.

## Root checks of the complete level-two packet

The root read the original Gross Proposition 5.3(2)–(3) in the MPI scan, at the end of the document. It identifies the complete quotient by the order-\(p^2\) scalar units, its simply transitive ring-class action, and the valuation-one formal modulus. The level-two degree in the unramified quadratic case is \(p(p+1)\). The endpoint frame and the actual transported prime-to-\(p\) subgroup are retained before the tame projection.

The exact \(p+1\) multiplier cancels only the corresponding factor in
\(j=k(p+1)\) when writing \(j c_j=[u^{j-1}]g\). This is an equality of the complete sum, without deleting any tame labels or dividing a mod-\(p\) trace by \(p\). The estimate for all \(k\ge4\) includes coefficients with arbitrarily large \(v_p(k)\); it is what permits truncation at the displayed three layers.

The unconditional trace-zero relation removes the first layer. The remaining two layers are the actual local obstruction to \(X^2\), and not the linear coefficient of the modular parametrization.
