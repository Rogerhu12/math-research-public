# One marked Gaussian Hida family isolates the original Katz branch up to a unit

**已证明。** 可在同一 Gaussian 椭圆点、完整 $137$ 二次属标记与固定 $2$ 测试上，只升固定的 $k$ 次，将原 $\psi_{137}$ 的单个反圆 Katz 函数读作一个整普通 CM 族的评价平方，差的因子在所有充分大的研究素处为单位。另一因子是一个预先固定、已知非零的经典临界值。由此得到原通常 Selmer 群的一个单侧权导数判据。本文不假设这一导数在无穷多个素数非零。

## A fixed complementary weight

Use the notation and real finite toric test in [the Serre–Tate comparison](R1082-the-fixed-gaussian-serre-tate-measure-two-katz-factors-and-a-single-algebraic-cm-value-for-the-original-usual-group.md). In particular $I=\mathbf Q(i)$, $U=\psi/\psi^c$, $\gamma=\chi_{137}\circ N_I$, $R_j=\psi\gamma U^j$ and $B_j=j!\pi^j L(R_j,1)/\Omega_\infty^{2j+1}$. The frame is the fixed real Gaussian period and its ordinary CM trivialization at $p$. There exists one fixed $k\equiv1\bmod8$ with $B_k\ne0$.

Here is a way to obtain that weight without an unverified central value. Use one prime $p_*$ on the positive-density ray outside the power-sparse exceptional sets of [the positive companion and the complete tame tests](R1082-the-complete-split-prime-heegner-logarithm-on-the-fixed-gaussian-curve-through-two-integral-digits.md). At $s=-1$ the two factors of the Serre–Tate comparison for $p_*$ are nonzero. The noncritical value is nonzero by [the actual rank-one component and its reversed group](R1082-the-original-diagonal-class-at-weights-two-two-two-has-nonzero-logarithm-on-the-137-component.md). The other is critical, with nonzero central value for $\psi\gamma\tau_*$, and its two ramified factors at $p_*$ are nonzero Gauss factors. By continuity, some arbitrarily large positive $j=0\bmod 8(p_*-1)$ has both factors nonzero. The classical comparison there implies $B_{j+1}\ne0$. Take $k=j+1$ once and for all. The particular $p_*$, $j$ and $k$ are independent of every subsequent $p$. We may take $p>k+1$ and omit primes dividing fixed algebraic normalizations.

## The actual ordinary family with a fixed number of derivatives

For $s\in\mathbf Z_p$ consider the CM family on the ordinary Igusa curve specified by its $p$-depleted expansion
$$
 g_s^{[p]}=\sum_{(\mathfrak a,2p)=1}
     \psi(\mathfrak a)^{-k}\langle\psi(\mathfrak a)\rangle^s q^{N\mathfrak a}.
