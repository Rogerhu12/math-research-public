# R2747 — The two old traces of the actual tame logarithmic form and the original diagonal as its entire old trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-two-old-traces-of-the-actual-tame-logarithmic-form-and-the-original-diagonal-as-its-entire-old-trace.md)。以下保留全部证明正文。

# The two old traces of the actual tame logarithmic form and the original diagonal as its entire old trace

Keep $K=\mathbf Q(\sqrt{-3})$, $M=720$, the strong prime $q=\pi\bar\pi$ with $\pi\equiv1\bmod M$, and $m=t^h\mid q-1$ with $t>5$. Use the singly depleted weight-two cusp form $F_q$ of [the good-prime realization](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md). Its group is $\Gamma_1(N)\cap\Gamma_0(q)$ over $R=\mathbf Z/m$. Take the fixed $N$ there large enough to include
$$
                     f^*(z)=\sum_{n\equiv1\bmod M}a_n(E_{2025})x^n ,
                      \qquad x=e^{2\pi iz},
$$
a fixed cusp form by progression projection. Assume $q\equiv1\bmod N$ and take $q$ larger than the fixed weight-two Sturm bound at level $\Gamma_1(N)$. Write $\operatorname{Tr}_q$ for the unnormalized trace to $\Gamma_1(N)$, and $W_q$ for the normalized Fricke operator at $q$, with identity old marking. Then
$$
   \boxed{\qquad \operatorname{Tr}_q F_q=0,\qquad
       \operatorname{Tr}_q(F_q|W_q)=\ell_q(Q_q\bmod\pi)\, f^*
                       \quad\text{over }R .\qquad}                \tag{1}
$$
Thus the actual form belongs to the simultaneous kernel of the two degeneracy traces if and only if its own original diagonal is zero at the indicated precision. Here the kernel is taken on modular forms over $R$; passage to the reduction of the characteristic-zero new lattice is not required.

## The first trace

We use the original weight $w(a,b)$: its antisymmetrization in the good-prime realization is equal to $w$ on the whole table by [the complete global sequence, (4)](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). At $q$ the first binary norm slot is spherical. In the second slot use split coordinates $(b_1,b_2)$, with $b_1$ the $(\pi)$ component and norm $b_1b_2$. Its test is
$$
  \varphi(b_1,b_2)=
   {\bf1}_{b_1\in\mathbf Z_q^\times,\,b_2\in\mathbf Z_q}
                              \ell(b_1\bmod q).
$$
Lift $\ell$ to integer representatives before doing Fourier transforms. Diamond translations change the lifted form modulo $m$ by a multiple of the corresponding singly depleted zero-logarithm theta series, which is identically zero. This is the descent proved in the good-prime realization. Consequently one may compute the trace with one chosen lift for each coset, without dividing by $q-1$.

Take the $q+1$ cosets represented by the identity and the finite Fourier transform followed on the transformed test by the $q$ upper translations. They can be realized with identity old action by the Chinese remainder theorem, using representatives $ST^r$ for the right slash action. The spherical slot stays fixed. In the finite Weil calculation the local Weil scalar of the split hyperbolic norm plane is one, with self-dual integral measure. The Fourier transform in the second slot is supported on $y_1\in\mathbf Z_q$, $y_2\in q^{-1}\mathbf Z_q$, and equals
$$
      \frac1q\sum_{x_0\in\mathbf F_q^\times}
          \ell(x_0)\,\mathbf e_q(x_0\,q y_2).
$$
A fixed unit in the argument of the nontrivial additive character is harmless below. The upper translations multiply this by $q$ when $y_1y_2$ is integral, and by zero otherwise. At integral $y_2$ the resulting sum is zero modulo $m$: each index in $R$ occurs $(q-1)/m$ times and $m$ is odd. At $v_q(y_2)=-1$ the surviving domain is $y_1\in q\mathbf Z_q$. On it the sum equals $C+\ell(qy_2)$ modulo $m$, where $C$ is independent of $y$. Indeed substitute $x_0\mapsto x_0/(qy_2)$ and use $\sum_{x_0\ne0}\mathbf e_q(x_0)=-1$. These calculations may be made in the unramified coefficient extension at $t$ containing the $q$th roots of unity.

