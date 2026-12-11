# R2079 — The ordinary Brandt measure of the repeated shell and the physical norm logarithm of the marked weight-two form

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-ordinary-brandt-measure-of-the-repeated-shell-and-the-physical-norm-logarithm-of-the-marked-weight-two-form.md)。以下保留全部证明正文。

# The ordinary Brandt measure of the repeated shell and the physical norm logarithm of the marked weight-two form

Fix $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, and take a sufficiently large split rational prime $p$. In [the repeated shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md), let $\mathfrak s=(\rho)$ be the selected prime used for the image of the quaternionic matrix. Put $\pi=\bar\rho$ and use the embedding $\iota$ at $(\pi)$. Thus $\pi$ is connected, $\rho$ is étale, and $u_D=\iota\psi_D(\mathfrak s)$ is the unit root for $D=A,B,C$, of coefficients $225,2025,25$, respectively. Put $v_B=p/u_B$, $d$ equal to the fixed denominator clearing integer of that calculation, and $a=-27/64$. Write $S=s_{225}$ for the degree-$90$ target section on $E_1$. Its measure on $\mathbf Z_p^\times$ is $\nu_S$. In the measure coordinate $T=[1+p]-1$ on $\Gamma=\mathbf Z_p^\times/\mu_{p-1}$ write $\bar\nu_S$ for its pushforward and put
$$
 L=p-1,\qquad
 A_p=\int_{\mathbf Z_p^\times}\frac{\log(x^L)}{\log(1+p)}\,d\nu_S(x).
$$
For a group-ring element $H$ write $H^\natural$ for inversion on group elements; on power series this sends $1+T$ to $(1+T)^{-1}$. We take no complex conjugation in this involution.

The exact marked comparison, at every such split prime, is
$$
 \mathcal N'_{AC}(0)=-a(1-u_C^{-1})\,\frac{A_p}{p-1},\qquad
 \Lambda_p^*=
 \frac{-2d\,\iota(\lambda)a(1-u_C^{-1})}
 {(1-v_B/u_B)(p-1)}\,A_p.                                      \tag{1}
$$
The factor multiplying $A_p$ is a unit outside fixed exclusions. In particular the integer shell logarithm, the augmentation valuation of the [global cyclotomic system](../notes/2026-12-11-the-global-circular-unit-on-the-starred-shell-and-its-ordinary-coleman-derivative.md) up to its stated unit, and the physical logarithm vanish for exactly the same split study primes. On the further fixed ray retaining the full old marking, $A_p$ is given by the norm derivatives of the [fixed weight-two cusp forms](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md), in their indicated frames. At all the split primes above there is also an equality of principal ideals on the **entire** bounded character disk,
$$
 (\mathcal N_{AC})=(\bar\nu_S^\natural)\quad
 \text{in }\mathcal O_{\mathbf C_p}[[T]].                              \tag{2}
$$
Here the measures use additive cylinders before passing to the unit group, and the group algebra in (2) uses multiplication on that unit group.

## The two lifts of each étale point

For $k\ge1$, use the degree-$360$ row $S_A(z)=a S(2z)$ and the row $S_C(z)=G_{25}(2\lambda z)$ of the [single split logarithm](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md). A common generator $V_k$ in $E_1[\rho^k]$ is represented by a complex lift $v_k=(\pi/\rho)^k b\Omega$, with $b\in\mathcal O_K$ prime to $\rho$. The old degree-$360$ samples $f_{D,k}(x)$ use this lift multiplied by $x$. For any section of degree $e$, use the reduced frame $S^*(v)=\exp(-e|v|^2/(2\mathscr A))S(v)$ with the same area constant $\mathscr A$. Since $360=4\cdot90$ one has **with the Gaussian included**
$$
                   f_{A,k}(x)=a\,S^*(2xv_k).                         \tag{3}
$$

