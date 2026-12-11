# A strict half-power simultaneous prime for a cubic character and a quadratic character of arbitrary conductor

Let $M=\mathbf Q(\sqrt{-3})$. Let $\omega$ be a nontrivial cubic Kummer character from a rational radical, and $\lambda$ a nontrivial quadratic character pulled back from $\mathbf Q$ by norm. Away from six let their rational conductors be coprime squarefree integers $R,T$ respectively. Thus at every divisor the corresponding character is ramified at all components and its local conductor exponent is one. Put $H=20+RT$.

**Theorem.** There exists an absolute $c>0$ and a rational prime
$$
     q\nmid6RT,\qquad q\text{ split in }M,\qquad
     \omega(\mathfrak q)\ne1,\quad \lambda(\mathfrak q)=-1,\qquad
                          q\ll H^{1/2-c},                         \tag{1}
$$
where $\mathfrak q$ is either prime over $q$. No lower bound by a positive power of $H$ is needed on either factor. The proof gives existence of the saving by compactness. We do not assert an effective value here.

The fixed-modulus argument in [the prime in the class seven](R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical.md) used a fixed progression for a positive logarithmic minorant. That argument does not directly give (1) when a real character of variable conductor has a possible exceptional zero. We will use the two separate short-sum lengths and compare the limiting measures of positive Euler products.

## 1. The products and their scales

If (1) fails, there is a sequence with $H\to\infty$ and no such prime through $H^{1/2-o(1)}$. Bounded conductors give only finitely many characters, with a simultaneous prime by Chebotarev and coprimality of the orders. After passage to a subsequence put
$$
    a=\lim\frac{\log R}{2\log H},\qquad b=\lim\frac{\log T}{2\log H},
    \qquad a+b=l=1/2,\qquad b\ge 0.
$$
Delete all prime ideals above $6RT$ throughout. Write $Z$ for the deleted Dedekind zeta function, $L_\xi$ for the deleted Hecke functions, $\nu=\omega\lambda$, and
$$
 A=Z L_\nu,\qquad B=L_\omega L_\lambda,\qquad
 C=Z L_\lambda,\qquad D=Z/L_\omega .
$$
Thus $C=BD$ exactly. Group the Euler factors by rational primes. Both characters are trivial at inert prime ideals away from deletion. At split primes take the two conjugate values of $\omega$ and the common sign of $\lambda$.

The logarithmic coefficients of $A,C,D$ are nonnegative. At a split prime, after removing the factor $1/j$ at the $j$-th power, they are respectively
$$
        2+2\Re\nu(\mathfrak q)^j,\quad 2+2\lambda(\mathfrak q)^j,\quad
                               2-2\Re\omega(\mathfrak q)^j .
$$
At an inert prime $A=C$ locally and $D=1$ locally. At every prime which is not a simultaneous detector, $A=B$ locally, hence $C=AD$ there. At such primes, coefficientwise on the logarithms,
$$
                 0\le\log D\le 3\log A,\qquad
                 0\le\log C\le 4\log A .                              \tag{2}
$$
These assertions include all powers. If $\lambda=1$ but $\omega^j\ne1$, the three displayed coefficients are $1,4,3$. The case $\omega=1$ gives the other possibilities.

## 2. Normalization and limits

Write $L=\log H$, $\sigma=1+1/L$. To a series $F(z)=\sum f(n)n^{-z}$ associate the normalized measure
$$
       \mu_{F,H}=\sum_{n\ge1}\frac{f(n)n^{-\sigma}}{F(\sigma)}
                                      \delta_{\log n/L}.
$$
All normalizing values used here are positive by conjugate pairing of Euler factors. For a logarithm write instead
$$
       \Lambda_{F,H}=\sum_{q,j\ge1}
            \frac{u_F(q,j)}{j q^{j\sigma}}\delta_{j\log q/L},
