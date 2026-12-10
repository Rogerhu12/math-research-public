# R1763 — The Frobenius trace polynomials and the first Witt coefficient of the ordinary division kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-trace-polynomials-and-the-first-witt-coefficient-of-the-ordinary-division-kernel.md)。以下保留全部证明正文。

# The Frobenius trace polynomials and the first Witt coefficient of the ordinary division kernel

On $E_1:y^2=x^3+1$ use $x=\wp(z)$, $y=\wp'(z)/2$, the reduced sigma with $\sigma'(0)=1$, and $\Lambda=\Omega\mathcal O_K$, $K=\mathbf Q(\delta)$, $\delta=i\sqrt3$, $\omega=(-1+\delta)/2$. For the ordinary prime $q=\pi a>3$, with $\pi$ the arithmetic Frobenius endomorphism and $a=\bar\pi$, put
$$
 N=(q-1)/6,\qquad t_q=\pi+a,\qquad a=m+n\omega .
$$
The trace satisfies $|t_q|\le2\sqrt q$ and $t_q\not\equiv0\bmod q$. Write $D_0(X)$ for the characteristic-zero monic sextic quotient of the punctured kernel of $[a]$, $X=x^3$. Its native reduction is the polynomial $D$ in the [ordinary tangent digit](../notes/2026-12-10-the-original-ordinary-tangent-digit-from-one-residue-field-division-polynomial.md). An overline on an expression below means reduction at $(\pi)$.

## The uniform polynomials and the marked endpoint

In the odd parameter $w=x^{-1/2}=z+O(z^7)$ put $s=w^6$ and
$$
 d_j=\binom{-1/2}{j},\qquad z(w)=w\sum_{i\ge0}\frac{d_i}{6i+1}s^i,\qquad
 G_j(A)=[w^{6j+1}]\frac{\sigma(Az(w))}{A}.
$$
Then $G_j\in\mathbf Q[A^6]$ has degree at most $j$ in $A^6$ and $G_j(0)=d_j/(6j+1)\ne0$. The kernel polynomial satisfies
$$
        D(X)=\sum_{j=0}^{N-1}\overline{G_j(t_q)}X^{N-j}+d(q).         \tag{1}
$$
Let $\epsilon\in\{\pm1\}$ be the residue of $a$ modulo $\delta$, put $\mathfrak s(b)=1$ on $2\mathcal O_K$ and $-1$ elsewhere, and set $\zeta_6=\exp(\pi_{\mathbf R}i/3)$. Then
$$
 d(q)=\overline{\epsilon\,\mathfrak s((a-\epsilon)/\delta)\,
                \zeta_6^{-\epsilon n}\,2^{(q-1)/3}/t_q}.              \tag{2}
$$
Thus the whole interior uses one bounded integral trace argument, and the endpoint also uses the fixed old congruences and the cubic residue of $2$.

Indeed $dz/dw=(1+w^6)^{-1/2}$. The division function in its exact sigma normalization gives
$$
 \psi_a=\sigma(az)/\sigma(z)^q=aD_0(x^3),\qquad
 s^ND_0(1/s)=\frac{\sigma(a z(w))}{aw}
           \left(\frac{w}{\sigma(z(w))}\right)^q .                    \tag{3}
$$
For ordinary $q$, $\Sigma(w)/w=\sigma(z(w))/w$ is an integral unit. This uses ordinary sigma integrality in the Néron parameter. The hexagonal rotation excludes the quadratic exponential correction, and the change $-x/y=w(1+w^6)^{-1/2}$ has integral inverse. See the [opposite-ray normalization](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). The series $z(w)$ and its inverse are integral in degrees less than $q$, hence $\sigma(z)$ is also integral in that range. In particular $G_j(A)$ is coefficientwise integral at $q$ for $j<N$. The last factor of (3) reduces to $1+O(w^{6q})$. Now $a\equiv t_q\bmod\pi$ gives (1) through every positive power of $X$. It also gives $d(q)=\overline{G_N(a)}$ with $a$ retained before reduction.

To evaluate that endpoint take $t=\Omega/\delta$. Its point $T$ satisfies $x(T)=0$, $y(T)=\pm1$. Put $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$ and $\Theta(t)=\exp(-|t|^2/(2A_\Lambda))\sigma(t)$. As $(a-\epsilon)t\in\Lambda$, sigma translation with quasi-period $\bar\lambda/A_\Lambda$ gives
$$
 \psi_a(T)=\epsilon\,\mathfrak s((a-\epsilon)/\delta)
     \exp\left(\frac{\epsilon(\bar a-a)|t|^2}{2A_\Lambda}\right)
     \Theta(t)^{1-q}.
$$
Here $A_\Lambda=\sqrt3|\Omega|^2/(2\pi_{\mathbf R})$, so the exponential is $\zeta_6^{-\epsilon n}$. With multiplier $2$ in the same calculation $2t=-t+3t$, where $3t=-\delta\Omega$ has sign $-1$. Hence $\Theta(t)^{-3}=\psi_2(T)=-2y(T)$. Since $(q-1)/3$ is even, the power $\Theta(t)^{1-q}$ is $2^{(q-1)/3}$. Dividing by $a$ and reducing proves (2).

## The boundary in degree $q$

The polynomial
$$
      R_q(A)=G_N(A)-d_N(1-A^{q-1})/q
$$
is coefficientwise integral at $q$. There is a first Witt coefficient identity
$$
 d_N\left(\frac{t_q^{\,q-1}-1}{q}+t_q^{-2}\right)
       =\overline{R_q(t_q)}-d(q)\qquad\text{in }\mathbf F_q .         \tag{4}
