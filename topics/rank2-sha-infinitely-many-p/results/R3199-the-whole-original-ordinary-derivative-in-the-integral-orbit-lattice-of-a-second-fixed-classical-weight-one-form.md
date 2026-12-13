# R3199 — The whole original ordinary derivative in the integral orbit lattice of a second fixed classical weight-one form

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-whole-original-ordinary-derivative-in-the-integral-orbit-lattice-of-a-second-fixed-classical-weight-one-form.md)。以下保留全部证明正文。

# The whole original ordinary derivative in the integral orbit lattice of a second fixed classical weight-one form

Let $B_b(x)$ and $C_b(x)$ be the tame sums on the same strictly descending degree-$p^b$ CM isogenies for the two fixed old weight-one forms $F_B$ and $F_C$, respectively. Use the algebraic source differential $\omega_0$ and the target differentials with pullback $\omega_0$ in the [integral cusp-form construction](../notes/2026-12-13-a-single-tame-sum-of-integral-values-of-one-fixed-cusp-form-on-strictly-descending-cm-isogenies-suffices-at-conductor-p-cubed.md). Use the same fixed integer to clear all old denominators in both rows, including for $F_C$, and denote it by $d$. The integrality argument for the holomorphic old form at the finite places is the same for the Eisenstein row. We make no cuspidal archimedean estimate for this row. Set $L$ equal to the completed unramified coefficient base at the split strong-ray prime $p$, $O=\mathcal O_L$, and let $G_b=\Gamma/\Gamma^{p^{b-1}}$ act on $L(\mu_{p^b})^{\mu_{p-1}}$, with generator $\sigma:\zeta\mapsto\zeta^{1+p}$.

For every $b\ge2$ and every individual $x\in G_b$ there is the integral identity
$$
        B_b(x)=Q_0(\sigma-1)C_b(x),\qquad
                Q_0(T)=\mathcal M_{F_B}(T)/\mathcal M_{F_C}(T)
                                                        \in O[[T]].     \tag{1}
$$
Here $\mathcal M_{F}$ is the original rational-index Mellin series with tame-trivial input, evaluated in the common Igusa frame. The element $C_b(x)$ is a normal basis generator over $L$. Consequently its actual orbit lattice $\mathcal L_b(x)=O[G_b]C_b(x)$ is free over $O[G_b]$. The following test detects the full characteristic-zero derivative, including any nonunit finite valuation:
$$
 B_b(x)\in(\sigma-1)^2\mathcal L_b(x)
                  \quad\Longleftrightarrow\quad
                   v_p Q_0'(0)\ge b-1 .                                \tag{2}
$$
Thus the entire usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite precisely when this containment fails at some finite depth. The first failure, if present, is $b=v_p Q_0'(0)+2$ for the chosen large prime. The two global input forms and the common denominator are fixed as $p$ and $b$ vary.

## The missing scalar line

For either row its trivial character average at depth $b$ in the algebraic differential normalization is
$$
 \frac{1}{p^{b-1}}\sum_{x\in G_b}I_{F,b}(x)
       = d\,\big(b(p+1-a_p)+(p-1)\big)\,F(P,\omega_0),                 \tag{3}
$$
where $a_p=\pi+\bar\pi$ on the strong ray. Indeed write $c=1/\bar\pi$. For the determinant-one translations, the full sum over the units is the evaluation of $p^bV^bU^b F-p^{b-1}V^{b-1}U^{b-1}F$ as in the integral cusp-form construction. This also holds for the constant term, since its unit sum is $p^b-p^{b-1}$. The repeated spherical roots are $1,1$ in both rows, and $U^kF=(k+1)F-kVF$, including at index zero. The canonical $V^k$ acts at the fixed source by $c^k$. To pass to the strictly descending differentials multiply by $\bar\pi^b$. After dividing by $p^{b-1}$ the scalar is
$$
      \bar\pi\big(pc(b+1-bc)-(b-(b-1)c)\big)
                  =b(p+1-\pi-\bar\pi)+(p-1).
$$
This proves (3). Its positive scalar is nonzero since $p+1-a_p=\#E_{225}(\mathbf F_p)>0$. The fixed empty Artin value vanishes, whereas $F_C(P,\omega_0)$ is nonzero and is a unit outside the old finite exclusions.

## All nontrivial lines and the integral lattice

For every character $\chi$ of exact order $p^{a-1}$ with $2\le a\le b$, the transform of the two row functions on $G_b$ has the same scalar multiplier times the respective $\mathcal M_F(\chi(\gamma)-1)$. More precisely the multiplier, in the Igusa frame, is
$$
 d\,\bar\pi^b p^{b-a}(b-a+1)c^{b-a}\chi(u_{b-a})G_{\chi,0}.
$$
Here $u_{b-a}$ is the common diamond translation and $G_{\chi,0}$ the primitive pure-wild Gauss sum. This follows by the imprimitive Fourier calculation in the integral cusp-form construction; at $a=b$ it is the primitive formula. The differential comparison from $\omega_0$ multiplies both transforms by the same unramified unit. All multipliers are nonzero in characteristic zero even when $p\mid b-a+1$.

Each row, evaluated at $ux$ instead of $x$, is the cyclotomic Galois translate by $u$ on this field over $L$. To see this without fixing auxiliary class-field orientations, decompose by the primitive shells. Each shell in either row is the unramified scalar and common label translate from the imprimitive formula times
$$
          \mathcal M_F(\sigma-1)\sum_{t\in\mu_{p-1}}
                                                    \zeta_{p^a}^{t x'},
$$
which is in the wild subfield and transforms by $x'\mapsto ux'$. The remaining trivial term (3) lies in $L$. This also shows that all the assertions hold on genuine algebraic sums after the common differential change and clearing by $d$.

The [true reference series](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md) is a unit, and the common old-width factor on the rational-index diagonal is a group-like unit. Hence $\mathcal M_{F_C}$ is a unit and $Q_0(0)=0$. The transforms on each nontrivial line agree after applying $Q_0(\sigma-1)$ to the reference. On the trivial line the result is zero, as is (3) for $B$. This proves (1) by Fourier inversion. Moreover every character resolvent of $C_b(x)$ is nonzero by the unit reference series and (3). The character decomposition over a splitting field now shows that $L[G_b]\to L(\mu_{p^b})^{\mu_{p-1}}$, $g\mapsto gC_b(x)$, is an isomorphism. Its restriction to $O[G_b]$ is injective, proving the integral freeness of the actual orbit lattice.

In this lattice (1) reduces (2) to the same membership test for $Q_0(T)$ in $O[[T]]/\big((1+T)^{p^{b-1}}-1\big)$. Modulo $T^2$, the relation is $p^{b-1}T=0$. Since $Q_0(0)=0$, (2) follows with no inverse to a rational character projector. Finally [the original ordinary derivative comparison](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md) identifies nonvanishing of $Q_0'(0)$ with finiteness of the entire usual primary. This criterion leaves open the infinitude of primes at which a failure of (2) occurs.
