# The common division projection and the exact primitive in the inert third coefficient

Use $E_0:y^2=x^3+1$, $\eta=dx/(2y)$, $f=2\sqrt{-3}\,37$, and one of the two original sources $j=1,3$. The result applies to every sufficiently large good inert $p$ in the [two-direction criterion](2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md). It identifies the primitive and the vertical correction that survive when evaluating the [three-term Fay formula](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md) on its actual local path.

Let $T=T_b$ range over the primitive $f$-torsion, $e_T=-w_j(b)^{-1}$, $a_T=\mathcal E_1^*(T)$, $r_T=(y+y_T)/(x-x_T)$, and $\lambda_p=e_{pT}/e_T$. In the original finite character $\lambda_p=-1$ at good inert rational $p$. We write $z$ for the Néron logarithm at $O$, $g=\zeta(z)$, and $b_p=[z^p]g$, of valuation $-1$. Let $C_p$ be the leading coefficient of the single-pole primitive used in the Fay formula. Write $E_k(P)=\sum_T e_T F_k^{\rm col}(P-T)$ and $\mathcal B_k(P)=\sum_T e_T E_{1,k}^{\rm col}(P-T)$. In the origin disc $E_k$ has exactly the translated-theta expansion in that formula.

## A single average on both the forms and their primitives

Set $A_p=p^{-2}\sum_{R\in E[p]}\tau_R^*$. All $p^2$ geometric translations are taken in characteristic zero. The distribution relations of Bannai, Furusho and Kobayashi give, for $1\le k\le3$,
$$
 A_p E_k(P)=\lambda_p^{-1}p^{-k} E_k([p]P),\qquad
 A_p\mathcal B_k(P)=\lambda_p^{-1}p^{-k-1}\mathcal B_k([p]P).
 \tag{1}
