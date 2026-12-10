# A logarithmic saving in the total height of the original integral conic product

Let $K=\mathbf Q(\sqrt{-3})$, $X=N^2$ and $N=\prod p^{h_p}>1$ be supported on the good inert study primes in the [simultaneous conic formula](2026-12-10-simultaneous-local-tangents-of-one-global-marked-conic-point-and-the-split-place-height-bound.md). We keep the original integral sphere, the twelve-unit quotient, the two marked points of the conic, and the old integer vector $w$ of the two sections $s_{225},a_{22500}/a_{22500}(0)$. In the notation of that source, the actual norm-one point obeys
$$
          h(\Omega_N)\ll_w N^2\prod_{p\mid N}(1+1/p)
                              (\log(2N))^{1/3}.                     \tag{1}
$$
This is an upper bound for the sum of the absolute valuations over **all** split primes with their logarithmic weights. The proof uses vanishing of the original central toric functional to remove the conjugation-invariant ideal characters in each coordinate separately.

## The two character averages on the actual old table

Put $G=(\mathcal R/180)^\times$, $T=(\mathcal O_K/180)^\times$ and $D_a=\operatorname{diag}(a,\bar a)$. Recall the two oriented vectors $w_\pm$, their projections $\phi_\pm$ onto the fixed $\pi_{144}^B$, and the character $\vartheta=\eta_{22500}/\eta_{225}$ of $T$. On the norm-one fiber $w_\pm(s)=24\phi_\pm(s)$, and $\phi_\pm(sD_a)=\vartheta(a)^{\pm1}\phi_\pm(s)$. The central character of $\pi_{144}^B$ is trivial. The physical $w$ is the fixed integral multiple of $w_+-w_-$ specified in the conic formula. These identities include the unit characters at $2,3,5$ and the ramified-uniformizer prescription at three. [Oriented toric old lines, (1), (2) and (8)](2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md).

For either sign, integration of a vector of $\pi_{144}^B$ against the full global character $\xi_{10}^{\pm1}$ on the CM torus vanishes. Indeed the central base-change value factors as the product of the central values for $E_{225}$ and $E_{22500}$, in either orientation, and the first is zero. Waldspurger's toric period formula applies to the full representation. Equivalently one takes the period of a vector and its complex conjugate in the paired formula. In particular this vanishing holds after *every* old right translation. [Cai–Shu–Tian, §3 and Theorem 1.9](https://arxiv.org/abs/1408.1733).

For a norm-one old letter $s=Q(\alpha,\beta)/N$ and any $a\in T$, the replacement $\beta\mapsto(a/\bar a)\beta$ gives $D_a^{-1}sD_a$. The replacement $\alpha\mapsto(a/\bar a)\alpha$ gives $(a\bar a)^{-1}D_a sD_a$. Both are again on the norm-one fiber. Consequently the respective $T$-averages of $\phi_\pm$ are the averages of
$$
          \vartheta(a)^{\pm1}\phi_\pm(D_a^{-1}s),\qquad
          \vartheta(a)^{\pm1}\phi_\pm(D_a s).
$$
The first expression, with $a$ inverted in the argument of the vector, uses the old unit component $\vartheta^{-1}$ of $\xi_{10}$ for the positive line. The second uses its inverse character on that line. Both vanish by the preceding period identity, and likewise on the negative line. To identify the finite averages, every global torus class has a representative which is a unit at every finite place, by class number one of $K$. At all other finite places the character is unramified and the translated vector is spherical. The weight-two definite archimedean representation is trivial on the compact torus. The unit representatives of the probability integral thus give precisely the uniform average on $T$; global units and rational scalar units act trivially on the integrand. The same reasoning covers letters outside the old special-unitary support by the equality with $24\phi_\pm$ on the entire norm-one fiber. Letters of any other norm stay off that fiber throughout these rotations and their extended weight is zero.

Fix values $A=\mathrm N\alpha$ and $B=\mathrm N\beta=X-A>0$. At each of $2,3,5$ there is a unique prime ideal over the rational prime. When $A$ or $B$ is represented, its old-prime ideal factors are determined by that norm. Choose generators $t_A,t_B$ for the two old parts. For the divisor sum we may average the table over the six generator choices in each coordinate independently. All choices occur in the full integral shell, and their anti-divisors are identical because changing a generator by a sixth root of unity changes the angular value by a root of unity. This associate average commutes with both torus averages above. The remaining generators thus give ray classes in the finite group
$$
                   \mathcal G=(\mathcal O_K/180)^\times/\mu_6 .
