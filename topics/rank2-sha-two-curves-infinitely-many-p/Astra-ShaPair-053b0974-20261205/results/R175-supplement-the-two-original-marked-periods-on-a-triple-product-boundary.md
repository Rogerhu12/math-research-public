# The two original marked periods on the boundary of a CM triple product

Let $\theta=\psi_1/N^{1/2}$, $\eta=\eta_{\delta}$ and $\delta=11-4i$. Take ideal generators so that $\theta((z))^m=(z/|z|)^m$ for $4\mid m$. Thus $\theta^c=\theta^{-1}$. Write $a=\chi_{137}\circ N$, $b=(\chi_{-3}\chi_{73})\circ N$. The character $\eta$ is quadratic and $\eta^c/\eta=a$. Use the finite-order character $\zeta$ which on prime-to-$2\cdot3\cdot73$ generators $z$ is
$$
 u_2(z)^2\chi_4(z\bmod 3)(z\bmod(3-8i)\mid73).
$$
Here $u_2(z)\in\mu_4$ is its unit reduction modulo $(1+i)^3$ and $\chi_4$ has order four on $\mathbf F_9^\times$. This product is trivial on the global units, and $\zeta^c/\zeta=b$.

**The marked tensor.** Use $8\mid m$ in the classical comparison, and put $k=m+1$. In unitary normalization the holomorphic forms $H_{-,m}$ and $H_{+,m}$ generate respectively
$$
 \pi_m={\rm AI}_{K/\mathbf Q}(\eta\theta^{-m}),\qquad
 \pi_m^\vee={\rm AI}_{K/\mathbf Q}(\eta\theta^m).
$$
The full real group admits the holomorphic vector in each of these two representations. Let $P_\mu(v)=\int_{[T]}v(t)\mu(t)\,dt$, where $T=K^\times/\mathbf Q^\times$ denotes the adelic torus and the adelic quotient has probability Haar measure in the original marked calculations. The two original selections in the convention $\int v\,\xi^{-1}$ have $\xi=\theta^k\eta^c$ and $\xi_*=\theta^k\eta^c b$. Take
$$
 \mu_1=\xi^{-1},\qquad \mu_2=\xi_* .
$$
The global sources are the first surviving leg of R165 and the second surviving leg of R175; the sign introduced in forming their difference is absent. In either case conjugate the marked embedding into the same standard embedding of $K$ in $M_2(\mathbf Q)$. If $\iota_j(t)=s_j\iota(t)s_j^{-1}$ with $s_j\in{\rm GL}_2(\mathbf Q)$, left automorphy changes the marking $g_j$ to $s_j^{-1}g_j$; no angle, character or Haar weight changes. Include the two actual archimedean and algebraic evaluation factors in the corresponding vectors $v_m,w_m$. Equivalently, divide each unitary marked evaluation by its factor $(\Im\tau_j)^{k/2}$ and convert its normalized holomorphic value to the algebraic differential $\phi_j^*\omega_j=dz$, as in R165. Retain $K_{137}\mathcal S\mathcal B_{137,m}$ and the full $K_*B_*(m)$, in particular the last-index translations, the term $73^mV_{73^2}$, and the normalization $1/(4\cdot72)$ from the two compact stars. The conductor-four projection in the first leg selects the base genus character, while the $3,73$ projections in the second select $b$. For $8\mid m$, the dyadic unramified inducing characters and the unitary weights at $1+i$ in the R165 local table specialize as at weight one. The factor $(1+i)^m$ is then $2^{m/2}$; on adelization its real size is canceled by the weight-dependent normalization of $V_2$. The same cancellation holds for $2^m V_4$. The torus conditions at 137 are $\eta^c$ in both tests. Thus R165 and the R175 toric supplement convert the full periods with these tests to the corresponding single normalized evaluations. With $b_0=(2\sqrt 2 i)^{-1}$ and the original fixed $d_0\ne0$, this yields
$$
 P_{\mu_1}(v_m)P_{\mu_2^{-1}}(w_m)
    = b_0^{-2}d_0(4\delta)^m P_{137}^{(m)}(0)P_{219}^{(m)}(0).                 \tag{1}
$$

**The classical global comparison.** In the theorem of Cai, Fan and Jiang take
$$
 \chi_1=\eta^c/\zeta^c,\qquad \chi_{2,m}=\theta^{-k}\zeta^c .
$$
Their products $\chi_1\chi_{2,m},\chi_1\chi_{2,m}^c$ are exactly $\mu_1,\mu_2$; the latter identity uses $\zeta/\zeta^c=b$. Neither character is invariant under conjugation. For the finite-order character the ratio is $ab\ne1$, while for the second the infinity type is nontrivial. Their central restrictions give the required inverse central character to that of $\pi_m$. Use the split quaternion algebra with this torus embedding. The global seesaw is the identity obtained by integrating one theta kernel in the two possible orders (Cai–Fan–Jiang, §3, Theorem 3.2). The local toric functionals at the two marked lines select this split model whenever their product is nonzero. The unconditioned theta-kernel identity on the split model continues to hold if one global integral is zero: it follows directly by restricting the same theta kernel and interchanging the torus and cusp integrals in the computation of that theorem. Proposition 2.8 states that the global Shimizu images span $\pi_m\boxtimes\pi_m^\vee$. Choose a finite preimage of the specified $v_m\otimes w_m$, i.e. $\sum_j\theta_{\pi_m}(\varphi_j,\Phi_j)=v_m\otimes w_m$. Then the product on the left of (1) equals the globally normalized finite sum of Ichino integrals
$$
 \sum_j P^{\rm I}\bigl(\varphi_j\otimes\theta_{\chi_1\boxtimes\chi_{2,m}}(\Phi_j)\bigr). \tag{2}
