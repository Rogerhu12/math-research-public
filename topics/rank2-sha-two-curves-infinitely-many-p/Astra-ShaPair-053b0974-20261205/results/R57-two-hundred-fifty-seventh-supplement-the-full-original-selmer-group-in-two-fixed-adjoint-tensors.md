# R57.257 — The full original Selmer group in two fixed six-dimensional adjoint tensors

**Status.** Intermediate result. Neither endpoint of this topic is proved. The isomorphism below retains the whole usual original Selmer group; the two certified nonzero central values belong to its complementary constituents. The original curves, their ranks, the rank-zero donor certificates, and the prior fixed algebraic-cycle/logarithm statements are used from the registered R195, R199 and R238, with the full-excess warning of R244 and R252 retained.

Let $K=\mathbf Q(i)$, $E_1:y^2=x^3-x$, $E':y^2=x^3+3x$, and $E_t:y^2=x^3-t^2x$. For each of the two pairs $(d,b)=(137,411),(219,73)$, put $A=E_d, B=E_b$. Write $T_X=T_pX, V_X=T_X\otimes\mathbf Q_p$, and take $p>3$ split in $K$, outside the fixed bad primes. We use arithmetic Frobenius and $\omega_p$ for the cyclotomic character. For a discrete quotient of a stable lattice we use the Bloch–Kato condition propagated from the rational finite condition at every place. This convention gives the usual $p$-primary Selmer group for an elliptic curve.

