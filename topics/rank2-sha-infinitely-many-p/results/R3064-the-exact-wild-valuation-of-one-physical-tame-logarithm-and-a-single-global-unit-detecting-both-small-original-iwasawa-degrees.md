# R3064 — The exact wild valuation of one physical tame logarithm and a single global unit detecting both small original Iwasawa degrees

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-wild-valuation-of-one-physical-tame-logarithm-and-a-single-global-unit-detecting-both-small-original-iwasawa-degrees.md)。以下保留全部证明正文。

# The exact wild valuation of one physical tame logarithm and a single global unit detecting both small original Iwasawa degrees

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the fixed $F_1,F_2$, $A=\log_p F_1+\omega\log_p F_2$, and the original ordinary measure $C_p(X)$ in [the inverse-weight identity](../notes/2026-12-13-one-study-prime-elliptic-unit-logarithm-at-inverse-weight-bounds-the-original-usual-corank-and-gives-the-augmentation-of-every-angular-table.md). Let $p$ be a sufficiently large good split study prime, $\mathfrak p$ the marked prime of $K$, and $\gamma=1+p$. Define
$$
        \lambda_p=\operatorname{ord}_X(C_p(X)\bmod p).
$$
This is finite by the ordinary CM $\mu=0$ theorem of [Gillard and Schneps](https://doi.org/10.1016/0022-314X(87)90013-8), applied to the original one-sided component via the one-variable main conjecture. All low-degree equivalences below also follow directly allowing an infinite reduction order. The original rank and parity give
$$
       \lambda_p\ \ge\ 2+\operatorname{corank}_{\mathbf Z_p}
                                      \Sha(E/\mathbf Q)[p^\infty].
$$

Take any generator $T_2$ of $E[\mathfrak p^2]$. At the marked place $K(E[\mathfrak p^2])$ is totally ramified of degree $e=p(p-1)$ over $\mathbf Q_p$, with maximal ideal $\mathfrak P$. The valuation $\operatorname{ord}_{\mathfrak P}$ gives a uniformizer order one. In the tame subgroup of $(\mathbf Z/p^2)^\times$ let $\hat a$ denote the Teichmüller lift of $a\in\mathbf F_p^\times$, and write $\theta(a)$ for the characteristic-zero Teichmüller root. Form the **single physical tame projection** at this point, taking no wild-character projection:
$$
 H(T_2)=\frac{1}{p-1}\sum_{a\ne0}\theta(a)^{-1} A([\hat a]T_2).
$$
Write $w_2=(p-1)^{-1}\sum_{a\ne0}\theta(a)^{-1} z_0([\hat a]T_2)$ for $z_0=-x/y$. It is a tame eigenuniformizer and $H(T_2)/w_2$ lies in the degree-$p$ wild fixed field of the tame subgroup. Then
$$
 \begin{split}
  2\le\lambda_p\le p-2\quad&\Longrightarrow\quad
            \operatorname{ord}_{\mathfrak P} H(T_2)=(p-1)\lambda_p+p,\\
   &\hspace{12mm}\operatorname{ord}_{\mathrm{wild}}(H(T_2)/w_2)=\lambda_p+1 .
 \end{split}                                                            \tag{1}
$$
For $\lambda_p\ge p-1$ the first order is at least $p(p-1)$. All the assertions hold at every generating point. 

For a genuine global unit choose the least nonnegative residue $[b]_p$ of each residue scalar in the marked $\mathbf F_p$. Set
$$
 Z_p=\prod_{a=1}^{p-1}
   F_1([a^p]T_2)^{[a^{-1}]_p}\,
   F_2([a^p]T_2)^{[\omega a^{-1}]_p}.
$$
Then the following disjoint alternatives hold:
$$
 \begin{array}{c|c}
   \lambda_p & \operatorname{ord}_{\mathfrak P}(Z_p-1)\\ \hline
      2&3p-2\\
      3&4p-3\\
      \ge4&\ge5p-4 .
 \end{array}                                                             \tag{2}
$$
Consequently the single noncongruence $Z_p\not\equiv1\bmod\mathfrak P^{5p-4}$ implies finiteness of the entire usual primary at $p$, and the first row implies it is zero. The exponents are all smaller than $p$. The tested depth is linear in $p$ in a field of ramification index $p(p-1)$.

## Fourier inversion at a physical generator

Use the formal isomorphism $\iota$ over the completed unramified integers and first take $T_2=\iota(\zeta_{p^2}-1)$. All generators differ by the full group of unit scalars. Write $\zeta_p=\zeta_{p^2}^p$. For $m\in\mathbf F_p$ let $\chi_m$ be trivial on the tame subgroup and satisfy $\chi_m(\gamma)=\zeta_p^m$. Let
$$
 S_m=\sum_{b\in(\mathbf Z/p^2)^\times}
          (\theta\chi_m)(b)^{-1} A(bT_2),\qquad x_m=\gamma^{-1}\zeta_p^m-1 .
$$
For $m\ne0$ the exact integral-primitive formula at inverse weight is
$$
 S_m=f^2\Omega_p\, g_m\, C_p(x_m),\qquad
 g_m=p\,\theta(m)^{-1}\zeta_{p^2}^{\hat m}.                              \tag{3}
$$
Indeed $A(\iota(u))=f^2\Omega_p\int ((1+u)^x-1)/x\,d\mu(x)$ for the original bounded additive measure of $G$. This integral identity, including the term at $x=0$, was proved in the inverse-weight note. At a $p^2$th root the primitive Gauss transform kills $p\mathbf Z_p$, and on the units it gives $\theta(x)\chi_m(x)g_m/x$. This recovers $C_p(x_m)$. For the Gauss sum decompose $b=\hat t(1+p)^j$. Summation in $j$ gives zero except for $t=m$, where it gives $p$. This proves the phase as well as the valuation in (3). In particular the valuation at any primitive wild character already detects whether $\lambda_p\le3$ by $v_p(S_m)<1+4/(p-1)$. A physical value in (1) has the additional cancellation now computed.

The wild-constant sum is controlled by the **study-layer distribution**, since the primitive Gauss computation for $m\ne0$ cannot be applied at $m=0$. Write $\pi$ for a generator of the marked $\mathfrak p$. For fixed tame $a$ the points $[\hat a(1+p)^j]T_2$ form a fiber of $[\pi]$ over $[\hat a]\pi T_2$. The exact divisor norm of the normalized functions gives $\sum_j A([\hat a(1+p)^j]T_2)=t(\pi)^{-1} A([\hat a]\pi T_2)$. This is the full fiber norm and has no deleted Euler term. Thus
$$
 S_0=(p-1)t(\pi)^{-1}w_1 L_p,
$$
where $w_1=e_\theta z_0(\pi T_2)$ and $L_p$ is (1) of the inverse-weight note. Since $v_p(L_p)\ge2$, the contribution $S_0/(p(p-1))$ has valuation at least $1+1/(p-1)$. Fourier inversion now gives
$$
 H(T_2)=\frac{S_0}{p(p-1)}
        +\frac{f^2\Omega_p}{p-1}
          \sum_{m=1}^{p-1}\theta(m)^{-1}\zeta_{p^2}^{\hat m} C_p(x_m).   \tag{4}
$$

Use $z=\zeta_{p^2}-1$ over the completed unramified base, so $v_z(p)=e$. Suppose $\lambda=\lambda_p\le p-2$ and let $c_\lambda$ denote the first unit coefficient of $C_p$. Put $b_0=p-\lambda$ and $k_0=p\lambda+b_0<e$. In calculating (4) modulo $z^{k_0+1}$ one may reduce unramified integral coefficients modulo $p$. All lower coefficients of $C_p$ then vanish. Since $x_m\equiv m z^p+O(z^{2p})$ in this range, only $c_\lambda m^\lambda z^{p\lambda}$ can contribute. Terms from the next power of $X$ or from the next term of $x_m^\lambda$ start at least at $p(\lambda+1)>k_0$. For the remaining $\zeta_{p^2}^{\hat m}=(1+z)^{\hat m}$, the coefficient in degree $b\le b_0<p$ reduces to $\binom{m}{b}$. Thus the sums still to inspect are
$$
                 \sum_{m\in\mathbf F_p^\times}
                        m^{\lambda-1}\binom{m}{b}.
$$
They vanish for $b<b_0$, since all positive monomial degrees are below $p-1$. At $b=b_0$ the top degree is $p-1$ with coefficient $1/b_0!$, so the sum equals $-1/b_0!\ne0$. This proves the first formula of (1). For $\lambda\ge p-1$, every $C_p(x_m)$ has valuation at least one, giving the stated lower bound directly. The tame scalar acts by its residue on $z_0(T_2)$ to first order, so $w_2$ has valuation $1/e$. The tame eigenspace on $H(T_2)$ is the same as on $w_2$. Dividing and passing to the degree-$p$ field gives the second formula of (1). Every other generator is a conjugate fixing the local coefficient field and has the same order.

## Recovering the two cases from an algebraic unit with residue-field exponents

At $O$ both fixed functions satisfy $F_j=1+O(z_0^5)$ integrally away from finitely many old primes. For the combination with old mark $t$, the log derivative is proportional to $G\,dz$, with $G(O)=0$ and $G(uY)=G(Y)$ for $u\in\mu_6$. Its coefficient functions in the scalar parameter $z_0$ therefore start in degree at least six. Replacing the old coefficients $t(d)$ by their complex conjugates gives a coefficient function transforming by $u^{-2}=u^4$, so it starts in degree at least four. Each integral coordinate $n_{j,d}$ is a linear combination of these two characters. The invariant differential is a unit times $dz_0$ at $O$. Integrating the orders or just comparing the first derivatives of the normalized functions proves the claim.

In the field of $T_2$, every $F_j([\hat a]T_2)-1$ then has order at least $5$ in $\mathfrak P$. For all sufficiently large $p$,
$$
 v_p\big(p\log_p F_j([\hat a]T_2)\big)\ \ge\ 5/(p-1).
$$
For the $r$th log-series term the valuation is at least $1+5r/e-v_p(r)$. For $v_p(r)=0$ this is greater than $5/(p-1)$, for $v_p(r)=1$ its minimum is the desired bound, and for $v_p(r)\ge2$ it is greater again. The scalar $a^p$ is the residue of $\hat a$ modulo $p^2$. Replacing the two characteristic-zero coefficients $\theta(a)^{-1}$ and $\omega\theta(a)^{-1}$ by their chosen integers modulo $p$ therefore gives
$$
         v_p\big(\log_p Z_p-(p-1)H(T_2)\big)\ \ge\ 5/(p-1).
$$
In integer $\mathfrak P$-orders the error is at least $5p$. This leaves the first two orders in (2) unchanged and retains the lower bound $5p-4$ for all other cases, by (1). Evaluation of the $F_j$ gives global units by the old disjoint-section proof, and $Z_p\equiv1\bmod\mathfrak P$.

It remains important to compare the logarithm with $Z_p-1$, since the ambient field is substantially more ramified than the logarithm isometry range. Write $r=\operatorname{ord}_{\mathfrak P}(Z_p-1)$. For $r>p$ the log is an isometry. For $r=p$ divide the input by the parameter $z_1=z_0(\pi T_2)$ of order $p$. The calculation for the first tame field works in the full local field: the first graded residue of the logarithm is $c-a_p(E)^{-1}c^p$ where $c$ is the nonzero input residue in $\mathbf F_p$. The local field is totally ramified over $\mathbf Q_p$ and $a_p(E)\not\equiv1\bmod p$, as follows from rational three-torsion and Hasse. Thus the logarithm then has order exactly $p$. If $1\le r<p$, the binomial expansion gives $\operatorname{ord}_{\mathfrak P}(Z_p^p-1)=pr$. When $r>1$ this is in the isometry range, and when $r=1$ it is the just treated boundary. Consequently $\operatorname{ord}_{\mathfrak P}(\log_p Z_p)=pr-e\le0$ in the remaining shallow cases. The established log orders in (2) exceed $p$, so $r>p$ and the log gives its exact order. This proves (2).

For clarity, the earlier tame test and the first positive critical value have identical low thresholds. Write $C_p(X)=X^2B(X)$, $x_0=\gamma^{-1}-1$ and $x_1=\gamma^{p-1}-1$. Both have valuation one and their difference has valuation two. Thus $B(x_0)\equiv B(x_1)\bmod p^2$ and the tests $v_p(C_p(x_i))\le3$ are equivalent. The first wild physical test in (2) captures all cases $\lambda_p=3$, including possible cancellation in $B(x_0)$. If $\lambda_p=2$, $B$ is a unit, giving triviality of the usual primary by the same main-conjecture and height argument as in the inverse-weight note. If $\lambda_p=3$, the corank bound and parity give finiteness. No infinitude of primes in these two rows has been established.
