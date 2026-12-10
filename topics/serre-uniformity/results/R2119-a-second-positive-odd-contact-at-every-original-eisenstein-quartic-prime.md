# A second positive odd contact at every original Eisenstein quartic prime

**Proved, with finite computation.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and $p>37$ an exceptional prime with actual nonsplit-normalizer quotient $M=\mathbf Q(\sqrt{-3})$. If $v_p(J-1728)>0$ is odd, then there is another prime $q\ge5$ with $v_q(J-1728)>0$ odd. This includes all denominators, positive cubic contacts and two-division signs. The asymptotic positive-support bound of [the angular theorem](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md) already gives an absolute bound on this branch with only one such contact. We exclude the entire branch above 37.

Suppose to the contrary that
$$
                     V=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\v_q(J-1728)\ {\rm odd}}}q=p .
$$
We first prove $p\equiv11\bmod12$ and $p<10^9$, together with a necessary integer trace test for small auxiliary primes.

## The sign at the ramified Eisenstein prime

The [original three fixed trace theorem](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md) gives the following actual comparison on $G_M$. Relative to the fixed CM curve $B_*:Y^2+Y=X^3$, the oriented scalar ratio $\nu$ has order dividing twelve. Its sixth power $\theta$ is the restriction of the rational quadratic character for $\mathbf Q(\sqrt{ep})$, $e\in\{1,2,3,6\}$. It has genuine ramification at $p$. Here $M$ is unramified and inert at $p$, so $p\equiv2\bmod3$. The positive own contact with $1728$ gives a potentially supersingular fiber with $j=1728$, whence $p\equiv3\bmod4$.

Over $M$ we can replace $3$ by $-1$ in the radicand. Write $e'=1,2,-1,-2$ according as $e=1,2,3,6$. In particular $\theta$ is unramified at the unique prime $\mathfrak t$ over three. In fact

$$
                            \theta(\mathfrak t)=1.                       \tag{1}

$$
To see this, take a degree-one Frobenius lift $g$ of the local field $M_{\mathfrak t}$, which has residue field $\mathbf F_3$. Both $E$ and $B_*$ are potentially good there: for $E$, a true pole at three is excluded by the original restriction $q\equiv\pm1\bmod p$. In the decomposition group modulo the common kernel of their finite inertial actions, a lift of the generator of $\widehat{\mathbf Z}$ gives a continuous procyclic section. Its closed image meets inertia trivially and surjects on the residue Galois group. The corresponding extension is finite totally ramified and both curves are good there by Néron–Ogg–Shafarevich. Thus the chosen lift realizes true good traces on both fibers over $\mathbf F_3$. Frobenius of $B_*$ commutes with its $M$-endomorphisms, all of which are defined over the base. It is an integral $\pi\in\mathcal O_M$ of norm three: the centralizer of the embedded quadratic field in the supersingular endomorphism algebra is this field. This also follows by reducing the CM endomorphisms over the good field and using the degree-three Frobenius endomorphism.

