# A linear pole bound at every precision for the original Gaussian weight-zero digit

**已证明。** 固定 $X_0(32)$ 和每个许可的普通研究素数 $p$，令 $\mathcal A=E_{p-1}$ 为归一化 Eisenstein 级数。对任一深度 $a$，同一个有理函数可在所有原典范提升标记上计算 $E_{219}$ 完整一阶读数模 $p^a$。其分母只需 $\mathcal A^{J_{p,a}}$，其中
$$
       J_{p,a}=\left\lfloor {p+1\over p}
                         \left(a+{1\over p-1}\right)\right\rfloor .
$$
特别地 $1\le a\le p-2$ 时 $J_{p,a}=a$。分母的总次数至多 $4(p-1)J_{p,a}$；辅助素数、Hall 因子和类群标记均不进入这个界。证明保留了单位特征根的倒数及模 $p^a$ 的完整 Frobenius。这个次数界本身没有推出原带号总和非零。

## The fixed ordinary companion on the original curve

Write $X=X_0(32)$, $f=\sum_{n\ge1}a_n Q^n$ for the weight-two newform of $E_1$, and $\omega=f\,dQ/Q$. Choose the target differential so that the fixed parametrization pulls it back to $\omega$. We take a sufficiently large prime $p\equiv1\bmod12$ split in $\mathbf Q(\sqrt{-23})$ and outside the fixed exceptions for the signed elliptic construction. In particular $p$ splits in $\mathbf Q(i)$ and $\bar a_p^6\ne1$. Let $\alpha$ be the unit root of $x^2-a_px+p$, $\beta=p/\alpha$ its nonunit root, and $u=\alpha^{-1}=\beta/p$. On the ordinary locus consider the actual normalized series
$$
 {\cal G}(Q)=\sum_{j\ge0}\ \sum_{p\nmid n}
                          u^j\,{a_n\over n}Q^{p^j n}.
                                                               \tag{1}
$$
It has trivial diamond character and rational $p$-adic coefficients. Its $U_p$ eigenvalue is $u$ and its $Q\,d/dQ$ is the critical refinement $f-\alpha V_p f$. Indeed the coefficients of this refinement at $p^jn$, $p\nmid n$, are $\beta^ja_n$.

Coleman's Proposition 7.1 proves, for a CM form whose CM field splits at $p$, that the critical refinement has an overconvergent companion. More precisely, in the proof he constructs the slope-zero form $H$ of weight $2-k$ on $W_1$ whose $(k-1)$st theta derivative is the critical refinement, with zero constant term. For $k=2$ the derivative and constant term determine (1) in characteristic zero. The normalized ordinary eigenvalue in this weight is consequently $u$. His §2 defines $M_0$ on the wide open $W_1$ where $v_p(\mathcal A)<p/(p+1)$, using the primitive metric of the Hodge bundle. In particular (1) is analytic on every closed domain $X_t$ defined by $v_p(\mathcal A)\le t$, $0\le t<p/(p+1)$. The result descends from $\Gamma_1(32)$ by its trivial diamonds. [Coleman, *Classical and overconvergent modular forms*, §2 and Proposition 7.1, pp. 217–218, 230–231](https://wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf)

Here is also a direct check of the integral ordinary germ at every depth. For $m=p^a$ put $k_a=(p-1)p^{a-1}$. The actual Gaussian form $f_{k_a}=\theta(\psi^{k_a-1})$ has, for $p\nmid n$, the coefficients $a_n/n\bmod p^a$: for each Gaussian unit generator the inverse is congruent to its $(k_a-1)$st power. The summand with the conjugate generator yields $a_n/n$ after permutation of all ideals of norm $n$. At $p$ the unit root becomes $\alpha^{k_a-1}\equiv u\bmod p^a$ and the other root is divisible by $p^a$ since $k_a-1\ge a$. Also $\mathcal A^{p^{a-1}}(Q)\equiv1\bmod p^a$. Thus the weight-zero rational functions $f_{k_a}/\mathcal A^{p^{a-1}}$ have $Q$-expansion (1) modulo $p^a$, and are integral on the entire ordinary formal locus. Divisibility of their differences follows on that locus by induction from reduction and the injective expansion at $\infty$ on the geometrically connected ordinary curve. They give the same ordinary function (1) by the expansion principle. In particular (1) has ordinary norm one, since its coefficient of $Q$ is one. No estimate on a strict neighborhood follows from its $Q$-expansion alone.

