# R2618 — A square-root logarithmic saving and whole cyclotomic class groups over growing multiquadratic fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-square-root-logarithmic-saving-and-whole-cyclotomic-class-groups-over-growing-multiquadratic-fields.md)。以下保留全部证明正文。

# A square-root logarithmic saving and whole cyclotomic class groups over growing multiquadratic fields

Let $d\ge3$ be fixed, write $t=\varphi(d)$ and take $p\equiv1\bmod d$. Let $\eta_p\bmod p$ have order $d$, and let $\psi$ be a real primitive quadratic Dirichlet character of conductor $f$, allowing the trivial character. Write
$$
     b(p,\psi)=\sum_{a\in(\mathbf Z/d)^\times}v_p(B_{1,\eta_p^a\psi}).
$$
Consider only the parity for which $\eta_p\psi$ is odd. Fix $A>0$. In a dyadic interval $(X/2,X]$, uniformly for $f\le(\log X)^A$, the number of study primes with $b(p,\psi)\ge t/2$ is
$$
       \ll_{d,A}\frac{X f^{t/2}(\log\log X)^{C_d}}{(\log X)^{3/2}}
                         +O_d(\sqrt X).                                         \tag{1}
$$
One can impose fixed compatible abelian Frobenius conditions over $\mathbf Q(\zeta_d)$, allowing the implied constant to depend on the initial condition. The $O_d(\sqrt X)$ zero-density exceptions may be chosen **once for every $\psi$ in the range**, since its exceptional Dirichlet characters identify their large rational study prime by their conductors. Exponents and implied constants in logarithmic smoothing can also depend on the fixed $A$.

For each $0<c<1/2$ let
$$
             H_p=\mathbf Q(i,\sqrt q:\ q\text{ prime},\ q\le c\log\log p).
$$
If $d=3,4,6$, the complete $p$-ideal class group of $H_p C_{p,d}$ vanishes for a relative-density-one subset of the primes $p\equiv1\bmod d$, with $C_{p,d}$ the degree-$d$ subfield of $\mathbf Q(\zeta_p)$. A fixed multiquadratic factor may be adjoined as well. These are growing fields with $(c+o(1))\log\log p/\log\log\log p$ independent rational-prime marks. In addition, for any $c<1/4$, all individual quadratic fields of conductor $\le(\log p)^c$ can simultaneously be combined with $C_{p,d}$ with zero whole $p$-class group, on a relative-density-one set. These latter fields need not have smooth conductors.

At the Gaussian two-axis quotient from [R2606](R2606-strict-primitive-class-number-bounds-in-the-original-split-and-inert-cm-division-fields.md), tensoring with this growing multiquadratic field still leaves only two possible mixed $p$-classes per quadratic mark and no $p^2$-torsion anywhere. We state the precise direct sum and wild consequences below.

[R2614](R2614-a-nonatomic-euler-product-forces-strict-half-length-and-density-one-nonvanishing-in-moving-cyclotomic-packets.md) gave a $1/10-\epsilon$ logarithmic saving for fixed quadratic twists, using a sharp cutoff, a second-moment tail bound and an antichain estimate on a shorter set of primes. Here we approximate the **whole characteristic function** of the smoothed sum at frequencies up to $\sqrt{\log X}/(\log\log X)^3$. The polynomial approximation has bounded total degree in its local variables. Its individual Hecke conductors and its total absolute Fourier mass stay within the effective prime ideal theorem range even though the full field containing all the local variables has much larger conductor.

## The normalized integer and the uniform smoothed model

