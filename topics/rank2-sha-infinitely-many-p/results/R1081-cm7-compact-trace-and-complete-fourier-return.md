# R1081续：Compact trace and the complete finite Fourier return

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是以下完整恒等式及其所明示的后果。** 固定曲线输入见[CM−7原曲线、角色与旧上同调](../notes/2026-11-29-cm7-real-characters-and-old-cohomology-line.md)。坏通常 Sha 到原完整双杯积消失的包含仍未证明，主目标未完成。

本文接续[固定H公式 R](R1081-cm7-fixed-miller-function-and-ordinary-euler-difference.md)，证明它确实返回原两条关系，因此不能作为新增非零论证。

Use the CM $-7$ curves, frames, $U,V,F$, $H_4=B[4]$, $H(P)=h_\beta(T_0+4P)$, $n_j=\pi^{s_0j}$ and all finite projection constants from (Q),(R). All cups are ordered. Write $t_h=C_8+h$ for $h\in H_4$. Each $t_h$ has primitive odd coordinates on both order-eight factors. The physical points $A,B_p$ denote the chosen generators at $\pi,\beta$. The finite $\eta^i$ is the actual endomorphism in (Q); it fixes the order-eight points.

## The proper integral trace and removal of the term without $\alpha$

Let $T=[\pi]_*$ on the good elliptic scheme over the framed $S$-integers ($S$ contains $2,5,7,p,q$ and the helper primes already in (Q)). For the present $\eta^i$ define $S_x(P)=\sum_a r_a\{U(\beta(xP+aA)),H(P)\}$. A trace at $O$ is evaluation on all geometric $\pi$-division points, grouped in the actual closed-point transfers. In particular $\mathcal V_s(x)=\operatorname{ev}_O T^{s+1}S_x$. Its supports are disjoint from all of these points. After applying $T$ once all $\pi$-primary parts of its support vanish. The remaining parts have orders dividing $8\mathfrak f_B$, $\beta$, or $\eta^i$, and are individually fixed by $[\pi^{s_0}]$. On a closed-point residue $[P]u$ pushforward sends it to $[\pi P]u$ with the appropriate field transfer. Once the label returns to itself, the induced map on its residue field is the identity because the point is fixed geometrically, not only setwise. Consequently $(T^{s_0}-1)TS_x$ has zero residues and lifts to the compact integral cohomology by the localization sequence.

Here are integral details for evaluating compact lifts. The fixed curve over $\mathbf Q$ has a Weierstrass model with unit discriminant after inverting $2,5,7$ and a nowhere vanishing invariant differential there. Base change gives the same differential over every framed $S$-ring. For $k>0$, the disjoint finite étale kernel divisor $[\pi^k]^*[O]$ has degree $p^k$ and sum of its points $O$, by pairing opposite points. The difference with $p^k[O]$ has trivial relative Picard class: it is degree zero and its Abel–Jacobi section is zero. It is the pullback of a line on the base. Its restriction on $O$ is a tensor power of the normal line to $O$ since $[\pi^k]\circ O=O$. This normal line is trivial by the fixed differential, so the base line is trivial as well. The equality thus holds in the integral Picard group. The projection formula for the proper pushforward and $c_1$ of those divisors gives $\operatorname{ev}_O T^k C=p^k\operatorname{ev}_O C$ for every compact class $C$. No splitting of an arithmetic Leray filtration is needed. It follows modulo $p$ that $\mathcal V_{s_0j}(x)$ has the same value for every $1\leq j<p$. Since $\ell(n_0)=0$ and $\sum_{j=1}^{p-1}\ell(n_j)=0$, its whole contribution to (R) vanishes.

All prime-to-$S$ torsion used in this argument extends as finite étale sections after the stated base change. Distinct sections in the common torsion scheme are disjoint. Normalizing a function whose divisor is supported on that torsion at a disjoint $O$, or by its leading coefficient in the fixed unit tangent when $O$ belongs to its divisor, introduces no vertical divisor: the horizontal line is principal over the generic fiber and its difference on the model is pulled back from the base, with trivialized restriction to $O$. The isogenies are étale at $O$ over this base. Transfer, projection and these normalization checks all precede restriction to the field, retaining integral Picard components. Excision back to the old coefficient group is the injectivity already checked in (Q) at the two primes over each introduced rational auxiliary.

## The one-layer Miller formula for the entire active term

Move $\alpha^{-1}$ in (R) to $H(\alpha P)$ by exactly its indicated CM reindexing. For $N\geq1$ let $\Psi_{\pi^N}$ have divisor $[\pi^N]^*[O]-p^N[O]$, with unit tangent coefficient. Comparing divisors gives
$$
 \Psi_{\pi^N}(P)=\Psi_\pi([\pi^{N-1}]P)+p\Psi_{\pi^{N-1}}(P)+\mathrm{const}.
$$
This is additive notation for units. In the triple Kummer localization with the other two functions, an additive constant gives zero by the total transferred residue identity. The term multiplied by $p$ vanishes in the original mod-$p$ coefficient. At the third divisor the $O$ coefficient outside the kernel is $-p^N$, hence zero. Thus the whole formula uses the actual fixed $\Psi_\pi([\pi^{s_0j}]P)$; it does not replace a primitive $p$-th root by a chosen division. The first and third divisor terms have positive sign, and the second divisor term has negative sign.

