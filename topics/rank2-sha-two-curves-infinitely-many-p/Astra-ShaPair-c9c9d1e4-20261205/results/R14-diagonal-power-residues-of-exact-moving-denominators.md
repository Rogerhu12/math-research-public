# R14 — A positive share of residue classes among the actual moving prime denominators

**Status. Proved intermediate result.** Keep the fixed direction $U_Q^{\rm dir}$ and the exact valuation $v_P(U_Q^{\rm dir})=-2$ from R12. There is an absolute $\eta>0$ depending only on the old data, independent of the sufficiently large split study prime $p$. For each original $Q$ choose any subset $\mathcal A_Q$ of at most $\eta p$ classes in $\mathbf F_Q^\times/\mathbf F_Q^{\times p}$. In the rectangular boxes of (1) of R12, at least $\gg_p X^2/(\log X)^4$ of its prime pairs satisfy
$$
              v_P(U_Q^{\rm dir})=-2,\qquad
              P\bmod Q\ \notin\mathcal A_Q .
 \tag{1}
$$
The choice of excluded sets may depend on $X$, on $Q$ and on the complete factorization. In particular, for arbitrarily large genuine auxiliary $Q$, the known exact prime denominator layers of $U_Q^{\rm dir}$ represent more than $\eta p$ classes at their *own* $Q$. For $p>\eta^{-1}$ one may exclude the identity class. Then $-2\operatorname{ind}_Q(P)$ is a nonzero summand of the discrete logarithm of the actual complete rational lift modulo $Q$. The statement retains the original Euler factor and the full primitive shell through the R12 valuation.

## Keeping the dependence on the Gaussian ray

Fix $p$ first, then send $X$ to infinity. Use exactly the R12 fields and at most the prime divisors $2,3,73,137,p$ in the progression modulus $W$ of that proof; take $4D\mid W$ as there. Use the fixed R12 progressions $Q=q_0+Wx$, $P=b_0+Wy$, for which $Q,P,s=(219Q-P)/2,t=(219Q+P)/4$ satisfy their abelian residue conditions. For a prescribed conjugacy class $C_i$ of a Galois field $K_i/\mathbf Q$, let $\kappa_i=|C_i|/[K_i:K_i^{\rm ab}]$. If a progression fixes a compatible residue modulo the conductor of its maximal abelian subfield, its conditional density within the reduced progression is $\kappa_i$. This follows from Chebotarev in $K_i\mathbf Q(\zeta_W)$ and $K_i\cap\mathbf Q(\zeta_W)=K_i^{\rm ab}$ when the conductor divides $W$. In particular $\kappa_P=1$, $\kappa_s,\kappa_t>0$ are fixed, while $\kappa_Q$ may vary with $p$.

