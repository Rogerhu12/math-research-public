# R2380 — One mixed ray unit and one mixed class group for all study primes, with a sharp obstruction to linear transfer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-mixed-ray-unit-and-one-mixed-class-group-for-all-study-primes-with-a-sharp-obstruction-to-linear-transfer.md)。以下保留全部证明正文。

# One mixed ray unit and one mixed class group for all study primes, with a sharp obstruction to linear transfer

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $P$ be a nonempty set of sufficiently large split study primes in $[X,2X]$. Put $N=\prod_{p\in P}p$, choose a single connected prime $\pi_p$ over each $p$, and define
$$
      F_p=K(E[\pi_p]),\qquad F=\prod_{p\in P}F_p,\qquad
      G=\operatorname{Gal}(F/K)=\prod_{p\in P}\Delta_p,\qquad
      \Delta_p\simeq\mathbf F_p^\times .
$$
The product of fields denotes compositum. The individual inertia groups at the chosen primes give the full direct product, since all other factors are unramified there. Write $\psi_p$ for the connected character, inflated to $G$ when necessary. No member of $P$ divides $|G|$. Indeed if $p\ne q$ are odd primes of the interval then $q-1$ lies strictly below $2p$, and it cannot equal the odd number $p$.

There are three different conclusions at this one mixed conductor.

* There is one Robert ray element, made into an ordinary unit by raising to a single element of the augmentation ideal, whose norms to the one-sided conductor fields have *all* the missing Euler factors $p$-adic units on their original $\psi_p$-lines. This uses the actual Frobenius values of these primes for the curve.
* Let $\Theta$ be any nontrivial complex character of $G$, of order $d$, let $D=F^{\ker\Theta}$, $k=\varphi(d)$ and $e$ the faithful rational projector on $\operatorname{Gal}(D/K)$. The prime-to-$d$ part of the **one mixed class group** obeys
$$
 \sum_{p\in P}\log\left|e\big(\mathrm{Cl}(D)\otimes\mathbf Z_p\big)\right|
 \le k\left(\tfrac12\log N+\log(k/d)+\log\log(3N)
                +\sum_{q\mid d,\ q\ {\rm prime}}\frac{\log q}{q-1}+O_E(1)\right).
                                                                        \tag{1}
$$
The same bound holds with the norm of its true conductor in place of $N$, with a fixed adjustment of the constant. In particular, take $\Theta$ to be the product of the unique quadratic characters on all the factors. For this one genuinely mixed quadratic field $D/K$ one has
$$
              \prod_{\substack{p\in P\\ \mathrm{Cl}(D)[p]\ne0}}p
                           \ll_E\sqrt N\log(3N).                       \tag{2}
$$
Thus the whole ordinary $p$-class group of the same field vanishes on at least half the logarithmic weight of the study primes, up to $O_E(\log\log(3N))$.
* A single rational $G$-representation with a $G$-stable integral lattice whose reduction at every $p\in P$ has $\psi_p$ as a composition factor has dimension at least
$$
                                 \sum_{p\in P}\varphi(p-1).            \tag{3}
$$
This is sharp. In particular a genuinely mixed rational character orbit does not contain any of the original one-coordinate characters after reduction at its study prime. Even field-theoretically, the entire family of original CM Selmer affine translations yields no abelian $p$-extension of the mixed quadratic $D$ inside their common Galois field over $F$.

## The mixed ray element

Fix a conjugation-stable modulus $\mathfrak f$ divisible by the old CM conductor, large enough that no nontrivial root of unity of $K$ is congruent to $1$ modulo $\mathfrak f$. Use an auxiliary integral ideal $\mathfrak a$ of norm greater than one, coprime to $6\mathfrak f$ and the study primes, fixed once away from finitely many exclusions. For a modulus $\mathfrak m$ write $H_\mathfrak m$ for its ray class field and write
$$
              u_\mathfrak m=\Psi(1;\mathfrak m,\mathfrak a^{-1}\mathfrak m)
                           \in H_\mathfrak m^\times
$$
for Robert's value. Take $\mathfrak m=\mathfrak f\prod_{p\in P}\pi_p$, so $F\subset H_\mathfrak m$, and put $\mathfrak m_p=\mathfrak f\pi_p$. For $p\in P$ the distribution relation gives
$$
 N_{H_\mathfrak m/H_{\mathfrak m_p}}u_\mathfrak m
       =u_{\mathfrak m_p}^{\,\prod_{q\in P,\ q\ne p}
                                  (1-\operatorname{Fr}_{\pi_q}^{-1})}.  \tag{4}
