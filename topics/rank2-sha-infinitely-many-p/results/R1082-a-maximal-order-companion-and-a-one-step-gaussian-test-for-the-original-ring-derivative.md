# A maximal-order companion to the original ring derivative and its one-step Gaussian test

**已证明。** 固定 \(K=\mathbf Q(\sqrt{-959})\)。在完整 \(\ell\) 环类目标旁取最大阶的完整参考迹，原一阶矩只损失固定点 \(Y'_0\) 的对数估价。原 Shimizu 数据在 \(\ell\) 处只移动一个格。对于每个非平凡 \(p\)-幂环类角，两个 theta 表示在 \(\ell\) 处相同。共同中点上的三线性测试有规范化局部因子 \(1/\ell\)。将一份原环类质量放回后，双边局部因子的比是 \(\ell^2\)，为研究素数处的单位。原完整全域一阶系数的非零仍待证明。

## A fixed companion at maximal conductor

Use the hypotheses and Artin sign of the [regular ring-prime theorem](R1082-a-regular-inert-ring-prime-with-prescribed-study-prime-frobenius.md). In particular \(p>137\) is sufficiently large, \(p\equiv7\bmod8\), \((137/p)=(-7/p)=1\), \(p\nmid h_K\), \(m=p^a\parallel\ell+1\); \(\ell\) is inert in \(K\), split in \(I=\mathbf Q(i)\) and \(\mathbf Q(\sqrt{-7})\). Use \(G=\mathrm{Pic}(\mathcal O_\ell)\), \(d:G\twoheadrightarrow\mathbf Z/m\) with \(d(\mathfrak p)=1\), and the complete genus \(\gamma=\chi_{137}\circ N_K\). Let \(f\) be the weight-two form of \(E_1:y^2=x^3-x\), \(\phi\) its actual level-32 parametrization, \(\mathcal L=\log_{\omega_f}/p\), and \(c\) the fixed torsion-clearing factor, a \(p\)-unit. Retain both original orientations at 32. Write
\[
   P_\gamma(Z)=\sum_{j\bmod m}
   \mathcal L\left(c\sum_{d(\mathfrak a)=j}\gamma(\mathfrak a)
   (\phi(P_{\mathfrak a}^+)-\phi(P_{\mathfrak a}^-))\right) Z^j,\qquad
   W_\gamma=P_\gamma'(1)\pmod m .
\]
Its augmentation is zero. At maximal order the two complete unweighted 32-orientations give the fixed signed non-torsion point \(Y'_0\) in the \(E_{959}\) line with the same \(c\). Set \(s_p=v_p(\mathcal L(Y'_0))\).

