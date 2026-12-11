# R2033 — The exact adjoint Hecke value in every sixfold physical Hermitian norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-adjoint-hecke-value-in-every-sixfold-physical-hermitian-norm.md)。以下保留全部证明正文。

# The exact adjoint Hecke value in every sixfold physical Hermitian norm

Put $K=\mathbf Q(\sqrt{-3})$, $\Lambda=\omega_0\mathcal O_K$, $\Omega=|\omega_0|$, $d=90$ and $c=\pi d/\operatorname{area}(\mathbf C/\Lambda)$. Let $G_n$ be the full Hermitian Gram of the transported $C=a_{225}$ and $R=a_{22500}/a_{22500}(0)$ in [the Eisenstein expansion of the physical norm](../notes/2026-12-11-the-physical-hermitian-gram-is-the-cm-taylor-expansion-of-a-fixed-weight-two-eisenstein-series.md). Use the finite character normalization $\psi_{144}((a))=a\eta_{144}(a)$ and write $b(a)=\eta_{144}(a)^{-2}$. For $6\mid n$ let
$$
       \lambda_n((a))=b(a)(\bar a/a)^{n+1},\qquad
       f_n=\Theta(\psi_{144}\Omega_n),\quad \Omega_n((a))=a^n .
$$
In unitary normalization at the finite places the exact result is
$$
 \boxed{\displaystyle
 \frac{G_n}{G_0}
     =(n+1)!\,c^n\,
       \frac{L_K^{(30)}(1,\lambda_n)}{L_K^{(30)}(1,\lambda_0)}
     =(n+1)!\,c^n\,\frac{L(1,\operatorname{Ad} f_n)}
                              {L(1,\operatorname{Ad} f_0)} .}               \tag{1}
$$
The superscript omits all prime ideals above $2,3,5$. The second quotient uses the finite adjoint $L$-function without archimedean gamma factors. We isolate the character using the actual marked ordinary depletions at **all** split primes. Merely identifying an unlabelled Eisenstein space would not determine it.

## Common old factors, complex scales and integral weights

Take the conjugation-stable common old modulus $\mathfrak f$ large enough for every old lattice and all characters in (7) of the preceding source, supported on exactly the primes above $2,3,5$. Inflate each occurring finite character to $H=(\mathcal O_K/\mathfrak f)^\times$, collecting equal characters. Write $L_{\nu,n}=L_K^{(30)}(1,(\alpha)\mapsto\nu(\alpha)(\bar\alpha/\alpha)^{n+1})$. Only $\nu(e)=e^2$ on the six units contributes. Each old factor omitted or put back in passing to $L^{(30)}$ is independent of $n$ on $6\mid n$: its ideal generator $t$ has $\bar t/t\in\mu_6$ because $2,5$ are inert and $3$ ramifies. Every generator $\Delta$ of an old divisor in (7) has the same property. Thus (6),(7) of the preceding source give constants $h_\nu$ in a fixed number field after one common scalar is removed, such that
$$
 G_n/G_0=(n+1)!c^n
       \frac{\sum_\nu h_\nu L_{\nu,n}}{\sum_\nu h_\nu L_{\nu,0}},
                         \qquad \sum_\nu h_\nu L_{\nu,0}\ne0 .              \tag{2}
$$
There are no new finite characters as $n$ varies in this progression.

Define the individually algebraic numbers
$$
 K_{\nu,n}= (n+1)!\,(2\pi/\sqrt3)^n
                       L_{\nu,n}/\Omega^{2n+2},
 \qquad U_{\nu,n}=h_\nu G_0 d^n
                 K_{\nu,n}/\sum_{\mu}h_\mu K_{\mu,0}.                     \tag{3}
