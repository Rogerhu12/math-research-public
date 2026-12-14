# R3554 — The entire tame trace separates the original scalar, the difference of two rank-zero twists, and the square of one Bernoulli derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-entire-tame-trace-separates-the-original-scalar-the-difference-of-two-rank-zero-twists-and-the-square-of-one-bernoulli-derivative.md)。以下保留全部证明正文。

# The entire tame trace separates the original scalar, the difference of two rank-zero twists, and the square of one Bernoulli derivative

Use the notation and hypotheses of the [full odd trace](../notes/2026-12-14-the-full-odd-trace-of-the-prime-level-product-is-the-single-twisted-cm-line-with-a-unit-old-projector-on-the-two-point-branch.md). In particular $k$ is the form of $X_0(32)$, $h=k\otimes\eta$ is new at $64$, $\eta=\chi_{-8}$, $\chi=(\cdot/41)$, $\delta=\eta\chi$, $\delta(q)=1$ and $j(2)=j(41)=0$. We use the unnormalized traces, the angular variable $\Psi(x)=\exp(j(x)u)$ modulo $(p^a,u^3)$, and write $[2]$ for its second coefficient. Put
$$
 F=\operatorname{Tr}_{q}\operatorname{Tr}_{41}
                         \big(K_0(z)K_0(4z+1/2)\big),\qquad
 B_1=[u]\, L(0,\delta\Psi)/2 .
$$
The Euler convention in this Bernoulli element is the singly depleted trivial specialization. Define the holomorphic level-four weight-two form
$$
 J(z)=\sum_{n\ {\rm odd}}\sigma_1(n)Q^n
     =-\big(E_2(z)-3E_2(2z)+2E_2(4z)\big)/24,\qquad Q=e^{2\pi iz}.
$$
Here $E_2$ is normalized with constant one. Its quasimodular corrections cancel in the indicated combination.

There is an equality in the entire weight-two Fourier lattice of level $64$ over $\mathbf Z/p^a$,
$$
 F=-\tfrac12 C_2 h+ [2](R/2-Z)\,2k(2z)
                             -\tfrac12 B_1^2 \,(J|W_{64}).          \tag{1}
$$
The scalar $C_2$ is the original rank-two symbol for $k\otimes\chi$ in the normalization of the preceding paper. The functions $R,Z$ below are taken from two actual Eisenstein-product traces. At each nontrivial complex character $\psi$ of the angular quotient, their difference has the exact relative normalization
$$
 (R/2-Z)(\psi)=A_\psi
 \big\{L(k\otimes\delta,1)L(k\otimes\bar\psi,1)
              -L(k,1)L(k\otimes\delta\bar\psi,1)\big\}.             \tag{2}
$$
The same nonzero unfolding scalar $A_\psi$ multiplies both products. Formula (1) uses the integral trace definitions, including the trivial-character convention, and so does not require reducing a complex multiplier separately. The fixed elliptic curves in (2) are the rank-zero congruent-number curves of parameters $1$ and $82$.

In particular for every odd positive $t$ the raw trace has
$$
\begin{aligned}
 a_t(F)&=-C_2 a_t(h)/2, &
 a_{2t}(F)&=[2](R-2Z)a_t(k),\\
 a_{4t}(F)&=a_{8t}(F)=0, &
 a_{16t}(F)&=-4B_1^2\sigma_1(t),\\
 a_{2^v t}(F)&=12B_1^2\sigma_1(t)\quad(v\ge5),&
 a_0(F)&=B_1^2/2 .
\end{aligned}                                                       \tag{3}
$$

## The exact local transform of the original untraced product

The $2$-Euler recurrence $a_{2n}(K_0)=a_n(K_0)$ gives
$$
 K_0(z)K_0(4z+1/2)=2K_0(z)K_0(8z)-K_0(z)K_0(4z).
