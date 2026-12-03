# R10 supplement — Moving ordinary angular costs on the same Euler minor

**已证明的中间结论；估计的费用不是实际分母的下界。**

Take the actual fixed vector component $V$ of [#52 R9 supplement](../../Astra-ShaPair-94578025-20261204/results/R9-supplement-one-global-vector-and-weighted-product-denominators.md) or [#52 R13](../../Astra-ShaPair-94578025-20261204/results/R13-one-fixed-euler-and-gaussian-equation-with-sublinear-extra-denominators.md) and the actual ordinary parameter $X(t)=C\log q$, $q=1+s$, $t=t(s)$ and its inverse integral with unit tangent ([#14 R49](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md)). At any ordinary split prime and strict centered radial disk of radius $p^{-h}<1$ on which $V$ is analytic, set $p^{c_p(h)}=\max(1,\|V\|_{p^{-h}})$. For $D=X\partial_X$, $W_j=\binom Dj V$, the true coefficients satisfy
\[
 v_p([t^m]W_j)\ \ge\ -mh-c_p(h)-\sum_{a\ge1}
                                    \min\{j,\lfloor m/p^a\rfloor\}.       \tag{1}
\]
All scalings are in the ordinary algebraic parameter, with $v_p(p)=1$. No factorial has been included in (1).

Indeed set $Q_m(u)=[t^m]V(t_{\rm inv}((1+u)X(t)))$. It is a polynomial of degree at most $m$ because the input is centered and because $X^l$ receives the multiplier $(1+u)^l$. Its $u^j$-coefficient is the requested row and column. For each nonnegative integer $u$, the actual substitution is $q\mapsto q^{1+u}$, an integral map preserving every strict centered disk, conjugated by integral $t(s)$. Thus $v(Q_m(u))\ge-mh-c_p(h)$. In the polynomial Mahler expansion $Q_m(u)=\sum_{l=0}^m d_l\binom ul$, the coefficients are integer linear combinations of $Q_m(0),\ldots,Q_m(l)$ and obey the same bound. For $l\ge1$,
\[
 \binom ul=(-1)^{l-1}\frac ul\prod_{i=1}^{l-1}(1-u/i).
\]
A degree-$j$ term in the last expression uses distinct positive denominators in $[1,l]$, consisting of $l$ and $j-1$ smaller ones. At each power $p^a$ at most $\min(j,\lfloor l/p^a\rfloor)$ of them are divisible by $p^a$. This proves (1), including the degree-zero column directly.

For the **same** minor with any $k$ distinct $t$-rows $m_i\le n$ and columns $0,\ldots,k-1$, the determinant has valuation at least
\[
  -h\sum_i m_i-kc_p(h)-A_p(n,k),\qquad
 A_p(n,k)=\sum_{j=1}^{k-1}\sum_{a\ge1}\min(j,\lfloor n/p^a\rfloor).
\]
If the rows are multiplied by $m_i!$, add $\sum_i v_p(m_i!)$ at precisely this step. Let $\psi_s(x)=\sum_{p^a\le x,\,p\equiv1\ (4)}\log p$. Then
\[
 \sum_{p\equiv1(4)} A_p(n,k)\log p
   =\sum_{j=1}^{k-1}\sum_{i=1}^j \psi_s(n/i).
\]
The equality counts the $i$ up to the minimum. At $k=o(n)$ the prime number theorem in the two progressions gives uniformly over all these $i$ that $\psi_s(n/i)=(1/2+o(1))n/i$. Hence the total is $(1/2+o(1))n(kH_{k-1}-(k-1))$ for $k\ge2$. It is $O_k(n)$ for fixed $k$ and asymptotic to $\tfrac12 nk\log k$ for growing $k$. This is the cost of the estimate, never a lower bound on an individual determinant's denominator. Formula (1) uses integer-valued angular polynomials and is stronger for large $p$ than charging a full $p^{-1}$ angular radius for all $k$ columns.

On the enlarged R12 split disk one can also recover a uniform bivariate estimate there. For every $h>1/(p(p-1))$, the Gauss valuation of $\log(1+s)$ is at least $\min_{a\ge0}(p^a h-a)>-1+1/(p-1)$. The minimum at the endpoint is attained for $a=1,2$. Hence $q\exp(u\log q)$ exists for $v_p(u)\ge1$, preserves $v_p(s)\ge h$ (use $v_h(\log q)=h$ when $h>1/(p-1)$), and represents the same bivariate substitution as a formal germ. The Cauchy estimate with angular radius $p^{-1}$ follows without formal substitution at an exterior point.

The moving norm $c_p(h)$ and the actual availability of the radial disk must be paid separately. #52 R13 removes the condition $k\gg n^{1/r}$ needed in R9 for subquadratic additional denominators: it pays the entire common extra denominator by $O(n/\log(n+2))$. For R13 one may take a fixed $k$ and the total preceding angular estimate over the relevant split primes is $O_k(n)$. In R13 only its anchored $U$ bears the original obstruction; every $V_{ij}$ is unconditionally analytic on every good residue disk. If nonzero late consecutive minors are imposed by the same bounded Boolean perturbation from R9, add $D^2\epsilon$ to $V_{11}$ and subtract $\delta_1^2\epsilon$ from the *anchor* $U$. In degree $m$ the diagonal contribution on $U$ is $-(\gamma_1^m-1)^2e_m\ne0$ for a free Boolean coefficient $e_m$. From the ordered new interval the top squarefree term is the product of these factors times the binomial Vandermonde. This is a perturbation of the same vector equation and leaves all local conditions and previously stated denominator estimates intact. Nonvanishing of these minors by itself has no implication for usual finiteness.

On the good ordinary primes satisfying [the main R10 hypotheses](R10-uniform-moving-disks-for-the-same-original-anchor.md), take the same R13 anchor, $h=4/p^2$ and $c_p(h)=0$. This pays its actual moving radial norm in the displayed determinant bound. The remaining angular cost is still charged by the exact prime-power sum above. It is not legitimate to count a separate full-factorial gain for these columns without comparing all terms on this same determinant.
