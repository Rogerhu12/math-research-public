# The all-height exclusion for a small ramified binary discriminant

Use the binary sign $\delta$, its product $\Xi=\delta\varepsilon^b$ with an optional original outer sign, the stripped character $\xi=\Xi\lambda_p$ and $D_0=\operatorname{cond}\xi$ of [the single-prime defect-four criterion](R2119-a-single-exceptional-prime-with-ramified-binary-sign-and-either-parity.md). Let $D_2'=\operatorname{cond}(\delta)/p$; throughout $\delta$ ramifies at the original exceptional prime $p$.

**Theorem (proved).** With an absolute sufficiently small $c>0$, whenever $D_0\le c p^2/\log^4(2p)$ one has $j(E)\in\mathbf Z$ and, for every $\epsilon>0$,
$$ h(j(E))\ll_\epsilon p^{1+\epsilon}(1+D_0). $$
In fact the bound is $h(j(E))\ll_\epsilon p^{1+\epsilon}\min(p,1+D_0)$. There is no parity or dyadic-conductor restriction. Write $D_K$ for the absolute discriminant of the Cartan field. With $D_0$ taken for $b=1$ in the following consequences, one has
$$
 \begin{gathered}
 D_2'\asymp D_K D_0,\qquad D_2'\gg_\epsilon p^{1-\epsilon},\\
 D_0\le c p^2/\log^4(2p)\quad\Longrightarrow\quad
 \begin{cases}
 D_0\gg_\epsilon p^{1-\epsilon} & (h_K=1),\\
 D_2'\gg D_0 p^{(16/3+\eta)h} & (h_K>1),
 \end{cases}
 \end{gathered}
$$
where $h_K$ is the class number, $\eta>0$ is absolute and $h$ is any attained normalizer depth at $p$. Thus a small stripped product character for a varying field of class number greater than one forces the *other* stripped conductor to be very large. The constants need not be effective.

By [the near-quadratic first moment](R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level.md) with $n=2p$, the conclusion and the lower bound by an absolute positive constant for the positive-sign moment in the single-prime criterion extend to this range. Indeed the imposed types there are regular on both alternatives and the character has conductor prime to $p$. The only possible overlap with $2p$ is at $2$. The scale, character on the actual point and the nonzero first coefficient at a pole in that criterion are unchanged. This proves integrality throughout the stated range.

## A quantitative cuspidal line at the actual complex cusp

Write $G=\mathrm{PGL}_2(\mathbf F_p)$, $N$ for the nonsplit normalizer, and $\eta$ for either of its characters trivial on the torus. For every nontrivial additive character $\psi$ there is a regular cuspidal type $\tau$ with
$$ \operatorname{tr}_\tau(e_\psi e_\eta)\gg 1/p. $$
Here $e$ denotes the corresponding unitary orthogonal projection. Work in the ordinary unitary induced representation $I=\operatorname{Ind}_N^G\eta$ and take the unit delta section $v$ at the identity coset. Its $\psi$ projection has squared norm $1/p$, since the unipotent group acts freely on that coset. In the radial $\psi$-model, after multiplication by a common scalar and extending to both signs of $y$, it is $d(y)={\bf1}_{y=1}\pm {\bf1}_{y=-1}$ on $\mathbf F_p^\times$. The induced norm on this model is a fixed scalar multiple of counting norm, constant in $y$.

As in [the cross-ramification proof, §1](R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor.md), every noncuspidal radial function $h(y)$ has an extension of $(y/p) h(y)$ to all $y$ whose additive Fourier spectrum misses $B=\{u:(\frac{u^2-\nu}p)=-1\}$ with $\nu$ a nonsquare. Write $d'(y)=(y/p)d(y)$; its two coefficients are still unit signs. For $k\ne0$ the additive sum of $\psi(ku)$ on $B$ is $O(\sqrt p)$ uniformly. Indeed the transform of $(\frac{u^2-\nu}p)$ at $k$ is the Kloosterman sum $\sum_{x\ne0}\psi(k(x+\nu/x)/2)$, by counting $(u-t)(u+t)=\nu$ and using orthogonality. Apply Weil's bound. Since $|B|=(p+1)/2$, it follows that
$$
 \inf_{A\in\mathbf C}\sum_{u\in B}|A+\psi(u)\pm\psi(-u)|^2
        =2|B|+O(\sqrt p).
