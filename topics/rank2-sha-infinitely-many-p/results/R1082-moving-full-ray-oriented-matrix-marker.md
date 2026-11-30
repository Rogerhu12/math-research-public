# R1082：移动背景原双加性检验的完整有向矩阵标

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**原完整矩阵标与43处真实twist correspondence已证明；主目标未完成。** 读数仍带全部原全局CM幂等和两389箭头。本条给出准确有向矩阵、unsigned carry及背景改变后的本原Euler单位，未证明全三杯非零。

Take [the complete moving-conductor heads](R1082-moving-tame-inert-full-ray-maps.md) at a split prime $q\equiv3\bmod4$ with $v_p(q-1)=1$, $\chi_d(q)=-1$, and a good inert $r$ as in R1082. Take also $r\equiv1\bmod d$ to remove the new tame scalars on $(r)$ from the compactly supported arithmetic lifts over $\mathbf F_{r^2}$. Keep both $389$ arrows, the first $\pi_2$ and the original Tate-basis normalization. Write $R=k[C]$, $C=\langle\sigma\rangle$ of order $p$, $X=\sigma-1$, $h=(p-1)/2$ and $j=h+1$. The two additive coordinates may be evaluated after the same finite coefficient extension as in R1082.

## The two complete heads

In the representation convention with arithmetic Hecke eigenvalues, let $U_1$ and $U_2$ be the two complete ordered induced heads with inducing characters $\psi\kappa\mu_{\mathfrak q}$ and $\psi\kappa^{-1}\mu_{\bar{\mathfrak q}}^{-1}$, with $\mu_{\bar{\mathfrak q}}=\mu_{\mathfrak q}^c$. There is an integral identification over the complete group ring
$$
 U_2\simeq U_1^\vee(j)\otimes\chi_d.
 \tag{1}
$$
Indeed $\psi\psi^c={\rm cyc}^j$, and $\kappa/\kappa^c=\chi_d|_{G_K}$ has order two. Identify the physical first inducing vector on $U_2$ with the dual of the second on $U_1$, with its Tate and quadratic factors. The character on this vector now agrees on $G_K$. Define the image of the second vector by applying complex conjugation on both sides, which accounts for the action on the chosen Tate line. The resulting two-by-two anti-diagonal matrix has invertible entries in the integral group ring. Composing with the $\chi_K$ self-twist would change the sign on one of the lines. We use the identification just specified.

This also respects the physical Hecke roots. Complex conjugation of Fourier coefficients on the first theta form, together with conjugating its indexing ideals, produces $\psi(\kappa^c)^{-1}\mu_{\bar{\mathfrak q}}^{-1}$. Twisting by $\chi_d$ gives exactly the second form. This works at faithful $\mu$ and at augmentation, where the omitted ideal changes from $\mathfrak q$ to $\bar{\mathfrak q}$ in the old stabilization. The surviving $q$-root is accordingly multiplied by the same $\chi_d(q)$ after conjugation. At all primes of $d$, both primitive forms have trivial Euler factor. Their Fourier coefficients at multiples of any such prime vanish before and after twisting. On these forms the quadratic twist at $d$ in both directions is the identity after the usual Gauss normalizations. The product of the two quadratic Gauss factors is $\chi_d(-1)d$, a $p$-unit, and finite fixed-level transfers at these primes have $p$-unit degree. No Fourier twisting sum at the wild-rank auxiliary prime $q$ is needed. The actual integral isomorphism used below is (1) transported by the original single-leg ray identifications, with the two labels fixed, so no uncomputed period ratio replaces that isomorphism.

Use the dual convention for the compactly supported insertions. Let $V$ be the first dual head, so the second is $V^\vee(-j)\chi_d$ under the matched contragredient convention. The finite Tate and quadratic bases at the place used in the pairing are recorded in the balanced tensor. Write $V=V_+\oplus V_-$ for its two $G_K$ lines, free of rank one over $R$. The chosen same-axis ray tensors then use $V_+$ and $V_-^\vee$. Use the actual cyclic delta bases from the induced modules. The rank-one tensor $v_{+,i}\otimes v_{-,j}^\vee$ sends the $j$th minus basis vector to the $i$th plus basis vector and vanishes on the others. Here the dual indexing is via the coefficient of $1\in C$ and group inversion, so $i-j$ is the original ring-class exponent. Let $E_{+,-}$ carry label $0$ of $V_-$ to label $0$ of $V_+$, extend it $R$-linearly, and put it zero on $V_+$. If $\gamma_r$ is an actual lift of the inert Frobenius, then
$$
 P_+\gamma_rP_-=u_r E_{+,-},\qquad u_r\in R^\times .
 \tag{2}
$$
Indeed it exchanges the two cosets; the matrix entry is the inducing character evaluated at the product of this lift with the chosen coset representative, including its ray label and coefficient normalizations. Equation (2) defines $u_r$ on the actual bases. The opposite oriented matrix entry must be removed. On the localized induced head, for any $g\in G_K$ such that $\lambda_+(g)-\lambda_-(g)$ is residually nonzero, $P_+=(g-\lambda_-(g))/(\lambda_+(g)-\lambda_-(g))$. Such $g$ exists by the distinct residual inducing characters. This gives an intrinsic description on the head, without asserting that arbitrary $g$ acts by a curve correspondence over $\mathbf F_{r^2}$.

