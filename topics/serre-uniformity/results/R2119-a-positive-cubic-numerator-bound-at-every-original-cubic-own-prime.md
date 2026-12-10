# A positive cubic numerator bound at every original cubic own prime

Let $E/\mathbb Q$ be non-CM, $J=j(E)$, and let $p>37$ be an exceptional nonsplit-normalizer prime of this curve. Write $K$ for its actual Cartan quadratic field and $D=|\operatorname{disc}K|$. Suppose $3\nmid v_p(J)$. Define

$$
 A_+^{(p)}=\prod_{\substack{q\ge5,\ q\ne p\\v_q(J)>0,\ 3\nmid v_q(J)}}q .

$$
For every $\epsilon>0$ and every sufficiently large such $p$, uniformly in the original curve and its field,

$$
                         \sqrt D\,A_+^{(p)}>p^{\,1-\epsilon}.                 \tag{1}

$$
The hypotheses allow both possible Cartan inertia images at $p$, all dyadic and triadic types, all external quartic inertia and arbitrary rational denominators. In particular a negative valuation of $J$, even one prime to three, contributes nothing to the left side. For a fixed field the constants in the nonintegral argument are effective; the uniform moving-field bound uses Siegel. The assumed own valuation concerns $J$, not $J-1728$.

## 1. Conductor on the original curve