## The integral norm on a strict neighborhood

Work temporarily at full level $32$ over an unramified coefficient ring containing $\mu_{32}$, using all components or a compatible connected component. Apply Katz's integral complementary lattices in weight zero: in their notation the numerical hypothesis of Theorem 2.5.1 is $n\ge3$, $k=0$, $p\ne2$. The complements to multiplication by $\mathcal A$ can be chosen over the unramified ring. They may be made equivariant for the fixed level group by averaging the splittings, since the factors of $|\mathrm{GL}_2(\mathbf Z/32)|$ are only $2,3$. Equivalently average the finite approximants before descent. In these complements the ordinary expansion is uniquely of the form
$$
                {\cal G}=\sum_{j\ge0} B_j/\mathcal A^j .
                                                               \tag{2}
$$
Here $B_j$ is a weight-$j(p-1)$ classical modular section and at $t=0$ belongs to its integral unramified lattice. Write $v(B_j)$ for its divisibility in this lattice, and put $v(0)=+\infty$. In particular every finite $v(B_j)$ is an integer. The same complements after scalar extension apply to every radius: if $v_p(r)=t$, Proposition 2.6.2 identifies integral functions with expansions $\sum r^j b_j/\mathcal A^j$ with integral $b_j$ tending to zero. The $B_j$ obtained on restricting from this radius agree with those in (2) by uniqueness at the ordinary radius. [Katz, *$p$-adic properties of modular schemes and modular forms*, Theorem 2.5.1, Lemma 2.6.1, Proposition 2.6.2 and §2.9](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf)

For rational $0<t<p/(p+1)$ choose a finite ramified extension only to realize $r$, and write $M(t)=\log_p\sup_{X_t}|{\cal G}|$. In the preceding basis one has
$$
                 M(t)=\max_j\{tj-v(B_j)\}.
                                                               \tag{3}
$$
To see explicitly that the integral model measures the geometric supremum, clear a coefficient denominator in the analytic function. The model in Katz §2.9 and Coleman §§1–2 is locally given by the inverse-Hasse coordinate $Y$ with $\mathcal A Y=r$. Near a simple Hasse zero its completed smooth-base parameter can be chosen to be $\mathcal A$ in a frame. After unramified extension this gives the equation $xY=r$; the special fiber for $t>0$ is reduced with equation $xY=0$. Away from the Hasse zeros the special model is smooth. Any section with nonzero reduction is nonzero on a smooth geometric point of some irreducible component, since the special fiber is reduced. Such a point lifts by formal smoothness, giving a point of unit absolute value for the section. If its reduction is identically zero, divide the section by the coefficient uniformizer; this is valid on the entire formal model by flatness. It follows that the integral lattice and the supremum unit ball agree. At $t=0$ use the smooth ordinary model. The radius-$t$ expansion theorem now gives (3), including after the extra scalar extension for another rational radius. Its right side is a maximum since the integral coefficients at that radius tend to zero after fixed denominator clearing. In particular $M(0)=0$, and convexity gives $M(t/p)\le M(t)/p$. This proves the needed convexity across all supersingular branches, with their common global norm.

On this same domain the weight-zero operator $U_p$ is $1/p$ times the sum over the $p$ noncanonical order-$p$ subgroups, with the given level transported. This also has the correct Fourier normalization $a_{pn}$ on the Tate curve. The Hodge height of the quotient by each noncanonical subgroup is the original height divided by $p$ when the original height is below $p/(p+1)$. This is Buzzard's Theorem 3.3, including the ordinary endpoint; it also follows by taking the inverse fibers of Coleman's canonical-subgroup Frobenius in (3.4). Hence at this radius the identity $U_p{\cal G}=u{\cal G}$ and the ultrametric triangle inequality give
$$
 M(t)\le1+M(t/p)\le1+M(t)/p,\qquad M(t)\le {p\over p-1}.
                                                               \tag{4}