Apply [the exact opposite-ray Fourier transform, (2), (5), (8), (9)](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) to the actual degree-$90$ section and the ordinary Igusa marking at $(\pi)$. It gives a generator $Q'_k$ of $E_1[\rho^k]$ such that for $x\in(\mathbf Z/p^k)^\times$,
$$
     \nu_S(x+p^k\mathbf Z_p)
          =\eta^k\iota(\rho)^{-k}\,S_{\rho}(x Q'_k).                  \tag{4}
$$
Here $\eta$ is the finite old eigenvalue for the normalized connected Euler operation, and $S_{\rho}$ denotes evaluation in the opposite-ray frame followed by transport to the study embedding. The orientation in that proof uses $[90]Q'_k=-[\pi^{2k}]Y_{k,1}$ with $Y_{k,1}$ suited to the inverse Fourier character. In particular the dependence on $x$ is *multiplication* by $x$ on this cyclic group. All lifts of the form $(\pi/\rho)^k b'\Omega$, $b'\in\mathcal O_K$, have integral squared norm after division by $|\Omega|^2$. Formula (5) of that proof identifies the reduced complex value at every such lift with the same algebraic $S_\rho$ at its point. This applies both to the lift supplied in the Fourier proof and to $2xv_k$ in (3). Merely choosing an arbitrary lift of a generator could have introduced a quadratic phase.

Let $t_k\in H_k=(\mathbf Z/p^k)^\times$ be defined by $2 V_k=t_k Q'_k$. For a measure at level $k$ let $[b]$ denote multiplication of its group-ring argument by $b$; its coefficient at $x$ after this operation is the previous coefficient at $b^{-1}x$. Write $\nu_{S,k}$ for the unit cylinder vector in (4), and define
$$
 P_{D,k}=u_D^{-k}\sum_{x\in H_k}\iota(f_{D,k}(x))[x],
       \qquad \epsilon=\frac{\iota(\rho)}{\eta u_A}.
$$
The choice of a $p$-adic transport for the separate values is the one in (4), extended to the common old coefficient field and both rows. Equations (3)–(4) give
$$
                       [t_k]P_{A,k}=a\,\epsilon^k\nu_{S,k}.            \tag{5}
$$
The quotient $\psi_A((\rho))/\rho$ is a unit of $\mathcal O_K$ since it is a quotient of two generators of the same ideal. As $\eta$ also has finite order, $\epsilon$ is a root of unity. In particular $\epsilon^k=1$ along a cofinal sequence of levels. There is no assumption that the individual old eigenvalues are one on every split prime.

The two rows used in $P_{D,k}$ are integral at the given completion uniformly in $k$. For $A$ this also follows directly from (5). For the second row use the integral model argument at the end of the opposite-ray transform: rigidify $\mathcal O([O])$ by the invariant differential on the good elliptic model, and apply its integral cubical isomorphism for multiplication by $m=1+p^k$ fixing the given point. At a nonzero torsion point the identity for the division function compares the norm of the algebraic opposite-ray sigma with the model norm of the canonical section. The proof for the even degree $360$ uses the same opposite lifts of integral squared norm as in (3)–(5) of that source. Multiplication by the rational factor for the integral holomorphic $S_C$ gives a value of absolute value at most one, extending over any removable pole. The fixed coefficients and rigidification exclude only fixed bad primes. At zero the chosen frame gives $S_C(0)=1$. The arithmetic normalizations $u_D^{-k}$ are units.

## Augmentations and the full disk

With the conventions above the corrected two factors of the repeated-shell calculation, (4)–(5) there, give exactly
$$
   \widehat N_k^{AC}=P_{A,k}^\natural P_{C,k},\qquad
   \widehat N_k^{CC}=P_{C,k}^\natural P_{C,k}.                        \tag{6}
$$
Both powers of the unit root in $\widehat N_k^{AC}=u_B^{-k}\iota(N_k^{AC})$ are accounted for here, one from the raw shell $N_k^{AC}$ and one from ordinary stabilization, because $u_B^2=u_Au_C$. The same proof gives at every level
$$
 \operatorname{aug} P_{A,k}=0,\qquad
 \operatorname{aug}P_{C,k}=1-u_C^{-1}.                               \tag{7}
$$
Indeed the first projection for the unit shell removes the zero point, and subsequent projections before normalization multiply the mass by $\alpha_D=\psi_D(\mathfrak s)$. The last quantity in (7) is a unit by the nonanomaly of $C$. Explicitly $\#C(\mathbf F_p)$ is divisible by three, and if $a_p(C)\equiv1\bmod p$, Hasse's bound for sufficiently large $p$ would give $\#C(\mathbf F_p)=p$.

At level $k$ the map $\ell_k(x)=\log_p(x)/\log_p(1+p)\bmod p^{k-1}$ is well defined. Its linear extension satisfies the augmentation product rule
$$
     \ell_k(GH)=\ell_k(G)\operatorname{aug}H+
                 \operatorname{aug}G\,\ell_k(H),\qquad
     \ell_k(G^\natural)=-\ell_k(G).
$$
It is unchanged on a zero-mass row by arbitrary common multiplication of its arguments. Work modulo $p^{k-1}$ in the integer ring of the coefficient completion. Equations (5)–(7), with $k$ a multiple of the order of $\epsilon$, give
$$
     \ell_k(\widehat N_k^{AC})
       =-a(1-u_C^{-1})\ell_k(\nu_{S,k})
       =-a(1-u_C^{-1}) A_p/L.
$$
The left side is $\mathcal N'_{AC}(0)$ to this precision. Passing to the limit and applying (8) of the repeated-shell proof gives (1), including its sign. In particular this calculates a scalar in $\mathbf Q_p$ even if the original Igusa measure was defined over a larger integer ring.

For (2), the individual normalized $P_{D,k}$ project to the preceding level up to a common translation, independent of $D$, by the fiber calculation in (5) of the repeated-shell proof. Choose $e_k\in H_k$ recursively so the two rows $[e_k]P_{D,k}$ are simultaneously compatible. This is possible because $H_k\longrightarrow H_{k-1}$ is onto. They therefore define bounded integral measures $P_D$ on $\mathbf Z_p^\times$. After passage to the tame quotient $\Gamma$ the resulting series $\bar P_C$ is a unit, by (7). Choose arbitrary unit lifts of $e_k/t_k$ to $\mathbf Z_p^\times$. Compactness supplies a convergent subsequence with limit $z$ on the cofinal levels $\epsilon^k=1$. On every fixed quotient the labels are eventually constant along that subsequence. Applying (5) there proves $P_A=a[z]\nu_S$. Equations (6) then give
$$
     \mathcal N_{AC}=a[\bar z]^{-1}\bar\nu_S^\natural\bar P_C,\qquad
     \mathcal N_{CC}=\bar P_C^\natural\bar P_C .
$$
Here $\bar z$ denotes the class of $z$ in $\Gamma$. This proves (2) with the actual reference measure; its augmentation is specified, while the group-like translation depends on choices of compatible labels. No compactness of $\mathcal O_{\mathbf C_p}$ is used.

Thus the repeated-shell series and the inverted physical measure also have equal orders at corresponding arbitrary wild characters and the same multiplicity at augmentation. On the full old split ray, (13) of the fixed weight-two comparison calculates the same analytic quotient of horizontal and diagonal norm derivatives; the marking condition is required for that modular identification. For the whole usual primary the repeated-shell bound gives $v_p(A_p)\ge v_p c(p)$ with infinity allowed. The independent [exterior starred-residue theorem](../notes/2026-12-11-the-complete-order-distribution-of-the-starred-residue-and-a-single-progression-criterion.md) supplies the equivalence for arbitrary study primes by varying the exterior split prime. Equality (1) removes the comparison between the three ordinary first derivatives from this question. A lower bound for the ordinary first derivative, or a proof of infinite prime support in the exterior orders, is still required.
