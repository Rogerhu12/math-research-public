# The complete nonscalar Fourier return on the three rank-two first characters at 109

Set $\ell=109$, $K=\mathbf Q(\sqrt{-3})$, and $E_B:y^2=x^3+B$. Three first characters belonging to rational curves of rank two occur in a single split Weil module on $E_1$. This note computes the full endpoint after Fourier transformation and a quadratic shear. Fourier inversion in the shear parameter returns each original endpoint with an explicitly nonzero factor. In the trivial character the two orders of these operations give both old coordinates. This accounts for the old logarithm separately from the three original endpoints.

## The finite module in one theta space

Start with the central, nonzero $E_{16}$ test $V$ with the good vacuum at $\ell$, normalized by $V(0)=1$. Here is an existence and normalization argument which does not require an equation for its divisor. The curve has the conductor-27 model $y^2+y=x^3$. Its newform is $\eta(3z)^2\eta(9z)^2$, the normalized cusp form in the one-dimensional space of weight two and level $27$. The Mellin integral on the positive imaginary axis is strictly positive at $s=1$. Use the Hermitian class and old test for $\varphi_{16}$ in [Yang, Theorems 2.6 and 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). Class number one reduces the compact torus integral to the value at the origin of the projected test. The finite factors away from $3$ may be taken spherical, in particular at $\ell$. The associated unary theta function in the additive variable is a section on the CM elliptic curve. Indeed the rational Weyl shifts fixing its finitely many local waves contain an ideal lattice of $K$; translation by that lattice gives the reduced theta multipliers by the product formula. This lattice can be chosen maximal at the good split prime $\ell$: input its self-dual good lattice there and clear only the other local denominators. The Hermitian parameter can likewise be chosen an $\ell$-unit by multiplying by a $K$-norm. Using class number one, rescale to the fixed lattice of $E_1$; the resulting integral degree $d$ is prime to $\ell$. Pull back by an integer prime to $\ell$ to arrange even degree and trivial semicharacter. The construction with the same reduced multipliers is described explicitly in [the scalar-five example](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). The finite compact character projectors are algebraic theta-group operators. The nonzero origin functional on their image therefore also admits an algebraic vector in the rigidified section space. Fix such a $V$, retaining the spherical component at $\ell$ and its compact old characters. This argument specifies a common frame up to a fixed choice; no absolute period comparison for the other curves is needed below.

Choose a generator $\lambda$ of a prime over $\ell$. In degree $D=d\ell$ write $I_\lambda V(z)=V(\lambda z)$, and likewise for $\bar\lambda$. The odd-order theta group above $E[\ell]$ is nondegenerate in degree $D$ because $\ell\nmid d$. Use its two isotropic subgroups $E[\lambda],E[\bar\lambda]$. The first has the descent splitting on $I_\lambda H^0(E_1,\mathcal O(d[O]))$. Choose generators of the two groups and compatible lifts so their commutator is $\zeta=\zeta_\ell$. For the generator $P$ of the second subgroup put
$$
 u_t=T_{tP}I_\lambda V,\qquad t\in\mathbf F_\ell .
$$
On these columns the first subgroup acts by the distinct characters $x\mapsto\zeta^{xt}$, and the second acts by translation. They are independent. Tensoring the same construction with the whole degree-$d$ space gives the full degree-$D$ space by dimension. Thus the operators below are actual finite operators on sections. Their matrices use this fixed basis at every study prime. We write $\delta_0=u_0$, and identify a function on $\mathbf F_\ell$ with its coefficient vector in the $u_t$.

Let $\chi$ be the primitive sextic character on $\mathbf F_\ell^\times$ oriented by the relative finite Hecke character of $E_{16\ell}$ at the chosen split place, with the coefficient-function convention just used. Reversing the split marking replaces $\chi$ by its inverse everywhere. Relative to the common diagonal multiplier on $\delta_0$, the five functions
$$
 f_e(t)=\mathbf1_{t\ne0}\chi(t)^e,\qquad 1\le e\le5,