$$
More explicitly the table on $\mathcal G^2$ is the associate average of the extended old weight at $Q(t_Au,t_Bv)/N$. Its Fourier coefficients are uniformly bounded by $\|w\|_\infty$, regardless of the old valuations. The two averages just proved imply that every contributing Fourier coefficient $\chi\otimes\psi$ satisfies
$$
                     \chi\ne\chi^{\,c},\qquad \psi\ne\psi^{\,c}.    \tag{2}
$$
Indeed averaging $u$ or $v$ under multiplication by $a/\bar a$ retains exactly those characters equal to their conjugates on that factor. This remains true even when an old residue is a nonunit or zero, since the identity was proved on the actual matrices, before division by the two chosen old factors. The precise coefficients may depend on $A,B,N$; only the finite character set and the bound for their absolute values will be needed. The primitivity condition on the shell is simply $(A,N)=1$: inertness and $A+B=X$ make simultaneous divisibility of the two coordinates by a study prime equivalent to that prime dividing $A$.

## Signed divisors with one specified prime factor

For ideals prime to $30$ let
$$
 a_\chi(n)=\sum_{\mathrm N\mathfrak a=n}\chi(\mathfrak a),\qquad
 d_\chi(n)=\sum_{\mathrm N\mathfrak a=n}\chi(\mathfrak a)d^-(\mathfrak a).
$$
The first is multiplicative, and $d^-$ is the integral vector of the differences of the two valuations at each split prime in the cited conic formula. Its complexification has norm $\|D\|_{\log}=\sum_{\ell\ {\rm split}}|D_\ell|\log\ell$. A split prime $\ell$ with $\ell^k\parallel n$ contributes to the corresponding coordinate of $d_\chi(n)$ the exact number
$$
 a_\chi(n/\ell^k)\sum_{j=0}^k(2j-k)
                 \chi(\lambda)^j\chi(\bar\lambda)^{k-j},             \tag{3}
$$
where $(\lambda)$ is the chosen ideal over $\ell$. Its local sum has absolute value at most $k(k+1)$. Changes of generator have no effect on a character of $\mathcal G$.

Here is a nonnegative multiplicative majorant $f_\chi$. Give every power of $2,3,5$ the value one. For $p\mid N$ give each positive power the value zero, using primitivity. At the other inert primes give even powers the value one and odd powers zero. At the remaining split primes use
$$
 f_\chi(\ell)=
 \begin{cases}|a_\chi(\ell)|&a_\chi(\ell)\ne0,\\
                 1/100&a_\chi(\ell)=0,
 \end{cases}
 \qquad f_\chi(\ell^k)=k+1\quad(k\ge2).