$$
where $q$ runs over primes and $u_F(q,j)/j$ is the actual logarithmic coefficient. In particular the Fourier transform, with negative sign in the exponent, is
$$
     \widehat\mu_{F,H}(v)=\frac{F(\sigma+iv/L)}{F(\sigma)}
                =\exp\left(\int (e^{-ivt}-1)\,d\Lambda_{F,H}(t)\right).
                                                                         \tag{3}
$$
This applies to the individual characters too, allowing signed coefficients.

Here are details permitting passage to the limit even for signed products. All $|u_F(q,j)|$ are bounded absolutely. The prime powers with $j\ge2$ have total first moment $O(1/L)$. For the primes, partial summation using the prime number theorem, or Mertens' formula, shows that the undeleted positive majorant with coefficient one tends on compact subintervals of $(0,\infty)$ to $e^{-t}dt/t$. Uniformly the first moment through $t=\eta$ is $O(\eta+1/L)$ and the mass beyond $t=V\ge1$ is $O(e^{-V})$ by Chebyshev's bound. Thus, after extraction, the logarithmic measures have limits $\Lambda_F$ on $(0,\infty)$ with densities bounded in absolute value by a fixed multiple of $e^{-t}/t$. Formula (3) converges to the same expression with $\Lambda_F$, since the factor vanishes to first order at zero.

Moreover the transforms are uniformly polynomially bounded in $v$. Indeed use $\min(2,|v|t)$ in the integral and split at $t=1/(1+|v|)$. The prime contribution below that point is bounded by Chebyshev summation of $\log q/q$ (zero if the upper bound on $q$ is below two). Above it the bound is $O(1+\log(1+|v|))$ by summing reciprocals of primes, also when $|v|\ge L$. Higher powers have bounded total mass. Fourier inversion against a smooth compactly supported test function therefore gives convergence as distributions. Products in (3) can be passed to the limit by multiplying the transforms, with the same polynomial domination. Whenever these transforms are those of finite measures this is ordinary convolution of the limits.

For $A,C,D$ we obtain probability measures $\mu_F$ by continuity at zero in (3). The logarithmic limits are positive for these products. Also
$$
                   t\,\mu_F=(t\,\Lambda_F)*\mu_F                       \tag{4}
$$
by differentiating (3), where the factor $t$ multiplies a measure by its coordinate. Thus $\mu_F$ has bounded density on every compact subinterval of $(0,\infty)$. It has an atom at zero exactly when $\Lambda_F$ has finite total mass. The Laplace transform at $v>0$ is given by replacing $e^{-ivt}$ with $e^{-vt}$, and letting $v$ increase to infinity gives the assertion. This Laplace formula follows either by the same limit of real Euler ratios or by truncating the positive logarithmic measure away from zero. In the finite case the entire probability is
$$
             \mu_F=e^{-\|\Lambda_F\|}
                           \sum_{j\ge0}\Lambda_F^{*j}/j!,             \tag{5}
$$
with the zeroth convolution the unit mass at zero.

Finally $\mu_Z=e^{-t}dt$ on $t\ge0$. Indeed the finitely deleted factors have negligible variation over any fixed multiple of $1/L$ from $\sigma$, since $\sum_{q\mid6RT}\log q/(q-1)=O((\log L)^2)$ by splitting at $L^2$. The simple pole of the fixed zeta function now gives the asserted transform $1/(1+iv)$.

## 3. Support from the individual short sums

The distribution limits of the three individual series $L_\omega,L_\lambda,L_\nu$ have supports in $[0,a],[0,b],[0,l]$, respectively. Indeed the short ideal sums of [the two moving supports comparison](R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion.md), §2 (5), apply with parameters $R,T,RT$. They save a power of $H$ on every closed interval of scaled logarithms strictly to the right of the stated cutoff. The proof there uses only the conductor properties above, including the uniformly bounded factors above six, and permits either short modulus to stay bounded. Beyond $H^{30}$ the disk completion in that proof suffices as well. Partial summation against $n^{-\sigma}\phi(\log n/L)$ for a smooth test function on such an interval gives zero in the limit, since the reciprocal normalizer is bounded by a fixed power of $\log H$ by the absolute Euler bound.