## The signed tensor and its complete arithmetic evaluation

Let $i_1,i_2$ denote the actual dual single-ray Hecke maps, followed by the original fixed tame maps on each leg. Define a $k$-linear endomorphism $A_n$ of the whole underlying $k$-space $V$ by duality, in the arithmetic trace convention of R1082:
$$
 w(A_n v)= {\rm tr}_{Y^1/\mathbf F_{r^2}}\!
 \left\langle {\rm Det},
 (e_n a^Q)\smile\theta_P^*i_1(v)
   \smile e_{-n}\theta_Q^*i_2(w)\right\rangle .
 \tag{3}
$$
The second variable $w\in V^\vee$ is inserted with the coefficient line and integral identification of (1). The $e_n$ are the complementary additive projectors on the specified full symplectic-frame torsor; the prime-to-$p$ additive degree is $q$. The maps in (3) include the original first isogeny and balanced contraction. The actual label classes are invariant over the indicated finite field with these good-prime Frobenius conditions. Equivalently (3) is defined on all their linear combinations via their unique compactly supported arithmetic lifts. The two sets of labels on the cosets are treated using the same convention. There is no $R$-linearity assumption on $A_n$.

Then the true signed and unsigned sums of R1082 are
$$
 H_n={\rm Tr}_{k}(A_n(-\sigma X^{p-2})E_{+,-}),\qquad
 K_n={\rm Tr}_{k}(A_n N_C E_{+,-}),\qquad N_C=X^{p-1}.
 \tag{4}
$$
Indeed $J_{ij}(n)=v_{-,j}^\vee(A_nv_{+,i})$. Summing the corresponding rank-one matrices over $i-j=b$ gives exactly $\sigma^b E_{+,-}$. In characteristic $p$ one has $\sum_{b=0}^{p-1}\sigma^b=X^{p-1}$ and $\sum_b b\sigma^b=\sigma (d/d\sigma)X^{p-1}=-\sigma X^{p-2}$. These are identities on the entire $2p$-dimensional space, before applying its ordinary $k$-linear matrix trace. Thus multiplication next to the signed tensor by $z=z_0+z_1X+\cdots$ gives $z_0$ times the original matrix and $-z_1$ times its unsigned version. In particular an explicit ray translation inside $u_r$ in (2) has a calculable unsigned correction. The latter is zero in the combined geometric sum by $K_1+K_{-1}=0$ under the original augmentation and norm conditions. It need not be zero at either single additive character.

The projective-frame multiplier must change for this background. Its normalized unramified root product is $t=\kappa(\bar{\mathfrak q})/\kappa(\mathfrak q)=\chi_d(q)=-1$; the actual opposite-prime wild labels still cancel. The general characteristic-zero local formula in the R1082 tripod proof therefore specializes exactly to
$$
 U_q=q+1+q^{-h}a_q(f_{p+1})
   =\det(1+{\rm Fr}_q\mid T(f_{p+1})(-h)).
 \tag{5}
$$
The two determinants of $1\pm{\rm Fr}_q$ on the residual first leg are both units if $\operatorname{Fr}_q(E[p])$ has eigenvalues $a,a^{-1}$ with $a\ne\pm1$. This is compatible with $q\equiv1\bmod p$, $v_p(q-1)=1$, $q\equiv3\bmod4$, splitting in $K$ and $\chi_d(q)=-1$ by the original large-image and tame CRT choice. In particular the previous convenient choice $-I$ for the background with $t=1$ would be inappropriate here. The active Euler-system norm still has its own $\eta_1$ and its complete $(q-1)$ term. Assuming the original derivative criterion's bottom and norm hypotheses with these data, the calculation gives
$$
 U_q\langle a,b_q({\rm Fr}_{r^2})\rangle
  =\tfrac12\sum_{n=1,-1}{\rm Tr}_k
        ( A_n(-\sigma X^{p-2})E_{+,-}).
$$

The moving-conductor result identifies each *localized* head with the entire corresponding rank-two $R$-module. The maps $i_1,i_2$ in (3) still use the global Hecke localization idempotents. In the transferred model extend the actual map between these two summands by zero on the complement of the first, writing $J=e_2Je_1$. Cyclicity then gives $\operatorname{Tr}(e_1 B e_2 J)=\operatorname{Tr}(B J e_1)$ for any $B$ of the appropriate type. This leaves the actual first idempotent in the formula, and does not require $B$ to be Hecke equivariant. In particular (4) identifies the exact matrix entry to be tested; its matrix is itself nonzero before evaluation but this yields no nonzero of the triple arithmetic trace.

Sources are the complete prior R1082 two-frame, two-additive-coordinate and projective-tripod proofs, and the induced-model maps in Marannino, *Diagonal cycles and anticyclotomic twists of modular forms at inert primes*, Remark 3.15 and Corollary 3.16, https://link.springer.com/article/10.1007/s40687-026-00651-w .


## A fixed tame correspondence isolating the matrix entry

