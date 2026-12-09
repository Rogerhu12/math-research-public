# The exact mean CRT budget and the local cost of an original binomial return

Use the positive integer sequence \(W_n\) and the additive correction preserving the exact original derivative in [the simultaneous integer normalizations](2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md). Let \(\mathcal P\) be its fixed set of retained inert primes. The construction can use any cofinite subset of that set. No new arithmetic values or replacement endpoints occur here.

At \(p\in\mathcal P\), write \(r=p+1\). The modulus used at the positive node \(i\) is exactly
\[
 e_{p,i}=i+1+2v_p(i)+v_p((i-1)!).
\]
At a global index \(n\), it occurs precisely when \(r\mid n\), with \(i=n/r\). Define its full prescribed logarithmic budget by
\[
 B_{\mathcal P}(X)=
 \sum_{n\le X}\ \sum_{\substack{p\in\mathcal P\\p+1\mid n}}
                 e_{p,n/(p+1)}\log p .
\]
This bounds \(\sum_{n\le X}\log W_n\). The budget is defined by the actual interpolation moduli; it need not equal the logarithmic height of the least positive CRT representatives.

## Exact leading constant of the complete budget

One has the unconditional limit
\[
 \boxed{\quad
 \lim_{X\longrightarrow\infty}\frac{B_{\mathcal P}(X)}{X^2}
   =\frac12\sum_{p\in\mathcal P}
          \frac{p\log p}{(p-1)(p+1)^2}.\quad}                       \tag{1}
\]
The series converges. In particular the constant tends to zero if all primes up to a growing bound are removed from \(\mathcal P\). This assertion concerns the complete CRT cost, including the primes that first appear in higher indices of a return.

For a finite exact formula put \(M=\lfloor X/(p+1)\rfloor\). Then the contribution of \(p\), divided by \(\log p\), is
\[
 S_p(M)=\frac{M(M+3)}2+2v_p(M!)
                  +\sum_{k\ge1}\sum_{j=0}^{M-1}
                                  \left\lfloor\frac j{p^k}\right\rfloor .
                                                                    \tag{2}
\]
Each sum over \(k\) is finite. If \(M=q p^k+s\), \(0\le s<p^k\), its inner sum equals
\[
                  p^k q(q-1)/2+qs.
\]
Thus (2) uses only integer valuations and finite floor sums.

To prove these formulas, first sum \(i+1\) and \(2v_p(i)\) for \(1\le i\le M\). Sum Legendre's formula for the remaining factorials. For fixed \(p\),
\[
 v_p(j!)=\frac{j-s_p(j)}{p-1},\qquad
 0\le s_p(j)\le(p-1)(1+\lfloor\log_p(j+1)\rfloor),
\]
where \(s_p\) is the base-\(p\) digit sum. Consequently
\[
 S_p(M)=\frac{p}{2(p-1)}M^2+O_p(M\log(M+2)).
\]
For every retained prime, the elementary bound \(e_{p,i}\le5i\) gives
\[
 0\le S_p(\lfloor X/(p+1)\rfloor)/X^2
                           \le 5/(p+1)^2
\]
when \(M\ge1\), and the expression is zero otherwise. The summable majorant \(5\log p/(p+1)^2\) allows dominated convergence over the primes. This proves (1), including interchange of the limit and the entire prime sum.

## The precise return threshold has a different local slope

The same integer sequence has the original binomial returns
\[
 H^W_{K,rb}=\sum_{i=1}^K(-1)^{i-1}\binom Ki\,\frac{W_{rbi}}i .
\]
For \(t=v_p(b)\), the known error threshold for its convergence to the original derivative is
\[
 E_p(K,b)=v_p(K!)+
       \min_{j\ge K+1}\big((t+1)j-v_p(j!)\big).                     \tag{3}
\]
The minimum exists because its argument tends to infinity. For all \(K\ge1\),
\[
 (t+1)K+t-\lfloor\log_p K\rfloor
       \ \le E_p(K,b)\ \le
                (t+1)(K+1)-v_p(K+1).                              \tag{4}
\]
In particular \(E_p(K,b)=(t+1)K+O_{p,b}(\log(K+2))\).