The singular series of Frei–Tinková, [Theorem 1.4 and formula (1.15)](https://doi.org/10.1112/mtk.70142), for the R12 variable change equals
$$
  \kappa_Q\kappa_s\kappa_t\,(W/\varphi(W))^4\,
       \prod_{\ell\nmid W}\frac{1-3/\ell}{(1-1/\ell)^3}.         \tag{2}
$$
Indeed each form has constant compatible unit residue modulo $D$; when dividing by $2,4$ one uses $4D\mid W$. Every $\ell\mid W$ sees only unit outputs. For $\ell\nmid W$, the four zero sets in the $Q,P$ plane are the four distinct lines $Q=0$, $P=0$, $P=\pm219Q$, because $2,3,73\mid W$. The fraction avoiding them is $(\ell-1)(\ell-3)/\ell^2$. Dividing by $(1-1/\ell)^4$ gives (2). The Euler product there stays between positive absolute constants as $p$ varies; its factors outside the fixed primes are $1+O(\ell^{-2})$, and $p$ only removes one factor. Also $W/\varphi(W)$ stays bounded. The area of the changed box is $0.1X^2/W^2$. Bounding the logarithmic weights above by $O((\log X)^4)$, (2) yields, for an old-data constant $c>0$ and sufficiently large $X$ depending on $p$, at least
$$
                      c\,\frac{\kappa_Q X^2}{W^2(\log X)^4}     \tag{3}
$$
full R12 pairs. On the other hand the number of eligible $Q$ in the box (regardless of $P$) is at most $C\kappa_Q X/(W\log X)$ for sufficiently large $X$ depending on $p$, by the one-variable Chebotarev assertion and bounded $W/\varphi(W)$. The same $\kappa_Q$ occurs on both sides.

## A single row and a single prescribed residue class

Fix such a $Q$; assume $Q\nmid W$. Write $P=b_0+Wy$ with $130X<P<140X$, an interval of length $Y=10X/W+O(1)$ in $y$. Fix any one coset $\mathcal C$ of the subgroup of $p$th powers modulo $Q$. We bound above the number of these $P$ for which $P,s,t$ are prime and $P\bmod Q\in\mathcal C$, dropping their Artin conditions for this upper bound. Set $R=X^{1/16}$. For each squarefree $d\le R^2$ supported on primes $\ell\nmid W$ with $\ell\le R$, the congruence $d\mid P s t$ has precisely $\rho(d)=3^{\omega(d)}$ solutions in $y\bmod d$. Here $Q>R$, and the roots for $P$ modulo each $\ell$ are distinct. On each progression, character orthogonality and the Pólya–Vinogradov inequality give
$$
 \#\{y:\ P\bmod Q\in\mathcal C,\ d\mid Pst\}
   = \frac{Y}{p}\frac{\rho(d)}d
              + O\bigl(\rho(d)\sqrt Q\log Q\bigr),                \tag{4}
$$
uniformly in $Q,p,\mathcal C$. Indeed $P$ runs through an arithmetic progression of step $Wd$ invertible modulo $Q$, so after dividing by the step and a translation each nontrivial character sum is an ordinary interval sum. The $1/p$ outside the sum of the $p-1$ nontrivial characters preserves the error constant. The principal character misses only multiples of $Q$, contributing $O(1+Y/(dQ))$ per progression, absorbed in (4). For completeness, the interval bound follows by completing the primitive nontrivial character modulo the prime $Q$: every nonzero Fourier coefficient is a Gauss sum of absolute value $\sqrt Q$, and the Fourier transform of an interval has sum of absolute values $O(Q\log Q)$. Complete periods sum to zero.

An elementary Selberg upper bound applied to (4) is
$$
       \#\{P,s,t\ {\rm prime},\ P\bmod Q\in\mathcal C\}
         \le C'\frac{X}{pW(\log X)^3}+O(X^{3/4}),                \tag{5}
$$
with $C'$ independent of $p,W,Q$. We give the sieve details. For squarefree $d\le R$ supported outside $W$ put $g(d)=3^{\omega(d)}/d$, $h(d)=\prod_{\ell\mid d}3/(\ell-3)$, and $H=\sum_{d\le R}h(d)$ over these $d$. For real weights $\lambda_d$ with $\lambda_1=1$, use the upper majorant $(\sum_{d\mid Pst}\lambda_d)^2$ for primality of the three factors in this box (all are $>R$). Its main coefficient is
$$
 \sum_{d,e\le R}\lambda_d\lambda_e g([d,e])
      =\sum_{k\le R}\frac{1}{h(k)}
                 \left(\sum_{d:\,k\mid d}\lambda_d g(d)\right)^2 .
$$
The identity follows at each shared prime from $1+1/h(\ell)=1/g(\ell)$. Make the inner sum $\mu(k)h(k)/H$. Möbius inversion gives $\lambda_1=1$ and $|\lambda_d|\le h(d)/g(d)\ll_\epsilon d^\epsilon$, with the bound independent of $W$ since $\ell\ge5$. The main coefficient is $1/H$. We have $H\gg(\log R)^3$ uniformly: restrict to squarefree products of primes outside $W$ below $R^{1/C_0}$ for a sufficiently large absolute $C_0$. Give these products masses proportional to $h(d)$. The expected $\log d$ is $3\sum_{\ell\le R^{1/C_0},\,\ell\nmid W}\log\ell/\ell<(\log R)/2$ for large $R$, by Mertens' estimate. At least half the mass therefore occurs at $d\le R$. The total mass before normalization is the product of $(1-3/\ell)^{-1}$ at the indicated primes, $\gg(\log R)^3$ by Mertens, uniformly after deleting the fixed old primes and one varying $p$. In (4) the sum of the errors over $d,e\le R$ is $O_\epsilon(\sqrt X\log X\,R^{2+\epsilon})$ after adjusting $\epsilon$, since $\rho([d,e])\ll_\epsilon(de)^\epsilon$. This is $O(X^{3/4})$ and proves (5).

Finally sum (5) over the at most $\eta p$ excluded cosets in each row and the eligible $Q$. For fixed $p,W$ and large $X$ the total error is $o_p(X^2/(\log X)^4)$. The main upper bound is at most $C''\eta\kappa_Q X^2/(W^2(\log X)^4)$ with $C''$ independent of $p$. Fix $\eta<c/(2C'')$ using (3), and subtract. This proves (1) and allows different excluded cosets in every row. If all contributing rows had at most $\eta p$ realized classes, excluding exactly those classes row by row would contradict (1).

A collection of nonzero discrete logarithms can have zero sum, and the uncounted prime factors of the complete lift also contribute. The calculation gives lower bounds for actual individual diagonal terms and their attained residue classes. It does not yet give a lower bound for the full diagonal class.