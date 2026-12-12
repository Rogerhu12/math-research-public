# R2620 — One fixed nonzero quadratic trace of the complete old kernel at both study types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-nonzero-quadratic-trace-of-the-complete-old-kernel-at-both-study-types.md)。以下保留全部证明正文。

# One fixed nonzero quadratic trace of the complete old kernel at both study types

Fix the curve, the complete old $G$ (or its actual $(11)$-smoothing) and the one-sided regularization $g$ of [R2612](../notes/2026-12-12-the-exact-old-eisenstein-function-and-its-robert-smoothing-in-a-nonzero-two-source-center.md). Fix independent rational sources $P,Q$ and nontorsion rational targets $U,V$. There is one fixed torsion field, one fixed pair $T,2T$, and a fixed nonzero scalar $D\in K^-=\sqrt{-3}\,\mathbf Q$ with the following property. On a positive-density set of inert study primes, and on another positive-density set of ordinary study primes, **the same complete quadratic Galois trace $D$** occurs in the balanced two-source formula. It is a unit at all the retained study primes. No higher tensor power or extra valuation loss is needed.

The global sources at $p$ are the rational nontorsion multiples $[m_p]P,[m_p]Q$ for a common integer $m_p$ prime to $p$. Their actual local prime-to-$p$ torsion lifts are the fixed $T,2T$ at a suitable embedding. The global sources are not torsion points. A fixed finite signed product of genuine central commutators at each such $p$ and every $e>d=w_p(U)+w_p(V)-2$ has exact order $p^{e-d}$. Its normalized leading scalar is $D$ up to basis and reciprocity units and the explicit ordinary primitive-norm unit. The new fixed trace is diagonal in the two source evaluations. Its trivial-character times trivial-character term is zero, as described below.

## Choosing a cyclic fixed field and a diagonal trace

The function $g$ is nonconstant, $\mu_6$-invariant, and has torsion poles disjoint from those of $g^c$. Choose a sufficiently large fixed rational prime $\ell\equiv2$ or $5\bmod9$, distinct from all earlier choices. It is inert in $K$. The group on $E[\ell]$ over $K$ is all of $\mathbf F_{\ell^2}^\times$: at the place $(\ell)$ the formal group is Lubin–Tate for $-\ell$ and its inertia gives every scalar. Choose a nonzero real point $T\in E[\ell]$ fixed by complex conjugation. This fixed line exists since conjugation acts semilinearly as an involution on $E[\ell]$ with determinant $-1$. The stabilizer of a nonzero $T$ in the scalar group is trivial. Put
$$
 M=K(E[\ell])^{\mu_6},\qquad \Delta=\operatorname{Gal}(M/K),\qquad u=g(T).
$$
Then $u\in M$, $\Delta$ is cyclic of order $n=(\ell^2-1)/6$, and $3\nmid n$ by construction. Write $c$ for actual complex conjugation, which preserves $M$ and conjugates $\Delta$ by the $\ell$-power automorphism. Let $s$ be the element induced by scalar $2$, so $s$ commutes with $c$.

Let $W=K[\Delta]u\subset M$. Choose $\ell$ so large that $g([4]T)\ne g(T)$ and all the evaluations in question are finite. Indeed the fixed rational function $g\circ[4]-g$ is nonzero by degrees; its finite zero and pole set contains torsion of only bounded order. Thus $s-s^{-1}$ is nonzero on $W$.

The Hermitian form
$$
                       H(x,y)=\operatorname {Tr}_{M/K}(x\,c(y))
$$
is nondegenerate on $W$. To verify this explicitly, the regular $K[\Delta]$-module $M$ is multiplicity-free on its $K$-simple components since $\Delta$ is abelian. Each component consists over $\bar K$ of the single Galois orbit of characters of a given order, because $\Delta$ is cyclic and $\mathbf Q(\mu_n)$ is disjoint from $K=\mathbf Q(\mu_3)$. Thus inversion, the $\ell$-power conjugation and conjugation on the coefficients all preserve each such orbit. In particular $cW=W$. The bilinear field trace pairs a character line only with its inverse and pairs them nondegenerately; both lines occur in $W$ together. This proves the assertion. Since $s$ commutes with $c$, it is unitary for $H$. The nonzero operator $s-s^{-1}$ gives a nonzero skew-Hermitian form $H(x,(s-s^{-1})y)$. Hermitian polarization over $K/\mathbf Q$ provides $w\in W$ with nonzero diagonal. Clearing a denominator, choose $w$ to be an integral $K$-linear combination (coefficients in $\mathcal O_K$) of actual conjugates of $u$. The resulting fixed nonzero value is
$$
 D=\operatorname{Tr}_{M/K}\bigl(w\,s c(w)-(s w)c(w)\bigr).
 \tag{1}
$$
It satisfies $cD=-D$. A fixed combination of at most two conjugates of $u$ suffices, up to coefficients in $\{1,\omega\}$ on the two terms: a nonzero diagonal is visible on one member of a spanning set, or on the sum of two, or on one plus $\omega$ times another, by polarization.

Writing each conjugate of $u$ using a scalar lift in $\mathcal O_K$ gives a fixed function $h$ made of $K$-linear combinations of CM dilations of $g$, with $h(T)=w$, $h(2T)=sw$ and $h^c(T)=c(w)$. Scalar lifts can be chosen units at all earlier fixed marking primes by the Chinese remainder theorem. Their norms and all denominators introduce only finitely many excluded study primes. Residues of $h\,\omega_E$ lie in $K$, since the derivative of a CM dilation is its CM scalar and the residues of $g\,\omega_E$ lie in $K$. Clearing these coefficients and splitting them in the basis $1,\omega$ realizes the centered $h$ by genuine principal functions as in R2612. Their support still has the same compulsory nonzero one-sided marking at the earlier split prime; it is distinct from the inert $\ell$ chosen here. The same construction applies to every conjugate test used below.

