# R4199 — Two primitive quaternion norm shells read the original Fermat first digit through the ramified quadratic Hecke block

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md)。以下保留全部证明正文。

# Two primitive quaternion norm shells read the original Fermat first digit through the ramified quadratic Hecke block

Let $p$ be a sufficiently large prime inert in $K=\mathbf Q(\sqrt{-3})$, and let $q=19$ or $37$. Use the [signed norm shell and integral zonal form](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md) $S_{q,m},G=G_{q,p}$ with the original first-orbit reading $U_{q,p}$. Write $S_{q,m}^{*}$ for the restriction to quaternions $\beta=a+bJ$ primitive at $p$. On the two shells below $Na$ is a $p$-unit at every such quaternion. Set $Q_p(n)=(n^{p-1}-1)/p$ for a positive integer $n$ prime to $p$.

There is one $u_p\in\mathbf Z_p^\times$, independent of both colors, for which
$$
 u_p\,\frac{U_{q,p}}p
 =\frac{a_{p^2}(G)-a_{p^4}(G)}{p}
 = S^*_{q,p^4}\!\left(Q_p(Na)\right)
       -S^*_{q,p^2}\!\left(Q_p(Na)\right)\pmod p.                     \tag{1}
$$
The two signed primitive sums have total norms $qp^4$ and $qp^2$ respectively. They use the original level-$27$ scalar at $3$, the fixed cubic color at $q$, and the same factor $1/36$ at both levels. The unit has a spectral definition. On the entire marked weight-$2p$ block the good-level operator $T=T_p$ satisfies $T^2=p u_p$ exactly. The block's integral Hecke order is the full integer ring of a ramified quadratic extension of $\mathbf Q_p$.

## The characteristic-zero operator

Put $V=S_{2p}(\Gamma_0(27),\mathbf Z_p)$ with the full Fourier lattice. Let $\epsilon$ denote the good-Hecke projector for the residual system of $f_0=\eta(3z)^2\eta(9z)^2$. The [two-dimensional block calculation](../notes/2026-12-14-the-entire-weight-twice-the-prime-fermat-block-is-generated-by-its-bad-hecke-operator-and-the-genuine-zonal-row-has-only-the-original-hasse-line.md) gives rank two, multiplicity one, absence of CM lifts on this block, and Hecke order $\mathbf Z_p[T]$.

