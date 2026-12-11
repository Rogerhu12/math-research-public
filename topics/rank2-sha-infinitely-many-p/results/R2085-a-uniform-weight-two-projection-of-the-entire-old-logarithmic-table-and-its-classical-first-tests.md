# R2085 — A uniform weight-two projection of the entire old logarithmic table and its classical first tests

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md)。以下保留全部证明正文。

# A uniform weight-two projection of the entire old logarithmic table and its classical first tests

Use the entire old integer table $w(a,b)$ of [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md), with the same clearing factor. Keep $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $M=720$, $A=E_{225}, B=E_{2025}$ and the old ray of sufficiently large primes $p=\pi\bar\pi$ with $\pi\equiv1\bmod M$. The unit root $u=u_B$, the other root $v=p/u$, and the exact stabilized number $\Lambda_p^*$ are as in [the repeated shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). Work at the embedding defined by $(\pi)$ when reading individual coordinates $b$ in an integral norm shell. This is the **direction** embedding. The opposite embedding used to normalize $\Lambda_p^*$ in the repeated shell remains unchanged. Both $u,\Lambda_p^*$ are rational $p$-adic numbers.

Put $q=e^{2\pi i z}$ in classical forms, using it also as a formal parameter. Write $U(\sum c_n q^n)=\sum c_{pn} q^n$, $V(\sum c_n q^n)=\sum c_n q^{pn}$, and
$$
  F(q)=\sum_{m\equiv1\bmod M} a_m(B)q^m,\qquad F_p=(1-vV)F.
$$
Then $F$ is a fixed weight-two cusp form at finite tame level by the finite Fourier projector on indices, and $UF_p=u F_p$, since multiplication by $p$ preserves the residue and $a_{p^j}(B)=u\,a_{p^{j-1}}(B)+v^j$ for $j\ge1$.

Define the full logarithmic series by
$$
        H_p(q)=\sum_{\substack{a,b\in\mathcal O\\\pi\nmid b}}
           w(a,b)\frac{\log_p b}{\log_p(1+p)} q^{N(a)+N(b)} .
$$
All terms are integral. There is an estimate on the full coefficient sequence at every stage:
$$
 \boxed{\displaystyle
     U^k(U^2-1)H_p
         \equiv6u^{k+2}\Lambda_p^*\,F_p
                             \pmod{p^{k+1}}\qquad(k\ge0).}        \tag{1}
$$
Thus after removing the two eigenvalues $1,-1$ the $U$-orbit has one explicitly given ordinary limit with an error uniform in **all** output indices. The same precision is obtainable from a fixed-level classical family, with no variable level in its input. Set
$$
       d_k=(p-1)p^k,\qquad
       \mathcal H_d(q)=\sum_{a,b\in\mathcal O}w(a,b)b^d
                                              q^{N(a)+N(b)}
            \quad(d>0).
$$
These are classical forms of weight $d+2$. Then
$$
     \boxed{\displaystyle
       U^k(U^2-1)\mathcal H_{d_k}
          \equiv6u^{k+2} d_k\log_p(1+p)\,
                      \Lambda_p^* F_p\pmod{p^{2k+2}}.}            \tag{2}
$$
In particular the first test is $U^2-1$ on the **classical** weight-$p+1$ form $-\mathcal H_{p-1}/p$ modulo $p$, giving $6u^2\Lambda_p^*F_p$ there.

## The exact second difference before truncation

Write $h_n=[q^n]H_p$, and let $d_n'=\log_p(Q_n)/\log_p(1+p)$ for the global norm-one sequence of the two differences. This is defined on units by the separation there. The following identity in $\mathbf Z_p$ is useful at every $m$ prime to $p$:
$$
       h_{p^r m}-h_{p^{r-2}m}
           =d_{p^r m}'-2d_{p^{r-1}m}'+d_{p^{r-2}m}'
                                           \qquad(r\ge2).        \tag{3}