For $p>2d f$ in the indicated range, $B_{1,\eta_p\psi}$ is integral in $\mathbf Q(\zeta_d)$, without a denominator growing with $f$. When $\psi\ne1$, grouping lifts modulo $p$ in its defining sum shows $f B_{1,\eta_p\psi}$ integral. Grouping instead the lifts of each $y\bmod f$ over $0\le j<p$ kills the term $y$ because $\sum_j\eta_p(y+jf)=0$, and shows $p B_{1,\eta_p\psi}$ integral as well. The two denominators are coprime. For $\psi=1$ use $\sum_{x=1}^{p-1}x\eta_p(x)\equiv0$ at all primes above $p$ as in R2614. The primitive odd functional equation gives
$$
  \frac{|N B_{1,\eta_p\psi}|}{p^{t/2}}
      =\left(\frac{\sqrt f}{\pi}\right)^t
                         \exp\left(\sum_{(a,d)=1}\log|L(1,\eta_p^a\psi)|\right).
                                                                                 \tag{2}
$$
The event in (1) puts the left side in $\mathbf Z_{\ge1}$.

Count degree-one primes $\mathfrak p$ in the fixed $k=\mathbf Q(\zeta_d)$ and take $\eta_{\mathfrak p}(r)=(r/\mathfrak p)_d$, for rational primes $r$. The norm and the event in (2) do not depend on the orientation. We can fix a Frobenius class in an initial abelian extension, including any required $p$-progression and the finitely many local values at primes dividing $d$ or the fixed initial conductor. At fresh $r$ the local symbol is an independent uniform variable $z_r\in\mu_d$ in the finite model, by Kummer inertia. We do **not** put the possibly varying primes dividing $f$ in this initial condition: their local Euler factors are simply one, so they can be removed from the sums.

Put $Z=(\log X)^B$, for a sufficiently large fixed $B$, and $V=Z(\log X)^2$. Define the real local functions
$$
 g_r(z)=\Re\sum_{(a,d)=1}\sum_{j\ge1}
           \frac{\psi(r)^j z^{aj}}{j r^j}\exp(-r^j/Z),\qquad
                        S_Z=\sum_{r\le V} g_r(z_r).