$$
The positive prime values have a fixed lower bound on the split primes, since the group of characters is fixed. On the permitted norms, with the old part of $n$ removed in $a_\chi,d_\chi$, we have
$$
          |a_\chi(n_{(30)'})|\le f_\chi(n),\qquad
          \|d_\chi(n_{(30)'})\|_{\log}
                      \ll_{\mathcal G} f_\chi(n)\log(2n).           \tag{4}
$$
For (4), divide the local bound in (3) by $f_\chi(\ell^k)$ and sum $O_{\mathcal G}(k\log\ell)$ over exact prime powers in $n$. If an inert prime has odd exponent both ideal sums are empty and the inequalities hold with zero on each side.

Let $d$ now denote the order of $\chi/\chi^c$. Over split primes the harmonic mean exponent of $|a_\chi(\ell)|$, measured relative to *all* rational primes, is
$$
            \kappa_d=\frac1d\sum_{j=0}^{d-1}|\cos(\pi j/d)|.
$$
This follows from the prime ideal theorem in the fixed ray classes of $K$: degree-one prime ideals have uniform ray class, the two ideals above a rational split prime give the same absolute value, and the ideals of degree two contribute a convergent harmonic sum. The finite trigonometric sum equals $d^{-1}\csc(\pi/(2d))$ for odd $d$ and $d^{-1}\cot(\pi/(2d))$ for even $d$. When $d$ is odd and nontrivial this is at most $2/3$, with equality only for $d=3$. When $d$ is even it is strictly less than $2/\pi$. Replacing a zero prime coefficient by $1/100$ adds at most $1/100$ to the exponent in this last case; in the odd case there is no zero prime coefficient at split primes. Condition (2) eliminates $d=1$ in both slots. Uniformly over $N$, therefore,
$$
           \sum_{\ell\le Z}\frac{f_\chi(\ell)}{\ell}
                        \le \tfrac23\log\log Z+O_{\mathcal G}(1).   \tag{5}
$$

## The complementary norms

For any pair occurring in (2),
$$
 \sum_{1\le A<X} f_\chi(A)f_\psi(X-A)
   \ll_{\mathcal G} X \prod_{p\mid N}(1+1/p)(\log(2X))^{-2/3}.     \tag{6}
$$
We spell out uniformity in the shift. Since $X$ is odd, write the even one of the two arguments as $2j$, and the odd one as $X-2j$. The functions ignore all powers of two. The two primitive linear polynomials $j,X-2j$ have no fixed prime divisor in their product. Its discriminant is $X^2$; the two roots coincide exactly at the odd primes dividing $N$, and there is just one root at two. Apply the multiplicative-function upper bound of [Henriot, Theorem 3](https://arxiv.org/pdf/1102.1643#page=3) in the two linear polynomials. The [published erratum](https://doi.org/10.1017/S0305004114000280) retains the upper bound and gives an equivalent congruence formulation. The functions here are products of one-variable multiplicative functions, with $f(p^k)\le k+1$ and the divisor-function growth estimates uniform in $N$.

For clarity, take dyadic intervals $Z<j\le2Z$ with $Z\ge X^{1/2}/2$, using a full interval as an upper bound when needed and deleting any vanishing argument. Equivalently truncate the last interval at the endpoint when its length exceeds $Z^{1/2}$, and use the divisor bound on a shorter remainder. Now $Z\gg\|j(X-2j)\|^{1/4}$ for sufficiently large $X$, and the large-interval hypothesis of that theorem holds. The smaller $j<X^{1/2}$ contribute $O_\epsilon(X^{1/2+2\epsilon})$ by the same divisor bounds. In the large intervals the product of the two linear-root factors in the harmonic sum can be majorized by the Euler products of $f_\chi,f_\psi$. By (5) these contribute at most $O((\log X)^{4/3})$; higher prime powers contribute only a bounded factor. The sieve density is bounded by
$$
 (\log X)^{-2}\prod_{p\mid N}\frac{1-1/p}{1-2/p}
            \ll (\log X)^{-2}\prod_{p\mid N}(1+1/p),
$$
where the difference of the local ratios after extracting $1+1/p$ has an absolutely convergent product, and the fixed prime two is handled separately. The discriminant factor in Henriot's upper bound has no positive local terms at $p\mid N$ because $f_\chi(p^k)=f_\psi(p^k)=0$ for $k\ge1$. This also follows by retaining only the coefficient pairs with neither argument divisible by $p$. The geometric sum of the interval lengths proves (6) in both orders.

Finally, multiplying the two ideal sums for $A$ and $B$ gives the vector
$$
              d_\chi(A_{(30)'})a_\psi(B_{(30)'})
                        +a_\chi(A_{(30)'})d_\psi(B_{(30)'}).
$$
The fixed powers of the old primes have zero anti-divisor. The independent six generator choices in each factor contribute a fixed bounded multiplicity, and the original orbit quotient divides the full sum by twelve. Applying the triangle inequality **after** the exact signed ideal sums (3), then (4), (6), and the bounded finite Fourier expansion, bounds the norm of the entire anti-divisor by the right side of (1), up to a fixed factor. Since $\Omega_N\bar\Omega_N=1$, its absolute logarithmic height is precisely one half of that norm. This proves (1) for the unmodified product with its original weights. The simultaneous divisibility under the infinite-primary alternative has logarithmic size $2\sum_{\rm bad} h_p\log p$ when a witness keeps the integral difference nonzero. Inequality (1) saves a power of $\log N$ in the actual height while leaving a factor of order $N^2$ between these scales. It does not prove nonvanishing of the derivative for infinitely many study primes.