$$
Expand the square and subtract the squared absolute mean divided by $|B|$; the two required nonzero frequencies are $1,2$. For each $h$ use at the origin for $d'$ the same value as its spectrally restricted extension. Plancherel now bounds $\sum_{y\ne0}|d(y)-h(y)|^2$ from below by an absolute positive constant. Thus the squared mass of $e_\psi v$ on the cuspidal summands is $\gg1/p$.

Each occurring cuspidal type has $\dim\tau^\eta=1$. The central projector onto its summand has constant diagonal $(\dim\tau)/[G:N]$ on all coset delta sections, by transitivity and its trace. Its image on $v$ lies on the $\eta$ line. The squared contribution of that type to the preceding mass is therefore $(\dim\tau)/[G:N]$ times $\operatorname{tr}_\tau(e_\psi e_\eta)$. Since $\dim\tau=p-1$, $[G:N]=p(p-1)/2$ and there are $O(p)$ types, some type has the asserted trace. A determinant twist preserves this trace when the line is twisted with the type. The corresponding quantitative assertion for regular principal types of the specified parity follows from [R1947 §1](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) (one may choose a primitive character of order $p-1$ or $(p-1)/2$ according to parity and one of its conjugates). The binary sign contributes trace one. Choose the complex cusp first and then use the type of the positive-sign alternative in the defect-four criterion. This choice may differ from that used at a finite pole.

## The fixed-type multiplicity including a growing cuspidal place

Retain the vector-valued Petersson space of [the prescribed-type theorem](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md): $(M,R)=(p,2)$ or $(1,2p)$, $n=MR=2p$, the singular cusp frequency is $1/R$, and $X=2pD_0$ or $pD_0$. Put $\Gamma=\Gamma_0(M)$. The type is the tensor $\pi$ of the cuspidal types at $R$, times the scalar nebentypus at $M$; write $v=\sum_jv_j$ with $v_j$ orthonormal eigenvectors indexed by $(\mathbf Z/R)^\times$. For a holomorphic vector form $F$ write
$$ F(z)=\sum_m A_m(F)v_{m\bmod R}e(mz/R),\qquad h(z)=\langle F(Rz),v\rangle. $$
The sum omits nonunit classes modulo $R$. Only terms prime to $MR$ enter the Mellin functional $\mathcal L(F)$ of the prescribed-type theorem; it includes the factor two and the multiplying characters have absolute value at most one.

The scalar map $F\mapsto h$ is an isometry up to a squared-norm factor
$$
 c_R=[\Gamma:\Gamma_D]/R^2=\prod_{r\mid R}(1+1/r),\qquad
 \Gamma_D=\{\gamma\in\Gamma:\gamma\bmod R\text{ diagonal}\}.
$$
In fact the change $z\mapsto Rz$ identifies $\Gamma_0(MR^2)$ with the indicated diagonal subgroup, and contributes $R^{-2}$ to the integral of the unscaled scalar function. Coset averaging replaces $vv^*$ by identity since $\|v\|^2=\dim\pi$ and the average over the full projective product is scalar by Schur. The average over its projective special linear subgroup has the same value: $v$ is **fixed** by the full split diagonal group, which represents every determinant squareclass. This bypasses any splitting of the restriction to the special linear group. The binary sign causes no exception.

The scalar image is spanned by the normalized exact-type newforms $h_f$ before the twist at $M$, as in the full-type identification in §1 of that theorem. For the converse inclusion used for choosing an orthogonal basis, each exact-type form, pulled to the full marking by the split diagonal newvector, gives the corresponding intertwiner by its compact-group translates; pairing the vector intertwiner with the diagonal-fixed $v$ gives that same normalized scalar form. Equivalently the scalar image is Hecke-stable away from $MR$ by the full-projective finite-type construction (include the action of the determinant in the Hecke correspondence); its contained normalized systems are separated by the good Hecke eigenvalues. The isometry is injective and gives Petersson-orthogonal vector lifts $F_f$, $A_1(F_f)=1$. For every $\epsilon>0$ we have
$$ \|F_f\|^2\gg_\epsilon (MR^2)^{1-\epsilon}. $$
Indeed, Rankin--Selberg relates the normalized scalar norm to the index times $L(1,\operatorname{Ad}h_f)$ up to $p^{o(1)}$. The Euler corrections are bounded at the two prescribed primes (tempered, principal conductor one or supercuspidal), and the fixed-weight adjoint lower bound is $\gg_\epsilon (MR^2)^{-\epsilon}$, allowing the ineffective bound for dihedral forms; see Hoffstein--Lockhart, Theorem 0.2 and its fixed holomorphic weight remark, https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf . One can use the trivial-center twist at $M$ for the adjoint since it is unchanged.