$$
Here the Frobenius symbols on the right belong to $\operatorname{Gal}(H_{\mathfrak m_p}/K)$. All moduli during the iteration retain $\mathfrak f$, so the orders of the congruent root-of-unity groups are one and no such exponents occur. See [Oukhaba–Viguié, §4, Robert distribution law](https://doi.org/10.4153/CMB-2011-173-1).

The point $(0,15)$ has order three. Consequently for different $p,q\in P$ we have $p\nmid\#E(\mathbf F_q)$: otherwise $3p\le\#E(\mathbf F_q)\le2X+1+2\sqrt{2X}$, impossible for large $X$. The good-reduction Galois characteristic polynomial now gives
$$
                   \psi_p(\operatorname{Fr}_{\pi_q})\ne1
                                              \quad\text{in }\mathbf F_p .
$$
Thus each factor of (4) is a $p$-adic unit on the connected Teichmüller eigenspace, simultaneously for all $p$. Choose one $\sigma\in\operatorname{Gal}(H_\mathfrak m/K)$ projecting to $-1$ on every connected $\Delta_p$, possible by the direct product. Then $u_\mathfrak m^{\sigma-1}$ is an ordinary elliptic unit and its further factor on every original line is $-2$, also a unit. The same norm formula holds with this extra factor on both sides by commutativity. Taking additional norms to $F_p$ is compatible with (4). In particular the additional study factors of the *actual mixed conductor* do not reduce the $\psi_p$ component obtained from the old fixed modulus. Should a nonprimitive choice of old $\mathfrak f$ introduce an old Euler factor, (4) preserves it on the two sides; the assertion of invertibility concerns exactly the newly added primes. One can also use each true old conductor after first taking the norm to it.

## The genuine mixed field estimate

The conductor of the cyclic quotient $D/K$ divides $\mathfrak f\prod_{p\in P}\pi_p$. Denote it by $\mathfrak m_D$ and put $Q=N_{K/\mathbf Q}\mathfrak m_D\ll_E N$. The roots of unity of $H_{\mathfrak m_D}$ are bounded by those in $K(\mathfrak f)$, since the conductor of a cyclotomic subfield is conjugation-stable and the moving modulus contains only one prime above each rational $p$. Every faithful character of $\operatorname{Gal}(D/K)$ has the same true conductor $\mathfrak m_D$.

Apply the proof of [R2376](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md) with this conductor. Explicitly, the conjugate logarithms of the normed Stark element raised to generator minus one have nonzero Fourier transforms of size $O_E(\sqrt Q\log(3Q))$ on every faithful frequency by the functional equation and the ray lattice estimate. In the faithful subspace the projected Euclidean norm is $O_E(\sqrt{k/d}\sqrt Q\log(3Q))$. The integral product $\prod_{q\mid d}(1-g^{d/q})$ projects away the lower-order characters, with absolute determinant $\prod_{q\mid d}q^{k/(q-1)}$ on this subspace. The covolume of the saturated faithful unit lattice is at least $(c_K\sqrt{d/k})^k$ by the uniform height bound over $K^{\mathrm{ab}}$. Hence the index in the true unit lattice of the resulting lattice of genuine elliptic units is bounded by
$$
        \left(C_E\sqrt Q\log(3Q)(k/d)
                               \prod_{q\mid d}q^{1/(q-1)}\right)^k.      \tag{5}
$$
The rational-block equality in [Oukhaba–Viguié, Theorem 3.5](https://doi.org/10.4153/CMB-2011-173-1) is an equality of class-group orders and elliptic-unit indices after inverting $d$. Since *every* study prime is prime to $d$, the product of all their class-group orders in (1) divides the **single** elliptic-unit lattice index in (5). This proves (1) without adding separate copies of the archimedean bound. For $d=2$ the trivial component comes from the original class group of $K$ and vanishes at all these odd primes by norm and extension. The faithful component is thus the entire primary group. Every nonzero one has order at least $p$, which proves (2). The same method gives the corresponding weighted scarcity bounds for fixed orders $3,4,6$ using $k=2$.

## The obstruction to carrying the original translations

Over $\mathbf Q$ the irreducible constituents of any finite abelian group are the orbits of its complex characters under power maps prime to their order. Over $\mathbf Z_p$, for $p\nmid|G|$, the idempotent for each such rational constituent is integral. Its reduction contains only the reductions of its characteristic-zero characters, as can also be seen after adjoining all prime-to-$p$ roots of unity to $\mathbf Z_p$. Reduction is injective on these roots. Consequently the occurrence of $\psi_p$ in the residual representation forces the rational orbit of its Teichmüller lift to occur over $\mathbf Q$. This orbit has size $\varphi(p-1)$ and its common kernel is the kernel of projection onto $\Delta_p$. The orbits are disjoint for the different $p$ because these kernels are different. This proves (3), including for arbitrary integral lattices. The direct sum of the lattices $\mathbf Z[\zeta_{p-1}]$, with $G$ acting through its respective $\Delta_p$ factors, attains the bound. In particular arbitrary coordinatewise CRT choices do not produce a fixed low-dimensional rational coefficient system transmitting the required original lines into the mixed quadratic block.

There is also an unconditional statement about the actual fields cut out by all the original cocycles. For each $p$ adjoin to $F_p$ the evaluation field of its finite usual Selmer group on the connected line, or of any stable subspace containing the desired point and strict marks. Write the translation group as $X_p$; $\Delta_p$ acts on it by $\psi_p$ and it is abelian of exponent $p$. Joint linear disjointness follows by the separate-inertia and commutator proof of [R2360](../notes/2026-12-12-one-rational-place-simultaneously-tests-distinct-study-primes-and-fixed-cm-twists-without-a-degree-loss.md). The joint extension over $K$ has group $(\prod X_p)\rtimes G$ since each one-factor extension splits by the central tame scalar. For $H=\ker\Theta$, its group over $D$ is $(\prod X_p)\rtimes H$. Its derived subgroup contains the full $X_p$ precisely when $\psi_p(H)\ne1$: a nontrivial scalar minus one is then invertible on $X_p$. When $\psi_p(H)=1$, that translation factor survives in its abelianization. The latter case requires $F_p\subset D$. For the mixed quadratic field and every sufficiently large study prime this containment is impossible by degrees. Its abelianization in the joint affine field therefore contains only the prime-to-all-study-primes group $H$. This proves the last assertion, even when the original $s_p$ are all positive.

The joint upper bound (1) is available on the mixed class group. A transfer of original strict classes to that group would need arithmetic beyond the original affine extensions or an equivariant map of their characteristic-zero abelian coefficients. No lower bound for those mixed primary groups under positive original coranks is supplied by the coordinate norm identity (4).