$$
The weight-one $8$-Fricke switch takes $K_0$ to $\lambda K_\gamma$ where $\lambda^2=-1$ with compatible choices of matrices. In fact before taking the angular derivative the ramified character $\eta$ switches from the second variable to the first in both $E_{1,\delta\psi}$ and $E_{\psi,\delta}$, giving $E_{\eta,\chi\psi}$ and $E_{\eta\psi,\chi}$. The ratio between their slash scalars is a power of $\psi(8)=1$, using $8ad=1\bmod 41q$ for the divided diagonal entries. At augmentation the scalar is a real quadratic-character value times $\tau(\eta)/\sqrt8$ or its inverse. Its square is $-1$ by $\tau(\eta)^2=-8$. The derivative of this scalar multiplies the zero augmentation of the difference. These computations use the primitive lattice switch of the [two old traces](../notes/2026-12-14-the-two-old-traces-of-the-complete-bernoulli-and-eisenstein-intersection-and-its-single-fricke-sign-at-every-angular-depth.md), applied with the primitive character of conductor $8$. At the trivial angular character the switch commutes with the single $q$-depletion up to matching the old $q$-values on the switched row; equivalently both differences have zero trivial specialization. Throughout, an integral norm-supported discrepancy has zero first and second jets.

At level $64\cdot41q$, the $64$-Fricke switch on $K_0(2^jz)$ for $0\le j\le3$ gives $2^{3/2-j}\lambda K_\gamma(2^{3-j}z)$. Indeed if the full matrix has divided diagonals $a,d$, the induced $8$-matrix has divided diagonals $2^j a,2^{3-j}d$, the same upper-right entry and the same divided lower-left entry. The unramified multipliers are unchanged since $\chi(2)=\psi(2)=1$. The trace over the odd level commutes with this switch. Hence
$$
 F|W_{64}=-2\, \operatorname{Tr}_{41q}
           \big(K_\gamma(8z)(K_\gamma(z)-K_\gamma(2z))\big)
           =-2 L_\gamma.                                           \tag{4}
$$
The difference in parentheses has only odd coefficients and zero constant. Equivalently $L_\gamma$ is the odd part of the double trace of $K_\gamma(z)K_\gamma(8z)$. The two odd Fricke switches on these products have scalar square one, so the trace through $41$ combines the genus row and the $U_{41}$-translate of the trivial-genus row in that order. The last equality concerning the odd part can also be read on the four explicit trace coefficients, as all the odd trace indices preserve parity.

## The unshifted eightfold comparison, with the two rank-zero centers

For a nontrivial $\psi$ put $\xi=\chi\psi$ and take the level-$64\cdot41q$ products
$$
 P=E_{1,\eta\xi}(8z)E_{\eta,\xi^{-1}}(z),\qquad
 P'=E_{1,\eta\xi}(8z)E_{\delta,\psi^{-1}}(z).
$$
Use the same $41$-Fricke matrix on both products. Put $\widetilde C=\operatorname{Tr}_{41q}W_{41}P$ and $\widetilde D=\operatorname{Tr}_{41q}W_{41}P'$. As before $P'$ is cuspidal because of the opposing $41$- and $q$-conditions on its two global cusp orientations. Then
$$
           L_\gamma=-\tfrac12[2]\big\{
                    \widetilde C\otimes\eta-\widetilde D^{\rm odd}\big\}.       \tag{5}
$$
The coefficient twist by $\eta$ includes its vanishing on even indices.

Here are the modifications needed in the paired proof of the odd trace. The four terms begin with the $41$ switch already in place, so the genus row occurs at the low $41$ index. At an odd positive total $td_T=n+8m$ one has $\eta(n)=\eta(td_T)$. Moving $\chi$ to the opposite divisor variable in the second product gives the multiplier $\chi(q)^{[q\in T]}\chi(n/41^{v_{41}(n)})=\eta(t)\delta(n^\flat)$. The extra $41$ switch has no effect on this multiplier, since its comparison ratio was one and $\eta(41)=\chi(2)=\psi(41)=1$. Here $x^\flat$ means $x$ with its $2,41,q$ factors removed. Thus subtracting $\eta(t)$ times the comparison coefficient retains exactly the $\delta(n^\flat)=-1$ rows, twice. The real sign outside the two local centered derivatives is $\eta(t)$, now with no $(-1)^m$. For every large solution prime to $q$ the phase is one by $n=-8m\bmod q$. Small solutions and their $q$-multiple companions have opposite phases and identical real weights, by the same two single-ramified Euler recurrences at $q$ as in the [full paired computation](../notes/2026-12-14-the-full-odd-trace-of-the-prime-level-product-is-the-single-twisted-cm-line-with-a-unit-old-projector-on-the-two-point-branch.md).