As $\widehat\mu_Z(v)=1/(1+iv)$, the distributional derivatives satisfy
$$
          (1+\partial_t)\mu_A=\mu_{L_\nu},\qquad
          (1+\partial_t)\mu_C=\mu_{L_\lambda}.
$$
Consequently on $t>l$ the density of $\mu_A$ is $c_Ae^{-t}$, and on $t>b$ that of $\mu_C$ is $c_Ce^{-t}$, with nonnegative constants. The limit of $B$ has support in $[0,l]$, being the convolution of the two compactly supported character distributions by (3). Here only the ordinary Fourier rule for convolution of compactly supported distributions is used, and (3) justifies convergence of the product against smooth tests.

On $0<t<l$ the logarithmic measures satisfy (2) in the limit and $\Lambda_C=\Lambda_A+\Lambda_D$. Moreover, upon further extraction,
$$
             B(\sigma)/A(\sigma)\longrightarrow k\in(0,\infty),
        \qquad \mu_A=k\mu_B\quad\text{on }t<l.                       \tag{6}
$$
The ratio is bounded above and below since local factors differ only at primes with scaled logarithm at least $l-o(1)$, where the absolute logarithmic mass is bounded. The second assertion follows from exact coefficient equality below the first detector.

## 4. The limiting probability must have an atom at zero

Suppose $\mu_A(\{0\})=0$. Then $c_A>0$. Otherwise $\mu_A$ has compact support, which is impossible for a probability of the form (3) with nonzero positive logarithmic limit. In fact one may split off any finite part of that limit of positive mass bounded away from zero, and (5) on this part gives positive mass arbitrarily far out, convolved with a probability on the nonnegative half-line. If the entire logarithmic limit is zero the probability is the unit mass at zero.

Take small fixed $h>0$ with $h<l/4$. For $n\le H^{l+h}$ a nonzero difference of coefficients of $A,B$ must be at $n=qm$ with $q$ a detector, to the first power, and $m\le H^{2h}$, for large $H$. At $m$ both coefficients are identical and nonnegative. The absolute difference at $qm$ is therefore at most eight times the coefficient of $A$ at $m$. Sum with weight $n^{-\sigma}/A(\sigma)$ against a smooth function bounded by one supported in $(l,l+h)$ and equal to one on its middle third, nonnegative throughout. The sum of $q^{-\sigma}$ for $H^{l-h}\le q\le H^{l+h}$ is $O(h)+o(1)$ by Mertens' formula. Passing to the limit using the support of $B$, and weak convergence on the positive side for $m$, gives
$$
                         c_A h\ll h\,\mu_A([0,2h]).
$$
The implied constant is uniform in small $h$. Letting $h$ decrease to zero contradicts $c_A>0$.

## 5. The endpoint of the convolution

It follows that $\Lambda_A$ has finite mass. By (2) the same is true of $\Lambda_C,\Lambda_D$. In this case the limit of the reciprocal series $1/D$ is an actual finite signed measure
$$
                  Q=e^{\|\Lambda_D\|}\sum_{j\ge0}
                                    (-1)^j\Lambda_D^{*j}/j! .
$$
Indeed this has the reciprocal transform by (3). Its total mass is one and its only possible atom is at zero. From $Z/D=L_\omega$ we get
$$
             \mu_{L_\omega}=\mu_Z*Q,\qquad
             Q=(1+\partial_t)\mu_{L_\omega}.
$$
Thus $Q$ is supported on $[0,a]$. For $t>a$ its convolution with $e^{-t}\mathbf 1_{t\ge0}dt$ is zero, whence
$$
                               \int e^u\,dQ(u)=0.                      \tag{7}
$$
This rules out $a=0$ as $Q$ has total mass one.