In the nonintegral branch the residual image is the full nonsplit normalizer: the proper residual possibility already forces integral $j$ by Le Fourn–Lemos, Theorem 1.2, also recalled in [Furio–Lombardo, Theorems 1.3 and 1.5](https://arxiv.org/abs/2305.17780). Thus the use of the full-image character results below follows from the original hypotheses. A true pole of an exceptional curve lies away from $p$; its projective inertia is trivial. At $p$ we are in the additive potentially supersingular cubic branch: $v_p J=3v_p(c_4)-v_p(\Delta)$ and the possible semistability defects at $p>3$ give defect three or six exactly when this valuation is not divisible by three. Use the own-prime classification of [R1743](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md). Then $p=2\bmod 3$. In the notation $T=\mathbb F_{p^2}^{\times}/\mathbb F_p^\times$, $n=p+1$, write $\lambda:G_K\to T$ for the actual projective rotation. The two possibilities are full inertia and cube inertia. In the latter $n=3d,\ 3\nmid d$, and the actual local exponent $B$ is $1\bmod d$ and $0\bmod3$ in the orientation of R166.

Let $\xi$ be a faithful character of $T$. At full inertia take the prime-to-$p$ ring conductor $c$ of $\xi^2\lambda$. At cube inertia take the ring conductor $c$ of $\vartheta\lambda$, for $\vartheta$ of order three. The latter character is unramified at $p$. Since $3\Vert n$ in the latter case, $\vartheta$ is faithful on the order-three subgroup. Both choices kill the order-two subgroup.

For $q\ge5,\ q\ne p$, an original potentially good curve attains good reduction over a tame extension of inertia degree $12/\gcd(12,v_q\Delta_{\min})$. The order of the resulting finite geometric inertia is preserved on $E[p]$: its kernel of reduction modulo $p$ is pro-$p$. Projectivizing can remove only the central sign on this geometric inertia. Thus there is an element of order three exactly when $v_q(J)\not\equiv0\bmod3$. Such a valuation is positive. The order-three subgroup persists on passage to $K$ of degree two. Conversely every external projective inertia *over $K$* has only the possibilities $1,2,3$; at these tame places this follows from the possible defects $1,2,3,4,6$. Potentially multiplicative reduction gives trivial projective inertia here: the possible unipotent has order $p$ and the normalizer has order prime to $p$. Therefore the support of $c$ away from $6p$ is exactly the support of $A_+^{(p)}$, each with exponent one. At a split prime the two unit characters are inverse, so one counts a single rational ring-conductor factor.

For clarity about the absolute small factors, the projective inertia **over $K$** at every external place is cyclic in $T$ and has order $1,2,3$. For potentially good reduction, an element there lifts to a finite-order automorphism of the good special fiber fixing its origin; its order divides $1,2,3,4,6$, with a square or cube central in the last two cases. This holds also for the exceptional geometric automorphism groups in characteristics two and three. Consequently the restriction of the chosen character to local units at $2,3$ has exponent dividing three. At 2 it kills principal units, at 3 unramified it kills $1+9\mathcal O_{K,3}$, and at 3 ramified the cube map carries $1+\mathfrak p^2$ onto $1+\mathfrak p^4$ by the local logarithm. Since $9\mathcal O_{K,3}=\mathfrak p^4$ in that case and the character is trivial on rational units, these give a uniform rational ring-conductor bound. For the split case apply this at both factors. Thus

$$
                     A_+^{(p)}\mid c,\qquad c\le18 A_+^{(p)}.                \tag{2}

$$

## 2. A single conductor at the cube-inertia prime

Put $M=Dc^2$. We show, for every $\delta>0$, that at any sufficiently large cube-inertia prime

$$
                    p\gg_\delta M^{1/2+\delta}
                  \quad\Longrightarrow\quad J\in\mathbb Z .                \tag{3}

$$
Here and below a sufficiently large implied comparison constant is allowed. For $p=1\bmod4$ (3) is [R226, Theorem 226.1](R226-two-primary-types-and-separated-conductor-thresholds.md). We treat $p=11\bmod12$, where that theorem and [R249, §7](R249-cm-rank-zero-through-real-quadratic-induction.md) previously retained the opposite two-primary conductor $b$. Write $T_0=T^3$. Choose precisely

$$
                 \theta=\xi^{6l}\quad(l\bmod n/6).

$$
Its order divides $d$, and $\theta$ kills the involution of $T$. For each regular $\theta$ of order $>2$, use both actual characters $(\theta\vartheta^{\pm1})\lambda$. At $p$ their matched parameter is $\theta$, because $(\theta\vartheta^{\pm1})^B=\theta$. By R214 and [R226 (226.1)](R226-two-primary-types-and-separated-conductor-thresholds.md), the exact external conductor of both is **$c$**. The [R213](R213-actual-depth-zero-uniform-central-nonvanishing.md) test with this conductor and (3)'s numerical hypothesis gives a nonzero central value for each needed parameter and sign. The estimates are uniform in the parameters. The actual rank-zero quotient follows for order $>4$ by R172/R181 and for order four including its CM possibility by R249. Order three cannot occur because $3\nmid d$. R87 and R69/R72 at the same $M$ also give the actual finite cubic Steinberg quotient, as recorded specifically in R226 §3. These choices are made for the same curve; there is no common nonvanishing requirement on a single newform for different parameters.

At a hypothetical original pole choose its one physical cusp, residue embedding and frequency $a\ne0$. Its residue characteristic $\ell>p+1$ is prime to $p(p^2-1)$. The integral row argument of R169/R181 makes the specified rows of each of those actual finite quotients zero at this one embedding. Use the coordinates of [R174](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md): $k=\mathbb F_{p^2}$, $\tau^2=z$ nonsquare, additive character $\psi$, and

$$
 A_{T_0}(y)=\sum_{t:\,[t+\tau]\in T_0}\psi(ty).

$$
Combining the two genuine rows gives, by (174.7), for every $b\ne0$,

$$
 \sum_{Nw=ab}\theta(w)\psi(-\operatorname{Tr}(\tau w))
                  A_{T_0}(N(w-a)/a)=p\,1_{a=b}.                            \tag{4}

$$
For $\theta=1$ or the quadratic determinant character the same formula holds: the nontrivial additive row kills the one-dimensional summand in the virtual Steinberg formulas, and the two old Steinberg row zeros give the full remaining row. This is the degeneration proved in R174 §7 and [R177 §7](R177-weil-parity-obstruction-and-complete-cuspidal-row-ideals.md). Also $A_{T_0}(a)=0$ follows from (174.4) and the same two Steinberg zeros. One does not discard the frequency at zero.

Let $H=\ker(N:k^\times\to\mathbb F_p^\times)$. On a generator of $H$ the indices of the preceding $\theta$'s are $-12l\bmod n$, hence they give exactly all characters of $H/\mu_{12}$. Use a basepoint on each nonzero norm shell, choosing $w=a$ when $b=a$. Its $\theta$-value in that case is one, and in every other case the right side of (4) is zero. Ordinary cyclic Fourier inversion on the shell gives

$$
 \sum_{\kappa\in\mu_{12}}\psi(-\operatorname{Tr}(\tau w\kappa))
           A_{T_0}\big(N(w\kappa-a)/a\big)=p\,1_{w\in a\mu_{12}}
                        \qquad(w\in k).                                    \tag{5}

$$
The case $w=0$ uses $A_{T_0}(a)=0$. In the integral Weyl basis $D_w$ of R177 let $P_{T_0}=|T_0|^{-1}\sum_{t\in T_0}K_t$. Expanding the coefficient of each $D_w$ as in (177.14), with the twelve rotations in (5), now gives

$$
                          P_{T_0}\sum_{\kappa\in\mu_{12}}D_{a\kappa}=0.      \tag{6}

$$
The projector has rank two over this actual residue field by the integral direct-summand argument R177 §§2–3. Its row space is stable under the full abelian torus. Over an algebraic closure it contains a nonzero torus eigenrow. The finite displacement lemma in [R2092, complete proof B](R2092-simultaneous-physical-characters-and-the-original-eisenstein-conductor-directions.md) rules out (6) for all sufficiently large $p$, uniformly in $\ell$. Explicitly one can use the twelve-point bound $p>(2000\cdot145^5 259^3+1)^4$ from [the matching-external-inertia theorem](R2119-only-the-matching-external-inertia-bounds-a-nonintegral-original-curve-at-large-full-additive-primes.md): its lattice proof allows **any** twelve nonzero coefficients, including all ones. This contradiction proves (3). At fixed $K$ the Pi and Steinberg estimates before Siegel give the effective hypothesis $p\gg_{K,\delta} c^{1+\delta}$ instead.

At **full** own inertia [the matching-external-inertia theorem](R2119-only-the-matching-external-inertia-bounds-a-nonintegral-original-curve-at-large-full-additive-primes.md) gives the same implication (3) with $c$ as in §1, including $p=11\bmod12$; its proof uses the nontrivial twelve-term projection, whereas (5) at cube inertia uses the trivial one and requires the old Steinberg constant mode. Thus for nonintegral $J$ either actual inertia gives $p\ll_\delta(\sqrt D\,c)^{1+2\delta}$. Substitution of (2), with $\delta$ chosen small in terms of $\epsilon$, gives (1).

## 3. The integer input and overlap

If $J$ is integral it cannot be a rational cube, since $3\nmid v_p J$. When $K\ne\mathbb Q(\sqrt{-3})$, [R2086 (2086.1)](R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md) gives $D A\gg_\delta p^{4-\delta}$ with $A$ the product over $q\ge5$ of all non-three-divisible valuations. Integrality gives the exact identity $A=pA_+^{(p)}$. Hence $D A_+^{(p)}\gg_\delta p^{3-\delta}$, more than is needed after taking a square root and using $A_+^{(p)}\ge1$. When $K=\mathbb Q(\sqrt{-3})$, [R2092 (2092.3)](R2092-simultaneous-physical-characters-and-the-original-eisenstein-conductor-directions.md) gives $Q_{\rm pole}Q_+>p^{1-\delta}$. Here $Q_{\rm pole}=1$ and the oriented $Q_+$ divides $A_+^{(p)}$. This finishes (1) on all original inputs.

The integer bounds just used were already proved. For a nonintegral input (2086.1) can include arbitrarily large negative-valuation factors, and (2092.3) includes the actual active poles. R2087 had a near-linear window under an identification of the Cartan field with the two-division sign field. R2096 A uses a specified dyadic inertia and includes the odd denominator radical. The present statement uses none of these restrictions and the cube-inertia argument removes the $b$ in the older simultaneous $bc$ threshold when $p=11\bmod12$. The discriminant and positive numerator radical can both vary, so the conclusion gives no absolute bound without further input.
