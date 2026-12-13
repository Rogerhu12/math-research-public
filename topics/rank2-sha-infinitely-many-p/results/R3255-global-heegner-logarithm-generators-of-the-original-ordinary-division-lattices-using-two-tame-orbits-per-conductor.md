# R3255 — Global Heegner logarithm generators of the original ordinary division lattices using two tame orbits per conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-global-heegner-logarithm-generators-of-the-original-ordinary-division-lattices-using-two-tame-orbits-per-conductor.md)。以下保留全部证明正文。

# Global Heegner logarithm generators of the original ordinary division lattices using two tame orbits per conductor

Let $p=\pi\bar\pi$ run on the sufficiently fine split old ray of the [integral maps on the ordinary division tower](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md). Use its embedding at $\pi$, its formal group $\mathcal F=\widehat E_1$, its compatible connected division points $P_i$, and its original rows $A=E_{225}$ and $C=E_{25}$. Write $O=\widehat{\mathbf Z_p^{\rm ur}}$, $\gamma=1+p$, $sP_b=[\gamma]P_b$, $R_b=O[s]/(s^{p^{b-1}}-1)$ and $T_b=s/\gamma-1$. Extend the original lattice $\mathcal L_b=e\log_{\mathcal F}\mathcal F(\mathfrak m_{\mathbf Q_p(P_b)})$ to $O$. Here $e$ projects onto the tame character $\omega=\omega_p$.