Suppose first that $b>0$. Then $c_C>0$. Otherwise $\mu_C$ is compactly supported and the preceding positive-measure argument forces $\Lambda_C=0$. Thus $\Lambda_D=0$ on $(0,l)$. The signed series defining $Q$ then has no mass on $(0,l)$ and a nonzero atom at zero. Since $a<l$ this contradicts (7).

Now $\mu_B=\mu_C*Q$. For $t<l$ sufficiently near $l$, all the arguments $t-u$ for $u\in[0,a]$ lie in a compact subinterval of $(0,\infty)$ since $b>0$. There the density of $\mu_C$ is bounded, and at arguments $>b$ it equals $c_C e^{-(t-u)}$. As $t$ approaches $l$ from below this latter formula applies eventually for each $u<a$. There is no atom of $Q$ at $a>0$. Thus by dominated convergence the density of $\mu_B$ tends to
$$
                         c_C e^{-l}\int e^u\,dQ(u)=0 .
$$
One may choose any bounded representative of the density below $b$ and the stated representative above $b$. The convolution gives a version of the density near $l$.

This contradicts the positive coefficient comparison. In fact let $M_0=\|\Lambda_C\|$. Since $t\Lambda_C$ has bounded density, say by $C_0$, the density of $\Lambda_C^{*j}$ at positive $t$ is bounded almost everywhere by
$$
                           C_0 j M_0^{j-1}/t .
$$
This follows by multiplying the convolution by $t$ and distributing the factor among its $j$ variables. Thus the tail of (5) for $\mu_C$ tends uniformly to zero in essential supremum on $l/2<t<l$. On $\max(b,l/2)<t<l$ its density is $c_C e^{-t}$ and bounded below. A fixed finite number of terms through $j=J$ therefore already supplies a positive lower bound there. Each such convolution is dominated on that interval by $4^J$ times the corresponding convolution for $\Lambda_A$ by (2), as every contributing variable is below $l$. Formula (5) gives a strictly positive lower bound for the density of $\mu_A$ almost everywhere on this left neighborhood. This is incompatible with (6) and the vanishing left limit for $\mu_B$. This settles the case $b>0$.

## 6. The endpoint with subpower quadratic conductor

It remains to handle $b=0$, so $a=l$. By the support assertion for $L_\lambda$ and the atom for $C$ we have
$$
                 \mu_C=c_0\delta_0+c_C e^{-t}\mathbf 1_{t>0}dt,
                 \qquad c_0>0,\qquad d=c_C/c_0\ge0 .
$$
Consequently
$$
                       d\Lambda_C(t)=e^{-t}(1-e^{-dt})\,dt/t .
$$
Indeed the Laplace transform of the probability at $s\ge0$ is $c_0(1+d/(1+s))$. Taking the negative logarithmic derivative gives the Laplace transform of $t\Lambda_C$, namely $1/(1+s)-1/(1+s+d)$. Write $g(t)dt=e^t d\Lambda_D(t)$. On $0<t<a$, (2) and $\Lambda_C=\Lambda_A+\Lambda_D$ imply
$$
          0\le t g(t)\le \tfrac34(1-e^{-dt})\le \tfrac34
                         \quad\text{almost everywhere}.                \tag{8}
$$
This bound holds also if $c_C=0$.

Let $V(du)=e^u Q(du)$ and $F(u)=V([0,u])$. This function is continuous on the nonnegative half-line, with $F(0)=\exp(\|\Lambda_D\|)>0$. Equation (7) gives $F(a)=0$. Differentiating the reciprocal transform or multiplying each convolution in the series for $Q$ by its argument gives the local measure identity
$$
                   u V(du)=-V*(t g(t)dt).
$$
The exponential weighting in this identity requires only bounded intervals. Integrating through $u$ and using Fubini gives
$$
                   uF(u)=\int_0^u F(u-t)(1-t g(t))\,dt .
$$
At the first zero in $(0,a]$ the right side is strictly positive by (8), which is impossible. This proves (1) without any relative size hypothesis.
