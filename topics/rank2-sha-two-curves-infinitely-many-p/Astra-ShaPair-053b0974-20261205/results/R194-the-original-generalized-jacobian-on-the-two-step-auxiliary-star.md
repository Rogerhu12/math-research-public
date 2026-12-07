# R194 — The original generalized Jacobian and the torus correction on the two-step auxiliary star

Fix the orientation $D_T=[T]-[-T]$ on $E=E_{137}$, with the actual $P$ and $T=[i]P'$ of R112, and let $J_R$ be the corresponding generalized Jacobian with extension class $R=2T$. In the notation of R116 the fixed point is $v=\iota(c)+[P]-[O]$, $c=\bar\Gamma/\Gamma$. The calculation uses the same $Q^2$ lines as R193. It determines the correction for this particular marked divisor when it is sent through those isogenies. The centered obstruction for the extension itself vanishes identically on that star.

Work first over a field containing the necessary sections in characteristic zero. As in R193 take $A,B$ of order $Q^2$ on the two complementary Gaussian axes, $w:E\to E_*=E/\langle QA\rangle$, $e=w(QB)$, $f=w(A)$. On $E_*$ these last points form a basis of $E_*[Q]$. For $b\in\mathbf F_Q^\times$, let $q_b:E_*\to E_b$ divide out $\langle e+bf\rangle$ and put $f_b=q_bw$. Thus
$$
       \deg f_b=d=Q^2,\qquad \ker f_b=\langle QB+bA\rangle .
$$
Indeed any nonzero lift of $b$ gives the same cyclic group of order $Q^2$: its $Q$-multiple generates $\langle QA\rangle$. Old prime-to-$Q$ isogenies transport both axes once, as in R193. On an old quotient $s:E\to E'$ use $sP,sT$ and the transported star. One can first identify $E_{137}$ with the R165 Gaussian curve over the fixed twist field. All formulas below apply on $E'$; pulling an endomorphism obstruction back through this extra old isogeny multiplies it by $\deg s$. In particular neither reselecting a generator on each old sheet nor suppressing an old operator is part of the construction.

## Pullback of the special-fibre Frobenius obstruction