$$
give the first characters for $E_{16\ell^e}$. To check the marking, the ratio of the CM characters of $E_{16\ell^e}$ and $E_{16}$ is the $e$-th power of the sextic Kummer character for $\ell$. In the split model the diagonal group acts on the unit orbit by multiplication, so it reads exactly this local character. At $2$, $\ell$ is a cube in $\mathbf Q_2$ and a square in its unramified quadratic extension ($\ell\equiv5\bmod8$). At $3$, $\ell\equiv1\bmod9$ is a sixth power. At every other place away from $\ell$ the compact data agree; the good test is spherical. The infinity type is fixed. A further everywhere unramified finite character with trivial infinity type is trivial by class number one. Finally $\chi$ is trivial on the six global rotations since $36\mid108$. Each displayed function belongs to the same global rotation block as $V$. In particular the origin evaluations vanish for $e=1,3,4$, by the central torus formula and the rank-two records (nonvanishing of the complex central value would imply rank zero).

For clarity, in increasing order of $e$ the actual Cremona labels are $320787d1,h1,f1,e1,g1$, with the common prefix $320787$ understood. The ranks are respectively $2,0,2,2,0$. The recorded minimal equations are $y^2+y=x^3+a_6$ with respective $a_6=27,2970,323757,35289540,3846559887$; their positive short coefficients are $16(4a_6+1)$. See the [pinned allgens rows](https://github.com/JohnCremona/ecdata/blob/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allgens/allgens.320000-329999) and [the complete twist-coset certificate](2026-12-09-three-rank-two-first-characters-in-degree-2664-and-complete-mordell-twist-cosets.md). In particular the plain split Fourier normalizer exchanges the first and fifth exponents, exchanges the second and fourth, and preserves the third line.

## Both orders of the operators, with every angular character

Use the following linear representatives for the finite operators:
$$
 (\mathcal F v)(t)=\sum_x\zeta^{xt}v(x),\qquad
 (\mathcal C_a v)(t)=\zeta^{a t^2}v(t).
$$
The first is the unnormalized Fourier matrix; $\mathcal F^2=\ell[-1]$. These matrices can also be built from translation and modulation: averaging the modulations with the appropriate character projects onto any one $u_t$, and translating that projection gives every matrix unit. Consequently the following identities are identities of algebraic operators on the prescribed space of sections. They require no independent action of a nonscalar rational isogeny of the complex elliptic curve.

For every even multiplicative character $\theta$ of $\mathbf F_\ell^\times$, let $f_\theta(t)=\theta(t)\mathbf1_{t\ne0}$; this includes $f_{\bf1}=\mathbf1_{t\ne0}$. Put
$$
 G(\theta)=\sum_{z\ne0}\theta(z)\zeta^z,\qquad
 C(\theta)=\sum_{z\ne0}\theta(z)\zeta^{z^2}.
$$
Every $G(\theta)$ is nonzero, including $G({\bf1})=-1$. Every $C(\theta)$ for even $\theta$ is nonzero as well. As a polynomial in $\zeta$ over $\mathbf Q(\mu_{108})$, its constant coefficient and all coefficients on nonsquares are zero, while the coefficient on $z^2$ is $2\theta(z)$. The minimal polynomial is $1+X+\cdots+X^{108}$ by coprimality of the cyclotomic conductors. This proves the assertion, with no estimate on a complex Gauss sum. All finitely many coefficients used below are units away from a fixed finite set of primes.

Write $U=\mathbf F_\ell^\times/\{\pm1\}$, of order $54$. For $u\in U$ and $\eta=\chi^e$, $e\in\{1,3,4\}$, one has the complete expansions
$$
\begin{aligned}
 \mathcal F\mathcal C_{u^2}f_\eta
 &=\eta(u)^{-1}
 \left(C(\eta)\delta_0+
   \sum_{\theta\ {\rm even}}\theta(u)^{-1}
       \frac{G(\theta^{-1})C(\eta\theta)}{108} f_\theta\right),\\
 \mathcal C_{u^2}\mathcal F f_\eta
 &=\eta(u)
 \sum_{\theta\ {\rm even}}\theta(u)
       \frac{G(\eta)C(\eta^{-1}\theta^{-1})}{108} f_\theta .
                                                        \tag{1}
\end{aligned}
$$
For the first identity change $x$ to $x/u$ in the transform. At $u=1$ the coefficient on $f_\theta$ is obtained by summing $\theta(t)^{-1}$ over $t\ne0$ and putting $z=xt$; the two finite sums then separate. In the second identity $\mathcal F f_\eta=G(\eta) f_{\eta^{-1}}$ since $\eta$ is nontrivial. The displayed coefficients follow directly. All the functions are even, so there are precisely the 54 unit characters and the one separate zero coordinate.

Let $L$ be any linear functional on this fixed space. In particular it can be the actual endpoint $L_{p,D}$, with its nonzero-mass extension as in equation (2) of [the degree-2664 comparison](2026-12-09-three-rank-two-first-characters-in-degree-2664-and-complete-mordell-twist-cosets.md). For every nontrivial even $\theta$ one obtains
$$
 \frac1{54}\sum_{u\in U}\eta(u)\theta(u)
             L(\mathcal F\mathcal C_{u^2}f_\eta)
       =\frac{G(\theta^{-1})C(\eta\theta)}{108}\,L(f_\theta).
                                                        \tag{2}
$$
In particular each of the three original rank-two functionals is recovered with a nonzero factor after the entire 54-term sum. The other order has the exact corresponding recovery with the coefficient in the second line of (1) and inverse weights. For $\theta={\bf1}$ the two sums give respectively
$$
 C(\eta)\left(L(\delta_0)-L(f_{\bf1})/108\right),\qquad
       \frac{G(\eta)C(\eta^{-1})}{108}\,L(f_{\bf1}).
                                                        \tag{3}
$$
Thus the two old-coordinate measurements can be solved independently, without a condition on $L$. For example, $\delta_0$ and the constant function $\delta_0+f_{\bf1}$ span the two split old lines. Descent along the opposite isogeny sends the constant function to the good norm-$109$ trace of $V$ up to the fixed trace normalization. One may alternatively avoid this normalization altogether, as follows.

## A calibrated old endpoint and the remaining nonzero character

Let $\Pi_0$ be the actual projector obtained by averaging the modulations, so $\Pi_0 v=v(0)\delta_0$ in the finite coefficient coordinates. On its image $I_\lambda^{-1}$ is the normalized isogeny trace. The algebraic map
$$
 B=(I_\lambda-I_{\bar\lambda})I_\lambda^{-1}\Pi_0
$$
takes $\delta_0$ to the mass-zero old section $V(\lambda z)-V(\bar\lambda z)$. Its endpoint, denoted $K_p$, is
$$
       K_p=\frac{\ell b_d(p+1)}p\log_p(\lambda/\bar\lambda)\,V(0)
              \ne0
$$
at every sufficiently large inert study prime. This is the same endpoint and degree as in (2); it follows from the scalar pullback formula of the cited comparison. The logarithm cannot vanish, because the quotient is a local unit and has opposite nonzero valuations at the two primes over $\ell$. In particular for $u_i=r_0^i$, $i=0,1,2$, with $r_0$ a generator of $\mathbf F_\ell^\times$, the entire calibrated matrix on the three original columns is
$$
 L_{p,D}(B\mathcal F\mathcal C_{u_i^2}f_{\chi^e})
       =K_p\,C(\chi^e)\chi(r_0)^{-ie},\qquad e=1,3,4.          \tag{4}
$$
The determinant is nonzero by the Vandermonde identity. Formula (1) supplies every term which is lost on applying $B$; in particular this is not an assumption that the transformed vector originally had only an old component.

Equations (2) and (3) also determine precisely where (4) enters a return. For a fixed input $\eta$ the calibrated term has $u$-dependence $\eta(u)^{-1}$, and its character-weighted sum in (2) is zero for every nontrivial $\theta$. This remains a direct-sum decomposition integrally at every study prime $p>109$, since $54$ is a unit. Obtaining nonvanishing for one of the rational rank-two first characters from these operators would require an independent nonzero value of a nontrivial weighted sum in (2), or a further arithmetic relation involving it.