$$
If $dt_{\rm CFJ}$ is the Haar choice of that paper, replace each of $v_m,w_m$ in the Shimizu image by $\operatorname{vol}_{dt_{\rm CFJ}}([T])^{-1}$ times its marked vector to use (2) with their measures. This fixes both volume factors. The sum is independent of the preimage because the seesaw annihilates the kernel. It has triple weights $(m+1,1,m+2)$. The central factors in the two toric slots at these weights are the fixed references $\theta^{-1},(\theta ab)^{-1}$, and the varying original characters $(\theta a)^{-(2m+1)},(\theta b)^{-(2m+1)}$, up to conjugating ideals. This uses the actual nonzero branches $H_-$ and $H_+$, not the opposite branches which contain a fixed zero factor.

For example the two eighth derivatives in (1) are $27780426240$ and $45328066560$. Indeed $X=z^4-2z^8/5+O(z^{12})$, $U=1+z^4/12+O(z^8)$, $t=1-z^4/2+O(z^8)$; insert $A_{137}=1360X+674016X^2+\cdots$ and $A_{219}=-960X+1140864X^2+\cdots$ in $U^{137}A_{137}$ and $U^{219}t A_{219}$. This confirms that (2) is a nonzero global trilinear scalar at one fixed classical boundary weight.

**Ordinary marked product.** At a good split study prime use the actual Igusa structure transported by the two CM quotient isogenies, with $\omega_{\rm can}=\Omega_p^{-1}\omega_j$. The ordinary refinement $V_p$ is taken along the canonical connected subgroup; the split CM torus preserves this horizontal subgroup. The finite tame projections retain their characters on these refinements. On $m$ in $8(p-1)\mathbf Z_{\ge0}$ the classical normalized ordinary CM weights occur on the trivial Teichmüller component. R165 and R175 give the bounded analytic interpolation of their actual marked product, including its entire scalar,
$$
 \mathcal I^{\rm mark}_p(T)
   = b_0^{-2}\Omega_p^2d_0(1+T)^{\ell_p(4\delta)}M_{137}(T)M_{219}(T).
                                                                            \tag{3}
$$
On the irregular ray $\chi_{137}(p)=1$ both $M$'s have zero constant. Thus $[T^2]\mathcal I_p^{\rm mark}=b_0^{-2}\Omega_p^2d_0M_{137}'(0)M_{219}'(0)$. The weight-eight computation is a classical calibration and in general lies outside this $p$-adic weight component. The span in Proposition 2.8 does not furnish one chosen analytic family of Shimizu preimages.

The spherical archimedean matrix-coefficient integral on the boundary has an elementary check. Take unit vectors of weights $k,1,-(k+1)$ in the two lowest and one highest lines. For Cartan $a_t=\operatorname{diag}(e^{t/2},e^{-t/2})$, the product of their normalized matrix coefficients is $\cosh(t/2)^{-2(k+1)}$; the two compact angular factors cancel. Equivalently the unit tensor of the two lowest vectors spans the lowest line of the $k+1$ summand with coefficient one. Haar measure with radial part $\sinh(t)dt$ gives $2/k$ by direct integration, and passing to positive determinant or a different fixed Haar measure only changes a fixed scalar. This component stays nonzero at $m=0$. The dominant CM form has adjoint $\chi_{-4}\oplus{\rm AI}(\theta^{-2(m+1)}b)$. Its unitary Hecke $L(1,\theta^{-2}b)$ at $m=0$ is nonzero by the nonvanishing theorem on the line one; $\theta^{-2}b$ and its square have nonzero infinity types. This adjoint concerns the dominant weight-two specialization. The comparison to a specifically normalized ordinary Petersson projector with one fixed set of local companion vectors would also have to account for its adjoint period and for the local ordinary Euler factors. No order-two nonvanishing assertion follows from (1)–(3).

Sources: [Cai, Fan and Jiang, *Ichino periods for CM forms*, §2.2, Proposition 2.8 and Theorem 3.2](https://arxiv.org/pdf/2310.02801); [published paper](https://doi.org/10.1016/j.jnt.2024.07.011); [R165 ordinary pure branches](R165-second-supplement-the-two-ordinary-cm-families-and-the-original-marked-tangent.md); [R175 common primitive form](R175-both-original-mellin-derivatives-on-one-primitive-cm-tangent.md); [R175 exact toric sectors](R175-supplement-the-two-exact-toric-sectors-on-the-common-primitive-form.md).