For \(N\ge a\), take \(\kappa=(p^2-1)p^{N-1}\), \(w=\kappa/2\), \(f_\kappa=\theta_I(\psi^{\kappa-1})\) and the unramified algebraic character \(\Lambda_w\) of the [linear mixed-period theorem](R1082-a-linear-first-ring-class-moment-from-one-mixed-gaussian-period.md). In its convention the summand at a positive flag of conductor \(r\), \(r=\ell\) or \(1\), is
\[
   H_r(\mathfrak a)=N(\mathfrak a)^{-w}\Lambda_w(\mathfrak a)^{-1}
       f_\kappa(P^+_{\mathfrak a,r},\omega_{\mathfrak a,r}) .
\]
Here the ideals avoid the level, study prime and conductor and the Hodge differential is transported from the base point of its packet. Define
\[
   A_\ell(Z)=\sum_{\mathfrak a\in G}\gamma(\mathfrak a) H_\ell(\mathfrak a)
          Z^{d(\mathfrak a)},\qquad
   A_{\max}=\sum_{\mathfrak a\in\mathrm{Pic}(\mathcal O_K)}H_1(\mathfrak a).
\]
Keep separate the units \(b_\ell,b_{\max}\) comparing the two physical base differentials with their Igusa frames. Then
\[
 [X]\, A_\ell(1+X)A_{\max}
  ={(p+1)^2\,\mathcal L(Y'_0)\,W_\gamma\over
            4c^2(b_\ell b_{\max})^\kappa}
       \quad\text{in }A/p^a,\qquad X^2=mX=0,                         \tag{1}
\]
where \(A\) is the unramified coefficient valuation ring used for the CM evaluation.

Indeed the target identity, before Fourier evaluation, is
\(c b_\ell^\kappa(1+Z^{b_2})A_\ell(Z)\equiv(p+Z^{-2})P_\gamma(Z)\pmod {p^N}\).
Here \(b_2\) is the fixed 32-flag translation in the chosen Artin coordinates. For the reference apply the same pointwise Igusa congruence at each maximal-order ideal. The two actual orientations are interchanged, up to translation by the fifth power of the ideal over 2, by \(W_{32}\) which acts as minus one on the weight-two quotient up to cuspidal torsion. Both ideal translation and \(F^2\) permute all maximal-order labels. The primitive at the canonical lifts is \((p+F^2)\mathcal L\phi\). It follows that
\(2 c b_{\max}^{\kappa} A_{\max}\equiv(p+1)\mathcal L(Y'_0)\pmod {p^N}\).
Combining at \(Z=1+X\) proves (1), using \(P_\gamma(1)=0\). This reference samples the maximal-order flags themselves. For \(N>s_p\) its valuation is \(s_p\); for \(a>s_p\) formula (1) recovers \(W_\gamma\) modulo \(p^{a-s_p}\). Positive and negative flags and the full prime-to-\(p\) kernels have been included. [Kriz–Li, Theorem 3.8 and §3.6](https://doi.org/10.1017/fms.2019.9)

## The linear mixed period and its full class masses

Let \(\nu\) be the fixed class character of order four with \(\nu^2=\gamma\) from the linear mixed-period theorem. Use unitary avatars on the analytic side. For \(z^m=1\) write \(\eta_z=z^d\), \(\chi_2=\nu\eta_z^{1/2}\), \(\chi_1=\Lambda_w\chi_2\); the half-power uses the inverse of two on the cyclic \(p\)-group. The two toric characters are \(\mu_1=\chi_1\chi_2=\gamma\Lambda_w\eta_z\) and \(\mu_2=\chi_1\chi_2^c=\Lambda_w\). Both inducing characters differ from their \(K/\mathbf Q\) conjugates, including at \(z=1\) globally. Their rational central restrictions meet the self-dual condition for \(\pi=\pi(f_\kappa)\).

Apply Cai–Fan–Jiang, Theorem 3.2, to the *split* algebra \(B=\operatorname{End}_{\mathbf Q}(K)\) and to the exact Shimizu preimage of \(\Phi_\ell^+\otimes\widetilde\Phi_{\max}^+\). The first factor is translated to the conductor-\(\ell\) neighbor; the second is spherical at \(\ell\). Both carry the original tame levels, orientations and holomorphic or dual angular line. The preceding mixed-period theorem gives the toric Hom on the split algebra; at \(\ell\) the unramified reference now has the spherical test. The identity equates the linear triple functional on the associated Schwartz lift with \(P^W_{\pi,\mu_1}(\Phi_\ell^+)P^W_{\pi^\vee,\mu_2^{-1}}(\widetilde\Phi_{\max}^+)\), also when a period value vanishes. Use the measures in that identity. If \(V\) is the full torus mass in the common convention, the individual class masses are \(V/[h_K(\ell+1)]\) and \(V/h_K\). The class number formula here uses \(\mathcal O_K^\times=\{\pm1\}\) and inert \(\ell\). Converting both integrals to the original algebraic values divides by these two masses and the base CM differential comparison scalars, with the fixed dual \(W_{32}\) character and frame factor. Conjugating the dual interchanges the two actual orientations and the inverse ideal indexing. The reference has no variable ring character and hence no \(z\)-phase in this step. The resulting value is exactly \(A_\ell(z)A_{\max}\). Character inversion here takes place in characteristic zero after this normalization; the integral first coefficient comes from (1). There is a single factor \(\ell+1\) in the two full class masses. The global Shimizu scale \(\zeta(2)/(2L(1,\pi,\mathrm{Ad}))\) in the convention of the preceding mixed-period theorem remains part of this exact preimage. It is not asserted to be a \(p\)-unit; normalization to the original CM values retains it before any valued comparison. [Cai–Fan–Jiang, §3, Theorem 3.2](https://arxiv.org/pdf/2310.02801)

## The one-sided Schwartz translate

Write \(q=\ell\), \(O=\mathcal O_{K,q}\), \(k=\mathbf F_q\), \(k_2=O/qO\). Start with the spherical Schwartz function \(\mathbf 1_{M_2(\mathbf Z_q)}(x)\mathbf 1_{\mathbf Z_q^\times}(u)\) in the similitude model \(B_q\times\mathbf Q_q^\times\), in the unramified Shimizu normalization. Choose \(hO=\Lambda_0\) an index-\(q\) neighbor with positive determinant \(q\) in a chosen basis. The torus translates have lattices \(\Lambda_t=\{v\in O:v\bmod q\in t\}\), \(t\in\mathbf P(k_2)\), where the projective lines are over \(k\). The action on the first output alone, by \(x\mapsto h^{-1}x,\ u\mapsto(\det h)u\) in the test function, gives the indicators \(xO\subset\Lambda_0,\ u\in q^{-1}\mathbf Z_q^\times\). This simultaneously preserves \(u\det x\) and the weighted measure \(|u|^2dx\,d^\times u\). The right torus's maximal-unit average acts on the input lattice \(O\) and fixes the whole indicator. The full, unnormalized moving sum is therefore
\[
 \mathbf1_{q^{-1}\mathbf Z_q^\times}(u)
   \sum_{t}Z^{d(t)}\mathbf1_{xO\subset\Lambda_t}.                 \tag{2}
\]
The unramified parts of the characters are trivial on units. Take \(t_0=k\cdot1\) and the induced reciprocity coordinate \(d_q:k_2^1\to\mathbf Z/m\) on \(v/v^q\); a simultaneous reversal changes the sign convention for the target moment. [Cai–Fan–Jiang, Lemmas 2.1–2.3 and the similitude action in Proposition 2.7](https://arxiv.org/pdf/2310.02801)

Only integral endomorphisms \(x\) occur. There are no contributions at reduction of rank two. Rank zero contributes all \(q+1\) lines, of total first moment \(((q+1)/m)m(m-1)/2=0\bmod m\). At rank one the unique line is \(\mathrm{im}(\bar x)\). Writing \(\bar x(v)=A_0v+B_0v^q\), we have \(N A_0=N B_0\ne0\), so each nonzero output \(y\) satisfies \(y/y^q=A_0/B_0^q\). The first moment is precisely \(d_q(A_0/B_0^q)\). In particular the stratum \(v_q(\det x)=1\) has elementary divisors \(1,q\) and \(xO=\Lambda_{\mathrm{im}\bar x}\). It is a complete single Hecke step with its oriented output. Ranks alone do not discard higher determinant strata or the Weil integrations in the global triple functional.

## The normalized paired local constants

This calculation applies at every nontrivial \(z\). The two local theta representations coincide: the extra factor \(\Lambda_w\) is unramified at \(q\) and has value 1 on the rational uniformizer in unitary normalization. The local class character \(\nu\) is also trivial on this uniformizer. Write \(\tau\) for their common depth-zero supercuspidal representation. The residue-field inducing character \(\eta_z^{1/2}\) has odd order greater than one and is conjugate to its inverse, giving a regular character of \(k_2^\times/k^\times\). Thus \(\tau^\vee\simeq\tau\), and its central character is the unramified quadratic character of \(K_q/\mathbf Q_q\). Its compact type \(\rho\) on \(\mathrm{GL}_2(k)\) has dimension \(q-1\). In the compact induction from \(\mathbf Q_q^\times \mathrm{GL}_2(\mathbf Z_q)\), take the newvectors at their common segment midpoint, so their finite-type vectors are the conjugate pair on the split-diagonal invariant line. Indeed the group which fixes the conductor-two newvector becomes the inverse image of the diagonal group on translating to the midpoint (with the unramified central character trivial on units); the finite cuspidal Kirillov model on \(k^\times\) has a single such line. Take for \(f_\kappa\) the sphere at this midpoint. Each vector in the matrix-coefficient integral is divided by its norm. Outside the inducing compact subgroup the resulting type coefficient is zero, and on it the spherical coefficient is identically one. With projective compact group of volume 1, Schur orthogonality gives the integral \(1/(q-1)\).

Let \(\alpha,\alpha^{-1}\) denote the unitary Satake parameters of \(f_\kappa\) and set \(D=q+q^{-1}-\alpha^2-\alpha^{-2}>0\). Its adjoint value at 1 is \(q^2/((q-1)D)\). For \(\tau\), the inertia-invariant part in the adjoint parameter is the unramified quadratic line, so \(L_q(1,\mathrm{Ad}\tau)=q/(q+1)\). The invariant part in \(\tau\otimes\tau^\vee\) is the sum of the trivial and unramified quadratic lines. The triple value at \(1/2\) is consequently \(q/D\). The normalized local Ichino factor, in the convention giving 1 on unramified spherical triples, is
\[
 \beta_{\rm I}=\frac1{q-1}
  \frac{\zeta_q(2)^{-2} L_q(1,\mathrm{Ad}f_\kappa)L_q(1,\mathrm{Ad}\tau)^2}
       {L_q(1/2,\pi\otimes\tau\otimes\tau)}=
 \frac1{q-1}\frac{(q-1)/D}{q/D}=\frac1q .                         \tag{3}
\]
Here \(\tau\otimes\tau^\vee\) and the local tensor in the formula are isomorphic; the selected paired type vectors are conjugate. [Cai–Fan–Jiang, §5](https://arxiv.org/pdf/2310.02801)

For clarity, write \(c_i\) for the spherical matrix coefficient at distance \(i\) in the tree. If \(a=q^{1/2}(\alpha+\alpha^{-1})\), then \(c_0=1,\ c_1=a/(q+1)\), and \(q c_2=a c_1-1\). The torus permutes the \(q+1\) neighbors transitively. A nontrivial angle on their orbit has raw probability average \((1-c_2)/(q+1)=D/(q+1)^2\). The normalizing factor \(L_q(1,\chi_K)L_q(1,\mathrm{Ad}f_\kappa)/\zeta_q(2)\) is \(q/D\); the ramified toric central local factor is 1. Thus \(\beta_{\rm tar}=q/(q+1)^2\). The maximal reference has the unramified spherical toric factor \(\beta_{\max}=1\). Restoring the **single** moving class index in the paired formula gives
\[
 (q+1)^2\,\frac{\beta_{\rm tar}\,\beta_{\max}}{\beta_{\rm I}}=q^2 . \tag{4}
\]
This number is a \(p\)-unit for all allowed depths. The adelic formulas use their respective canonical measures throughout; the computation (3)–(4) uses the standard local normalizations by spherical values. At \(z=1\) the two theta representations are locally unramified. The group-ring assertion (1) and the one-sided test (2) already include that specialization.

There is a further distinction for the Petersson normalization in a paired calculation. For genuine Fourier-normalized automorphic vectors with their factorized Whittaker functions, Cai–Shu–Tian, Proposition 2.1, equation (2-2), express the Petersson pairing divided by the global adjoint value as the product of normalized Whittaker pairings times their fixed measure constant. In an undivided triple Petersson integral this removes the global adjoint denominators of the two moving theta forms in Ichino's squared formula. At \(q\) their conductor-two Whittaker newvectors have \(W(\operatorname{diag}(y,1))=\mathbf1_{\mathbf Z_q^\times}(y)\) in the unramified additive normalization \(W(1)=1\). Thus their local Whittaker integrals have value 1 for unit-volume units, and \(\zeta_q(2)/(\zeta_q(1)L_q(1,\mathrm{Ad}\tau))=1\). Simultaneous unitary translations preserve the pairings. This observation still retains all archimedean and exceptional finite pairings, Whittaker comparison scalars, and the CM period frames. Dividing a Petersson integral by the target's Petersson norm to form an eigenprojection changes that normalization. [Cai–Shu–Tian, §2A, pp. 2544–45](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)

Identity (1) concerns the signed original algebraic value at every class. Formula (4) controls the paired local costs for the indicated test, independently of the order of the nontrivial character. It assigns neither a branchwise linear phase to the Schur calculation nor a lower bound on the original global first moment. Proving that (1) is nonzero for infinitely many study primes remains the arithmetic step.
