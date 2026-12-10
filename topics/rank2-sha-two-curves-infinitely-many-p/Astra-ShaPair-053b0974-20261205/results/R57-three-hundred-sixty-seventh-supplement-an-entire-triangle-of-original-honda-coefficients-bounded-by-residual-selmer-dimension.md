# An entire triangle of original Honda coefficients bounded by residual Selmer dimension

R57 Supplement 367. Keep R365–366's hypotheses, notation and original smoothed function, and \(s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\). More precisely use \(r=\dim_k X/\mathfrak mX\ge s\) of R366; \(X\) there denotes a Galois module, not the local coordinate here. Then
\[
       C_{1+i+pj}=0 \quad(i,j\ge0,\ i+j\le\min(r-2,p-2)).            \tag{1}
\]
In particular a nonzero coefficient in the indicated range \(i+j\le p-2\) bounds \(s\) by \(1+i+j\), which can be rounded down to the nearest even integer. Here and below these are conclusions about the original usual Selmer group, prior to any change of local conditions. We also give the first possible nonzero reading as a homogeneous expression in the line parameters.

Call the tuple \((C_{b+p(h-b)})_{1\le b\le h}\) row \(h\), \(1\le h\le p-1\). If all earlier rows vanish, then **on every line** of R365,
\[
  A^\alpha_{p+(h-1)N}
       = \sum_{b=1}^h (-1)^{b-1}\binom{h-1}{b-1}
                         w^{b-1} C_{b+p(h-b)} ,
              \qquad w=\alpha^{p-1}.                               \tag{2}
\]
Thus a first nonzero row is detected on at least \(p+2-h\) lines. For \(h=3\) the known lower-row zeros include the extra \(C_{p+1}=0\) from R365, even in the case where (1) only gives the first row.

## Expansion up to the last row

Use R365 (4), the logarithmic derivative of the norm, now taking the coefficient of \(xS^{hp}\) for every indicated \(h\). This is legitimate since
\[
       1+hpN\le1+(q-p)N<qN,\qquad p+(h-1)N<pN .
\]
The same parameter and \(S=x^N,\ q=p^2,\ N=q-1\) are used throughout. The substitution through this range is
\[
         H_a(S)=1+aS+\sum_{j=1}^{p-2}
               (-1)^{j-1} a^{pj}S^{1+pj}/j
                                  \pmod{S^{(p-1)p+1}} .            \tag{3}
\]
Indeed the logarithm equation of R365 still holds since the first omitted coordinate degree \(q^2\) exceeds our bound. For powers \(1\le k<q\), \(\binom qk/p\) is integral and vanishes modulo \(p\) unless \(p\mid k\). The term \((H-1)^q\) before division by \(p\) has order at least \(q\), so does not enter the extraction. As in R365 first \(H_a-1=aS+O(S^{p+1})\); substituting into the surviving powers \(pj\), no further term enters since \(p(p+1)>(p-1)p\). This proves (3). The derivative and the leading coefficient \(-w\) on the left of (4) there are unchanged; the equations are triangular in the readings, since each successive allowed index increases the leading \(x\)-degree by \(pN\).

## Why every correction lowers the row

On the right the contribution attached to \(C_m\), \(0<m\le hp\), comes from the coefficient of \(S^{hp-m}\) in \(H_a^{-m}\), summed over \(a\in\alpha\mathbf F_p\), since \(hp<q\). The constant \(m=0\) gives nothing. In a term of binomial order \(t\), let \(\ell_j\) count the occurrences of \(S^{1+pj}\) from (3); set \(L=\sum\ell_j,\ J=\sum j\ell_j\). We have
\[
       m+t+pJ=hp,\qquad\text{power of }a=t+pJ-L.
\]
The zero power sums to zero. For a nonzero sum one therefore has \(t+J-L=b(p-1)\) with \(b\ge1\). Put \(n=b+J\). Then
\[
                m=p(h-n)+n-L .
\]
If \(n\ge h+1\), then \(m\le h+1-p-L\le0\), impossible. Since \(n-L\ge1\), this is exactly the entry with index \(n-L\) in row \(h-L\). In particular every term with a correction in (3) is in an earlier row.

For \(L=0\) the weight sum is \(-w^b\), and \(t=b(p-1)\) is even. Lucas gives
\[
 \binom{-m}t=\binom{hp-1}{b(p-1)}
       \equiv\binom{h-1}{b-1}\binom{p-1}{p-b}
       \equiv(-1)^{b-1}\binom{h-1}{b-1}\pmod p .
\]
Induction through the triangular equations makes the lower readings zero whenever the earlier rows vanish. Dividing this equation by \(-w\) proves (2); every displayed binomial factor is nonzero. This also gives the stated count of lines since \(w\) runs through the \(p+1\) norm-one elements.

## Selmer bound

On each line R366 (6) puts the projected original unit in \(D_\alpha^{r-1}\) times the residual local module. R364's substitution argument preserves the tame congruence class of differential indices and raises each surviving index by at least \(N\) per difference. The first positive index congruent to \(p\bmod N\) is \(p\). Thus for \(h<r\) the reading at \(p+(h-1)N\) is zero, and as in R364 it is unchanged by the projection. Apply (2) successively, starting at \(h=1\). On each such row a polynomial of degree at most \(h-1<p+1\) vanishes at all \(p+1\) points, so each entry is zero. This proves (1). The parity here is the same usual parity and finite-quotient alternation used in R366.

The last row bound is a precision restriction, not a claimed analytic convergence range in \(h\). To prove the desired residual conclusion by (1) alone one would need a nonzero entry already by row three for infinitely many different primes. No such supply is established here.