For completeness set $y_0=R/(2X)$. Orthogonality of the $v_j$ and of distinct integer translations of the frequencies in a given component gives
$$
 \frac R{4\pi}\sum_m\frac{|A_m(F)|^2}m e^{-4\pi m y_0/R}
 =\int_{y_0}^\infty\int_0^1 \|F(x+iy)\|^2\,dx\,dy
 \ll (1+D_0)\|F\|^2.
$$
The covering multiplicity of the strip over $\Gamma\backslash\mathfrak H$ is $O(1+1/(My_0))$ by the bottom-row count in R1947 §2, applicable to vector-valued forms with unitary multiplier. Cauchy--Schwarz against the remaining exponential gives $\|\mathcal L\|^2\ll(1+D_0)\log(2X)/R$. Thus by Bessel
$$ \sum_f |L(f\otimes\xi,1)|^2/\|F_f\|^2\ll (1+D_0)\log(2X)/R, $$
where $f$ denotes the final trivial-center twist, so the scalars on the left are $\mathcal L(F_f)$. Unfolding the first-frequency Poincaré series against $F_f$ gives coefficient $R/(4\pi\|F_f\|^2)$, since $A_1(F_f)=1$. The positive-sign moment in the single-prime criterion is bounded below by a positive absolute constant for $D_0\le c p^2/\log^4(2p)$. Cauchy--Schwarz, restricted to its $t$ nonzero terms, gives
$$
 1\ll R^2\left(\sum_{L\ne0}\|F_f\|^{-2}\right)
                    \sum_f |L(f\otimes\xi,1)|^2/\|F_f\|^2,
 \qquad
 t\gg_\epsilon \frac{p^{1-\epsilon}}{(1+D_0)\log(2pD_0)} .
$$
Constants in the exponent $\epsilon$ may be rescaled. This yields growing multiplicity for either of the two choices of the $p$-type.

## Height and the single-prime exclusion

The single-prime criterion proves integrality. At its actual complex cusp the quantitative local calculation above gives $\kappa\gg1/p$ for one specified type with the appropriate sign. Apply [the short correspondence theorem](R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md) with $n=2p$, binary sign, this principal or cuspidal type, subgroup $S_3\times N_p$ and character the binary sign times $\varepsilon^b(\lambda_p\circ\det)$. Its pullback on the original curve is $\xi$. Substituting the multiplicity yields $h(j(E))\ll_\epsilon p^{1+\epsilon}(1+D_0)$, after adjusting $\epsilon$. Using $t\ge1$ as well gives the minimum in the theorem.

## The two conductors

By [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), the odd ramification of the Cartan field is supported on the binary sign. The prime $p$ itself is unramified in that field. At any other odd prime of simultaneous ramification the two inertia characters cancel. Thus the odd part of $D_2'$ is the product of the coprime odd parts of $D_K$ and of $D_0$ for $b=1$. Every quadratic dyadic conductor divides eight, proving the comparability with absolute constants.

If $h_K=1$, the absolute discriminant is bounded by the class number one theorem. For integral $J$, [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) then gives $1+h(J)\gg p^2$. With either choice of $b$, a conductor in the range of the theorem must therefore be $\gg_\epsilon p^{1-\epsilon}$ by the upper bound. Larger conductors already meet this estimate.

If $h_K>1$, any one of the two conductors in range gives integrality. Apply [the fixed saving below three eighths](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) at the single prime and depth $h$. The gcd of the pole orders is now zero by convention. Thus $p^{2h}\ll D_K^{3/8-c_1}$ with an absolute $c_1>0$. This gives $D_K\gg p^{(16/3+\eta)h}$ for a fixed $\eta>0$. With $b=0$ the hypothesis would be $D_2'\le c p^2/\log^4(2p)$, impossible for large $p$ by $D_K\le8D_2'$. With $b=1$ multiplication by the remaining conductor proves the assertion. In particular for class number greater than one we actually have $D_2'>c p^2/\log^4(2p)$.

The estimate for $b=1$ in this last case is a lower bound for the other conductor. There is no absolute upper bound for $D_K$ in this argument.
