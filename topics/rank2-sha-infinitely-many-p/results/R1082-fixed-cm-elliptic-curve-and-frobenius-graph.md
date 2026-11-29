# One fixed CM elliptic curve for the two good-prime slots

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是本文完整比较与恒等式，主目标未完成。** 原完整好 r 读数已写成同一固定 CM−43 曲线 B 上的真实 Frobenius 图；整 Hom 饱和、两轴刚化、非可分度 r 和全部真实退化保留。单条图存在不推出完整和非零。

原源及通常 Selmer 条件桥见[R1080 首导数](R1080-first-ring-class-derivative-usual-selmer.md)。

Retain the hypotheses, the normalization of the first derivative, the two integral single-ray heads, and the common full $p$-mark in the good-prime Poincaré-divisor note. This refinement is for the old $K=\mathbf Q(\sqrt{-43})$ setting. Fix an elliptic curve $B/\mathbf Q$ with full complex multiplication by $\mathcal O_K$ (for example Cremona $1849\mathrm a1$), with canonical principal polarization. Let $\lambda,\lambda^c$ be its two weight-two CM Hecke characters over $K$, with infinity types $(1,0),(0,1)$ in the ideal convention. The comparison can be made with arbitrary rational models of this fixed $B$ once one keeps their finite twisting characters. For simplicity exclude primes of bad reduction of the fixed data. All degree-one inputs below use their actual compactly supported, cusp-normalized arithmetic classes.

## The maps from the full marked Jacobian

Write $R=\mathcal O[C]$ with $\mathcal O$ unramified containing the two $p$-adic embeddings of $\mathcal O_K$. The two physical inducing lines that correspond to the original equal-embedding component have characters
$$
  \xi_-\rho,\qquad \xi_+^c(\rho^c)^{-1}.
 \tag{A}
$$
Here the second expression writes the conjugated inducing character in the third weight-two leg; switching both conventions together gives the conjugates of (A). In particular the two archimedean types in (A) agree. Each equals the type of $\lambda^c$, up to the simultaneous dual and Tate convention used for cohomology. The finite factors $\rho,(\rho^c)^{-1}$ are the two actual ordered rays, and $\xi_+^c=(\chi_p\circ N)\xi_-$. Let $F/K$ contain the fields cut out by the two finite character quotients $\xi_-/\lambda^c$ and $\xi_+^c/\lambda^c$, their conjugates and the two full finite ordered rays. Enlarge by the finite marked determinant and tame cusp fields as needed. A field Galois over $\mathbf Q$ can be used.

For clarity the choice of integral line at the true single-ray head precedes restriction to $G_F$. In its characteristic-zero $R$-module the restriction to $G_K$ has two entries given by the actual characters and permuted by complex conjugation. Choose $g\in G_K$ on which their augmented residual characters are different; such an element exists since their quotient is $\chi_p\circ N$ modulo $p$. If the two eigenvalues are $d_1,d_2\in R^\times$ then $d_1-d_2$ is a unit of this local ring. Thus $(g-d_2)/(d_1-d_2)$ is an integral idempotent, by the characteristic-zero diagonal description and torsion-freeness. It projects to the specified first line, and its complement projects to the second. The two summands of the $R$-free rank-two head are projective of rank one, hence free. Their reduction is the actual decomposition of the original head from (3) in the good-prime note. Every single residual dual ray label therefore has an integral lift in its indicated summand. Choose the remaining lifts by genuine diamond translation of the lift of the zero label. Upon restricting to $G_F$, the single labels transform by precisely the same character as one of the two cohomological lines of $B$; the common Tate and dual convention is applied on both sides. The finite-type evaluation vectors on the full $p$-mark give scalar cohomology on the whole marked modular curve. If its Weil marking is not already fixed, include its determinant field. The representation of $G_{\mathbf Q}$ on these evaluated copies is the same one from the true Hecke quotient, with the indicated determinant twists. All the relevant rational isotypic summands are realized in actual Jacobians as explained in the preceding note.

Let $X$ be a marked component with its cusp as base point and let $J=\operatorname{Jac}(X)$. One can equivalently use the product of the Jacobians of all marked components before base extension. Fix a primitive $\eta\in H^1(B_{\bar F},\mathcal O)$ in the identified $\mathcal O_K$-line. Since $p$ is unramified in $K$, the two CM idempotents are integral after extending scalars to $\mathcal O$. If $b$ is any integral scalar label above, use the linear map $H^1(B_{\bar F},\mathcal O)\to H^1(J_{\bar F},\mathcal O)$ sending $\eta$ to $b$ and the opposite CM line to zero. It is $G_F$-equivariant. By the homomorphism theorem of Faltings it comes from an element of $\operatorname{Hom}_F(J,B)\otimes\mathcal O$. For precision the rational theorem implies the integral assertion here: the canonical injection from $\operatorname{Hom}_F(J,B)\otimes\mathbf Z_p$ into homomorphisms of Tate modules has saturated image. Indeed an integral homomorphism inducing zero on $J[p]$ factors over $F$ through $[p]:J\to J$, by the quotient property of $[p]$. Reduction of finite $\mathbf Z_p$-linear combinations to this statement gives saturation, and finite flat scalar extension gives the stated $\mathcal O$ version. The dual of $T_p J$ gives $H^1(J)$, so this is precisely pullback in the direction displayed. Since the residual bases are fixed in (A), this constructs true maps $m_{s,t},n_{0,t}:J\to B$ with $\mathcal O$ coefficients giving the individual factors of the actual cross tensor. These are integral linear combinations of ordinary abelian-variety homomorphisms after reducing modulo $p$. Compose with the indicated Abel and old degeneracy maps from $X$ and use the same notation. In particular the $s$ dependence comes from the actual $q$-diamond, not a new family of free test matrices.

