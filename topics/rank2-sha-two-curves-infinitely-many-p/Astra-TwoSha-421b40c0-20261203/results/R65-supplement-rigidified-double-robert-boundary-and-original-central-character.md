# The rigidified double Robert boundary at the actual central tame character

Let $a=137$, $b=219$, $D=ab$, $K=\mathbf Q(i)$, $F=K(\sqrt a,\sqrt b)$, and $E/K:y^2=x^3-x$. All Abel sums below use the original $O$ and all functions at poles use the leading coefficient in $t=-x/y$. Write $R_d$ for the genuine functions of [the original rational Coleman construction](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). The [original complete convolution](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) gives
$$
 H(X)=R_a(X+\operatorname{div}R_b)=R_b(\operatorname{div}R_a-X),
 \qquad H(0)=U=(514881482+2972521\sqrt D)^{-15360}.
 \tag{1}
$$
Evaluation on a divisor always uses its multiplicities. $R_d(-z)=R_d(z)^{-1}$ and $R_d(T_0+z)=R_d(z)^{-1}$ for the actual common $T_0=(0,0)$. Statements about $p$ below exclude the fixed exceptions in R65 and the finitely many prime divisors of the tame degrees. At ordinary split $p$ choose generators $P\in E[\bar\pi]$, $Q\in E[\pi]$, and put $k_h=F(E[p^h])$. Work in $k_1$ for the two first tame rows, adjoining a fixed splitting field for the marks if a pointwise evaluation requires it. Galois-invariant products descend. A tensor product with $\mathbf Z_p$ is understood for sums with Teichmüller weights. The displayed identities of unprojected rational functions are ordinary multiplicative identities in characteristic zero.

## The fixed half-divisors and their exact joint rational function

Write $A_d=(\operatorname{div}R_d)_+$, $A_d^-=[-1]_*A_d$, $n_d=\deg A_d$, so $\operatorname{div}R_d=A_d-A_d^-$. In the explicit formula of the complete convolution, the support of $A_d$ has the description $2\sum_v[\tau_v(\mathcal C+v)]$, where $v$ ranges over Gaussian units modulo $d$, written as points of $E[d]$, and $\tau_v=\chi_d(Nv)$, after using the common signed dyadic convention of its final section. Indeed $r_d=2(\delta_{\mathcal C}-\delta_{-\mathcal C})*V_d$ and $\tau_{-v}=\tau_v$. The odd parts cancel in the Abel sum, by $v,-v$, and the dyadic part is zero since $\sum_v\tau_v=0$. The latter is the nontrivial quadratic character of the finite Gaussian unit group, by surjectivity of norm on each split or inert quadratic residue algebra at the odd factors. In particular $n_d=2|(\mathbf Z[i]/d)^\times|$ is even. There is therefore a unique $g_d$ with
$$
 \operatorname{div}g_d=A_d-n_d[O],\qquad
 (t^{n_d}g_d)(O)=1,\qquad R_d(z)=g_d(z)/g_d(-z).
 \tag{2}
$$
For the last equality compare divisors and limits at $O$, using $R_d(O)=1$ and even $n_d$. The rigidification also proves that the nontrivial tame quadratic action for $d$ interchanges $g_d(z)$ and $g_d(-z)$. The other independent quadratic action fixes them.

The two relative Miller evaluations are the very same rational function
$$
 V(X)=\frac{g_a(X+A_b)}{g_a(X)^{n_b}}
     =\frac{g_b(A_a-X)}{g_b(-X)^{n_a}}.
 \tag{3}
$$
For generic $X$, apply Weil reciprocity to $g_a(z)$ and $g_b(z-X)$ at their disjoint divisors, and then extend the identity of rational functions. In particular (3) holds at all nonzero $p$-primary points. The following identities simultaneously keep the original $O$ values and the mixed evaluation:
$$
 \boxed{\ \frac{V(X)}{V(-X)}
              =\frac{R_b(X)^{n_a}}{R_a(X)^{n_b}},\qquad
 (1-\sigma_a)(1-\sigma_b)V(X)=H(X).\ }
 \tag{4}
