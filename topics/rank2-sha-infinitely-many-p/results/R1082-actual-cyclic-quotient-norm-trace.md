# R1082：指定Gaussian伴随在真实循环商及norm微分框上的无权全迹

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

完整伴随读数现在写成同一原标记函数在全部p+1个真实conductor-p商上的迹。每个微分框由实际有限平坦isogeny的determinant norm固定，故ρ_H角色因子被精确支付；保留同构但不同marked的全部商。待求同一trace常数项c0的估值上界。

Keep the notation of the [complete first supersingular companion calculation](R1082-full-companion-cw-integral-bound.md) for $E:y^2=x^3-137^2x$ over $K=\mathbf Q(i)$. At an inert good prime let $\Phi=K_p$, $q=p^2$, $\pi=-p$, and let $s$ be the strict Honda coordinate with $[\pi]s=-ps+s^q$ and invariant differential $\omega(O)=ds(O)$. Fix the specified $P_1=\Omega/p\bmod\Lambda_\omega$, set $s_1=s(P_1)$, and write $[u]$ for a Teichmüller lift of $u\in\mathbf F_q^\times$. The original unit $U_-$ has divisor $\sum_t\bar\epsilon(t)[-T_t]$ and $F=d\log U_-/\omega$. Its normalized complete reader is
$$
 \frac{C_p}{s_1^{p-1}}=
 \frac1{(q-1)s_1^{p-1}}\sum_{u\in\mathbf F_q^\times}[u]^{1-p}F([u]P_1).
$$

For each of the $p+1$ lines $H=\{[r][u]P_1:r\in\mathbf F_p\}$, let $\phi_H:E\to E_H=E/H$ be the physical isogeny. Use
$$
  \rho_H=[u]^{p-1}s_1^{p-1},\qquad \rho_H^{p+1}=p.
$$
This is independent of the representative of the line. Locally $\Phi(E[p])=\Phi(s_1)$ is the totally ramified LT extension of degree $q-1$, with the simply transitive tame action on nonzero $P_1$. The stabilizer of the line is $\mathbf F_p^\times$, and all Teichmüller coefficients belong to $\Phi$. The field of definition of one line is therefore $B=\Phi(\rho_H)$ of degree $p+1$. Its ring of integers is $\mathcal O_B=\mathcal O_\Phi[\rho_H]$, by the Eisenstein polynomial $X^{p+1}-p$. The $p+1$ embeddings send $\rho_H$ to all the displayed $\rho_{H'}$. This is a local field statement; it does not identify a global ring class field with the splitting field of $X^{p+1}-p$.

Over $\mathcal O_B$, take the schematic closure of $H$ in the finite flat $E[p]$. Saturation over this DVR gives the flat closed subgroup of rank $p$, and the elliptic quotient has good reduction. Its special fiber map is purely inseparable of degree $p$, since a supersingular elliptic curve has no nontrivial étale subgroup of order $p$. In characteristic zero $\operatorname {End}(E_H)=\mathbf Z+p\mathbf Z[i]$: a Gaussian integer preserves the superlattice of the line exactly when its reduction modulo $p$ preserves the corresponding $\mathbf F_p$ line in $\mathbf F_q$, or equivalently lies in $\mathbf F_p$. Any endomorphism of the quotient is integral and belongs to $K$, hence is a Gaussian integer. All kernels must be counted, including isomorphic unmarked quotients.

Use the norm of the source's single coordinate under the finite flat map of completed local rings to define $y_H=\operatorname {Norm}_{\phi_H}(s)$ on the quotient formal group. In the splitting extension its pullback is
$$
  y_H(\phi_H(P))=\prod_{T\in H}s(P+T).
$$
It vanishes at the origin. After reducing, its pullback is $s^p$, whereas a quotient uniformizer pulls back with order $p$. Thus $\bar y_H$ has order one on the quotient and $y_H$ is an integral relative parameter. Define the invariant differential $\omega_H$ by its cotangent value $dy_H(O)$. The scalar $a_H$ in $\phi_H^*\omega_H=a_H\omega$ is completely determined by differentiation at $O$. Only the factor indexed by $T=O$ vanishes there. In the Honda coordinate $s([r][u]P_1)=[r][u]s_1$, so
$$
 a_H=\prod_{0\ne T\in H}s(T)
     =\left(\prod_{r\in\mathbf F_p^\times}[r]\right)[u]^{p-1}s_1^{p-1}
     =-\rho_H.                                                   \tag{1}
$$
In particular its valuation is $1/(p+1)$. Equation (1) is exact in $\mathcal O_B$.

Let $U_H=\operatorname {Norm}_{\phi_H}U_-$ in the same multiplicative tensor, and put $F_H=d\log U_H/\omega_H$. All tame marks remain, with divisor $\sum_t\bar\epsilon(t)[-\phi_H(T_t)]$. They are distinct and disjoint from the origin because $p$ is prime to their order. One may normalize $U_H$ at $O$ without changing $F_H$. Norm compatibility of the logarithmic derivative gives
$$
  a_H F_H(\phi_H(P))=\sum_{T\in H} F(P+T).                      \tag{2}
$$
The source is even and satisfies $F([i]P)=-F(P)$, by its actual $\bar\epsilon$ character and the invariant differential. It follows that $F(O)=0$. The nonzero torsion points are partitioned by the lines; on one line the character is constantly $[u]^{1-p}$. Equations (1) and (2) therefore prove
$$
 \boxed{\displaystyle\quad
   \frac{C_p}{s_1^{p-1}}=
     -\frac1{q-1}\sum_H F_H(O)
     =-\frac1{q-1}\operatorname {Tr}_{B/\Phi} F_{H_0}(O).
 \quad}                                                         \tag{3}
$$
All frames and marked units are conjugate over the same local extension. In particular $F_H(O)\in\mathcal O_B$ for sufficiently large $p$, by the original integrality or the series below. If $F_{H_0}(O)=\sum_{j=0}^p c_j\rho_{H_0}^j$ in the integral power basis then the right side of (3) is $-c_0/(p-1)$ exactly.

To check all terms, put $F(s)=\sum_{n\ge0}A_n s^n$. Summing over the genuine $\mathbf F_p^\times$ subset in (2) and using (1) yields
$$
 F_H(O)=-(p-1)\sum_{m\ge1} A_{m(p-1)}\rho_H^{m-1}.
$$
The even $m$ terms are zero by the order-four CM character. The subsequent trace selects $m=1+j(p+1)$ with all $j\ge0$, recovering every term $p^jA_{p-1+j(q-1)}$ of the original full reader. The integral constant-coefficient bound under the original bad hypothesis is $c_0\in p^4\mathcal O_\Phi$. Formula (3) makes this a concrete upper-bound question for a single marked weight-one Eisenstein trace on the quasi-canonical Gaussian quotients. An ordinary unweighted Hecke trace evaluated in a different choice of quotient differentials must retain the ratios of those differentials before comparison.