At $r$ as in the good-prime note, the prime $(r)$ of $K$ acts trivially on both finite character ratios: $\lambda((r))=\lambda^c((r))=-r$, from trace zero and determinant $r$ of the rational $B$ at an inert prime, and $\xi_\pm((r))=-r$ since $[r]=-1$ and $h$ is odd. Its norm-ray labels are trivial because $r\equiv1\bmod q$. Also $\mu_p,\mu_q$ are contained in $\mathbf F_{r^2}$. Hence the splitting extension used for the actual Hecke characters does not enlarge the residue field beyond $k_r=\mathbf F_{r^2}$. The finite extension to split auxiliary fixed tame markings, if used, has bounded prime-to-$p$ residue degree; retain that factor when taking traces. Good reduction extends the abelian-variety homomorphisms to the corresponding local models and hence specializes all these maps together.

## The only varying endomorphism on the fixed target

Write $\Phi_r$ for the $r$-power endomorphism of the reduction of $B/\mathbf F_r$. Then
$$
 \Phi_r^2=[-r],\qquad \Phi_r\alpha=\bar\alpha\Phi_r
 \quad(\alpha\in\mathcal O_K).
 \tag{B}
$$
The first identity follows from the Frobenius polynomial; for the second, Frobenius acts by complex conjugation on the CM endomorphisms. Let $\mathcal P$ be the normalized Poincaré line bundle on $B\times B$ under the principal polarization and let $\pi_\eta$ be the CM idempotent acting identically on $\eta$ and trivially on the opposite line. It is an $\mathcal O$-linear combination of actual endomorphisms, with denominator a $p$-unit dividing the fixed CM discriminant locally. Its action on a normalized cross-divisor is defined by bilinearity on each input. Over $k_r$, form the class
$$
 \mathcal Q_r=(\pi_\eta,\Phi_r\pi_\eta)^*\mathcal P
 \in (\operatorname{Pic}(B\times B)/p)\otimes k .
 \tag{C}
$$
Before the second idempotent is applied, the alternating tensor of $\mathcal P$ pairs the two primitive CM lines perfectly. Indeed each is isotropic, and they form an integral direct sum. Since $\Phi_r$ is an isomorphism on $B[p]$ and interchanges the two lines, (C) has geometric Künneth tensor exactly $u_r\,\eta\boxtimes\eta$, with $u_r\in k^\times$. This scalar denotes the coefficient of that specified normalized Poincaré tensor, so it includes the choice of generator of $\mu_p$ and the polarization sign once for the entire sum. Both sides are normalized to vanish on the two axes. As in the good-prime note their arithmetic Chern classes agree, by jointly restricting the $H^1(k_r,H^1(\bar B^2))$ correction to the two axes.

In particular (4) of the good-prime note can be written with one and the same cross-divisor on the fixed elliptic curve:
$$
 -\frac{1}{m u_r}\sum_{\mathrm{components}}\sum_{s,t}s\
   {\rm tr}_{X/k_r}\left(a_t\smile
       c_1\big((m_{s,t},n_{0,t})^*\mathcal Q_r\big)\right).
 \tag{D}
$$
The right hand side is bilinear in the two maps; expansion in actual morphisms defines the formula for their coefficient-linear combinations. Taking $\mathcal P$ with cross term $\Delta-B\times[O]-[O]\times B$ fixes a sign of the principal polarization convention, absorbed in the specified $u_r$. For actual morphisms $u,v:X\to B$, the representative of $(u,\Phi_r v)^*\mathcal P$ is the Cartier pullback of this normalized bundle. When the three displayed pullbacks are proper intersections, it is
$$
 (u-\Phi_r v)^*[O]\;-\;u^*[O]\;-\;r\,v^*[O].
 \tag{E}
$$
Here $(\Phi_r v)^*[O]=r\,v^*[O]$ includes the inseparable multiplicity. If an input or the difference is constant, use the line-bundle pullback; the pullback from a point has zero Chern class, also over the finite base. Formula (E) continues to hold as an identity of pullback line-bundle classes with that convention. Apply the finite coefficient combinations representing $\pi_\eta$ in both entries. Thus (D) has an explicit Frobenius-graph interpretation retaining both boundary fibres and the whole ray derivative. In the complete derivative the last two axis contributions of (E) cancel separately. For each fixed $t$ and each coefficient-linear summand use the diamond translates of the same lift. Then $u_s=u_0\circ\langle d_s\rangle$, with the common $p$-mark and the fixed tame old maps unchanged under this diamond. The first scalar test is diamond-invariant because it is pulled through the actual $\pi_2$. Hence its evaluation on $u_s^*[O]$ is independent of $s$. The evaluation on $r v^*[O]$ likewise has no $s$ dependence. Now $\sum_{s\in\mathbf F_p}s=0$ gives the assertion, including the constant-map convention above. Thus only the genuine graph intersections $(u_s-\Phi_r v)^*[O]$ enter the signed value. A nonzero sum in (D) would imply a nonzero original $b_q$ and the previously proved usual-Selmer bound. Nonvanishing of this sum still requires information about the prescribed modular maps and the first $E$ slot.

Primary references: [Faltings, Endlichkeitssätze für abelsche Varietäten über Zahlkörpern, the Tate homomorphism theorem](https://math.uchicago.edu/~drinfeld/Deligne%27s_conjecture_Manin_conf/Faltings_argument/Faltings.pdf). [Tate, Endomorphisms of abelian varieties over finite fields, Main Theorem and Lemma 1](https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf). [One fixed CM model, Cremona 1849a1](https://www.lmfdb.org/EllipticCurve/Q/1849a1/).