$$
The group-ring action in the second formula uses additive notation for multiplication, and $\sigma_a,\sigma_b$ change the respective square roots on coefficients. To prove the first formula directly write $\check g(z)=g(-z)$ and $e_d=(g_d+\check g_d)/2$, using additive notation over $\mathbf Z[1/2]$. Write $\langle A,B\rangle_X=A(X+\operatorname{div}B)$, a bilinear pairing. Simultaneous negation of its two functions gives its value at $-X$. The difference for $g_a,g_b$ is consequently $\langle R_a,e_b\rangle_X+\langle e_a,R_b\rangle_X$. In $\operatorname{div}e_b=(A_b+A_b^-)/2-n_b[O]$ the unsigned mark sum is invariant under translation by $T_0$. Pairing opposite translates against $R_a(X+z)$ cancels them exactly: on the full unsigned divisor all orbits have two points and equal multiplicities, with no sign constant. Thus the first term is $-n_b R_a(X)$. The other term, after reciprocity, is $-n_a R_b(-X)=n_aR_b(X)$. Multiplying the displayed bilinear decomposition by two is an identity of integral divisors and evaluations, so at worst a constant sign is lost by division. At $X=O$ the order of $V$ is $n_an_b$, even, since the two odd tame supports are disjoint. Thus both sides of the first formula in (4) have limit one, which fixes the sign. The second formula in (4) follows immediately from the rigidified quadratic action and bilinearity, in the ordinary integral multiplicative group. It is equivalent to $e_{\chi_D}V=H/4$ in additive notation. In particular the two projections in (4) concern different pieces of this *same* fixed function.

Let $w_u=[u]^{-1}$, $u\in\mathbf F_p^\times$, and $C_d(S)=(p-1)^{-1}\sum_u w_u R_d(uS)$ for either of the two CM lines. The one-line central reading of (3) is exactly
$$
  \frac1{p-1}\sum_u w_u V(uS)
       =\frac{n_a C_b(S)-n_b C_a(S)}2.                 \tag{5}
$$
This follows by substituting $u\mapsto-u$ and using (4). The two actual R65 $p^{1+\delta_d}$ divisibilities thus transfer to (5) on the same line. On the conjugate line they also transfer since complex conjugation exchanges the lines, takes $R_d$ to its fixed $[-i]$ translate on arguments as in the complete convolution, and the central character turns the rescaling of the generator into a unit. In contrast, the actual double reading $\sum_{u,v}w_uw_v V(uP-vQ)$ kills the odd part of (4) term by term under simultaneous negation and has $\chi_D$ component $\tfrac14\sum_{u,v}w_uw_v H(uP-vQ)$. More intrinsically it is the Weil evaluation of $G_{a,P}=\sum_u w_u g_a(z+uP)$ at $\operatorname{div}G_{b,Q}$, with both sources in the same integral module. Constants have zero evaluation on both resulting divisors. No divisibility of this double reading follows from (5).

## Exact re-centering cost

Put $Z_S=\sum_u w_u[-uS]$, $A_{d,S}=\sum_u w_u(A_d-uS)$. Both have degree zero, and
$$
 \operatorname{div}G_{d,S}=A_{d,S}-n_d Z_S,\quad
 G_{d,S}(O)=(p-1)C_d(S)/2,\quad
 \operatorname{AJ}(Z_S)=-(p-1)S,\quad
 \operatorname{AJ}(A_{d,S})=-n_d(p-1)S.                 \tag{6}
$$
For the Abel sums one reduces the weights modulo $p$ on the point $S$ of order $p$, so $w_u u=1$ there. The equality at $O$ follows by odd projection of $g_d$ and (2). In particular moving only the pole sum back to $O$, or making the positive weighted sum separately principal, costs exactly one factor $p$, independently of whether the two displayed $O$ values have $p^3$ roots. Indeed its nonzero Abel class has order $p$ over the field $k_1$, and normalized Miller functions with divisors $p([-uS]-[O])$ supply the integral correction. More explicitly their weighted sum $M_S$ has $\operatorname{div}M_S=p Z_S$ and leading value one at $O$ in multiplicative notation, since $\sum w_u=0$. Hence $pG_{d,S}+n_d M_S$ has divisor $p A_{d,S}$ and value $p(p-1)C_d(S)/2$ at $O$ in additive notation. This performs each separate re-centering, without asserting that the product of the two separate costs is a minimum on a surface. The corrected divisor still has degree zero, so reciprocity with it still kills scalar constants. At a single unaveraged primitive point $S_h$ of order $p^h$, moving $[S_h]-[O]$ alone has exactly the analogous cost $p^h$.

## The two-coordinate cycle before and after rational equivalence

For comparison take $P_h,Q_h$ primitive in the opposite $p^h$ lines, $X_{uv}=uP_h+vQ_h$, and $u,v$ running over $(\mathbf Z/p^h)^\times$. Use the genuine inverse weights $(uv)^{-1}\bmod p^h$ in expressions killed by $p^h$. At $h=1$ these agree with the actual two central Teichmüller coefficients on the corresponding torsion tensors. The first moment $\sum(uv)^{-1}X_{uv}\otimes H(X_{uv})$ is zero by simultaneous negation and evenness. In the ordered, separately labeled tensor product one has the exact second moment
$$
 \sum_{u,v}(uv)^{-1}(uP_h)\otimes(vQ_h)\otimes H(X_{uv})
              =P_h\otimes Q_h\otimes U^4\qquad(\chi_D(p)=-1).       \tag{7}