$$
The unit eigenvalue creates no denominator; the contribution $1$ is the genuine $1/p$ in the trace. [Buzzard, *Analytic continuation of overconvergent eigenforms*, Theorem 3.3](https://www.ma.imperial.ac.uk/~buzzard/maths/research/papers/wild6.pdf)

Let $t$ tend upwards through rational values to $p/(p+1)$ in (3)–(4). Termwise this proves
$$
                   v(B_j)\ \ge\ {jp\over p+1}-{p\over p-1}.
                                                               \tag{5}
$$
For $j>J_{p,a}$ the right side is strictly greater than $a-1$, so integrality of the unramified valuations gives $v(B_j)\ge a$. Truncating (2) at $J=J_{p,a}$ gives one rational function
$$
   R_{p,a}={\sum_{j=0}^J \mathcal A^{J-j} B_j\over \mathcal A^J}
                   \equiv {\cal G}\pmod{p^a}
                       \quad\hbox{on the entire ordinary formal locus}.
                                                               \tag{6}
$$
Its finite numerator is integral and descends to the specified $X_0(32)$ by prime-to-$p$ averaging if full level was used. There is no division by the degree of the auxiliary ramified scalar extension: the $B_j$ in (2) were fixed on the original unramified lattice. The fixed horizontal divisor of $\mathcal A$ specializes simply to the supersingular divisor and has degree $4(p-1)$ on this coarse modular curve. Equation (6) therefore gives the asserted total pole-degree bound in characteristic zero. For $1\le a\le p-2$ the displayed floor is $a$. The bound does not require the numerator to avoid the divisor everywhere.

## Evaluation with the original CM markings

For the target or its cubic reference let $Z=\sum_i w_i\Phi(P_i)$ be the integral fully signed marked Gaussian point. The $w_i$ retain every required proper class and the full prime-to-$p$ Hall trace, both signed descending branches at $3$ and the $72$ descending branches at $73$ on the target, the complete nonhorizontal $q$ branches, and the original fixed $32$ orientations. Write the identity first before transporting the elliptic differential through a twist. Reduction at the study prime is ordinary and the CM conductors are prime to $p$, so these are actual canonical lifts. The integral point combination has $W=\log Z/p$ integral under the same nonanomalous study-prime hypotheses, without requiring integrality termwise before the Hall projection. The Frobenius $\phi$ acts on the local unramified coefficient ring and the exhibited $p$-adic weights are fixed by it. A quadratic differential-change factor, if applied later, must also be acted on by $\phi$.

Buium–Poonen Theorem 3.17(iii) gives the exact canonical-lift function with Fourier expansion $-u{\cal G}$, and their equation (4.8) gives the additive character $(\phi-pu)\log/p$. The identification holds on the entire allowed ordinary formal open by the expansion principle, or by analytic continuation from the cusp. The marked points do not reduce to the excluded $j=0,1728$, since the ordinary endomorphism algebra of each underlying curve is $\mathbf Q(\sqrt{-23})$. Thus (6) gives for all $a$
$$
                  (\phi-pu)W\equiv -u\sum_i w_iR_{p,a}(P_i)
                               \pmod{p^a}.
                                                               \tag{7}
$$
Here $\phi-pu$ is an integral automorphism on the finite unramified additive lattice: factor out $\phi$ and invert $1-pu\phi^{-1}$ by its integral geometric series. In particular (7) detects the native elliptic digit at its stated precision. For $a=1$ the explicit representative $G=\bar f_{p-1}/A$ has a simple pole at every supersingular point as shown by differentiating its full $Q$-expansion. Changing digit lifts in the native combination does not change the congruence when performed compatibly with its actual Hall orbits. [Buium–Poonen, *Independence of points on elliptic curves arising from special points on modular and Shimura curves, II: local results*, Compositio Math. 145 (2009), Theorems 3.5, 3.17(iii), 4.4 and (4.8)](https://doi.org/10.1112/S0010437X09004011)

The bound controls the single function tested at every point of the actual signed array. It does not bound the number of its traces over unrelated class fields, or force a value for a specified sum of the $q-1$ branches merely from the inequality $q-1>4(p-1)J_{p,a}$.