The rational norm-one factor $\pi/\bar\pi$ has valuations $1,-1$ at these two components. Write $y=(\pi/\bar\pi)c$ in the binary theta variable. At the other finite places it is a unit and is congruent to one at the old modulus, and at infinity it preserves the norm. The new domain is therefore $c_1\in\mathbf Z_q,\ c_2\in\mathbf Z_q^\times$. The weight becomes $\ell(c_2)+C'$ for a fixed constant $C'$. The part with $C'$ is again an identically zero singly depleted theta series, now on the opposite component. The remaining part is $-F_q$ by simultaneous conjugation in both slots, since $w(\bar a,\bar b)=-w(a,b)$. The identity coset contributed $F_q$. This proves the first equality in (1).

## The opposite trace

In weight two the coset trace has the formula
$$
                   \operatorname{Tr}_q(F|W_q)=F|W_q+U_qF .
$$
Indeed the nonidentity cosets after the Fricke operator give the $q$ translates of $F((z+r)/q)/q$. Their sum retains exactly the coefficients at indices divisible by $q$; the old diamond factor is one since $q\equiv1\bmod N$. For $F=F_q$ every coefficient of $F_q|W_q$ of index less than $q$ is zero: its first unary slot in each nonzero summand is a constant multiple of $\theta_c(qz)$ with $c$ a unit at five, and the other slot is holomorphic.

Take $1\le n<q$. From the shell calculation (5) of the good-prime realization, extended to all the global norm shells with the same $w$, we have
$$
            a_{qn}(F_q)=\ell_q(Q_{qn})-B_1(qn).
$$
There are no deeper shells since $qn<q^2$. A term in $B_1(qn)$ satisfies $Na+qNc=qn$ with both slots nonzero. Then $Na$ is divisible by $q$ but smaller than $q^2$, so $a=\pi d$ or $\bar\pi d$ with $q\nmid Nd$. These choices are disjoint and preserve the old weight, and $Nd+Nc=n$. Conversely every nonaxial term of norm sum $n<q$ has both norms prime to $q$. Hence $B_1(qn)=2\ell_q(Q_n)$. Reduction at $(\pi)$ here is legitimate for every $Q_j$, including composite indices, by Section 1 of the complete global sequence.

The depth-one case of (1) in that result, with its exponent taken at the auxiliary $q$ and followed by the present index of order $m\mid q-1$, states precisely
$$
       \ell_q(Q_{qn})-2\ell_q(Q_n)
                  =6a^*(n)\ell_q(Z_q)=a^*(n)\ell_q(Q_q),
 \qquad  a^*(n)=[x^n]f^* .
$$
This uses the same fixed clearing factor in the angular table. If $n\not\equiv1\bmod M$, both sides vanish. Thus (1) holds through every index less than $q$. The left and right are integral weight-two forms at the fixed old level, so the fixed Sturm bound proves the equality over $R$. Since $a^*(1)=1$, it also proves the simultaneous-kernel test.

## Prescribed good coefficients in the trace kernel

There are actual forms realizing arbitrary good-prime data even in the simultaneous kernel. Take any of the study primes $t$ and sets of strong eligible rows $r_i$ with the exterior unit minor of [the high-rank theorem](../notes/2026-12-12-near-linear-exterior-kummer-rank-on-the-original-star-eligible-prime-rows-for-almost-all-moving-study-primes.md). For every $h\ge1$ and each prescribed vector $(b_i)\in(\mathbf Z/t^h)^d$ there are positive-density strong level primes $q>\max_i r_i$, $q\equiv1\bmod N$, $v_t(q-1)=h$, for which
$$
   \operatorname{Tr}_q F_q=\operatorname{Tr}_q(F_q|W_q)=0,\qquad
              a_{r_i}(F_q)=b_i\bmod t^h\quad\text{for every }i.   \tag{6}
$$
Apply [independent specialization at every tame depth](../notes/2026-12-12-independent-specialization-of-the-original-diagonal-and-all-high-rank-starred-exterior-directions-at-every-tame-depth.md) with the compact pairing prescribed zero and the fixed old field enlarged by $\mu_N$. The level prime has all original elliptic multipliers equal to $-1\bmod m$, so both the original star exponent and the coefficient relating the starred product to $Q_q$ are units. Hence $\ell_q(Q_q)=0$. All $\ell_q(Q_{r_i})$ can be prescribed independently: the conversion from the starred representatives used in that theorem multiplies by units modulo $m$ because $t>3$ and the star exponent at each $r_i$ is a $t$-unit. Since $r_i<q$, equation (3) of the good-prime realization reads the complete value $\ell_q(Q_{r_i})$ at coefficient $r_i$. Now (1) proves (6).

The second trace singles out exactly the fixed old cusp direction where a nonzero diagonal would be detected. Formula (6) shows that even an arbitrary vector of complete good readings on these actual forms can occur with this entire trace zero. Detecting it at infinitely many different $t$ remains open.