There is an isomorphism of actual discrete Selmer groups for every sufficiently large prime $p$, including the inert primes,
$$
 \operatorname{Sel}_{\rm BK}\!\left(\mathbf Q,\;(T_B\otimes\operatorname{ad}^0 T_{E'})\otimes\mathbf Q_p/\mathbf Z_p\right)
 \ \simeq\ \operatorname{Sel}_{p^\infty}(A/\mathbf Q).
 \tag{1}
$$
It preserves the entire ground group, including its quotient by the Mordell–Weil contribution. The proof uses two fixed, independently certified central values of weight four. It gives no upper bound on the right side beyond the ones already proved for the original arithmetic problem.

## The integral representations

Write $\psi$ for the Gaussian character of $E_1$ in the fixed study embedding, so $\psi\psi^c=\omega_p|_{G_K}$. Let $\theta$ be the quartic character for $E'$ used in R195 and R199, with $\psi_{E'}=\psi\theta, \theta^c=\theta^{-1}$ and $\theta^2=\chi_{-3}|_{G_K}$. On $G_K$ one has $\chi_b\chi_{-3}=\chi_d$. The choice between the two rational quadratic characters of opposite discriminant restricts identically on $G_K$. For use over $\mathbf Q$ the fundamental odd discriminants $D=137,-219$ give $V_A=\mathrm{Ind}_{K}^{\mathbf Q}(\psi\chi_D)$.

At an odd split prime the two CM lines in each elliptic Tate lattice are integral direct summands, by the idempotents of $\mathbf Z_p[i]\simeq\mathbf Z_p^2$. The trace-zero matrices split as the diagonal line spanned by $[i]$, carrying $\chi_K$, and the two off-diagonal matrix units exchanged by conjugation. On the latter pair the characters over $K$ are $a=(\psi/\psi^c)\theta^2$ and $a^{-1}$. Tensoring with $T_B|_{G_K}$, one obtains three conjugate pairs of free rank-one direct summands. The diagonal pair induces $T_B\otimes\chi_K\cong T_B$, with integral intertwiner $[i]$. On the other pairs the two inducing characters can be chosen as
$$
 \psi\chi_b a^{-1}=\psi^c\chi_d,\qquad
 \psi\chi_b a=\psi^3\chi_d\,\omega_p^{-1}.
$$
Each pair descends integrally by swapping a basis with its actual complex conjugate. This proves
$$
 T_B\otimes\operatorname{ad}^0T_{E'}\simeq T_B\oplus T_A\oplus T(W_d),
 \qquad W_d=\mathrm{Ind}_{K}^{\mathbf Q}(\psi^3\chi_D)(-1).\tag{2}
$$
An integral basis of a rank-one CM Tate lattice suffices for the displayed identifications. All three pairs are actual direct summands, so there is no projection by a residual Hecke congruence denominator.

## Integral descent at inert study primes

The representation and usual Bloch–Kato assertion extend to all sufficiently large $p$ without an ordinary or signed convention at an inert prime. Here is an integral construction, independent of residual-lattice uniqueness. On the full normalized tensor
$
 \mathcal T=T_B\otimes T_{E'}\otimes T_{E'}(-1)
$
let $J_i$ be the CM endomorphism $[i]$ in slot $i$. Complex conjugation changes the sign of each $J_i$, so $J_1J_2$ and $J_1J_3$ are commuting, $G_{\mathbf Q}$-invariant involutions. For $p>2$ the four projectors
$
 e_{a,b}=\frac{(1+aJ_1J_2)(1+bJ_1J_3)}4,\qquad a,b\in\{1,-1\},
$
are integral and have rank two. This can be checked after the finite faithfully flat coefficient extension adjoining $i$; there they cut out the four pairs of opposite CM signs. The projector $e_{+,+}$ gives $(+,-,-),(-,+,+)$, hence the $A$ pair; $e_{-,-}$ gives the all-equal signs, hence $W_d$.

The swap of slots 2 and 3 fixes these two images and interchanges the other two images. Its $+1$ eigenspace is $T_B\otimes\operatorname{Sym}^2 T_{E'}(-1)$, identified with the trace-zero tensor by the perfect Weil pairing. Its remaining rank-two summand is $T_B\otimes\chi_K$, and $[i]$ on $B$ gives its integral identification with $T_B$.

For clarity, the $A$ summand is the original Tate lattice, not just an unspecified lattice in its rational representation. Over $L=\mathbf Q(i,\sqrt b,\sqrt d,s)$, $s^4=-3$, transport the three slots and the target to $T_pE_1$ by the geometric isomorphisms $f_{\sqrt b},f_s,f_s,f_{\sqrt d}$. They preserve the Weil pairings. Write $\pi_A=e_{+,+}$, let $F_0$ contract slots 1 and 2 by the Weil pairing, and let $I_0$ insert its canonical inverse bivector in these slots. In a symplectic frame, that bivector is $e_1\otimes e_2-e_2\otimes e_1$ divided by $\langle e_1,e_2\rangle$, with the natural Tate twists. Then
$
 F_0 I_0=2,\qquad F_0\pi_A I_0=1.
$
For the second equality, after adjoining $i$ each target CM line retains just one of the two bivector terms under $\pi_A$, and its contraction is $1$. Set
$
 F=J_A F_0\pi_A,\qquad I=\pi_A I_0(-J_A).
$
It follows on both CM lines that $FI=1$ and $IF=\pi_A$. These maps descend to $\mathbf Q$: on $G_K$ the two equal $s$-slot characters contribute $\theta^2$ and $\chi_b\theta^2=\chi_d$, while complex conjugation gives a factor $-1$ from the two $s$-slots and another $-1$ from $J_A$. Thus $F,I$ are actual inverse integral maps between $\pi_A\mathcal T$ and $T_A$ for every odd $p$. Faithfully flat descent verifies the assertion also when $p$ is inert. The remaining image $e_{-,-}\mathcal T$ is an actual stable lattice in the fixed rational cubic system, to which Kato's theorem for any stable lattice applies. This proves (2) for all odd $p$ as an integral decomposition, with the same fixed bad-prime exclusions as above. The later ordinary local table remains restricted to split study primes.

## The two central values

Let $g_0=\theta_{\psi^3}$ be the weight-four newform of level 32 and trivial character. Its Hecke character has conductor $(1+i)^3$. Its classical coefficient $a_n$ is the sum of $x(x^2-3y^2)$ over $x^2+y^2=n$, $x$ odd, $y$ even, $x+y\equiv1\pmod 4$. Indeed every ideal prime to 2 has a unique such primary generator. Pairing with its conjugate gives the real coefficient, including the self-conjugate cases. See Fité–Kedlaya–Sutherland, *Sato–Tate groups of some weight 3 motives*, §4.2, for the identification of this particular cubic character and newform. [Author copy](https://math.mit.edu/~drew/conm13350.pdf#page=15)

The primitive quadratic twist $g_d=g_0\otimes\chi_D$ has level $N=32d^2$. At an odd prime dividing $d$ its two unramified inducing parameters both acquire a conductor-one twist. At 2 the twist is unramified. Its coefficients are the indicated $a_n\chi_D(n)$, with the Kronecker character equal to the product of Legendre symbols $(n/l)$ over $l\mid d$. The self-dual functional equation has sign $+1$ in both cases. This follows either from the twist sign $w(g_0)\chi_D(-32)$ or from the exact Fricke fixed-point check below. For the latter observation, the self-dual weight-four Fricke eigenform evaluated at $i/\sqrt N$ must be zero if its functional-equation sign is minus.

Put $c=2\pi/\sqrt{N}$. Splitting the Mellin integral at its Fricke fixed point and using $\Gamma(2,x)=(1+x)e^{-x}$ gives
$$
 L(g_d,2)=2\sum_{n\ge1}\frac{a_n\chi_D(n)}{n^2}(1+cn)e^{-cn}.
$$
The accompanying [exact certificate](../scripts/fixed-adjoint-cubic-certificate.py) uses integer and rational arithmetic only. It proves
$$
 916085/10^6<L(g_{137},2)<916086/10^6,\qquad
 7252213/10^6<L(g_{219},2)<7252214/10^6.\tag{3}
$$
For details, it obtains a rational interval for $\pi$ by Machin's identity and alternating arctangent sums, and brackets $\sqrt{32}$ by integer square roots at scale $10^{45}$. Alternating Taylor sums through degrees 17 and 16 bracket $e^{-c}$. With $L=12000$, it propagates interval endpoints and each signed summand outward. There are at most $\tau(n)\le2\sqrt n$ ideals of norm $n$; each has coefficient bounded by $n^{3/2}$. Thus $|a_n|\le2n^2$. The absolute central-value remainder is bounded by $4\sum_{n>L}(1+cn)e^{-cn}$; the Fricke fixed-point remainder is bounded by $2\sum_{n>L}n^2e^{-cn}$. Both sums are bounded by the geometric-series formulas in the script. The exact fixed-point interval omits zero before its sign is used for the central-value formula.

## The local conditions and the extra factors

With cohomological Deligne conventions, Kato's $V(f)$ is dual to the covariant compatible system $U_f$ with arithmetic Frobenius polynomial $1-a_\ell X+\ell^{k-1}X^2$, for a rational newform of trivial character. For $k=4$, $U_f^*(2)\cong U_f(-1)$. Hence Kato's critical coefficient $V(g_d)(2)$ is precisely $W_d$. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, §14.1 and Theorem 14.2(2), pp.234–235, for the trivial character over $\mathbf Q$, proves that its discrete Bloch–Kato Selmer group is finite at every place and is zero at all but finitely many places for **any stable lattice**. The start of §14 announces and §15 carries out the CM case. The convention at good $p$ is the crystalline finite condition, and outside $p$ is the unramified rational condition propagated to the quotient. [Kato](https://www.numdam.org/item/AST_2004__295__117_0.pdf#page=119)

Apply this result using (3). Apply it also in weight two to the fixed rank-zero $B$, using the previously registered nonzero central values for $E_{411}$ and $E_{73}$ in R195. Direct sums commute with the kernels against inertia or $B_{\rm cris}$, with passage to the image in the discrete quotient, and with the global localization conditions. Equation (2) therefore proves (1) after the two finite sets of exceptional primes are removed. The rational finite groups of the two spectators are zero at every good study place. At finite $p^h$ one may take inverse images of the same discrete local conditions. Once the two discrete spectators are zero, the only extra global terms in their $p^h$-Selmer groups would come from global $H^0(\mathbf Q,W/T)/p^h$; these vanish at sufficiently large $p$. For example at a fixed good prime $r$, the Weil absolute values of the Frobenius eigenvalues of every weight-one normalized constituent are $\sqrt r$, so the rational nonzero numbers $\det(1-\mathrm{Fr}_r)$ are $p$-adic units outside a finite set. This gives the same identification at every $h$ with those propagated conditions. No equality with an arbitrarily selected balanced or relaxed condition has been used.

## The center and its definite trilinear functional

For the three weight-two forms of $B,E',E'$, the full normalized tensor has, in addition to (2), a second $V_B$ from the scalar endomorphisms. At the classical center its complex $L$-function factors into two copies of $L(B,1)$, one $L(A,1)$, and $L(g_d,2)$, prime by prime with their complete local factors. All four summands are self-dual in unitary normalization, so the two copies of the $B$-factor give square root number $+1$ at every place. At each odd unramified place the other two factors have root number $+1$; if $l\mid d$ both are conductor-one quadratic twists of two unramified Satake parameters of determinant one. Their local root numbers agree by multiplicativity of epsilon factors, so again the product is $+1$. At infinity weight two and four give signs $-1,+1$. The original elliptic factor has sign $+1$ for both $d$, as in the original packet; the other sign was independently certified in (3). The product formula then gives the unique negative finite sign at 2. Consequently the local trilinear dichotomy selects the definite quaternion algebra of discriminant 2. For the place 2 we use the all-residue-characteristic theorem in Prasad, *Relating invariant linear form and local epsilon factors via global methods*, Theorem 2 (with the dichotomy recalled in §1), not just the original odd-residue-characteristic calculation; [author's preprint](https://arxiv.org/pdf/math/0512151). Its full central trilinear period is zero because $L(A,1)=0$. This locates the classical test on the actual six-dimensional constituent; substituting the nonzero high-weight spectator by itself would remove the arithmetic target.

## The Chow projection onto the elliptic constituent

The maps $F,I$ constructed above are induced over the fixed 2-power extension $L$ by the Poincaré divisor, the geometric elliptic isomorphisms and the degree-one Künneth projectors (the origins provide the latter). Averaging these correspondences over $\operatorname{Gal}(L/\mathbf Q)$ gives rational correspondences over $\mathbf Q$, with only fixed 2-primary denominators. Their cohomological actions on the $A$ pair are still $F,I$, since those actions already descend; on the other constituents the projection to $A$ is zero. This is also a projection of the full tensor, including its scalar summand.

A rational homologically trivial codimension-two cycle on the fixed triple therefore projects to the Kummer class of a rational point of $A(\mathbf Q)\otimes\mathbf Q$. The correspondence gives a degree-zero divisor class on $A$ and commutes with the étale Abel–Jacobi map. For the original two independent Mordell–Weil points a strict algebraic-coefficient combination with zero elliptic logarithm is zero, by the analytic subgroup argument of R238 (for rational coefficients one can use injectivity of the local elliptic logarithm modulo torsion). A derivative of a varying family can have $p$-adic coefficients; no finite fixed algebraic cycle representing such a derivative has been identified here. Equation (1) retains the full divisible Tate–Shafarevich contribution and supplies no proof of nonzero projection of such a derivative.

## What the four ordinary local conditions see at the actual weight

Take the connected line of each of the three ordinary elliptic Tate modules to have sign $+$ and Hodge–Tate degree one, with $\mathbf Q_p(1)$ of degree one. All three curves have good reduction and the same Gaussian CM type at a chosen split study place. The normalized tensor has one Tate twist $(-1)$. In the balanced condition the selected tensors have at least two connected slots. In the condition dominated by a given slot the connected line in that slot is selected. These are statements about the four actual local subrepresentations in the weight $(2,2,2)$ fiber.

On $W_d$ the signs are $(+,+,+),(-,-,-)$, of degrees $2,-1$. The four selections therefore all give the same line $W^+$ of degree two. Its local $H^1$ is finite in the Bloch–Kato sense. Indeed a one-dimensional crystalline line of Hodge–Tate degree two has $H^0=H^2=0$ and a one-dimensional filtered tangent space; the local Euler formula and Bloch–Kato dimension formula give dimension one for both $H^1$ and $H^1_f$. The opposite line has $H^1_f=0$. This proves that any global class finite at the other places and satisfying one of those four local conditions has zero projection to $W_d$ in rational cohomology, by (3) and Kato. In particular the nonzero central value of the cubic companion cannot supply a singular component on any of these four ordinary specializations.

On $V_A$, the signs are $(+,-,-),(-,+,+)$, of degrees $0,1$. The balanced condition and either condition dominated by an $E'$ slot select the second line, the ordinary finite condition of $A$. The $B$-dominated condition selects the first line. Its local $H^1$ is the complementary singular line. Here the étale ordinary line has nontrivial unramified Frobenius at the study place, since its unit root has complex absolute value $\sqrt p$, and the same holds for its dual twist. Thus the two local $H^1$ lines are each one-dimensional. For an $A$-class finite away from $p$, global duality pairs its localization at $p$ trivially with the localization of $A(\mathbf Q)\otimes\mathbf Q_p$. The latter spans the finite line because a rational nontorsion point has nonzero elliptic logarithm. The line is its own annihilator under the self-dual local pairing from the Weil polarization. Hence the $B$-dominated projection onto $V_A$ has zero localization. If it comes from a single rational fixed classical cycle, the preceding Chow calculation shows that its global projection also vanishes. No argument here applies that last fixed-cycle assertion to a derivative of a varying family.


## Verification and precise scope

The script `../scripts/fixed-adjoint-cubic-certificate.py` was executed by the original-cycle reviewer with Python 3's standard library and exited with code 0 (native session 42685, approximately 20:27–20:29 UTC on 2026-12-09; exact start/end seconds were not recorded). The complete output was:

```
137: 916085/1000000 < L(2) < 916086/1000000
219: 7252213/1000000 < L(2) < 7252214/1000000
```

The parameters are `SCALE = 10**45` and `LIMIT = 12000`; the script SHA-256 is `9729b5a89fa5b7b6eddf4b020f47b918cf1848e471fe5d589bfb8d8aba54baf1`. The main session read the complete proof and script, checked the outward rounding and both tail formulas, and independently read Kato's original §§8.3,14.1–14.2, the cubic-character identification in Fité–Kedlaya–Sutherland §4.2, and Prasad's all-residue-characteristic Theorem 2. The explicit integral $F,I$ construction was independently checked by both mathematical reviewers; it avoids an assumption that arbitrary stable lattices are homothetic. These are exact interval certificates for two fixed complex values, not tests at new successful study primes.

The four ordinary selections above are used only after projecting onto the unique $A$ and $W_d$ constituents. On the two copies of $B$ in the full eight-dimensional tensor an ordinary selection can be a graph between the scalar and trace-zero summands; no direct-sum assertion about that graph is made. No claim here transports the vanishing of the ground $W_d$ Selmer group to auxiliary ramified extensions. Those extensions require their own local and global control. In particular neither a trace-zero projection nor a nonzero $W_d$ central value proves a bound on the full usual $\operatorname{Sha}(A/\mathbf Q)[p^\infty]$.