The sole Bernoulli boundary of the primitive packet is now at $T=\{41\}$, $m=0$, $n=41t$, because the two $41$ switches cancel there. It contributes the first Bernoulli derivative times the first derivative of the second coefficient when that coefficient has zero augmentation, exactly as at $n=t$ before the initial switch. The boundary on the product side occurs likewise in the $U_{41}$-translate of the $K_0$ row, and has its two copies at $41t$ and $41qt$ with $a_{qv}(K_0)=a_v(K_0)$. The genus row has zero constant. This proves (5) at every odd index, including the boundary, without small-prime vanishing assumptions beyond the two stated. The two traces are integral at $p$; the primitive comparisons determine the second coefficient modulo the group norm, whose second coefficient vanishes modulo $p^a$ for $p>3$.

Write $Rk$ for the level-$32$ double trace of $E_{1,\eta\xi}(4z)E_{\delta,\psi^{-1}}(z)$. Write $Z$ for the coefficient of $h$ in the cuspidal projection of $\operatorname{Tr}_{41q}P$. The [eightfold conductor comparison](../notes/2026-12-14-one-cuspidal-hecke-difference-at-every-two-power-level-and-four-reciprocities-of-the-same-weight-one-autocorrelations.md) and the [second-product comparison](../notes/2026-12-14-a-second-weight-one-product-removes-the-bernoulli-term-and-all-but-two-distinct-inert-primes-from-the-original-quadratic-symbol.md) give the following cusp components at odd indices. The unshifted $k$ coefficient of $\widetilde C$ is $C/2$, and its $h$ coefficient is $Z$. The unshifted $k$ coefficient of $\widetilde D$ is $R/2$, and its $h$ coefficient is zero. More explicitly, insertion of $W_{41}$ is adjoint to replacing each old cusp test $f(z)$ by $41f(41z)$. In the unfolded series this introduces $a_{41v}/a_v=1$ in the second divisor series, interpreted as the identity $a_{41v}=a_v$ also at a zero coefficient. The unramified values are $\eta(41)=1$ in $P$ and $\psi(41)^{-1}=1$ in $P'$. Thus the inserted switch preserves the stated pairings. The zero for the second product at $h$ comes from $L(h\otimes\delta,1)=L(k\otimes\chi,1)=0$. The norm at the higher power of $2$ divides the unshifted $k$ coefficient by two. Fixed level $64$ permits an integral cusp projector $(16-T_3^2)/16$ since every Eisenstein eigensystem has $T_3=\pm4$ and all three cusp old/new vectors have $T_3=0$. Within the projected cusp space $T_5$ distinguishes the $h$-line from the $k$-old space with eigenvalue difference $4$. In particular these scalar definitions use $p$-integral coefficient lattices.