$$
The scalars cancel and the full double-primitive norm on every layer is $U^4$ by [the genuine norm calculation](../../Astra-ShaPair-4ec5e805-20261203/results/R24-original-cross-unit-orbit-and-integral-beilinson-flach-lattice.md). The tensor in the two marked cyclic groups and $k_h^\times/\mu(k_h)$ has order $p^h$ for all sufficiently large such $p$. To check nondivisibility of $U^4$ even in $F^{\rm ab}$ modulo torsion, note that $F$ is fixed, its unit lattice is finitely generated, and $U^4$ is a fixed nontorsion unit. Outside finitely many $p$ it is not a $p$th power in $F$. If $x^p=U^4$ in $F^{\rm ab}$ then $[F(x):F]=p$ by irreducibility of the prime binomial, and normality forces $\mu_p\subset F(x)$, impossible for all large $p$. A root-of-unity multiplier can first be absorbed by adjoining a suitable root of unity within $F^{\rm ab}$. Finally $k_h^\times/\mu(k_h)$ is free abelian, by the unit and principal-ideal sequence. Formula (7) is an assertion about the separately recorded coordinates of the actual points.

To compare it with the genuine surface, keep the two copies of $E$ in order and consider over $k_h$ the rectangular zero-cycle
$$
 T(A,B)=([A]-[O])\boxtimes([B]-[O]).
$$
It is separately additive in $\mathrm{CH}_0(E\times E)$, by linear equivalence on each curve and the external product. Push the principal divisor $[A+B]+[O]-[A]-[B]$ on $E$ forward by the diagonal morphism, then use the separate additivity and the two axis classes. This gives $T(A,B)+T(B,A)=0$. Pushing this equality forward by $(\alpha,1)$, for any endomorphism $\alpha$ defined over $k_h$, and applying the same alternating identity to $A,\alpha B$, gives
$$
                    T(\alpha A,B)=T(A,\alpha B).                       \tag{8}
$$
The two true CM lines have scalar actions of $i$ equal to $r,-r\bmod p^h$, with $2r$ invertible. Taking $\alpha=i$ in (8) and using that $p^h$ kills the rectangle gives $T(P_h,Q_h)=0$ in the actual $\mathrm{CH}_0(E\times E)$ over this finite field of definition. The same is true of every $T(uP_h,vQ_h)$ with its specified coefficient $H(X_{uv})$. Thus even the natural surface rational equivalence has already discarded the ordered nonzero tensor in (7). On a single curve this defect can also be checked from the principal divisor of $(x-x(P_h+Q_h))/(x-x(P_h-Q_h))$: it has leading coefficient one at $O$, zero Abel sum and ordered CM quadratic moment $4P_h\otimes Q_h$. A theory which retains that leading tensor must specify extra rigidified data and prove compatibility with its allowed principal relations.

## The actual symbol at $O$

There is one way to keep both $O$ values bilinearly without evaluating on a degree-zero divisor: specialize the symbol $\{G_{a,P},G_{b,Q}\}$ at the regular point $O$. Modulo $p^h$, use integer representatives of the two separate Teichmüller projections in the symbols. At $O$ neither translated Miller function has a zero or pole. Specialization therefore gives the actual cup of $C_a(P),C_b(Q)$ times $((p-1)/2)^2$, by (6).

For $\chi_D(p)=-1$ this cup vanishes in $H^2(k_h,\mu_{p^h}^{\otimes 2})$ for every $h$, independently of any enhanced central divisibility. Each entry here is the original first tame unit restricted to $k_h$. At primes away from $p$ both units yield unramified Kummer classes, hence their cup is zero. At a place above $p$, local duality makes $H^2(k_{h,w},\mu_{p^h}^{\otimes 2})$ a free rank-one $\mathbf Z/p^h$ module on which the decomposition group over $K$ acts through the cyclotomic character. Indeed $\mu_{p^h}\subset k_h$ and the local Brauer invariant on $H^2(\mu_{p^h})$ is unchanged by field automorphisms. The two entries have characters $\chi_a[\bar\psi]$ and $\chi_b[\psi]$, with the brackets denoting the Teichmüller action on their respective first-layer generators. Their product divided by the cyclotomic character reduces modulo $p$ to $\chi_D$, by the determinant identity on $E[p]$. At either prime of $K$ above $p$, the decomposition group surjects on the unramified quadratic extension cut out by $\chi_D$. An element of negative sign acts through two scalars differing by a unit of $\mathbf Z/p^h$, so the cup is zero there as well. There are no real places. Choosing a generator of $\mu_{p^h}$ over $k_h$ identifies the target with the usual degree-two Kummer group, and the Brauer–Hasse injection makes the global cup zero. For $h=1$ this is already the statement over the full first tame field $k_1$. The comparison uses the whole symbol specialized at the original $O$. Neither its vanishing nor the unquotiented norm (7) bounds the two distinguished global indices from above.