For every $j\geq1$ all the first-divisor points become independent of $j$ after $[\pi^{s_0j}]$: their single $\pi$ part is killed and their other components are fixed. They give zero on summing with $\ell(n_j)$. On the second divisor the points are exactly $t_h+bB_p+D$ ($h\in H_4,b\ne0,D\in B[\lambda]$), with multiplicity $m_b$. This follows from $\alpha\equiv1\bmod 8p$ and the full divisor of $H$. The $D=0$ term is independent of $j$ and drops. For a nonzero $D$, replacing the primitive generator by $\eta^iD$ is a genuine automorphism of the full auxiliary orbit. The new slope is $v=n_j/r^i$, of weight $\ell(v)=\ell(n_j)$. Its $\eta^i$ multiple kills no geometric point. Define
$$
 X_h(C)=\sum_a r_a U\big(\beta(t_h+aA+C)\big),\qquad
 Y_h(C)=\sum_b m_b\Psi_\pi(t_h+bB_p+C).
$$
With the full transfer over $L=M(C)$, the double sum of differences on the right side of (R), before its prefactor $-c_\kappa/16$, is exactly
$$
 \sum_h\sum_{v\ne0}\ell(v)\operatorname{Cor}_{L/M}
      \{X_h(C),Y_h(vC)\}. \tag{S1}
$$
No $D$ was chosen independently in the two slots. In particular no cyclic $p$-degree extension was canceled.

The $\lambda$-norm of $Y_h(C)$ is zero even before reduction. Indeed $[\alpha]_*\Psi_\pi=\Psi_\pi+\mathrm{const}$ by its whole divisor and $\alpha$ fixes $t_h+bB_p$; the constant is killed by the $b$-sum. The norm of $X_h(C)$ is $-2X_h(0)$: $[\alpha]_*U=-U+\mathrm{const}$ by the physical odd conductor and the $a$-weights kill the constant. Thus the actual first derivative of $Y_h$, taken with the convention $\mathrm{res}\,z_\lambda(Y_h)=\sum_v\ell(v)Y_h(vC)$, converts (S1) to $2\sum_h z_\lambda(Y_h)\cup X_h(0)$. Hilbert 90 supplies a descent of the derivative using the exact norm-zero input. Any class in the kernel of restriction cups trivially with $X_h(0)$ by its above norm identity and the projection formula ($2$ invertible). One may instead retain the complete formula (S1), which avoids choosing a descent.

## Exact finite Fourier check against the physical source

Let $\widetilde h_\beta$ have divisor $\sum_bm_b[bB_p]$, normalized to $1$ at $O$. Weil reciprocity on the $\pi$ divisor gives
$$
 Y_h(C)=([\pi]_*\widetilde h_\beta)(\pi(t_h+C))-p\widetilde h_\beta(t_h+C)
       =\pi_\beta^2\widetilde h_\beta(t_h+\pi C)+\mathrm{const}\pmod p .
$$
The last identity is the full reindexing of the $\beta$ labels of the divisor. Constants in this formula give zero in (S1). Put $\Theta(k)=\theta(C_8+k)$ on $H_4$ and $\widehat\Theta(\kappa')=\sum_k\Theta(k)\kappa'(k)^{-1}$. The physical identity $U(P)=\sum_S\theta(S)V(P+S)$ gives exactly
$$
 X_h(0)=\beta_\pi\sum_{\kappa'}\widehat\Theta(\kappa')\,
              \kappa'(2C_8+h)^{-1} X_{\kappa'},\qquad
 X_{\kappa'}=\sum_a r_aY_{\kappa'}(aA).
$$
Here the two order-eight marks add to $2C_8+h+k\in H_4$. For the other slot compare all divisors on the curve:
$$
 \sum_h \kappa'(h)^{-1}\widetilde h_\beta(t_h+Z)
    =\kappa'(2C_8)\sum_b m_b F_{\kappa'}(Z+bB_p)+\mathrm{const}.
$$
In fact its poles and zeros have coordinates $-C_8-h+bB_p=C_8+k+bB_p$ with $k=-2C_8-h$. The two $\kappa'(2C_8)$ factors therefore cancel exactly. Constants have zero logarithmically weighted derivative on the full $\lambda$-orbit. If two descents after a change of normalization differ by inflation, the paired first slot is a norm, so its cup with that ambiguity vanishes. Replacing $C$ by $\pi C$ in the derivative only changes the log by $\ell(\pi)$ times the norm, zero for the original $\kappa'$ unit modulo the allowed constants. For rigor one can make this last comparison inside (S1): the extra full $v$-norm is a field constant independent of $b$ for $F_{\kappa'}$, killed by $\sum_bm_b$, since $\alpha$ fixes its full support and the center $bB_p$.

For a cyclic coordinate $k=2jC_\pm$, the four entries of $\Theta$ are $(1,-1,-1,1)$. Only the two primitive characters $u'=\kappa'(2C_\pm)=\pm i$ survive, with Fourier coefficient $2(1+u')$. Thus precisely four products from the two coordinates survive and $\widehat\Theta(\kappa')=4(1+u')(1+v')$. The original finite projection has $c_{\kappa'}=(1-u')(1-v')/4$ and $\widehat\Theta(\kappa')c_{\kappa'}=4$. Consequently (S1) gives the original full four-character Fourier combination of the $\lambda$ derivative of $W(F_{\kappa'})$ with $X_{\kappa'}$, with scalar $2\pi_\beta^2\beta_\pi$ before the original $-c_\kappa/16$. Its $\theta$ projection has the original two components $z_\lambda(W)\cup x$ and $z_\lambda(W_\delta)\cup X_\delta$ from the physical calculation; the one-sided $\delta_\pm$ base values vanish by parity. The four coefficients reproduce the factor $16$ on the trivial base component. Although the unshifted function in (R) is $U$, the surviving $\lambda$ residue contains the actual translates $U(t_h+\cdot)$ on all sixteen odd-odd order-eight centers. They reduce to the lower four-level source. The native $I^3$ divisibility of unshifted $U$ cannot be applied to them as a single original class. The compact and residue simplification supplies no independent contradiction to the usual bad hypothesis.
