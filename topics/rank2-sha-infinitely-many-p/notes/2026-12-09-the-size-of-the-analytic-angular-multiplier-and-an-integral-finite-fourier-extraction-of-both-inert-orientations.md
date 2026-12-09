# The size of the analytic angular multiplier and integral extraction of the two finite Fourier orientations

Let $p>5$ be inert in $K=\mathbf Q(\sqrt{-3})$, put $q=p^2$, $r=p+1$, and write $\mathcal O=\mathbf Z_{p^2}$. Conjugation on $\mathcal O$ is denoted by a bar. We use $v_p(p)=1$. Retain the original corrected unary theta function, the unit $b$ and the restricted endpoint $N_p(X)$ of [the angular translation formula](2026-12-09-the-complete-restricted-translation-of-the-inert-angular-square-and-its-negative-integer-values.md). In that formula the coefficient of $\lambda^{dr}$ at $X=0$ is
$$
 \frac{p^{2d}(d!)^2}{(dr)!(a^r b^2)^d}\,N_p(-d)^2, \qquad d\ge0. \tag{1}
$$
Here $a=(-540)^{-1}$. In particular the marking of (1) is the one of the original coefficient-225 curve and $d=0$ gives $N_p(0)^2$. We compare the cost of two ways of testing a mixed angular power. The finite statement below specifies all the test values needed after summation.

## The analytic multiplier on an entire division disk

Use the Honda parameter of the height-two Lubin–Tate group with logarithm $\ell(T)=\sum_{i\ge0}(-p)^{-i}T^{q^i}$. Only absolute values enter the estimate, so signs do not affect it. At the closed disk of radius $p^{-\eta_n}$, where $\eta_n=1/((q-1)q^{n-1})$, the Gauss valuation of $\ell$ is $q/(q-1)-n$. In fact $q^i\eta_n-i$ has equal minimum at $n-1,n$. This is a norm of a series, also at levels where its values at every division point are zero.

Consider the angular part of the analytic shear
$$
 \mathcal E_\lambda(T_1,T_2)
   =\sum_{d\ge0}\frac{\lambda^{dr}}{(dr)!}
       \ell(T_1)^{dr}\ell(T_2)^{dr}.
$$
If this series is bounded on the closed product disk, its Gauss valuation is at most
$$
 r\bigl(v_p(\lambda)+q/(q-1)-n+\eta_n\bigr)-1.                  \tag{2}
$$
One can also read (2) as a bound on its coefficient seminorm without assuming boundedness. Indeed the coefficient of $T_2^r$ comes from $d=1$ alone and is $\lambda^r\ell(T_1)^r/r!$. The Gauss valuation of a product of convergent one-variable series is additive. Weighting by the radius in the second variable and using $v_p(r!)=1$ proves (2). Thus paying at most $2n$ units of valuation loss uniformly on that disk requires
$$
 v_p(\lambda_n)\ \ge\ (1-2/r)n-q/(q-1)-\eta_n+1/r.
$$
With integral arguments $\lambda_n$ meeting this condition, the sum of the positive-degree terms of (1) has valuation at least $(r-2)n-O_p(1)$. Indeed $N_p$ is integral, $a,b$ are units and $v_p((dr)!)\le dr/(p-1)<2d$. This calculation uses the norm of this particular multiplier. In an integral theta-group representation finite phases can be tested separately.

## An oriented finite Fourier identity

Let $u\in\mathcal O$, and identify its two orientations as $u,\bar u$. For integral $z\in\mathbf Z_p$, use the binomial series $(1+S)^z$. The finite angular average
$$
 K(S;u)=r^{-1}\sum_{\zeta\in\mu_r}
                     (1+S)^{\operatorname{Tr}(\zeta u)}
