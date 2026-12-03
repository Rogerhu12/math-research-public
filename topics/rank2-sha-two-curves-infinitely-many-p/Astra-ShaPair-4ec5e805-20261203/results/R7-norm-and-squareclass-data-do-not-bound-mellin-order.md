# Fixed norm identities and central squareclasses do not bound the primitive Mellin order

**已证明。** This is a comparison of proposed inputs, not a counterexample to the question about the two original curves. From the fixed actual unit in [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md), construct other fixed rational units satisfying all its prime-to-conductor norm identities and the same quadratic Galois labels. Every nonzero positive central coefficient and highest critical coefficient stays nonzero, and the central coefficients retain rational-square comparisons with the unchanged references. Nevertheless their primitive Mellin orders increase by two at every sufficiently large inert prime. The new units change the primitive divisor at 73 and cannot replace the exact source in R2–R6.

## An operator on actual rational units

Put $I=\mathbf Q(i)$ and
$$
 \beta=-3-8i,\quad \bar\beta=-3+8i,\quad a=-3,\quad b=-8,\quad
 N\beta=73,\quad \gamma=\beta/\bar\beta=(-55+48i)/73.
$$
For a rational function $R$ with $R(O)=1$ on a Gaussian CM curve define
$$
 {\cal S}_\beta R=\frac{[\beta]^*R}{R^a([i]^*R)^b},\qquad
 {\cal S}_{\bar\beta}R=\frac{[\bar\beta]^*R}{R^a([i]^*R)^{-b}},
 \qquad {\cal T}R=({\cal S}_{\bar\beta}{\cal S}_\beta R)^{73}.
 \tag{1}
$$
All exponents are integers. These are actual rational functions over the same coefficient field, and the operations commute with Galois over $I$.

Let $\alpha$ be any primary Gaussian integer allowed in R6, prime to $2\cdot137\cdot219$. The degrees of its isogeny and of $[\beta]$ are coprime. The square of these commuting isogenies is Cartesian: the induced map to the fiber product has degree one because the kernels intersect trivially. Norm base change gives
$$
 \operatorname{Norm}_{[\alpha]}[\beta]^*R
   =[\beta]^*\operatorname{Norm}_{[\alpha]}R,
$$
and likewise for $\bar\beta$ and $i$. Thus if $R$ satisfies
$\operatorname{Norm}_{[\alpha]}R=R^{\sigma_\alpha}$, so do all functions in (1), for the entire original set of allowed $\alpha$.

The marked functions $R_d$ in R6 also satisfy $R_d(P+T_0)R_d(P)=1$, by $v(P+T_0)=-v(P)$ and $F_d(-Y)=F_d(Y)^{-1}$. This holds for $R_*$ since $[i]T_0=T_0$, and says $\operatorname{Norm}_{[1+i]}R_*=1$. Coprimality of 73 and 2 shows that (1) preserves this dyadic identity too.

The functions and inverses are integral units on the formal disk outside fixed primes. Pullback enlarges the fixed tame torsion support by factors above 73. These functions are genuine norm-fixed Coleman units at all sufficiently large inert primes.

## Exact change of the original Mellin function

Fix such a $p$, put $N=p^2-1$, and keep one invariant logarithm and one Fourier period on the same curve throughout. Let $M_R(U)$ be the primitive locally $\Phi$-analytic Mellin function of the weight-one tame component, $\Phi=\mathbf Q_{p^2}$.

For $\xi\in\mathbf Z[i]$ prime to $p$, invariant differentiation and the Fourier kernel give
$$
 \mu_{[\xi]^*R}=\xi[\xi]_*\mu_R,\qquad
 M_{[\xi]^*R}(U)=\xi\exp(NU\log\langle\xi\rangle)M_R(U).
 \tag{2}
$$
Multiplication by $\xi$ commutes with the tame projector. In particular $M_{[i]^*R}=iM_R$, since $\langle i\rangle=1$. Hence
$$
 M_{{\cal T}R}(U)=73^2
 \{\exp(NU\log\langle\beta\rangle)-1\}
 \{\exp(NU\log\langle\bar\beta\rangle)-1\}M_R(U).
 \tag{3}
$$
Both logarithms are nonzero: the kernel of the logarithm on the units of the finite unramified field $\Phi$ consists of roots of unity, whereas the algebraic numbers $\beta,\bar\beta$ have complex norm 73. Each factor has a simple zero at zero. Therefore
$$
 \operatorname{ord}_0M_{{\cal T}R}=\operatorname{ord}_0M_R+2.
 \tag{4}
$$
Iteration gives arbitrarily many additional zeros at all sufficiently large inert primes simultaneously. In particular, applying this to R6 gives order at least four at every such prime.


## Highest critical coefficients

Write $h_n(R)=[z^{n-1}]D\log R$ in the invariant logarithm. The chain rule gives
$$
 h_n({\cal S}_\beta R)=(\beta^n-a-bi^n)h_n(R).                   \tag{5}