$$
The log sum on the right in (2) equals the actual $S_Z$ to $O((\log X)^{-10})$ outside $O_d(\sqrt X)$ primes. The varying characters have conductor $pf<X^3$; the varying-conductor zero-density estimate of [Thorner–Zaman, Theorem 1.2](https://arxiv.org/pdf/1906.07717) provides the same fixed-width zero-free rectangle used in R2602 and R2614. The remaining Mellin shift gives the stated error after increasing $B$, and terms past $V$ are exponentially small. Each exception identifies the unique large rational prime in its conductor. These arguments treat the members of any quadratic-twist family jointly, not by summing independent zero-density exceptions. Also
$$
  \sum_{r\le V}\|\widehat g_r\|_1\le C_d\log\log V,\qquad
                          |S_Z|\le C_d\log\log V,                               \tag{3}
$$
where Fourier transforms have normalized counting measure on $\mu_d$. Indeed each local function has sup norm $O_d(1/r)$ and its finite Fourier norm is bounded by a constant depending on $d$ times that sup norm. For counting the possible integers in (2) we will use the sharper deterministic upper bound
$$
                     \exp(S_Z)\ll_d(\log V)^t ,
$$
by the unsigned Euler product or the rational prime harmonic sum.

## Polynomial comparison at frequencies up to almost square-root log conductor

Write $L=\log X$, $L_2=\log\log X$, and $T=\sqrt L/L_2^3$. For all real $|u|\le T$, uniformly approximate $e^{iu S_Z}$ by its Taylor polynomial of degree
$$
                  k=\left\lceil C_d(T\log\log V+L_2)\right\rceil
$$
with a sufficiently large constant. The error is $O(L^{-10})$ or better, since for a real argument the remainder is bounded by $|uS_Z|^{k+1}/(k+1)!$ and (3) holds everywhere. Each individual Fourier character in the Taylor polynomial involves at most $k$ rational primes $\le V$, ignoring the fixed initial class. Its Hecke conductor over $k_d$ therefore has norm at most $\exp(O_d(k\log V))=\exp(o(\sqrt L))$. Outside the primes dividing $d$, each new Kummer prime is tame with conductor exponent at most one. The local exponent-$d$ Kummer possibilities at the fixed primes of $k_d$ over $d$ are bounded. Meanwhile the **sum of the absolute Fourier coefficients** of the Taylor polynomial is at most $\exp(O_d(T\log\log V))=\exp(o(\sqrt L))$ by the algebra norm inequality and (3). Incorporating the initial fixed class indicator only multiplies these bounds by constants.

The uniform Hecke prime ideal theorem, with its single possible exceptional real primitive character, compares the weighted expectation on prime ideals with the finite random model. More explicitly, use the actual finite abelian Galois group generated by the local Kummer axes and the fixed initial extension. For a polynomial in the local characters, integrate it term by term over degree-one prime ideals in the dyadic interval, with weights $\log N\mathfrak p$, divided by the corresponding main term. The principal Fourier coefficient contributes the uniform expectation. Every nonprincipal primitive character of the above conductor size, except possibly one, costs $O(\exp(-c\sqrt L))$ times its coefficient. An imprimitive character has the same estimate after deleting the primes dividing its modulus; the total norm support of any individual term is at most $\exp(o(\sqrt L))$. Prime powers and prime ideals of higher residue degree can be omitted at a smaller error. The possible exceptional term is a real scalar of bounded absolute value times the single Fourier coefficient at its quadratic character $\Theta$. Distinct characters of the finite group define distinct primitive Hecke characters after inflation to absolute Galois, so at most one such coefficient appears. The scalar is fixed across the frequency parameter $u$; the real-zero contribution to the dyadic weighted prime count depends only on the interval and that primitive character. If the exceptional character does not appear in the finite group take scalar zero. This gives, up to $O(L^{-10})$ error uniform in $|u|\le T$, the model expectation of $e^{iuS_Z}$ and a bounded real multiple of the model expectation of $e^{iuS_Z}\overline{\Theta}$, with the fixed initial indicator in both. One can pass between the Taylor polynomial and the function in both model terms by their uniform approximation. [Maynard, Lemmas 4.4–4.5](https://doi.org/10.1017/fmp.2019.8)

To translate this into an upper comparison, use a nonnegative Fejér kernel
$$
                         K_T(x)=\left(\frac{\sin(Tx/2)}{Tx/2}\right)^2 .
$$
It has Fourier support $[-T,T]$, Fourier $L^1$ norm bounded absolutely under fixed normalization, and is bounded below by a positive constant for $|x|\le1/T$. Integrating the preceding comparison against its Fourier transform and an arbitrary translation phase shows that the **prime** mass of $|S_Z-x|\le1/T$ is at most a constant times the **model** expectation of $K_T(S_Z-x)$ plus $O(L^{-10})$. Here the exceptional term is harmless even when it occurs: the absolute value of its *integrated* contribution is bounded by the model expectation of the nonnegative kernel, since $|\Theta|=1$. Fixed initial conditions are kept in the model comparison and have positive fixed probability. The same bounds hold for ordinary unweighted counts with adjusted constants since all prime logs in the dyadic interval are comparable.

## A uniform small-interval estimate in the finite model

Under the random model each fresh rational prime contributes independently. We claim that for any real $x$,
$$
            \mathbf E\,K_T(S_Z-x)\ll_d (1+\log(2f))/T                          \tag{4}
$$
with fixed initial class factors allowed. The Fourier transform of $K_T$ is bounded by $O(1/T)$, so it is enough to bound the integral of the absolute model characteristic function on $[-T,T]$. For $|u|$ larger than a sufficiently large constant times $1+\log(2f)$, take rational primes
$$
                             A_d|u|<r<2A_d|u|
$$
with $A_d$ a sufficiently large fixed constant. There are $\gg_d |u|/\log(2|u|)$ for large $|u|$ by the ordinary prime number theorem. Removing the fixed primes and the primes dividing $f$ still leaves that order, because at most $\log f/\log(A_d|u|)$ of them divide $f$. At such an $r$ compare $g_r(1)$ and $g_r(\zeta_d)$ for one primitive root. Their difference is
$$
          \frac{\psi(r)e^{-r/Z}}r\bigl(t-\mu(d)\bigr)+O_d(r^{-2}),
$$
using the Ramanujan sum for primitive $d$th roots. Here $r\ll_d T=o(Z)$ and $t-\mu(d)>0$, so the two phases multiplied by $u$ are separated, modulo $2\pi$, by constants bounded above and below away from zero. This is true for either sign of $\psi(r)$. A uniform average of $d$ unit complex numbers with two such separated values has absolute value at most $1-c_d$. Independence therefore bounds the full characteristic function by $\exp(-c'_d|u|/\log(2|u|))$ in this range. Below it the elementary bound one suffices. Integrating proves (4).

On the normalized-integer event the target $x$ for $S_Z$ is $\log n-t\log(\sqrt f/\pi)$ with $1\le n\ll_d f^{t/2}(\log V)^t$, by (2), the deterministic bound and the log approximation. Its actual error $O(L^{-10})$ lies below $1/T$. Summing the small-interval comparison and (4) over these integers yields, among dyadic primes, a fraction
$$
           \ll_{d,A} f^{t/2}(\log\log X)^{C_d}/\sqrt{\log X}.
$$
The sum of the negligible per-integer errors is absorbed here even for fixed large $A$: relative to the displayed main bound, both contain $f^{t/2}$ and only fixed powers of $\log\log X$ remain. This proves (1). In particular the true horizontal nonvanishings for Euler and ordinary Bernoulli indices, and the strict-majority assertions for fixed higher packets, inherit the square-root logarithmic saving.

## Whole groups with growing conductors

In the dyadic interval first take the full auxiliary field corresponding to the upper endpoint $X$, so all smaller marked fields are subfields. Its quadratic characters have conductors
$$
             f\ll_H\prod_{q\le c\log\log X}q=(\log X)^{c+o(1)}
$$
and their number is $\exp(O(\log\log X/\log\log\log X))=(\log X)^{o(1)}$. Here $H$ denotes any additional fixed multiquadratic factor; a bounded power of two is implicit in the conductor bound. Summing (1) over them gives exceptional prime proportion at most $(\log X)^{-1/2+c t/2+o(1)}$ for the primitive $d$th-order odd study packet. Alternatively one may sum over **all** quadratic characters of conductor at most $(\log X)^c$, regardless of prime support. The resulting bound is $(\log X)^{-1/2+c(1+t/2)+o(1)}$. The joint zero-density exclusions continue to cost only $O(\sqrt X)$ rational primes. These estimates also give strict half-length uniformly for fixed $d$ whenever their exponents are negative.

For the corresponding even packets the totally real primitive regulator bound in R2614 is uniform here. The field for each twist has fixed degree at most $2d$ with inertia of order $d$ over $p$, so the primitive unit height lower bound is uniformly $\gg_d\log p$. The old ramification correction is at most one by the placewise strong-ambiguity calculation of R2143, the roots of unity in these real fields have bounded orders, and the conductor factor is at most $(pf)^{t/2}$. All needed individual $L(1)$ bounds are $O_d((\log\log X)^2)$ outside the same conductor-family exceptions. Thus the primitive integer is bounded by
$$
       \ll_d (pf)^{t/2}\bigl((\log\log X)^2/\log p\bigr)^t<p^{t/2}
$$
for $f\le(\log X)^c$ with $c<2$ fixed and large $p$. For quadratic characters the usual class number bound on discriminants $O_H(p(\log p)^c)$ gives an absolute order less than $p$, including for imaginary quadratic fields. Apply the odd relative class number formula and the real primitive bound as in R2614. For $d=3,4,6$ every primitive nonquadratic order in the compositum has the totient two, reducing to order $3,4,6$ study characters times one of the allowed quadratic twists. Their strict length bound is zero. The union bounds above, with $t=2$, prove the asserted complete $p$-ideal class group statements for $c<1/2$ and $c<1/4$, respectively. Extension and norm also give the result in every intermediate field. For the growing smooth field the exceptional count of study primes is $\ll X/(\log X)^{3/2-c-o(1)}$.

## The growing two-axis quartic quotient of the Gaussian rank-two curve

Let $p\equiv1\bmod16$ and choose primary $\pi,\bar\pi$ in $K=\mathbf Q(i)$ over $p$. Put $J=K(\sqrt[4]\pi,\sqrt[4]{\bar\pi})$ and $M=JH_p$, for $c<1/2$ as above, optionally with fixed multiquadratic factors. For all large $p$, the prime-to-$p$ Galois group over $K$ is the product of the two quartic axes and $D=\operatorname{Gal}(H_p/K)$ (incorporate fixed factors into $H_p$). Indeed every nontrivial quotient of $J/K$ ramifies over $\pi$ or $\bar\pi$, whereas the quadratic auxiliaries are unramified at both. Let $\lambda,\bar\lambda$ be the ordinary tame CM characters of $E$ and now write $h=(p-1)/4$. For $\sigma\in\widehat D$, the notation $(a,b;\sigma)$ denotes $\lambda^{ah}\bar\lambda^{bh}\sigma$. The restricted character $\sigma$ always lifts to a quadratic Dirichlet character of the auxiliary multiquadratic field, of conductor $f\le(\log p)^{c+o(1)}$.

On a relative-density-one subset of these $p$, uniformly for every $\sigma$, only
$$
                 (1,2;\sigma),(3,2;\sigma),(2,1;\sigma),(2,3;\sigma)
$$
can have a nonzero $p$-class component in $M$. At most one of the first two and one of the last two can occur; if either occurs the other pair contributes its conjugate, both of order exactly $p$. Thus the entire class group at $p$ is elementary abelian, its rank is twice the number of contributing auxiliary characters, and that rank is at most $2|D|$. In particular the order-$p^2$ exclusion holds for every ideal class, not just for its projections.

Here is the check of all axes with the growing auxiliary conductor. A pure quadratic auxiliary character is supported on a biquadratic field of small discriminant and has zero $p$-class component. For a genuine one-sided degree-two or degree-four isogeny mark multiplied by $\sigma$, the faithful conductor norm over $K$ is $\ll_E p f^2$. Its inertia over one study prime still has order two or four. In the strong ambiguous bound (3)–(5) of R2606 the height is therefore $\gg\log p$, so its fixed-degree primitive integer is strictly below $p^{\varphi(d')/2}$, where $d'=2$ or $4$: the factor $f(\log\log X)^2/\log p$ tends uniformly to zero. This gives complete vanishing on those slots. The anticyclotomic marks $(a,-a;\sigma)$ cut out rational Kummer radicals over $K$ supported on $p$ and the small auxiliary primes (multiply the native radicand by a square of a rational auxiliary radicand). They vanish by (1) of [R2602](R2602-the-whole-study-primary-ideal-class-group-vanishes-in-a-growing-quartic-radical-field-for-density-one-primes.md), since their combined auxiliary support product is $\le(\log p)^{c+o(1)}$. The cyclotomic marks $(a,a;\sigma)$ vanish by the growing-field result just proved. Finally each mixed degree-four field has faithful conductor norm $\ll_E p^2 f^2$, and the same rank-two primitive regulator bound now gives an integer strictly below $p^2$, since $f^2(\log\log p)^4/(\log p)^2=o(1)$. Its two inverse primitive components have combined length at most one. Complex conjugation preserves $\sigma$ and exchanges the two indicated pairs. Integral prime-to-$p$ character descent proves the classification.

In the wild extensions $MK(E[p^m])$, the two-sided-ramified tame characters inherit these bottom vanishing statements and each of the possible mixed branches needs at most one generator over the wild group ring. This follows exactly by residual inflation–restriction at both study decomposition groups as in R2606; the auxiliary inertia away from $p$ remains of order prime to $p$. We only assert this propagation here for characters ramified at both study places, which remains true after these quadratic twists. The unshifted original elliptic character has order $p-1$. The low-order calculations do not control its whole usual elliptic Tate–Shafarevich group.