The residual representation at $p$ is locally irreducible with norm-one tame exponents $\pm1$ modulo $p+1$. In classical weight $2p$, the small-weight crystalline reduction theorem gives, for $0<v_p(a_p)<1$, the induction with inertia characters $\omega_2^p,\omega_2^{p^2}$. At slope one the residual semisimplification is reducible. At slope greater than one, including $a_p=0$, the inducing exponent is $2p-1$, giving norm-one exponents $\mp3$. The ordinary case is reducible. Hence both eigenvalues of $T$ have valuation strictly between zero and one. See [Breuil, *Sur quelques représentations modulaires et p-adiques de GL2(Qp), II*](https://doi.org/10.1017/S1474748003000021), [Berger, compatibility with reduction, Theorem A](https://www.numdam.org/item/AST_2010__330__263_0/) and the explicit range in [Ganguli and Ghate, Theorem 1(3)](https://mathweb.tifr.res.in/~eghate/LLCA.pdf).

The rank-two étale rational algebra cannot split over $\mathbf Q_p$, since a rational eigenvalue has integer valuation. Its two embeddings thus give the same valuation, necessarily $1/2$. The quadratic twist by the character of $K/\mathbf Q$ preserves the marked systems. Away from $3$ this follows from the residual CM self-twist and the unramified character. At $3$ the two forms are new of conductor exponent three, supercuspidal with irreducible Weil parameter. Its wild invariants are zero: this invariant space is Weil-stable, and trivial wild action would give conductor at most two. Twisting by the tame quadratic character preserves all positive ramification invariants and leaves the inertia invariants zero. The conductor is still three and the central character stays trivial. At infinity the twisted newform has the same holomorphic weight. Consequently the twist permutes the two embeddings and changes $a_p$ to $-a_p$. Since $a_p\ne0$, the trace is zero, giving $T^2=p u_p$ for a single unit $u_p$. An Eisenstein quadratic generator of valuation $1/2$ generates the integer ring here. Explicitly, writing an element as $a+bT$ with $a,b\in\mathbf Q_p$, its two terms have distinct valuations modulo $\mathbf Z$ when nonzero, so it is integral exactly when $a,b\in\mathbf Z_p$.

## A Cartier calculation on the entire Fourier lattice

Let $A$ be the Hasse invariant. In characteristic $p$, the reduction of $F\in V$ determines the rational differential $\eta$ of weight two associated to $\bar F/A^2$ on $X_0(27)$. Its only possible poles are at the supersingular points, of order at most two. The Hasse divisor is simple and there are no elliptic stabilizers on the coarse curve beyond the ineffective center. At the cusp $\infty$, $\eta=\bar F(Q)\,dQ/Q$ because $A(Q)=1$. On $\mathbf F_p$ Fourier coefficients the absolute Cartier operator $C$ on this differential is exactly the operation $U$ taking every $p$th Fourier coefficient, which is $T\bmod p$ under the identification. This follows from the Laurent series formula for $C$, including its inverse Frobenius action on coefficients. Equality extends from the cusp to the curve.

After one Cartier operation the poles are at most simple. Every supersingular point on $X_0(27)$ has residue field contained in $\mathbf F_{p^2}$. Indeed each geometric supersingular elliptic curve has a model over $\mathbf F_{p^2}$ with scalar $p^2$-power Frobenius $[-p]$, and on that model every cyclic order-$27$ subgroup is stable. One can also see the required coarse descent without choosing such a model. On a supersingular elliptic curve $[p]$ is purely inseparable of degree $p^2$, hence factors through the relative $p^2$-power Frobenius by an isomorphism. This isomorphism takes the Frobenius transform of each cyclic subgroup to its multiplication-by-$p$ image, the initial subgroup. At any geometric pole, the Laurent formula gives $\operatorname{res}(C\eta)=\operatorname{res}(\eta)^{1/p}$. The residues of an $\mathbf F_p$-rational differential at conjugate points are Frobenius conjugate and each lies in $\mathbf F_{p^2}$. It follows that $C\eta-C^3\eta$ has no residues, hence is regular. The genus is one and its regular differentials are generated by $f_0$. Returning to weight $2p$ gives on the full lattice
$$
                       (T-T^3)V\bmod p\subset\mathbf F_p A^2f_0.        \tag{2}
$$
This proof also controls generalized eigenspaces. For example on the ordinary summand $T$ is invertible, while $T(A^2 f_0)=0\bmod p$. Thus $T^2=1\bmod p$ there as an operator. On any other nonordinary good-Hecke block the right side of (2) vanishes and $1-T^2$ is invertible, so $TV_{\rm other}\subset p V_{\rm other}$ on its full integral direct summand.

The previously proved depletion is $\bar a_{pm}(G)=0$ for every $m$. The good-level Hecke coefficient formula therefore gives $TG\in pV$ in the full Fourier lattice. Apply (2) to $TG/p$. The result $(T^2-T^4)G/p\bmod p$ is already on the indicated marked line. Projecting to that line's good-Hecke block changes nothing. On that block one has $(T^2-T^4)/p=u_p(1-pu_p)$, and the actual projected reduction is $\epsilon G=(U_{q,p}/p)A^2f_0$. Thus
$$
                 (T^2-T^4)G/p=u_p(U_{q,p}/p)A^2f_0\pmod p.             \tag{3}
$$
Taking the first Fourier coefficient gives the first equality of (1). In fact $T$ on formal Fourier expansions is $U+p^{2p-1}V_p$, where $V_p$ substitutes $Q^p$ for $Q$. Its second and fourth powers agree coefficientwise with the corresponding powers of $U$ modulo $p^2$.

## Removing all polynomial weights on the two shells

For $m=p^2$ or $p^4$ use the homogeneous coefficients $c_i=(-1)^i {p-1\choose i}{p-1+i\choose i}$ of the zonal polynomial. The constant term has zero signed sum. For $1\le i<p-1$ the factor $(qm)^{p-1-i}$ vanishes modulo $p^2$ after the common division by $p$ because $c_i/p$ is integral. Thus
$$
                    a_m(G)=q^{1-p}(c_{p-1}/p)\,
                             S_{q,m}((Na)^{p-1})\pmod{p^2}.
$$
The scalar in front reduces to $-1$ modulo $p$. If $p\mid Na$, then $p\mid a,b$ by inertness and the norm equation. Such terms vanish modulo $p^2$. The total mass on the remaining primitive shell is zero in characteristic zero, by subtracting the shell of the quaternions divisible by the rational scalar $p$ from the full shell. Both scalar masses vanish separately. On the primitive shell $(Na)^{p-1}=1+p Q_p(Na)$ exactly. Therefore $a_m(G)/p=-S^*_{q,m}(Q_p(Na))\bmod p$, with the same normalization at both radii. This proves (1).

The criterion concerns the original signed reading for each color. Infinitude still requires proving the difference of these two specific sums nonzero modulo $p$ for infinitely many inert primes.