$$
The conjugate formula holds for $\mathcal{S}_{\bar\beta}$. For every integer $n\ge2$ the multipliers are nonzero: $|\beta|^n=73^{n/2}\ge73>|a|+|b|=11$ in the complex embedding. Thus every nonzero original highest critical coefficient stays nonzero. At indices $n=1+Np^r$, however, the multipliers have the two arithmetic zeros displayed in (3). Characteristic-zero nonvanishing in (5) does not bound the Mellin order by three.

## Positive central coefficients and rational squareclasses

The central coefficients here are the fixed CM-period coefficients $\kappa_n$ of the weight-one marked section in [R4](R4-e219-e3-matched-central-squareclasses-and-original-row.md). We compute them for the transformed functions, without relabeling them as the original primitive Hecke values.

The prime-to-$p$ isogeny $[\beta]$ at the CM point extends to its actual étale isogeny branch after adjoining its fixed tame division labels. The original target labels lift uniquely étale locally; their full $\beta$-preimages supply the source labels. This construction works also when 73 divides the original conductor. Its period-coordinate angular multiplier is $\gamma=\beta/\bar\beta$ and its differential multiplier is $\beta$, so its action on $qX^n$ is $\beta\gamma^n$. The $[i]$ branch is the explicit isomorphism between parameters $t$ and $-t$ in $y^2=x^3-d^2x+t$. It acts on $qX^n$ by $i(-1)^n$.

Consequently the central multiplier of $\mathcal{S}_\beta$ is
$$
 B_{\beta,n}=\beta\gamma^n-a-bi(-1)^n
 =\begin{cases}
       \beta(\gamma^n-1),&n\text{ even},\\
       \bar\beta(\gamma^{n+1}-1),&n\text{ odd}.
   \end{cases}                                                 \tag{6}
$$
The conjugate multiplier is obtained by conjugating this expression. For $m=\lceil n/2\rceil$ their product is
$$
 B_{\beta,n}B_{\bar\beta,n}
 =73(2-\gamma^{2m}-\gamma^{-2m})
 =73\left(\frac{\gamma^m-\gamma^{-m}}i\right)^2.
$$
Since $\gamma\bar\gamma=1$, the number
$$ K_n=73\,\frac{\gamma^{\lceil n/2\rceil}
                         -\gamma^{-\lceil n/2\rceil}}i $$
is rational. It is nonzero for $n\ge1$: the only roots of unity in $I$ are $\pm1,\pm i$, and the displayed $\gamma$ is none of them. The final exponent 73 in (1) gives the exact identity
$$ \widetilde\kappa_n=K_n^2\kappa_n\quad(n\ge1).                 \tag{7} $$
Every nonzero positive central coefficient is retained. At the first transverse coefficient $K_1=96$, so its fixed nonzero value remains a unit outside finitely many primes.

Keep the original references $E_1$ or $E_3$ unchanged. If
$\kappa_n^{(d)}=C\lambda^{1-4n}R_n^2\kappa_n^{(b)}$ as in R4–R5, the transformed coefficient has the same square form with the rational root $\widetilde R_n=K_nR_n$. This is the algebraic identity (7), not an assertion that the transformed function is a primitive Hecke eigenform.

For $M=p+1$ and $n=jM$, one has $\gamma^M=1$ in the residue field because $\gamma^p=\gamma^{-1}$. Thus $\gamma^{n/2}=\gamma^{-n/2}$ there and $K_{jM}\in p\mathbf Z_p$. The original roots lie in $p\mathbf Z_p$, so the new roots lie in $p^2\mathbf Z_p$. All short-weight square congruences in R5 still hold, now with both sides zero. Their lowest nonzero digits are not preserved.

The physical first-division row verifies this directly. With $[\beta]_{\rm T}$ the Teichmüller lift of $\beta\bmod p$, reindexing its complete finite Fourier sum gives
$$
 H({\cal S}_\beta R)
   =\{\beta[\beta]_{\rm T}^{p-1}-\bar\beta\}H(R).
$$
Indeed $H([\beta]^*R)=\beta[\beta]_{\rm T}^{p-1}H(R)$, while $H([i]^*R)=-iH(R)$. The factor in braces is divisible by $p$, since $\beta^p=\bar\beta$ modulo $p$. The conjugate factor has the same property. Thus the transformed row gains at least two powers of $p$, as required by the vanishing digits.


## Exact scope

Together, the following properties permit Mellin order at least four at every sufficiently large inert prime: one fixed rational norm-compatible unit, all the prime-to-conductor norm identities of R6, its dyadic norm identity, the two quadratic Galois labels, nonzero highest critical coefficients, nonzero positive central coefficients, their rational-square comparisons with unchanged references, and a fixed transverse derivative that is a unit outside finitely many primes.

The construction increases the 73-part of the torsion divisor and introduces multipliers vanishing at the original arithmetic point. It fails the exact original-source requirement. In the global Iwasawa comparison these are nonunit multipliers, not the single unit permitted in the maximal-minor identity of R2. Nor does it preserve equation (12) of R6 for the original primitive Hecke value.

The original curves and their usual Tate–Shafarevich groups have not changed. Replacing their source by the transformed unit gives no conclusion about their primary groups. The missing frequency theorem must use information distinguishing the original primitive source from these transforms. This result rules out an inference from the listed norm and characteristic-zero nonvanishing properties alone; it leaves the original question open.