## Two Chebotarev prescriptions for actual rational sources

The simultaneous translations for $\ell$-division of $P,Q$ over $K(E[\ell^2])$ fill $E[\ell]^2$ for all large $\ell$. Their span over $\mathcal O_K$ has finite saturation index in the finitely generated Mordell–Weil group over $K$ modulo torsion. The joint residual Kummer classes are consequently independent over $\mathbf F_{\ell^2}$. They remain independent over the $\ell^2$-torsion field: the abelian scalar Galois group contains a central element with unit difference from $1$ on $E[\ell]$, so its first cohomology with those coefficients vanishes. The joint translation image is stable under all residual scalars and is an $\mathbf F_{\ell^2}$-subspace, so independence of the two classes gives the full image. Thus an element with prescribed linear torsion action can be lifted with any prescribed pair of $\ell$-translations. Apply Chebotarev in the finite Galois extension over $\mathbf Q$, choosing the prime above $p$ that realizes the desired representative.

For the inert set prescribe the action of $c$ on $K(E[\ell])$, hence rational study primes inert in $K$ with $p\equiv-1\bmod\ell$. Prescribe the translations $k_P,k_Q$ so that
$$
              -(1+c)k_P=T,\qquad -(1+c)k_Q=2T.
$$
The map $1+c$ surjects onto the real line. On the good reduction at $p$ the rational Frobenius $\Phi$ satisfies $\Phi^2=[-p]$. If $k_R=(\Phi-1)(\bar R/\ell)$, then exactly
$$
                 (1+\Phi)k_R=-[(p+1)/\ell]\bar R .
$$
Put $m_p=(p+1)/\ell$, a $p$-unit. The two rational reductions are precisely $T,2T$ under our chosen embedding, and injectivity of prime-to-$p$ torsion on reduction gives those exact local lifts. This argument does not require an assumption on the $\ell$-adic valuation of $p+1$.

For the ordinary set prescribe the scalar $1+\ell\bmod\ell^2$ over $K$, using the full Lubin–Tate image at the fixed inert $\ell$. Then the $\ell$-primary part of $E(\mathbf F_p)$ is exactly $E[\ell]$: $\psi(v)-1$ is a unit times $\ell$ on the $\ell$-adic Tate module at the degree-one study orientation $v$. Moreover $(\psi(v)-1)/\ell\equiv1\bmod\ell$. The ordinary $\ell$-Kummer translation of a rational point equals this scalar times its $\ell$-primary reduction in $E[\ell]$, the prime-to-$\ell$ part giving zero. Prescribe these two translations to be $T,2T$. Choose a positive $m_p$ congruent to one modulo $\ell$ and divisible by the prime-to-$\ell$ part of $\#E(\mathbf F_p)$, and prime to $p$. This is possible by the fixed rational $3$-torsion and Hasse, which give $p\nmid\#E(\mathbf F_p)$ for sufficiently large $p$. The two source lifts again are exactly $T,2T$. The determinant character gives $p\equiv1\bmod\ell$.

## The identical trace from genuine local products

At inert $p$ the normalized source readings of R2612 for the chosen $h$ are $w,sw$, with their second coefficients obtained by $c$, because the chosen rational Frobenius acts as $c$ on the mark. At ordinary $p$ the two coordinates of the primitive norm contain $\bar\pi h([p^{2e}]H)-h([p^{2e-1}]H)$ and its function-conjugate version. As $p\equiv1\bmod\ell$, both reduce, and in fact evaluate on the torsion lifts, as $(\bar\pi-1)h(H)$ and $(\bar\pi-1)h^c(H)$. Indeed $[\bar\pi]=[p]$ on the lift $H$ here since $[\pi]H=H$. The common $\bar\pi-1$ is a study-place unit because $a_p(E)\not\equiv1\bmod p$ by rational $3$-torsion. In both cases all torsion arguments have the fixed order $\ell$ and avoid the fixed polar sets, over the integers outside finitely many primes. Thus the local approximation and distribution of R2596 apply to the varying rational **multiples** of $P,Q$, with the same precision. Multiplying by the common integer does not change their study logarithm depths, and the target logarithms in the two-source formula have not been changed.

For precision, set $\delta(w)=w\,s c(w)-(s w)c(w)$ and $\tau^c=c\tau c$ for $\tau\in\Delta$. Although an individual $\tau\delta(w)$ need not be a physical determinant in the chosen local embedding, its pair with its conjugate-index counterpart is:
$$
 \delta(\tau w+\tau^c w)-\delta(\tau w-\tau^c w)
                      =2(\tau+\tau^c)\delta(w).
$$
This follows by expansion using that $s$ commutes with $c$ and with $\Delta$. Sum over $\tau$. The left side, made from fixed genuine tests and commutators by (3) of R2604, gives $4D$ after normalization in both study types. The factor four is a unit. Away from the fixed prime divisors of $D$ the full signed product therefore has exact order $p^{e-d}$. Formula (1) is a trace of a **single quadratic source determinant**, and its realization does not use separate traces of the two entries.

Finally the trivial character of $\Delta$ has eigenvalue zero for $s-s^{-1}$. Thus (1) comes from the nontrivial mutually inverse character terms of the marked tensor, even though its total is $\Delta$-invariant and the old $t(b)$ has been kept throughout. This distinction persists with the torsion mark now fixed once for all. A comparison with the unshifted second angular coefficient that controls the usual primary group remains unproved.