At a good split study place of residue characteristic $p\ne Q$, take the fixed square-CM Frobenius lift $[\pi]$ of the original Gaussian reduction. It preserves the first Gaussian kernel and carries $\ker f_b$ to another $\ker f_{b'}$. Thus there is a unique isogeny $F_b:E_b\to E_{b'}$ with $F_b f_b=f_{b'}[\pi]$. Its reduction is the relative Frobenius after identifying the conjugate quotient in the target. This formulation allows the tame marks to be transported by Frobenius. Over the unramified study marking field the quotient maps have finite étale kernels and extend to the good integral models. For an old curve of nonmaximal CM order one can equivalently first pass to a fixed residue degree $l$ for the old markings and replace $\pi,p$ by $\pi^l,p^l$ in the resulting diagram. The degree-one obstruction asserted below is on the original $E_{137}$.

Put $R_b=f_bR$. In the relative Barsotti--Weil identification, the defect between pulling back the extension by $F_b$ and pushing it out by $[p]$ on the torus is $\Delta_b=\widehat F_b R_{b'}-pR_b$. Dualizing the displayed isogeny identity gives, integrally over every allowed Artin base,
$$
       \widehat f_b\Delta_b=Q^2([\bar\pi]-[p])R .                \tag{1}
$$
On the formal neighbourhood the return map is a prime-to-$p$ isomorphism. Equation (1) therefore preserves the depth of the original defect, which the R112 lifting note identifies with $v_p(\log_E T)$. Its right hand side is independent of $b$.

In particular if $n\mid(Q-1)/4$ is odd and $j:\mathbf F_Q^\times/\mu_4\twoheadrightarrow\mathbf Z/n$, then the weights $(n-1)/2-\widetilde j(b)$, with representatives $0,\ldots,n-1$, have sum exactly zero over all $b\ne0$. Their centered pullback of (1) vanishes even before reduction. The raw $\widetilde j(b)$ have sum divisible by $n$. Changing the marks by transported prime-to-$p$ torsion cannot change the formal logarithm. In particular vanishing of these centered pullbacks carries no information about the next lifting depth, even if it holds for every auxiliary $Q$.

## The correction on the specified lift of $P$

Let $T_b=f_bT$ and let $L_b$ be the rational function on $E$ with
$$
       \operatorname{div}L_b=f_b^*D_{T_b}-d D_T,\qquad L_b(O)=1 .
$$
The divisor has degree and Abel class zero because $\widehat f_b f_b=[d]$. The sections at $O$ and $P$ avoid its support: $T,P-T,P+T$ are nontorsion by the original Gaussian independence of $P,P'$. This also ensures $T_b\ne -T_b$. All functions here are defined over the fields of the specified finite sets and marks by their normalization.

The natural homomorphism $\Psi_b:J_R\to J_{R_b}$ covers $f_b$ and acts by the $d$-power on the torus, since $\widehat f_bR_b=dR$. For a degree-zero divisor $D$ disjoint from the markings and their inverse images it sends its divisor lift to $[f_{b*}D]-\iota(L_b(D))$, where the minus means inversion on $\mathbf G_m$. Indeed for a principal divisor $\operatorname{div}u$ the tautological torus coordinate on the target is
$$
 \frac{(\operatorname{Nm}_{f_b}u)(T_b)}
      {(\operatorname{Nm}_{f_b}u)(-T_b)}
 =\left(\frac{u(T)}{u(-T)}\right)^d
                      L_b(\operatorname{div}u)
$$
by Weil reciprocity. The induced morphism is unique by $\operatorname{Hom}(E,\mathbf G_m)=0$. Hence on the actual $v$
$$
 \Psi_b(v)=[f_b P]-[O_b]+\iota\!\left(c^d/L_b(P)\right).
                                                               \tag{2}
$$
The return homomorphism covering $\widehat f_b$ with identity torus map exists by $f_bR=R_b$; its composite with $\Psi_b$ is $[d]$ by the same uniqueness. This makes the distinction in (2) essential: its variable scalar measures the difference from the separately chosen tautological divisor section on $E_b$.

There is one fixed rational function for all the scalars in (2). With the monic Miller functions of R355--R356 set
$$
 h=h_{P,T}=g_{-P,-T}/g_{-P,T},\qquad
 \operatorname{div}h=[-T]+[T-P]-[-T-P]-[T],\qquad h(O)=1.
$$
In particular $h=(\lambda/\bar\lambda)h_{356}^{\,c}/h_{356}$ for precisely the function $h_{356}=\lambda g_{-P,T}$ of private R356: complex conjugation of coefficients fixes $P$ and sends $T$ to $-T$. Here the symbol $c$ on a function denotes coefficient conjugation, distinct from the fixed torus scalar. Over the complex uniformization write $H_T(z)=\sigma(z-T)/\sigma(z+T)$. Its period multipliers are constants. Thus
$$
 L_b(z)=
 \left(\frac{H_T(0)}{H_T(z)}\right)^d
              \prod_{u\in\ker f_b}\frac{H_T(z+u)}{H_T(u)} .
$$
All period multipliers cancel. The formula has the prescribed divisor and value one at $O$, and each factor in the product is independent of the choice of lift of $u$. As a function of $u$, $H_T(P+u)H_T(0)/(H_T(u)H_T(P))$ has the divisor and origin value of $h$. We obtain an equality of algebraic values,
$$
                       L_b(P)=\prod_{u\in\ker f_b}h(u).          \tag{3}
$$

## Two horizontal norms on the actual angular labels

Write $H=\operatorname{Nm}_w h$ on $E_*$, and $q_e,q_f$ for its two quotient maps with kernels $\langle e\rangle,\langle f\rangle$. All following evaluations are nonzero and finite by the same nontorsion check. In the multiplicative group of the common marking field modulo $n$-th powers one has
$$
 \prod_{b\ne0}L_b(P)^{j(b)}
 =
 \prod_{a\ne0}
 \left(\frac{(\operatorname{Nm}_{q_e}H)(q_e(af))}{H(af)}\right)^{j(a)}
 \prod_{u\ne0}
 \left(\frac{H(ue)}{(\operatorname{Nm}_{q_f}H)(q_f(ue))}\right)^{j(u)} .
                                                               \tag{4}
$$
The exponents can be any integer lifts. Equation (3) first gives $L_b(P)=\prod_{x\in\langle e+bf\rangle}H(x)$. The common $H(O_*)$ disappears from (4) since $\sum_b j(b)=0\bmod n$. The remaining points are exactly $af+ue$ with $a,u\ne0$ and $a=bu$. Replacing $j(b)$ by $j(a)-j(u)$ and taking the two complete norms proves (4); their displayed denominators remove exactly the missing axis points. Formula (2) uses the inverse of this correction. Its separate $c^d$ factor disappears in the same quotient. Norms on an additional fixed old isogeny may be retained literally: $\operatorname{Nm}_s h_{P,T}$ is a scalar multiple of $h_{sP,sT}$ by its pushed divisor, the scalar being the norm evaluated at $O$. This proves compatibility with the same transported labels on the old sheets.

For comparison, R193 reads an additive sum of the weight-one values of $G$ with its actual two old operators. R140 expresses the first row in the study cohomology using the variable velocity $j(a)U_{\rm ar}(\delta aT_*)$ against the logarithmic derivatives of the fixed old torsion divisor, and the second with its original degree-three reference. Formula (4) is a multiplicative class with the fixed nontorsion marking $P,T$. The functorial torus construction alone has trivial action under geometric diamonds changing only the tame $\Gamma_1(548)$ generator with $P,T,A,B$ held fixed. Each pullback $G_b$, before the two original marked evaluations, transforms by $\chi_{-4}\chi_{137}$. A diamond with value $-1$ therefore kills the projection of the bare torus construction to that character in an odd-order additive or Kummer target. This character check concerns the universal unweighted lift; the signed old coefficients in a separate comparison at the specified marked points would have to be retained and matched. Neither a norm of arbitrary points nor vanishing of (1) against the centered weights proves equality of (4) with either original angular reading or lifting of Frobenius one level further.

Sources: the original marked one-motive and Kummer normalization in [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md) and [R116](R116-the-canonical-central-local-target-and-a-weaker-sufficient-comparison.md); the fixed function and scalar in private [R356](https://github.com/Rogerhu12/math-research/blob/b49bb4fe603178ee13f779e21ba9c84d86153651/topics/bsd-rank-two-sha-finite/Astra-Sha2-95751727-20261202/results/R356-marked-root-from-fixed-eightfold-splitting-cover.md) (proof blob f27a0b704102795df2ad2630676fe7a2908304b8); the extension criterion in [the lifting-depth note](../notes/the-lifting-depth-of-frobenius-on-the-original-generalized-jacobian.md); the actual old differential, reference, and star conventions in R140, R168, R175, R180 and [R193](R193-the-two-actual-angles-and-the-ordinary-derivatives-in-one-fourier-lattice.md).