We give explicit algebraic linear combinations $H_{B,b}$ and $H_{C,b}$ of logarithms of global CM divisors on fixed ordinary modular quotients for this $p$. Each needs at most two tame orbits at every conductor for each fixed old marking. They give the exact lattice and the primary index
$$
 \begin{aligned}
  \mathcal L_b\otimes O&=R_b T_b H_{C,b},\\
  (\mathcal L_b\otimes O)/(T_b(\mathcal L_b\otimes O)+R_b H_{B,b})
     &\simeq O/p^{\min(b,t_p)}O,\qquad
       t_p=v_p\big((U_A/U_C)'(0)\big).
 \end{aligned}                                                        \tag{1}
$$
Thus $H_{B,b}\notin R_b T_b^2 H_{C,b}$ at some $b$ is equivalent to finiteness of the full usual primary for $A/\mathbf Q$ at this prime. All the growing denominators in the point coefficients for (1) are cleared at $\pi$ by $\pi^{b-1}$. The modular quotients can depend on $p$.

## The primitive character projection

Use the two original Artin and reference rows $J_D$ for $D=B,C$ in the common Igusa frame. Put
$$
 W_D(Z)=J_D(\gamma^{-1}(1+Z)-1,Z).
$$
The [reference identity](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md) makes $W_C$ an integral unit, and $W_B/W_C=Q(\gamma^{-1}(1+Z)-1)$ for the true one-variable point quotient $Q$. Write $z_i$ for the primitive $p^i$th root given by the multiplicative marking of $P_i$. Let $\Gamma_{i-1}$ be the wild unit quotient of size $p^{i-1}$. For every $\chi$ of exact order $p^{i-1}$, including the trivial character when $i=1$, set
$$
 G_{i,\chi}(z_i)=\sum_{v\in(\mathbf Z/p^i)^\times}(\omega\chi)(v)^{-1}z_i^v.
$$
The [ordinary modular logarithm formula](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md) realizes
$$
 S_{D,i,\chi}=G_{i,\chi}(z_i) W_D(\chi(\gamma)-1)
$$
as a sum of logarithms of global CM divisors in the newform differential. For the reference use the same proof with the old cubic inducing factor removed and the old toric character for $C$. Its inducing character is $\beta/\omega(\beta)$ on $(\beta)$, still of type $(1,0)$ and ordinary with exactly one unramified root at $p$. The unit-index twist, primitive Gauss identity and deleted $p$-indices in that proof are unchanged. The primitive, normalized to vanish at the cusp, is the abelian logarithm of the corresponding cusp-based map also in this row. If the original modular formula uses an additive root $z_i^0$ with $z_i=(z_i^0)^{k_i}$, multiply its whole right and left sides by $(\omega\chi)(k_i)$, where $k_i$ is any representing integer unit. This allows a separate finite marking change at each depth.

Define
$$
 H_{D,b}=\sum_{i=1}^b \frac{\pi^{i-b}}{(p-1)p^{i-1}}
              \sum_{\operatorname{ord}\chi=p^{i-1}}S_{D,i,\chi}.
                                                                         \tag{2}
$$
Finite Fourier inversion gives the exact equality
$$
 H_{D,b}=W_D(s-1)\sum_{i=1}^b\pi^{i-b}e z_i.                           \tag{3}
$$
In fact at character $\chi$ the Fourier sum of the function $x\mapsto s_x e z_i$ on the wild units, with transform weight $\chi(x)^{-1}$ and $s_x z_i=z_i^x$, is $G_{i,\chi}(z_i)/(p-1)$. At $i\ge2$ it vanishes at lower-order characters by summing the $p$ lifts in the last wild level. Applying $W_D(s-1)$ first multiplies this transform by $W_D(\chi(\gamma)-1)$, as is seen on the monomials $s^j$ by shifting $x$. Fourier inversion at the identity proves (3). This argument concerns the action on the cyclotomic input, with coefficients of $W_D$ fixed over the completed unramified base.

## At most two tame orbits for each original marking

For the old marking $D_r$ let $c_r,d_r$ be its old coefficient and degree for the chosen row. Write $F_D$ for the fixed cusp-normalized weight-two abelian logarithm and $\alpha_D$ for the ordinary Hecke eigenvalue. Before the character sum in (2), its individual terms have coefficients
$$
 c_r\langle d_r\rangle^{1/2}\omega(k_i/v)\chi(k_i/(d_r v)),
 \qquad
 F_D\big(n(v/p^i)D_r\big)
$$
being the corresponding point logarithm. Denote by $[u]_h$ the wild class of a unit modulo $p^{h+1}$. For $i\ge2$ the normalized sum over the exact characters leaves the factor
$$
      {\bf1}_{[d_r v]_{i-1}=[k_i]_{i-1}}
       -p^{-1}{\bf1}_{[d_r v]_{i-2}=[k_i]_{i-2}}.                     \tag{4}
$$
This is orthogonality for all characters minus orthogonality for the ones factoring through the preceding level. The first term leaves $p-1$ numerators. For each of the $p-1$ tame classes in the second term, group its $p$ lifts of a single $v_0$ modulo $p^{i-1}$. Their tame factors agree. The actual trace of their logarithms equals
$$
        \alpha_D F_D\big(n(v_0/p^{i-1})\,V_{\rm can}D_r\big),          \tag{5}
$$
where $V_{\rm can}$ is the canonical $p$-isogeny on the marked CM curve. Indeed in the primitive $\sum a_m q^m/m$ the sum of the $p$ translations kills $p\nmid m$. At $m=p h$ the factor $p$ cancels the denominator $p$ and $a_{ph}=\alpha_D a_h$. The equality on the old marked point follows from the [trace identity on the ordinary component](../notes/2026-12-13-the-tame-normalized-trace-of-every-individual-deep-ordinary-heegner-logarithm-and-its-exact-linear-growth-rate.md). The same congruent lifts preserve the old level in both terms. For $i=1$ the second term is absent. This proves the claimed linear-in-depth support on actual marked CM divisors. In (2) before the compression, multiplication by $\pi^{b-1}$ turns $\pi^{i-b}/p^{i-1}$ into $\bar\pi^{1-i}$, a unit at the specified place. In the compressed formula the coefficients are $\pi^{i-1}$ and, for $i\ge2$, $-\pi^{i-1}\alpha_D/p$, both integral there, apart from any fixed old denominators.

## Comparison on both genuine rows

Let $\Omega_p$ be the unit period of the formal marking. The local reference in the integral maps is
$$
 y_b=\Omega_p U_C(T_b)\sum_i\pi^{i-b}e z_i,\qquad
 x_{C,b}=T_b y_b,\quad x_{A,b}=(U_A/U_C)(T_b)y_b.
$$
There is one compatible group-ring unit at every level, the image of
$$
       g(Z)=\frac{W_C(Z)}
         {\Omega_p U_C(\gamma^{-1}(1+Z)-1)}\in O[[Z]]^\times.
$$
By (3), $H_{C,b}=g(s-1)y_b$. By the [signed comparison on the common degree-360 chart](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md), $Q=\epsilon_p a\,U_A/U_C$ with fixed algebraic $a$ a unit at the primes retained here and sign $\epsilon_p$. Consequently $H_{B,b}=\epsilon_p a\,g(s-1)x_{A,b}$, while $T_b H_{C,b}=g(s-1)x_{C,b}$. Now the local reference generates the full lattice after unramified scalar extension. Its quotient by $T_b$ is $O/(\gamma^{p^{b-1}}-1)$, on which the target acts through $(U_A/U_C)'(0)$. This gives (1). It identifies the two orbit lattices of logarithms after the indicated base change. Whether the strict inequality in (1) occurs at infinitely many different study primes remains open.