There is also a geometric choice of $P_+$ on this localized head. At the rational prime $\ell=43$ the inducing character of $K$ is unramified, whereas $K/\mathbf Q$ is ramified quadratic. Thus the local two-dimensional parameter is an unramified scalar character times $1\oplus\chi_K$ (after choosing the unramified extension of the inducing local character). Both the parent and its $\chi_K$ twist have conductor exponent one and are the same automorphic representation. The normalized newform attached to the parent equals its primitive twist by $\chi_K$: away from $\ell$, split primes have $\chi_K=1$ and a term above an inert prime can occur only with even exponent. At $\ell$ the primitive twist exchanges the unramified and ramified inducing characters and has the same surviving Euler root. This reasoning includes the two true $q$ refinements since $q$ is split and $\chi_K(q)=1$.

Use the quadratic twisting correspondence given by translation by $b/\ell$ on the full level, weighted by $\chi_K(b)$ and divided by the Gauss factor in the same additive normalization, and then project to the original $\ell$-new marking by averaging its stabilizer. All local indices here divide products of $\ell$ and $\ell^2-1$ prime to our $p$. The raw translation sum on the Fourier expansion of a newform kills multiples of $\ell$ and otherwise supplies the quadratic twist. In the primitive twist representation this vector is precisely the newvector with its positive-valuation Whittaker values removed. For clarity, the one-unramified principal series in Kirillov coordinates has newvector supported on $v(y)\ge0$ with $W(1)=1$ and $|W(y)|^2=\ell^{-v(y)}$ in unitary normalization. Averaging the truncated vector supported on $v(y)=0$ onto its stabilizer character line therefore gives $(1-1/\ell)W$: the ratio of the two local inner products is $1/\sum_{m\ge0}\ell^{-m}$. This is the same computation as the explicit newvector formulae in Ralf Schmidt, *Some remarks on local newforms for GL(2)*, §2.4, Eqs. (49)–(50), https://sites.math.unt.edu/~schmidt/papers/gl2.pdf . The projected twist is multiplied by $(1-1/\ell)^{-1}$, a $p$-unit. This fixes its scalar on the normalized holomorphic form at every characteristic-zero ray specialization. With the usual choice of Weil component used for the translations, Galois conjugates a translation by changing $b$ by the cyclotomic residue unit (or its inverse, which has the same quadratic value). Thus the normalized correspondence $\mathcal J_K$ transforms by $\chi_K$ in the geometric Galois action. The Gauss normalization is an external coefficient, included after extending the coefficient field by $\mu_\ell$. This is the intertwiner on a CM head, defined over $K$, with the complete determinant components transported.

The square of this endomorphism on the localized head is one. In each characteristic-zero ray specialization it commutes with $G_\mathbf Q$ after squaring, so is scalar by absolute irreducibility. Its square on the normalized holomorphic newform is one by the normalization just computed. The head over the full integral ray ring is free, and its characteristic-zero specializations including the old stabilized augmentation detect equalities. Hence $\mathcal J_K^2=1$ also integrally and residually. It is diagonal on the two distinct $G_K$ characters and has opposite signs on them since complex conjugation switches the two and $\chi_K(c)=-1$. Choose the sign of $\mathcal J_K$ to act as $+1$ on the physically specified original first inducing line, equivalently record the sign obtained on that line by the chosen coset and Gauss conventions. Write the resulting involution as $J_K$. This choice is fixed once on the actual head; the conjugate line then has sign $-1$. It follows that $P_\pm=(1\pm J_K)/2$ throughout the ray family. When the dual cohomological convention is used, dualize this correspondence and match the ray labels before applying the projectors.

In particular the oriented marker admits the following two-correspondence description on that same head:
$$
 E_{+,-}=u_r^{-1}\frac{1+J_K}{2}\gamma_r .
$$
Indeed $\gamma_r$ exchanges the two eigenlines, so $P_+\gamma_rP_-=P_+\gamma_r$. At the good residue place the twisting correspondence is defined over $\mathbf F_{r^2}$ since $\chi_K(r^2)=1$. This expresses the selector by the sum of genuine Frobenius and fixed quadratic-twisted Frobenius on the CM summand. It still requires the one full CM Hecke idempotent, the true factor $u_r$, and both physical old-level projections in the externally evaluated trace (3).


## Prior physical diagrams and scope

The original geometric comparison is [the projective split-ray tripod](R1082-projective-split-ray-tripod-and-primitive-euler-factor.md); its general multiplier is specialized here at \(t=-1\). The complete two additive measurements, including the cancellation of their combined unsigned carry, are [the original two Whittaker coordinates](R1082-two-additive-whittaker-coordinates-of-original-derivative.md). These dependencies retain the true first \(\pi_2\) and the simultaneous diamond quotient.

The Gauss number used to normalize the \(43\)-twisting correspondence is an external coefficient in the chosen coefficient field. Geometric Galois acts on the correspondence and acts trivially on that external coefficient; its \(\chi_K\) covariance is therefore retained. The newvector projection and the normalization of its square are made on the entire integral CM head. They do not assert a projector onto that head on all other Hecke packets.