$$
Indeed the algebraicity is the critical-value theorem of Damerell (for the same normalization see [Bannai–Kobayashi, Corollary 2.11](https://arxiv.org/pdf/math/0610163)). Also $c=d(2\pi/\sqrt3)/\Omega^2$, so $\sum_\nu U_{\nu,n}=G_n$. The same algebraic embedding of these numbers and the old vectors will be used at each split prime. Unlike $\Omega$, the period in the Katz theorem is allowed to generate $\Lambda$ as $\Omega_{\mathfrak f}\mathfrak f$. Since $K$ has class number one, take $(s)=\mathfrak f$ and $\Omega_{\mathfrak f}=\omega_0/s$. As the model is real, $\bar\omega_0/\omega_0\in\mu_6$; hence $(\omega_0/\Omega)^{2n+2}$ is constant on $6\mid n$. Apart from this fixed algebraic unit the conversion is the old unit $s^{-(2n+2)}$ at each auxiliary split prime. This records rather than suppresses the period normalization.

## Two depletion calculations

Fix a sufficiently large split prime $l=a\pi$ of $K$ with $\pi=\bar a$ connected at the chosen embedding above $l$. Let $r_a=(\pi/a)^{n+1}$. In the [ordinary unit moments of the physical Gram](../notes/2026-12-11-the-exact-ordinary-unit-mass-of-the-physical-four-variable-gram-on-every-split-ray.md), the actual old eigenvalue is $b(a)$. For the period $\Omega_l$ of the isomorphism of the original formal group with the formal multiplicative group, the precise unit moment is
$$
        \Omega_l^{2n}G_n\,P_b(r_a),\qquad
 P_b(r)=(1-b(a)r/l)(1-b(a)r).
 \tag{4}
$$
This holds also for $n=0$ and does not require either Euler factor to be an $l$-unit there.

On the other hand take the algebraic Hecke character $\varphi_{\nu,n}((\alpha))=\nu(\alpha)^{-1}\alpha^{n+2}\bar\alpha^{-n}$, of type $(k,-j)=(n+2,-n)$. It has conductor dividing the fixed $\mathfrak f$, is unramified at both primes above $l$, and $L_\mathfrak f(\varphi_{\nu,n}^{-1},0)=L_{\nu,n}$. Apply [Bannai–Kobayashi, Theorem 3.11, unramified case](https://arxiv.org/pdf/math/0610163#page=44) with $\mathfrak p=(\pi)$. Its Gauss sum is $1$. The multiplier $1-\varphi_{\nu,n}(\mathfrak p)/l$ is $1-\nu(\pi)^{-1}r_a$. The omission of $\bar{\mathfrak p}=(a)$ from $L_{\mathfrak f\bar{\mathfrak p}}(\varphi_{\nu,n}^{-1},0)$ contributes $1-\varphi_{\nu,n}^{-1}((a))=1-\nu(a)r_a/l$. Thus its net multiplier and exact scalar before the period are
$$
 P_\nu(r)=(1-\nu(a)r/l)(1-\nu(\pi)^{-1}r),\qquad
 (-1)^{2n+1}(n+1)!\,(2\pi/\sqrt3)^n/\Omega_{\mathfrak f}^{2n+2}.
 \tag{5}
$$
The ordinary CM elliptic curve and its differential may be chosen to have the same lattice $\Lambda$ as above. The multiplicative formal-group isomorphism may likewise be the same; changing it changes $\Omega_l$ by an element of $\mathbf Z_l^\times$, which has the same weight continuity below. The factor $\Omega_l^{2n+2}$ from the theorem is two fixed extra powers compared to (4).

Here is the exact use of weight continuity, including the un-depleted factors. Fix any nonnegative $n$ divisible by six and choose $n_i=n+6(l-1)l^i$. If necessary multiply the increment by a fixed common multiple of the finite residue orders of the old $l$-units in (3) and the period conversion $s$. Then $n_i\to n$ $l$-adically and $n_i\to+\infty$ as ordinary integers. The two unit exponents in the Katz integral vary continuously along this sequence: its integrand contains $x^{k-1}y^j=x^{n+1}y^n$ on the two unit groups. The finite ray character is fixed, and the $l$-adic avatar of the extra unramified angular character has the same continuity. Equivalently on any ideal representative away from $l$ the varying power is the power of an $l$-unit; representatives can be chosen once in this finite ray group. The fixed sign in (5), $d^{n_i}$ and $s^{-(2n_i+2)}$ all tend to their values at $n$. Therefore the normalized, depleted quantities $\Omega_l^{2n_i}U_{\nu,n_i}P_\nu((\pi/a)^{n_i+1})$ tend to $\Omega_l^{2n}U_{\nu,n}P_\nu(r_a)$. This invokes only the ordinary bounded measure on units; even if some $l$-adic normalizing scalar is a nonunit it is fixed here. Since $(\pi/a)^{n_i+1}\to0$, the factors $P_\nu$ tend to $1$ and may be removed on the left. Precisely the same argument using the bounded physical measure (4) gives the corresponding limit with $G$ and $P_b$. Consequently the identity $\sum U_{\nu,n_i}=G_{n_i}$ implies
$$
                  \sum_\nu U_{\nu,n}\,[P_\nu(r_a)-P_b(r_a)]=0 .            \tag{6}
$$
All the factors of (6) are algebraic after cancelling the **same** $\Omega_l^{2n}$. It is therefore an algebraic identity also in the complex embedding. This cancellation precedes variation of $l$.

## Fourier separation on the full old ray group

Fix an arbitrary unit $a_0\bmod\mathfrak f$. There are infinitely many distinct rational split primes with degree-one generators $a\equiv a_0\bmod\mathfrak f$: apply the prime ideal theorem in the ray class of $(a_0)$, discard the degree-two primes of zero density by norm, and use principality with a generator in the indicated residue. Choose the completion in which $\pi=\bar a$ is connected. The values of $\nu(a),\nu(\pi), b(a)$ are constant in this family. Dividing (6) by $-r_a/l$ gives a relation
$$
                          l A+B-r_a C=0 ,
$$
where
$$
\begin{aligned}
 A&=\sum_\nu U_{\nu,n}(\nu(\bar a_0)^{-1}-b(a_0)),\\
 B&=\sum_\nu U_{\nu,n}(\nu(a_0)-b(a_0)),\\
 C&=\sum_\nu U_{\nu,n}(\nu(a_0)\nu(\bar a_0)^{-1}-b(a_0)^2).
\end{aligned}
$$
These constants are independent of $l$. Since $|r_a|_\infty=1$, letting $l$ grow gives $A=0$. The $r_a$ take distinct values at two different rational split primes because $(r_a)$ is supported on exactly those two primes above $l$ with nonzero exponents $\pm(n+1)$. Thus $B=C=0$ as well. For every $a_0\in H$ the identity $B=0$ says
$$
                 \sum_\nu U_{\nu,n}\nu(a_0)=G_n b(a_0).
$$
Finite Fourier orthogonality gives $U_{b,n}=G_n$ and $U_{\nu,n}=0$ for every other collected character. In particular at $n=0$ the $b$ term is present with $U_{b,0}=G_0>0$. Thus $h_b\ne0$ and $L_{b,0}\ne0$; applying the $b$ equality at all weights and taking its quotient by the weight-zero equality proves the first formula in (1). No nonvanishing assumption about the other Hecke values was required.

For the second equality put $\psi_n=\psi_{144}\Omega_n$. Then $\bar\psi_n/\psi_n=\lambda_n$ on all good prime ideals, and the dihedral adjoint is $\chi_K\oplus \mathrm{Ind}_{K}^{\mathbf Q}(\lambda_n)$, with taking the inverse character giving the same induced representation. The character $\lambda_n/\lambda_0$ is unramified at all finite primes since $6\mid n$ makes it independent of every choice of generator. At each prime above $2,3,5$ it takes value one, as these primes are all fixed by complex conjugation and their generator quotients belong to $\mu_6$. Thus the local factors at the deleted primes are the same at all weights, and the Dirichlet factor $L(1,\chi_K)$ is fixed. Taking the quotient gives the second equality, with all old factors accounted for.

A period-free algebraic consequence at every sixfold weight is
$$
 \frac{G_{2n}G_0}{G_n^2}\frac{((n+1)!)^2}{(2n+1)!}
 =\frac{L(1,\operatorname{Ad} f_{2n})L(1,\operatorname{Ad} f_0)}
        {L(1,\operatorname{Ad} f_n)^2}.
$$
The equality is valid when $G_n\ne0$, as follows for these physical weights also from the ordinary-$19$ nonvanishing anchor. The external arithmetic denominator has therefore been identified with a fixed normalization of one adjoint family. A uniform estimate on its reduced prime divisors strong enough for the original infinitude claim remains an additional input.

## Rational descent, the primes 2 and 3, and the total logarithmic mass

The ratios in (1) also determine a sequence of actual positive rational numbers after including its factorial and period. Choose a positive rational integer $M$ whose ideal is a period for $b$, supported on $2,3,5$, and use the old residues $u\in(\mathcal O_K/M)^\times$. For $z_u=\omega_0 u/M$ on $\mathbf C/\Lambda$ let $E_n(z_u)=e^*_{n,n+2}(z_u,0)/(A/\pi)^n$ in the usual reduced Kronecker normalization. Direct substitution of $\lambda=(\omega_0/M)\alpha$ in the lattice sum gives
$$
 \sum_u b(u)E_n(z_u)
   =6M^2\omega_0^{-2}(\bar\omega_0/\omega_0)^n
                 (\pi/A)^n\,L_K^{(30)}(1,\lambda_n).
 \tag{7}
$$
One can begin with an extra positive norm exponent and pass to zero by analytic continuation. The phase $(\bar\omega_0/\omega_0)^n$ is exactly one on these sixfold weights. Dividing (7) by its version at $n=0$ rewrites (1) as $(n+1)!\,d^n$ times the ratio of the two old weighted sums.

Here the field descent of these sums can be checked directly at the torsion points, without choosing an unproved rational period. Write $Z(z)=\sigma'(z)/\sigma(z)$, and $\psi_m(z)=\sigma(mz)/\sigma(z)^{m^2}$ up to its fixed constant. Take $m=M+1$. For a nonzero $M$-torsion point $P$ represented by $z_P$ the rational division function has neither zero nor pole there, and
$$
 D\log\psi_m(P)
 =mZ(mz_P)-m^2 Z(z_P)
 =-m(m-1)\bigl(Z(z_P)-\pi\bar z_P/A\bigr).
$$
This uses $mz_P=z_P+Mz_P$ and the exact reduced quasiperiod on the full lattice. Thus the expression in parentheses is a rational function of $P$ over $K$. In the translated Kronecker theta expansion
$$
 \Theta_{P,0}(z,w)=\frac{e^{-\pi w\bar z_P/A}}{\sigma(w)}
                       \frac{\sigma(z+z_P+w)}{\sigma(z+z_P)}
$$
the linear coefficient of the logarithm of the numerator ratio, with that exponential included, is $Z(z+z_P)-\pi\bar z_P/A$. Its Taylor coefficients of positive order and every higher coefficient in $w$ are derivatives of $-\wp$ at $P$. The Taylor coefficients of $\sigma(w)/w$ are in $K$. It follows that all these Laurent coefficients are in $K(P)$ and are Galois-equivariant as functions of $P$. By the Kronecker expansion in Bannai–Kobayashi, Theorem 1.17, this applies to $E_n(P)$ as well. Every $\gamma$ over $K$ acts on the old torsion by a scalar $t\in(\mathcal O_K/M)^\times$, since the endomorphisms are all defined over $K$ and the module is free of rank one. The values $b(u)\in\mu_3\subset K$ are fixed. Hence $\gamma$ multiplies both old sums by $b(t)^{-1}$. Their quotient is in $K$; (1) and the Hermitian norm make $G_n/G_0$ real, hence rational.

There is one integer $D>0$ with $D G_n/G_0\in\mathbf Z_{>0}$ for all $6\mid n$. In [Ônishi, Theorem 2.10](https://arxiv.org/pdf/1003.2927#page=7), sigma itself is Hurwitz integral over $\mathbf Z[\mu_1/2,\mu_2,\mu_3,\mu_4,\mu_6]$. Here $\mu_1=\mu_2=\mu_3=\mu_4=0,\ \mu_6=1$, so this includes both $2$ and $3$. Each fixed algebraic unary is a linear combination of $\sigma^d x^i y^j$, $j=0,1$ and $2i+3j\le d$. The identities $\sigma^2x=(\sigma')^2-\sigma\sigma''$ and $2\sigma^3y=-\sigma^2\sigma'''+3\sigma\sigma'\sigma''-2(\sigma')^3$ express these in products of Hurwitz integral series up to a **single fixed** factor $2$ per unary. Differentiation and products preserve Hurwitz integrality. The finite transported tensor coordinates, their coefficient conjugates, and $G_0^{-1}$ require only one more fixed algebraic denominator. Clear these denominators by a rational integer. There is no loss proportional to $n$ at the primes $2$ or $3$. Positivity at every sixfold positive weight follows from the ordinary-$19$ anchor for $u_n(C)$; it also follows from (1) and the nonvanishing on the line $\Re s=1$ proved next.

For the archimedean size one has an elementary two-sided logarithmic bound at $s=1$. For $j=1,2$ and every $x\ge2$,
$$
       \left|\sum_{N\mathfrak a\le x}^{(30)}
                                \lambda_n(\mathfrak a)^j\right|
                      \ll(n+1)\sqrt x .
$$
To prove it, split the element sum into fixed old residue classes and divide by six. In one class the remaining weight on the complex plane is an angular exponential of nonzero order $2j(n+1)$, whose disk integral vanishes. Replacing its area integral by its lattice sum costs $O(\sqrt x)$ boundary cells, and $O((n+1)\sqrt x)$ for the interior errors by integrating the gradient bound $O((n+1)/|z|)$. Consequently, by cutting the Dirichlet series at $(n+2)^4$ and partial summation, $|L^{(30)}(\sigma,\lambda_n^j)|\ll\log(n+2)$ and $|(L^{(30)})'(\sigma,\lambda_n)|\ll\log^2(n+2)$ throughout $1\le\sigma\le2$. At $\sigma=1+\epsilon$ the nonnegative trigonometric polynomial $3+4\cos t+\cos(2t)\ge0$ in the logarithm of the Euler products gives
$$
  1\le\zeta_K(1+\epsilon)^3
      |L^{(30)}(1+\epsilon,\lambda_n)|^4
      |L^{(30)}(1+\epsilon,\lambda_n^2)|.
$$
Using the simple pole of $\zeta_K$ gives $|L^{(30)}(1+\epsilon,\lambda_n)|\gg\epsilon^{3/4}(\log(n+2))^{-1/4}$. Taking $\epsilon=(\log(n+2))^{-12}$ makes the derivative error $O((\log(n+2))^{-10})$, smaller than that lower bound. Thus for $n$ large the logarithm of the absolute value of the $L$-factor in (1) is $O(\log\log(n+2))$. In particular the **total** numerator size of this positive integer is
$$
       \log(DG_n/G_0)=\log((n+1)!)+n\log c
                                  +O(\log\log(n+2)).                       \tag{8}
$$

The sign and scale of the linear term can be determined without a numerical period approximation. The positive real primitive period of $y^2=x^3+1$ is $\Omega_{\mathbf R}=\int_{-1}^{\infty}dx/\sqrt{1+x^3}=B(1/3,1/2)$ by dividing at zero and using the beta reflection identity. For this model $\Omega_{\mathbf R}=\sqrt3\,|\omega_0|$. Indeed the lattice $\mathcal O_K$ has $g_3>0$: in $E_6((-1+i\sqrt3)/2)$ the first Fourier contribution is positive, and all even negative contributions have absolute sum less than $504\sum_{j\ge2}2j^5/200^j<1$, since $e^{\pi\sqrt3}>200$. The real proportionality constant between $g_3$ and $E_6$ is positive. Our $g_3=-4$ therefore rotates the lattice generator by $\pi/6$ modulo $\pi/3$. The shortest real vector of that rotated hexagonal lattice has length $\sqrt3\,|\omega_0|$. It follows that
$$
            c=\frac{180\sqrt3\,\pi}{B(1/3,1/2)^2},\qquad 4<\log c<4.02 .
$$
For a direct two-decimal estimate split the beta integral at $1/2$. The result is the sum, for $(a,b)=(1/3,1/2),(1/2,1/3)$, of $2^{-a}\sum_{k\ge0}(1-b)_k/(2^k k!(a+k))$. Retaining $0\le k\le5$ gives a lower bound; the omitted terms in each sum have total at most $2^{-a-5}/(6+a)$. Substitution gives $4.20<B(1/3,1/2)<4.22$, and the displayed bounds for $\log c$ follow. The usual inert factorial baseline at a native weight uses $v_p(n!)-n/(p+1)$; for each fixed inert prime its slope in $n$ is $2/(p^2-1)$. Even allowing all primes, the sum of these linear costs is at most $2\sum_{m\ge2}\log(m)/m^2<3$, by expanding $1/(p^2-1)$ in prime powers and using the integral test. In fact after deleting the old primes the inert primes begin at $11$, so their sum is bounded by $(121/60)((\log 11)/121+(1+\log11)/11)<0.67$. The binomial carry in the exact native Gram has size $O(\log_p(n+1))$ at each fixed prime and does not change that slope. Consequently $\log c$ is strictly larger than the sum of the native forced inert linear slopes. This comparison does not remove the larger factorial on the archimedean side of (8) or bound the reduced denominator after cancellation by the two original unaries.