For the upper bound in (4), choose \(j=K+1\) in (3). For the lower bound, Legendre's formula gives
\[
 \begin{split}
 v_p(K!)+(t+1)j-v_p(j!)
   &=\frac{K-s_p(K)}{p-1}
       +\left(t+\frac{p-2}{p-1}\right)j
       +\frac{s_p(j)}{p-1}\\
   &\ge(t+1)K+t+\frac{p-2-s_p(K)}{p-1}.
 \end{split}
\]
The digit-sum bound and integrality imply the lower inequality in (4).

This also gives a finite interval on which to determine (3) exactly, without a minimum over an unspecified tail. In the case \(b=1\), any minimizing index satisfies
\[
 K+1\le j\le
 K+\left\lfloor\frac{s_p(K)+p-1}{p-2}\right\rfloor .                 \tag{5}
\]
Indeed (4) gives an available value at most \(K+1\), whereas the first line above is at least
\(K+(p-2)(j-K)/(p-1)-s_p(K)/(p-1)\).
Every larger \(j\) is strictly worse. The interval in (5) always contains \(K+1\).

For the column \(a=r\), the interpolation budget at its last sampled index \(n=rK\) is \(e_{p,K}\). Its difference from the return threshold has the exact lower bound
\[
 e_{p,K}-E_p(K,1)\ \ge
       v_p((K-1)!)+2v_p(K)+v_p(K+1).                               \tag{6}
\]
This follows directly from the upper bound in (4). In particular,
\[
 \frac{e_{p,K}}K\longrightarrow\frac p{p-1},
       \qquad \frac{E_p(K,1)}K\longrightarrow1 .
\]
More generally, at the last index of the column \(a=rb\),
\[
 \frac{e_{p,bK}}K\longrightarrow\frac{bp}{p-1},
       \qquad \frac{E_p(K,b)}K\longrightarrow1+v_p(b).              \tag{7}
\]
The first limit is strictly larger than the second. If \(t=0\), use \(b\ge1\). If \(t\ge1\), use \(b\ge p^t\) and \(p^t\ge t+1\), with strictness after multiplication by \(p/(p-1)\).

Equations (6) and (7) compare two proved allowances in precisely the original column. They are not lower bounds for the actual integer \(W_{rbK}\), the actual return, or a determinant. CRT representatives can be much smaller than their modulus; there can also be substantial cancellation in the binomial sum. The conclusion is that the displayed general CRT upper bound, by itself, already pays more at the last native index than the guaranteed bad-primary divisibility of that single return. Counting the latter as a free surplus is therefore unjustified.

## Why the factorial in the interpolation modulus is present

The rational Cayley nodes used in the normalization are
\[
 z_{p,i}=\frac{g^{ri}-1}{\delta(g^{ri}+1)},\qquad
 g=\frac{1+p\delta}{1-p\delta},\quad\delta^2=-3 .
\]
Their exact distances are \(v_p(z_{p,i}-z_{p,j})=1+v_p(i-j)\). The additive correction is \(Z^2L_p(Z)\), and its monic Newton basis starts at \(z_{p,1}\). To extend the interpolation from \(i-1\) nodes to node \(i\), the divisor is
\[
 z_{p,i}^2\prod_{j=1}^{i-1}(z_{p,i}-z_{p,j}).
\]
Its valuation is exactly
\[
 2(1+v_p(i))+(i-1)+v_p((i-1)!)=e_{p,i}.                            \tag{8}
\]
A discrepancy has an integral new Newton coefficient if and only if it is divisible by this divisor in \(\mathbf Q_p\). Thus the factorial term in this ordered monic interpolation is an exact integrality requirement, not an estimate that can be dropped. Other constructions may impose different constraints, but replacing (8) by \(p^{i+1}\) in this construction would leave some coefficients nonintegral.

The original derivative is still present exactly in every return, and the previously proved common rational determinant nonvanishing remains available. A successful comparison can use actual small CRT representatives, cancellation, stronger correlations between different native columns, or a different construction with its own paid costs. Formula (1) supplies a sharp complete mean budget for such a comparison. It does not establish nonvanishing at infinitely many study primes.