If $\theta(g)=-1$, write $\omega=\nu(g)^4\in\mu_3$; $\nu(g)/\omega=\nu(g)^{-3}$ is a square root of $-1$. For $\beta=\omega\pi$, write $A=\beta+\overline\beta,\ b=(\beta-\overline\beta)/\sqrt{-3}$, integers with $A^2+3b^2=12$. Since $b=0$ would give a rational integer of norm three, $b\ne0$. The trace $a$ of $E$ thus has $p\mid a^2-3b^2$ by the actual CM comparison, while $0<|a^2-3b^2|\le12$. This proves (1). Evaluating in the residue field gives $(e'p/3)=1$. Since $p\equiv2\bmod3$, this leaves exactly $e=2,3$.

At any split rational prime $q\ne p$ which is not a true pole, the same argument over a common totally ramified good field gives, whenever $(ep/q)=-1$,

$$
  p\mid a^2-3b^2\ne0,\qquad |a|\le2\sqrt q,\qquad A^2+3b^2=4q.            \tag{2}

$$
The old three fixed trace theorem proves this comparison including possible nontrivial cubic inertia, and the preceding argument at three uses its same trace identity in the ramified CM base field. In particular $(ep/q)=1$ at every split prime $q<p/4$: such a small prime cannot be a pole. For explicit finite tests one need only enumerate the integers $a,A,b$ in (2), using $b\ne0$. No curve-dependent rational two-division parameter enters.

Quadratic reciprocity gives a convenient expression on ideals. On a prime of $M$ above a split rational $q$, $\theta$ equals $(q/p)$ for $e=3$, and $(q/p)(-2/q)$ for $e=2$, since $p\equiv3\bmod4$ and $3$ can be replaced by $-1$ over $M$. For a general principal ideal $(z)$ coprime to $2p$ these same expressions use the positive integer norm $Nz$ in place of $q$: equivalently pull back the rational quadratic character for $e'p$ by the ideal norm. This description also agrees with (1) at $\mathfrak t$. In particular

$$
           \theta((z))=\theta_8(z)\theta_p(z),\qquad
           \theta_p(z)=(Nz/p).

$$
The first factor is constant on each projective direction of $z\bmod8$: a scalar odd unit multiplies $Nz$ by a square modulo eight. The second is the unique nontrivial quadratic character of $(\mathcal O_M/p)^\times/\mathbf F_p^\times$ (the residue norm is surjective and scalars have square norm).

## The directions modulo eight and the large-prime estimate

Write $z=a+b\zeta_3$. Work with primitive integer coordinate pairs, identified up to simultaneous sign, of norm $0<Nz<4\sqrt3\,p$. The lattice $\mathcal O_M$ in $\mathbf C$ has covolume $g=\sqrt3/2$. The coordinate determinant of two vectors in this disk has absolute value less than $4\sqrt3\,p/g=8p$. Primitive vectors are units modulo $2$ and $p$, since both rational primes are inert. There are $(64-16)/4=12$ projective directions modulo eight. Within any one such direction, coincidence of the $p$-directions forces the determinant to be divisible by $8p$, hence zero. Consequently coincident vectors agree up to sign. In a fixed direction modulo eight, every element with $\theta((z))=1$ must lie in one coset of the kernel of $\theta_p$ in the $p$-directions, giving at most $(p+1)/2$ vectors. The overall capacity is at most $6(p+1)$.

We prove a contradiction for $p\ge10^9$. Write $R=\sqrt{4\sqrt3\,p}$. For $L(x)=\#\{z\in\mathcal O_M:|z|\le x\}$, comparison using centered fundamental parallelograms of circumradius $<1$ gives

$$
      |L(x)-1-\pi x^2/g|\le8x+5\qquad(x\ge1).

$$
There is no boundary issue at $R$, since $R^2$ is irrational. Möbius inversion counts the primitive directions as

$$
 \tfrac12\sum_{d\le R}\mu(d)(L(R/d)-1)
 \ \ge\frac{3R^2}{\pi g}
      -\frac R2\bigl(2\pi/g+8(1+\log R)+5\bigr)>7.63p.                  \tag{3}

$$
The tail of $\sum\mu(d)/d^2=6/\pi^2$ is bounded by $2/R$. For the last inequality $3R^2/(\pi g)=24p/\pi$, and the error divided by $p$ decreases for $R>80\,000$. Substituting $p=10^9$, use $R<84\,000,\ \log R<11.35,\ 2\pi/g<7.3$ to give error $<0.005p$.

Primitive vectors have no inert prime factor; the prime above three was dealt with in (1). If a remaining prime factor has rational norm $q\ge p/4$, its cofactor is primitive of norm $m<16\sqrt3$. The list of possibilities, with signed representation numbers $r(m)=\#\{(a,b):Nz=m,\ \gcd(a,b)=1\}$, is

$$
 (m,r(m))=(1,6),(3,6),(7,12),(13,12),(19,12),(21,12).

$$
For example enumerate one torus-unit and conjugation sector as $0\le 2b\le a$ for $a^2-ab+b^2=m$, also using $a\le6$. The boundary rays give the first two numbers with orbit size six. For every $q$ choose a generator at each of its two split primes. With all associates already present among the $r(m)$ cofactor vectors and after simultaneous sign, at most $r(m)$ bad directions arise at this $q,m$.

Put $L=p/4,\ U=c_m p,\ c_m=4\sqrt3/m$. The rational prime factors in question are $q\equiv1\bmod3,\ L<q<U$. The lower endpoint is not integral. Bennett, Martin, O'Bryant and Rechnitzer, [*Explicit bounds for primes in arithmetic progressions*, Corollary 1.7 (2018 preprint), p. 7](https://arxiv.org/pdf/1802.00085), give $|\vartheta(x;3,1)-x/2|<0.024x/\log x$ for $x\ge10^6$. In particular $0.498x<\vartheta(x;3,1)<0.502x$ for $x\ge L$. Partial summation bounds the number in this interval by

$$
                 0.502\int_L^U\frac{dt}{\log t}
                         +0.004\frac{L}{\log L}.                         \tag{4}

$$
After dividing by $p$ this upper bound is decreasing in $p$, as seen by putting $t=p u$. The following rational bounds record the numerical margins at $p=10^9$, with $c_m\le h_m$ and $\log(10^9h_m)>\ell_m$:

$$
\begin{array}{c|rrrrrr}
m&1&3&7&13&19&21\\\hline
h_m&6.930&2.310&0.990&0.534&0.365&0.330\\
\ell_m&22.6&21.5&20.7&20.0&19.7&19.6
\end{array}

$$
Since $19.3<\log(10^9/4)<19.35$, integration by parts gives

$$
 \int_{1/4}^{h_m}\frac{du}{\log(10^9u)}
   \le \frac{h_m}{\ell_m}-\frac{1}{4(19.35)}
                              +\frac{h_m-1/4}{19.3^2}.

$$
Thus (4), summed with the indicated $r(m)$, is less than $1.62p$. One can check the final arithmetic directly from
$\sum r(m)=60,\ \sum r(m)h_m<83,\ \sum r(m)h_m/\ell_m<3.81$;
the upper bound divided by $p$ is less than

$$
  .502(3.81-15/19.35+68/19.3^2)+.004(15/19.3)<1.62.

$$
It follows from (2) and factorization in $\mathcal O_M$ that more than $7.63p-1.62p=6.01p$ directions have trivial $\theta$, violating the capacity $6(p+1)$.

## Finite exclusion

Use [serre-sole-quartic-prime.cpp](../scripts/serre-sole-quartic-prime.cpp) at commit `f2c7150bcb050a65f21287071e6fed6d57ec2e68`. For each $e=2,3$ the program traverses all **integers** $p=47,59,\ldots$ in the progression through $10^9$. Only primes among them matter. Its probes are all primes $q\le2000$ with $q\equiv1\bmod3$, i.e. split in $M$ (the workflow step label inherited from a different test says “inert”; the source enumerates $q=7,13,\ldots$ in the progression $1\bmod6$ and tests primality).

It tests $ep\bmod q$ against the full table of squares including zero. A nonsquare is a witness if $4q<p$. For larger probes it omits $q=p$ and $q\equiv\pm1\bmod p$. At any remaining probe it checks all $b\ge1,A\ge0$ with $A^2+3b^2=4q$ and $a\ge0$ with $a^2\le4q$. These ranges lose no signs. A nonsquare is a witness if none of these triples satisfies the congruence of (2). Thus every witness contradicts the original point for prime $p$. The fallback trial division is not needed in either row. All arithmetic is integral and the intermediate products fit in unsigned 64-bit integers.

[Public Actions run 48527569528, job 149086224752](https://github.com/Rogerhu12/math-research-public/actions/runs/48527569528/job/149086224752) found a witness for each of the 83,333,330 integers in **each** row. The largest probe used was 277 at $e=2$ and 271 at $e=3$. Neither row had a survivor. Compile with `g++ -O2 -std=c++17 -Wall -Wextra serre-sole-quartic-prime.cpp -o check` and run `./check` without arguments. SHA-256 of standard output: `599de959d18d7b6c8aa68c64e316e5a98b6186aafec686b7792197db34f043d1`. This eliminates $V=p$ and proves the theorem.