$$
In fact $[w^q]z(w)=d_N/q$. All preceding coefficients of $z(w)$ and $\sigma(z)$ are integral. As $[w^q]\Sigma(w)$ is integral, one has $[z^q]\sigma(z)\in-d_N/q+\mathbf Z_{(q)}$. Only the linear and degree-$q$ terms can give a pole in $G_N$. Their polar polynomial is the one subtracted in $R_q$. Finally $a=t_q-q/a\equiv t_q-q/t_q\bmod q^2$, so $(a^{q-1}-1)/q\equiv(t_q^{q-1}-1)/q+t_q^{-2}\bmod q$. Together with $d(q)=\overline{G_N(a)}$ this proves (4). The coefficient $d_N$ is a unit, since $2N<q$.

## An increasing interval of actual nonzero coefficients and traces

For $Y\ge3$ and $1\le J\le(Y-1)/6$, at most
$$
                           O((J+1)^2\sqrt Y)                           \tag{5}
$$
split primes $Y\le q\le2Y$ have a zero coefficient $[X^{N-j}]D$ for some $1\le j\le J$ with $j<N$. In particular all these coefficients through $Y^{1/4-\varepsilon}$ are simultaneously nonzero on a relative-density-one set of ordinary primes for any fixed $\varepsilon>0$.

Here are uniform height bounds used in the count. There are integers $b_j>0$ with $\log b_j\ll j\log(j+2)$ such that $b_jG_j$ has integral coefficients of absolute value at most $\exp(O(j\log(j+2)))$. To verify this, integrate $d\zeta=-x\,dz$ and use
$$
 \zeta(z(w))=w^{-1}U(s),\quad
 U(s)=-\sum_{i\ge0}\frac{d_i}{6i-1}s^i,\quad
 d\log(\Sigma(w)/w)=\big(U(s)(1+s)^{-1/2}-1\big)\,dw/w .
$$
At index $i\ge1$ every coefficient of $U$, $z(w)/w$ and $\log(\Sigma(w)/w)$ has $\ell$-valuation at least $-C i/(\ell-1)$ for an absolute $C$, with support in primes $\ell\le6i+1$ in its denominator. Indeed $d_i=(-1)^i4^{-i}\binom{2i}{i}$, and the valuations of the possible factors $6k\pm1$ and $6k$ in the two integrations are $O(i/(\ell-1))$ for $k\le i$, using $\ell^e\ge1+e(\ell-1)$. Products preserve the linear bound since their indices add. Exponentiation adds at most $i/(\ell-1)$ by the factorial estimate. Inverting the substitution $w\mapsto wV(w^6)$ with $V(0)=1$ and composing back preserves a bound of the same form: in each term the excesses over the linear degree sum to $6i$, and inversion requires no division beyond the linear coefficient. The same holds on substituting $Az(w)$. Taking common exponents $\lfloor C'i/(\ell-1)\rfloor$ and using $\sum_{\ell\le x}\log(\ell)/(\ell-1)\ll\log(2x)$ gives the stated denominator size. On $|A|=1$ choose a fixed small complex disk for $w$; Cauchy's inequality twice gives a bound $\exp(O(i))$ for the rational coefficients before clearing denominators.

There are $O(\sqrt Y)$ possible integral $t_q$. For each $t$ with $G_j(t)\ne0$, the nonzero integer $b_jG_j(t)$ has logarithmic size $O(j\log(2Y))$, hence at most $O(j)$ prime divisors of size at least $Y$. The fixed polynomial $G_j$ has at most $6j$ integer roots. For each such trace the CM norm identity $4q=t_q^2+3n^2$ gives $O(\sqrt Y)$ possible primes. When $j<N$ none of the possible denominator primes equals $q$. Summation gives (5).

One can also keep the entire orbit and the original old polynomial. For $1\le j<N$ put
$$
 S_j(A)=-j[s^j]\log(\sigma(Az(w))/(Aw)).
$$
Newton's identity applied to (3) gives $\operatorname{Tr}_{\mathcal A/\mathbf F_q}X^j=\overline{S_j(t_q)}$. In this range the logarithm involves only denominators smaller than $q$. Write $\wp(z)=z^{-2}+\sum_{j\ge1}c_j z^{6j-2}$. One has $c_1=-1/7$ and
$$
 ((6j-2)(6j-3)-12)c_j=6\sum_{i=1}^{j-1}c_ic_{j-i}\qquad(j\ge2)
$$
by $\wp''=6\wp^2$. Thus $(-1)^jc_j>0$. Using $-(\log\sigma)''=\wp$, the leading coefficient of $S_j$ is $c_j/(6(6j-1))$, so its degree in $A$ is exactly $6j$. The same denominator and height bounds apply by taking a formal logarithm at one.

Writing $P_{225}(X)=\sum_{e=0}^{14}p_eX^e$, $p_{14}=35$, gives
$$
 \operatorname{Tr}_{\mathcal A/\mathbf F_q}(P_{225}(X)X^j)
       =\sum_{e=0}^{14}p_e\,\overline{S_{j+e}(t_q)}
       \qquad(1\le j<N-14).                                         \tag{6}
$$
Its trace polynomial has exact degree $6(j+14)$. The preceding prime-divisor argument shows all the indicated traces through $J$ are nonzero outside $O((J+14)^2\sqrt Y)$ primes. The tangent digit also contains the native sigma marking and a cyclic logarithmic weight. The simultaneous estimate here is for (1) and (6), before that final signed contraction.