For (2), unfold the single infinity-coset first factor as in the eightfold conductor comparison. The normalized holomorphic factor $E_{1,\delta\psi}(2^b z)$ has the same global lattice normalization for $b=2$ and $b=3$. The two Dirichlet convolutions have the common denominator $L(\delta\bar\psi,2s-1)$. For $R$ the numerators are $L(k\otimes\delta,s)L(k\otimes\bar\psi,s)$, and for $Z$ they are $L(h\otimes\eta,s)L(h\otimes\chi\bar\psi,s)$. These equal the second two factors in (2) after untwisting. At $41$ and $q$, just the sole unramified divisor variable enters, so the Euler identity gives the unramified member of the pair of local elliptic factors. At $2$ both elliptic Euler factors are trivial, also after the indicated twists; the Dirichlet denominator is ramified there. There is consequently no relative adjustment at these places. Moreover the unnormalized Petersson squared norm of $h$ at level $64$ is twice that of $k$ at level $32$: one can unfold the weight-zero Eisenstein series at infinity and take its residue, using $|a_n(h)|=|a_n(k)|$ at every $n$ and the volume ratio two. This cancels precisely the factor $1/2$ on $R$ in (2). For the single-cusp Rankin unfolding see [Dickson and Neururer, Section 4](https://arxiv.org/pdf/1603.00774).

## The entire Eisenstein term and its normalization

The boundary of $\widetilde C$ at level $64$ is supported at the cusps of denominator $8$ and depends on the numerator $x$ by the character $\eta(x)$. This residue calculation for $P$ before the inserted switch is the cusp calculation in the eightfold conductor comparison with $b=3$. At depth $v_2(c)=3$ the $41$ switch permutes its odd cusp lifts; on the numerator parameter modulo $8$ it multiplies by a unit independent of the numerator. For example, with $c=8d$ at the indicated depth the transformed primitive pair before canceling any common $41$ has numerator congruent to $41a x\bmod8$ and denominator divided by $8$ congruent to $41d'd\bmod8$, for the two divided diagonals $a,d'$ of the switch. The common factor at $41$ depends only on the odd denominator label. Hence the same numerator character is retained. At other depths there is no old residue. The good correspondence $T_\ell$ on that boundary acts by $\eta(\ell)(1+\ell)$, as its two possible multiplier classes on the numerator are $\ell,\ell^{-1}$ with total degree $1+\ell$.

The sole Eisenstein eigenline at this level with those good eigenvalues is the primitive $E_{2,\eta,\eta}=\sum_{n\ge1}\eta(n)\sigma_1(n)Q^n$. Indeed the primitive pairs of trivial product have character conductor dividing $8$, and the pair with these good values is $(\eta,\eta)$, of exact product conductor $64$. It has no further degeneracy shift there. The exceptional weight-two trivial-character old forms have $T_5=6$, whereas this line has $T_5=-6$. Consequently $\widetilde C\otimes\eta$ in (5) has its Eisenstein component in the single line $J$. This argument is made in characteristic zero before taking the integral angular coefficient. Alternatively the $T_3^2$ projector above separates the whole Eisenstein part integrally. The form $\widetilde D$ is cuspidal.

It follows from (5) that the cusp part of $L_\gamma$ is
$$
            -C_2 h/4+[2](R/4-Z/2)\,k .
$$
The conductor Fricke signs of $k,h$ are both $-$ since their curves have nonzero central value. Hence $h|W_{64}=-h$ and $k|W_{64}=-2k(2z)$. Applying (4) gives the cusp part of (1). The possible Eisenstein term of $F$ is a scalar times $J|W_{64}$. Its scalar comes directly from the infinity constant. In the inner $41$-trace the $K_0$ constant is $B_1/2$ and the $K_\gamma$ constant is zero. The outer trace is $1+U_q$ on this Fricke-positive product and doubles its constant. Thus $a_0(F)=B_1^2/2$. Finally
$$
 J|W_{64}=-\tfrac{16}{24}
          \big(4 E_2(64z)-3E_2(32z)+\tfrac12 E_2(16z)\big).
$$
Its constant is $-1$. This gives the Eisenstein scalar in (1) without any denominator from the residues of the varying forms. Expanding this fixed form proves (3).

In particular a nonzero Bernoulli square or a nonzero rank-zero difference has an explicit verifiable location in the same unprojected trace. The terms occupy distinct powers of $2$ in its Fourier index, so either of those two values alone is compatible with vanishing of the original odd trace. Formula (1) leaves the nonvanishing of $C_2$ at infinitely many study primes open.