$$
In $H_p$ the terms with $a=0$ vanish. Indeed if their weight is supported, $D(0,b)$ is an old unitary matrix reducing to an off-diagonal monomial. For diagonal $\operatorname{diag}(b,\bar b)$ at the old level of norm one, take $b$ primary by multiplying by a sixth root, which does not change the weight. Then the two scalar lifts used in (6) of the two differences, one in each slot, show that $S_A\boxtimes S_C$ is taken to a multiple of itself. The first section has center zero. To realize the two different diagonal arguments one can choose two distinct auxiliary primes in those scalar lifts. The action on the product is then the tensor product of the two one-slot actions, with the same normalization by the determinant exponent, so it has the asserted action. A right unit takes this diagonal entry to the off-diagonal one. This proves $w(0,b)=0$, and likewise $w(a,0)=0$.

Now use the decomposition in Section 3 of the two differences for $p^r m$, with
$$
     a=\pi^s\bar\pi^{i-s} A_1,\qquad
     b=\pi^t\bar\pi^{l-t} B_1,
$$
both $A_1,B_1$ prime to the two primes over $p$. For each fixed $i,l$, the total weight over $A_1,B_1$ is zero by simultaneous conjugation, and the weight does not see the distribution between $\pi$ and $\bar\pi$. Thus the contribution to $d'_{p^r m}$ is $(i+1)(l+1)$ times the sum with $\log_p(B_1)/\log_p(1+p)$, while that in $h_{p^r m}$ is $i+1$ times the same sum, since $t=0$ is required. All factors that are powers of the two generators have disappeared **before** taking logs. In the second difference on the right of (3) the multiplier is therefore one for $i=l=0$ and two whenever both are positive. On the left it is one for $i=l=0$, and two for $i,l\ge2$ by subtraction. If one of $i,l$ equals one, then both equal one since $r\ge2$. This again gives two, proving (3).

Taking the normalized logarithm in (1) of the two differences therefore gives
$$
 h_{p^r m}-h_{p^{r-2}m}
       \equiv6a^*(m)\,u^r\Lambda_p^*\bmod p^{r-1}.
$$
For the output index $p^j m$ in (1) set $r=k+2+j$. The coefficient of $F_p$ is $u^j a^*(m)$. This proves (1), in fact with modulus $p^{k+1+j}$ at that index.

## Integral lift by ordinary harmonic powers

Every $\mathcal H_d$ is a finite linear combination of products of the two series
$$
    \sum_{a\equiv c\bmod M}q^{N(a)},\qquad
                 \sum_{b\equiv e\bmod M} b^d q^{N(b)}.
$$
The harmonic theta construction gives weights one and $d+1$, by the binary norm form and the homogeneous harmonic polynomial $b^d$. The level can be taken common to all $d>0$, using the same discriminant module for the lattice $M\mathcal O$. Here one may equivalently use the vector-valued transformation law obtained by Poisson summation of the Gaussian times the harmonic polynomial. The polynomial transforms into its scalar multiple in the same degree, and all residue classes enter the fixed finite Fourier transform of that lattice. The positive-degree series has zero constant at every cusp since each transformed polynomial vanishes at zero.

For every integer $n$ the sum of $w(a,b)$ on $N(a)+N(b)=n,\ \pi\nmid b$ is zero. Indeed the full sum cancels by simultaneous conjugation, and the complementary sum with $b=\pi b'$ cancels by the same conjugation after replacing $w(a,\pi b')$ by $w(a,b')$. For $\pi\nmid b$ we have
$$
            b^{d_k}\equiv 1+d_k\log_p b\pmod{p^{2k+2}}
$$
by the Teichmüller decomposition and exponential series. For $\pi\mid b$ the power has valuation at least $d_k\ge2k+2$. Consequently
$$
           \mathcal H_{d_k}
                \equiv d_k\log_p(1+p)\,H_p\bmod p^{2k+2}.
$$
This proves (2) by (1) and $v_p(d_k\log_p(1+p))=k+1$. The first test uses $d_0\log_p(1+p)/p\equiv-1\bmod p$. On the stronger ray where $p$ is one modulo a common tame principal level, $U$ can also be replaced by the Hecke operator $T_p$ at every occurrence in (2) to this precision. Indeed the other term has the multiplier $p^{d_k+1}$, and the diamond on the fixed residue system is then trivial. This change requires no division by a weight-dependent denominator.

Thus vanishing of the ordinary number forces divisibility by $p^{2k+2}$ at **every** coefficient in (2), for every $k$. Conversely these divisibilities imply its vanishing just by taking the first coefficient. The formula identifies this complete collection with one mode after removing $U^2=1$, so detecting a nonzero logarithm before that removal is alone insufficient.