$$
is integral. At $S=\zeta_{p^n}^{a'}-1$ it is exactly the average of the corresponding finite additive characters. With $w=\log(1+S)$ the identity $[w^{2d}]K=(u\bar u)^d/(d!)^2$ holds when $2d<r$. Indeed among the weight differences from $-2d$ to $2d$ only zero survives, and its binomial coefficient is $\binom{2d}d$. In particular $[S^2]K=u\bar u$. The congruence $\bar u\equiv u^p\bmod p$ relates this coefficient to the first holomorphic angular power only after reduction.

Here is an exact extraction of $u^{dr}$ itself. Fix $\delta=\sqrt{-3}$, $\xi=1+p\delta$ and $s=(\xi/\bar\xi)^r$, so $v_p(s-1)=1$. Put $\partial=(1+S)d/dS$. For $d\ge1$ define
$$
 F_i=\frac{\bar\xi^{-idr}}{q-1}\sum_{\tau\in\mu_{q-1}}\tau^{-dr}
 \left.\partial^{dr}(1+S)^{\operatorname{Tr}(\tau\xi^i u)}
 \right|_{S=0}.
$$
The derivative in this formula is an ordinary iterate, with no factorial denominator. In the binomial expansion of the trace power, write $k$ for the exponent of $u$. The tame exponent is $k+p(dr-k)-dr=(p-1)(dr-k)$, hence $r\mid k$. Consequently
$$
 F_i=\sum_{j=0}^{d}\binom{dr}{jr}\,
             u^{jr}\bar u^{(d-j)r}s^{ij}.
$$
With $\mathsf E F_i=F_{i+1}$ this yields
$$
 \left.\prod_{j=0}^{d-1}(\mathsf E-s^j)F_i\right|_{i=0}
      =\prod_{j=0}^{d-1}(s^d-s^j)\,u^{dr}.                          \tag{3}
$$
The scalar on the right has valuation $d+v_p(d!)$, since $v_p(s^k-1)=1+v_p(k)$. Interchanging bars extracts $\bar u^{dr}$ with the same cost. The numerator of (3) is an integral linear combination of tests; it can therefore be taken through an integral sum over labels. For $1\le d<p$ its exact scalar valuation $d$ equals $v_p(p^{2d}(d!)^2/(dr)!)$ in (1). Equality of these two valuations concerns the displayed scalar factors; it supplies no identification between two different sums over labels.

## Precision from values at finite additive characters

Let $M=\sum_e c_e[e]$ be a finite sum with coefficients in the integers of a finite unramified extension of $\mathbf Q_p$. Let $z_e\in\mathbf Z_p$ and let $f\in\mathbf Z_p[X]$. Suppose all the Fourier tests $\sum_e c_e\zeta_{p^n}^{a'z_e}$ have valuation at least $D$, for $0\le a'<p^n$ and $0\le D\le n$ integral. Then
$$
 v_p\left(\sum_e c_ef(z_e)\right)\ge D-1.
$$
If $\sum_{x\in\mathbf F_p}\bar f(x)=0$ the bound is $D$.

For the proof reduce the input labels to integer representatives modulo $p^n$, changing the required moment by an element of $p^n$. The inverse Fourier weights are $p^{-n}\sum_{x\bmod p^n}f(x)\zeta_{p^n}^{-a'x}$. Write $p^h$ for the conductor of a nontrivial additive character. Average over digits above level $h$. For integers $j\ge0$, the normalized averages $p^{-m}\sum_{i=0}^{p^m-1}i^j$ have valuation at least $-1$. To see this, write $i^j$ as an integral sum of $k!\binom{i}{k}$. The normalized sum of the latter is $\frac{k!}{k+1}\binom{p^m-1}k$, whose valuation is at least $-1$. For $j=1$ the average is integral. Taylor expansion of $f(x+p^hi)$ therefore gives $f(x)$ modulo $p^h$, for $h\ge1$. This introduces an integral error in the inverse weight.

For $h\ge2$ write $x=c+p^{h-1}e$ and sum first over the $p$ choices of $e$. The constant term disappears. The linear term, after dividing by $p^h$, has valuation at least $-1/(p-1)$ because the sum of $e$ times a primitive $p$th root to the power $e$ has valuation $1-1/(p-1)$. Every higher Taylor term is integral after normalization. For $h=1$ the crude bound is $-1$. The improvement is strict if $\sum\bar f=0$, by reduction of the unnormalized sum modulo the maximal ideal. For the trivial character, the same conclusion follows by first averaging down to the $p$ residue classes. Fourier inversion proves the assertion, with the strict bound rounded up because the final moment lies in the unramified field.

Apply this to $z_e=\operatorname{Tr}(\tau\xi^iu_e)$ and $f(X)=X^{dr}$. In the range $1\le d<(p-1)/2$ the sum of $\bar f$ on $\mathbf F_p$ vanishes, since $dr\equiv2d\bmod(p-1)$. Thus all the indicated finite character tests at precision $D$ recover $\sum c_eu_e^{dr}$ at precision at least $D-d-v_p(d!)$ via (3). The hypotheses quantify over the same labels, all $a',\tau$ and $0\le i\le d$, with the finite phase inserted before summing. A bound for a single already summed Hamilton section does not by itself give these additional tests. Their realization by the original two marked geometric directions is the remaining comparison.