$$
Here the bracket is the principal unit at the chosen Gaussian embedding. It is the standard ordinary CM family for the finite branch $\operatorname{Teich}(\psi)^{-k}$, specialized at the principal weight $s-k$ and then depleted. For the ordinary table one initially omits only the nonunit prime $\mathfrak p$, since $\psi(\bar{\mathfrak p})$ is a $p$-unit. Applying $1-V_p U_p$ to this ordinary table gives the displayed series, with *both* primes removed. Alternatively the ordinary CM theta construction is the sum over integral ideals prime to the branch conductor and $\mathfrak p$, using the universal principal-unit character; this gives the same series after the indicated deletion. In the dense arithmetic range $s>k$, $8(p-1)\mid s$, the undepleted newform is exactly $g_s=\theta(\psi^{s-k})$ of weight $m=s-k+1$, fixed conductor $32$ and trivial nebentypus. Each is normalized by its coefficient of $q$ being one. [Francesc Castella, On the generalized Kato class and Iwasawa main conjectures (2022), §3.2 for the ordinary CM theta construction](https://arxiv.org/pdf/2204.09608)

Apply the same true finite dyadic and $137$ operations, and use the ordinary differential operator $\theta^k$ exactly $k$ times. Write $J_p(s)$ for the resulting value on the ordinary Gaussian frame. We specify the finite translations as right translations of the *final* adelic weight $s+k+1$, with the full fixed local toric eigentests. Equivalently translate first and then raise, since the adelic operations commute. To interpolate the normalizations of rational representatives of determinant $d>0$ prime to $p$, a normalized slash contributes the usual determinant power. On the arithmetic class $8(p-1)\mid s$ interpolate its weight-dependent part $d^{s/2}$ by $\langle d\rangle^{s/2}$; all fixed determinant powers are retained. Isogeny transport of the Igusa frame uses its actual unit differential. Thus these operations on the analytic family have bounded coefficients (clear fixed tame denominators once). They do not introduce a divided variable-weight idempotent. The same construction using $\theta$ after the newform test gives the same values on a dense set, hence on the branch. The coefficient family on units is a bounded measure in $W=(1+p)^s-1$, with logarithmic exponents $\log\langle\psi(\mathfrak a)\rangle/\log(1+p)\in\mathbf Z_p$. These tame weight transports are also integral characters in $W$ for rational determinant units; where a choice of Igusa differential has an unramified period use the same frame on both sides of the evaluation.

At $s=0$ the identity on the untransformed $p$-depleted expansion is
$$
  \theta^k g_0^{[p]}=\sum_{(\mathfrak a,2p)=1}\psi^c(\mathfrak a)^k q^{N\mathfrak a}
     =\theta(\psi^k)^{[p]}.
$$
It is important that the original family $g_s$ itself has weight $1-k$ here. The weight derivative of the series *after* the $k$ derivatives has coefficient $\sum_{N\mathfrak a=n}\psi^c(\mathfrak a)^k\log\langle\psi(\mathfrak a)\rangle$ for $p\nmid n$. It is a single Gaussian embedding inside the logarithm. To evaluate the derivative of the globally marked form one differentiates the full tame action as specified above, including its determinant normalization. An ordinary eigenform at weight $k+1$ is not substituted for this differentiated family.

## The global and local comparison

For $s>k$ in the arithmetic range use the matching torus character
$$\gamma U^{(s+k+1)/2}.$$
The unitary inducing character of $g_s$ is $(\psi/\sqrt{N_I})^{s-k}$. Combining the two exponents at infinity, including complex conjugation of one factor and translating the unitary center back to $1$, gives precisely $L(R_k,1)$ and $L(R_s,1)$. In particular the first factor is constant as a primitive complex $L$-function. At $2$ the unitary local character $\psi/|\psi|$ on the units and on $1+i$ has order dividing eight: the units contribute fourth roots and $(1+i)/|1+i|$ is an eighth root. Thus its power $s-k$ is its inverse on this local group. This inverse is its field conjugate, and automorphic induction of the two conjugate local characters gives the identical representation with identical normalized newvector. The torus exponent $(s+k+1)/2$ is $1\bmod4$, so the complete dyadic test, including its uniformizer phase, is the one fixed above. The real-place torus has matching pure angular weight; use the real structure at $i$ and the two true unit and uniformizer projections as in the Serre–Tate comparison.

At $137$ the Kirillov calculation on the translated spherical newvector with $W(1)=1$ is the primitive Gauss integral on the unit shell, independently of $s$, including for the dual vector. For precision in a comparison of *different* global representations, the normalization of the spherical pairing also matters here. With Satake parameters $\alpha,\beta$ in unitary central-character-one normalization, put $\lambda_j=(\alpha^{j+1}-\beta^{j+1})/(\alpha-\beta)$ with the limiting convention at a double root. The unnormalized newvector pairing in the unit-volume multiplicative measure is
$$
 \sum_{j\ge0}137^{-j}|\lambda_j|^2
 =\frac{\zeta_{137}(1)L_{137}(1,\mathrm{Ad}\,\pi_s)}{\zeta_{137}(2)} .
$$
This follows by summing the four geometric series for $\lambda_j\bar\lambda_j$ or by continuity. The $L_{137}(1,\mathrm{Ad})$ in the normalized toric quotient cancels this very factor; the toric $L$-factor is $1$ since both branches of the torus character are ramified. The split torus matrix-coefficient integral can be evaluated as the product of the two Kirillov Mellin functionals divided by this original spherical pairing: in the multiplicative integral put $y'=yt$, with the unitary torus character and its inverse on the two variables. Fixed volume factors and Gauss phases are independent of $\alpha,\beta$. One may use the norm of the originally normalized newvector when placing the finite operators inside that pairing. This gives the full weighted trace on all $136$ open neighbors, with no change of normalization by the varying norm of a projected vector. Unramified spherical factors away from the marked primes are one.

It remains to compare global scales, since the weight and the Petersson norm of $g_s$ now vary. Unfold the level-$32$ Eisenstein series at infinity against $y^m|g_s|^2$ and take its residue at $1$. The gamma integral is $\Gamma(m)/(4\pi)^m$ and the finite residue is a fixed constant times $L^{\rm fin}(1,\mathrm{Ad}\,\pi_s)$: at a spherical prime the Euler identity is the one above with variable $r^{-w}$, and at $2$ the local representation and $W(1)=1$ newvector are fixed. The Eisenstein residue and the level volume are fixed as well. Raising $k$ times gives the additional squared-norm factor
$$
 (4\pi)^{-2k}k!\,\Gamma(m+k)/\Gamma(m).
$$
Consequently the global quotient of norm by the finite adjoint value, with the raising included, is a fixed nonzero constant times
$$\frac{k!\,s!}{(4\pi)^{s+k+1}}.$$
The real toric integral of the unit vector is the fixed compact volume. Since the final differential weight is $s+k+1$, the squared algebraic-frame conversion is $(2\pi i/\Omega_\infty)^{2(s+k+1)}$. This is a real square up to a sign constant on the indicated arithmetic range. Comparing with $B_sB_k$ leaves a fixed constant (the powers reduce to a fixed multiple of $\pi$ because $\sqrt{|D_I|}=2$). The fixed real toric projection and the class-number-one unfolding identify its square with the square of the value at the selected $i$ in that frame. [J.-L. Waldspurger, Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie (1985), the toric period formula](https://www.numdam.org/item/CM_1985__54_2_173_0/) · [Massimo Bertolini, Henri Darmon and Kartik Prasanna, p-adic L-functions and the coniveau filtration on Chow groups (2012), Proposition 3.5 and (3-17)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/52.BDP2/bdp-pjm.pdf)

Algebraicity of this constant follows by dividing at one fixed large arithmetic integer $s$ with $B_s\ne0$ and $B_k\ne0$. Use the same $p_*$ as above; the nonzero analytic value there gives arbitrarily large $s=0\bmod 8(p_*-1)$ with $B_s\ne0$ on the original classical branch. This argument concerns the unramified classical moments, so does not leave a denominator depending on later $p$.

## The single factor and its integral first weight

At a new split study prime use $\pi,\bar\pi$ and the horizontal transport convention of the fixed Serre–Tate comparison. The $p$-depletion of $g_s$ has roots $\pi^{s-k}$ and $\bar\pi^{s-k}$. After the $k$ derivatives the value of one $V_p$ contributes $b=\gamma(p)p^k/\bar\pi^{s+k+1}$. Consequently
$$
 1-\bar\pi^{s-k}b =1-R_k(\bar{\mathfrak p})^{-1},\qquad
 1-\pi^{s-k}b=1-R_s(\bar{\mathfrak p})^{-1}.
$$
The $p$-adic periods on the square have exponent $2(s+k+1)=(2s+1)+(2k+1)$, and the two Euler factors squared are exactly the two native Katz Euler factors. The CM equality between ordinary and Maass–Shimura differential evaluations therefore gives, and analytic continuation on the branch preserves,
$$
 J_p(s)^2=C'\,\mathcal K_p(R_k^{-1})\,
              \mathcal K_p\big((\psi\gamma D_p^s)^{-1}\big)
 \qquad(s\in\mathbf Z_p).
$$
On the arithmetic range $\mathcal K_p(R_k^{-1})=\Omega_p^{2k+1}(1-R_k(\bar{\mathfrak p})^{-1})^2 B_k$, a fixed value also at every other $s$. Its Euler factor is a unit at every study prime because $v_p(R_k(\bar{\mathfrak p})^{-1})=k>0$. Both $B_k$ and $C'$ are fixed nonzero algebraic numbers and $\Omega_p$ is a unit. Hence this entire complementary factor, including $C'$, is a unit for all sufficiently large study primes. No moving Katz factor or physical Mordell–Weil index remains in this identity. [Castella (2022), Theorem 2.1.1 for the native Katz element](https://arxiv.org/pdf/2204.09608)

It follows that the order of the **single** original Katz branch at augmentation is exactly twice the order of this marked CM-family evaluation. For every sufficiently large prime under consideration the two orders are finite by the nonzero value at $s=-1$ on the original rank-one subray. In particular the one-sided coefficient derivative $J_p'(0)$ with its complete marked evaluation is nonzero if and only if the original Katz branch has order exactly two. This implies $\dim\operatorname{Sel}(\mathbf Q,V_pE_{137})=2$ and finiteness of the usual $\Sha[p^\infty]$ by the height-one main conjecture and the augmentation comparison. The same conclusion follows from $v_p(J_p(-1))=1$ by integrality of the native factor. On the subray on which the four original constituents and the selected ordinary refinement satisfy the hypotheses of Castella's diagonal-class criterion, that criterion also gives nonvanishing of the original strict diagonal class from the order-two test and the nonzero localization of a rational nontorsion point. This is an implication from the tested derivative. Neither the known nonzero value of $B_k$ nor the known nonzero rank-one specialization at $s=-1$ determines the order of $J_p$ at $0$.