$$
In fact the untwisted distribution factors before dividing by $p^2$ are $p^{2-k}$ and $p^{1-k}$. Relabelling $pT$ supplies $\lambda_p^{-1}$ in both. Their Coleman integration convention gives $d\mathcal B_k=(-1)^kE_k\eta$. These formulas hold at supersingular good primes. [Bannai–Furusho–Kobayashi, Propositions 4.6, 4.7 and 4.9, Definition 4.10](https://doi.org/10.1215/00277630-2891995).

Take the raw affine addition coordinate $U$ on the universal vector extension, locally normalized so that $U=g(z)+h$ in the horizontal frame near $O$. In this frame $h$ is a constant along a horizontal section. The rational change under $[p]$ is $U\mapsto pU+g(pz)-pg(z)$, so $h\mapsto ph$. This follows as well from invariance of $dU+x\eta$. Translations by torsion are lifted through their unique torsion points in the vector extension. For $0\le d\le2$ put
$$
 \Omega_d=\sum_T e_T(U-a_T)^d r_T\eta.
$$
The complete Fay identities of the linked calculation give, by expanding in the indeterminate $h$,
$$
 \Omega_d=\sum_{i=0}^d\binom di i!\,h^{d-i} E_{i+1}\eta.       \tag{2}
$$
All coefficients in (2) are the fixed weighted translates of the corresponding coefficients in the single Kronecker section. Indeed multiplication of its generating series by $\exp(hv)$ gives (2), with $d!$ on the coefficient of $v^d$. This proves the translation statement for the whole differential in the degree-$d$ polynomial bundle. The form is regular over the unmarked $O$ in the regular local frame.

Define its raw depletion by
$$
 \Omega_d^\circ=\Omega_d-\lambda_p^{-1}p^{-d-2}[p]^*\Omega_d .
$$
Here $[p]^*$ pulls back coefficient polynomials as functions, including $h\mapsto ph$ and $[p]^*\eta=p\eta$. In (2) this replaces **each** $E_{i+1}$ by $(1-A_p)E_{i+1}$. Equivalently this is the same horizontal torsion-average complement on the entire polynomial-valued form. The statement specifies the raw linearization. In the usual cohomological logarithm convention the graded dual and the Tate twist enter the crystalline Frobenius formula separately. [Bannai–Kobayashi–Tsuji, Theorems 3.6 and 4.19](https://doi.org/10.24033/asens.2119).

## Exactness on the punctured special fibre

Remove the special-fibre divisor $\Gamma=E_0[f]$, after extending the unramified coefficient field to split its points. At a primitive mark $T$ trivialize horizontally using the torsion lift, with constant fibre coordinate $h_T=U(T)-a_T$. The coefficient-valued annular residue of $\Omega_d$ is $e_T h_T^d$. In the connection the change to horizontal coordinates is regular throughout this mark disc. At unmarked points every residue is zero. On the tube of $T$, the pullback of the horizontal frame at $pT$ takes its constant variable to $ph_T$. This follows from horizontality and evaluation at the canonical tame torsion lift. The pullback multiplies the scalar annular residue by $p^2$, since all $p^2$ geometric preimages of $pT$ lie in that tube. Thus the residue of $[p]^*\Omega_d$ there equals $p^{d+2}e_{pT}h_T^d$.

Every residue of $\Omega_d^\circ$ vanishes. The whole class is in the augmentation part for additive translations by $\Gamma$. For $\Omega_d$ this uses its complete translate expression and $\sum e_T=0$. For $[p]^*\Omega_d$ use that $p$ permutes $\Gamma$ in the pullback-translation identity. The localization sequence now makes $\Omega_d^\circ$ exact in rigid cohomology with these coefficients. Indeed proper $H^1$ has trivial finite translation action in the constant coefficient case. Filter the polynomial bundle by its degree. Each successive quotient is constant, hence translations act unipotently on its proper cohomology by the long exact sequence. A finite group acting in characteristic zero with this filtration acts trivially. This argument applies to the specific polynomial connection in (2).

## The two Taylor terms on the original path

Set $P_i=(-1)^{i+1}(1-A_p)\mathcal B_{i+1}$ and
$$
 \mathcal P(z,h)=\sum_{i=0}^2\binom2i i!h^{2-i}P_i(z).
$$
At fixed $h$ its horizontal differential is precisely $\Omega_2^\circ$. The normalization in (1) specifies the Coleman primitives, including their integration constants. A change by a horizontal constant polynomial would have no effect on the coefficients below.

The original regularized path is $h(z)=-b_pz^p$. The depletion preserves the *joint* reduction of the original three terms. Indeed at degree $kp-1$ the extra term from (1) is the original coefficient times $\lambda_p^{-1}p^{kp-1-k}$. Through this range the degree-$k$ Fay coefficient is a sum of $r_T(g-a_T)^{k-1}$ divided by $(k-1)!$. Its valuation is at least $-(k-1)$, since the only nonintegral relevant Laurent coefficient of $g$ is $b_p$. The additional factor $b_p^{3-k}$ still leaves the extra term of strictly positive valuation for $p>5$.

The chain rule in the characteristic-zero local coordinate therefore yields the exact residual identity
$$
 \boxed{\quad
 \frac{h_{3,j}^{1/p}}{C_p^2}
 =\overline{\ 3p[z^{3p}]\mathcal P(z,-b_pz^p)
       +p b_p[z^{2p}]\,(\partial_h\mathcal P)(z,-b_pz^p)\ } .
 \quad}                                                     \tag{3}
$$
Specifically, $d\mathcal P(z,h(z))/dz=(\Omega_2^\circ/\eta)(z,h(z))-pb_pz^{p-1}\partial_h\mathcal P(z,h(z))$. The bar in (3) is taken on the whole expression. The leading factor $3p$ multiplies a coefficient of a primitive whose denominator can contain $p$. The second term records the vertical motion of the chosen regularized path.

Formula (3) evaluates the original sufficient coefficient on explicit canonical exact representatives. It puts every degree and every primitive in the common $1-A_p$ part. The resulting horizontal question is whether these two primitive terms, evaluated together at one of the two fixed rank-two markings, have nonzero residue for infinitely many inert primes.