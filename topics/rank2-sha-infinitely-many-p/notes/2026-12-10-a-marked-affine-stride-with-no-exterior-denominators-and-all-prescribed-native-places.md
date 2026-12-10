# A marked affine stride with no exterior denominators and all prescribed native places

Use the fixed rational coefficients \(Y_n\) of [the explicit principal minor](2026-12-10-an-explicit-nonzero-stride-minor-with-all-exterior-denominators-controlled-under-the-finite-prime-hypothesis.md), built from the single original theta derivative \(h_n\), the native inert factorial and the Cayley fixed divisor. Recall their exact denominator and the stronger native vanishing at retained primes with infinite usual primary group:
$$
 \operatorname{den}Y_n=\prod_{\substack{p\notin S\\p-\chi(p)\mid n}}
                        p^{(v_p n-s_p)_+},\qquad
 \bigl(s_p=\infty,\ p-\chi(p)\mid n\bigr)\ \Longrightarrow\
                              v_p(Y_n)\ge1.                           \tag{1}
$$
Here \(s_p=v_p(L'_{p,0}(0)/p)\) with infinity for a zero derivative.

Assume the set \(G=\{p\notin S:s_p<\infty\}\) is finite and put \(M=\prod_{p\in G}p\). This product is greater than one since it contains the certified prime \(89\). Let \(L_0\) be *any* positive multiple of \(90\). There exists a fixed \(a\), independent of \(L_0\), for which
$$
              b=89^aL_0,\qquad h_b\ne0 .
$$
Indeed the native germ at \(89\) has a simple zero. On a sufficiently small punctured disk its first term after division by its argument is a unit times a fixed nonzero scalar. Every index \(89^a L_0\) is native there and belongs to that disk when \(a\) is sufficiently large, by the inert coefficient formula.

Set \(Z_j=bY_{b(1+Mj)}\), \(j\ge0\). All \(Z_j\) are rational integers. In fact at each \(p\in G\) the valuation of the index is precisely \(v_p b\), independently of \(j\), so the denominator in (1) divides \(b\). All other places are integral already. Every prescribed native place \(p-\chi(p)\mid L_0\) sees the same genuine native angular component throughout. For \(p\notin G\) the index \(b(1+Mj)\) tends to zero \(p\)-adically on taking \(j\) to \(-1/M\), a rational center common to all these places. In particular (1) gives \(p\mid Z_j\) for every \(j\) at each such retained \(p\notin G\). This construction allows \(L_0\) to have prime factors in \(G\).

There are explicitly specified unbounded orders at which the principal determinant of these integers is nonzero. Take
$$
       q=-1\bmod bM,\qquad q>b+1,\qquad q\notin S,\qquad q\nmid h_b
$$
prime. Infinitely many such \(q\) exist by Dirichlet's theorem, and they are inert. The progression \(b\bmod bM\) is wholly nonnative at \(q\). In the centered Frobenius formula \(h_{qc+r}\equiv\kappa^c(r)_c h_{r-c}\bmod q\), the nonnegative integer \(r-c\) in this progression is at least \(b\). The largest degree with nonzero coefficient is exactly \(n_*=q^2-qb-1\): it is obtained at \(c=q-1-b,r=q-1\) and its coefficient is \(-\kappa^{-b}h_b/b!\bmod q\). Beyond that degree within the first \(q^2\) moments the candidate \(r-c\) is too small; all moments from \(q^2\) on vanish modulo \(q\). Since \(q+1\) is divisible by \(bM\), one has \(n_*\equiv b\bmod bM\). In every index in this progression the factor multiplying \(h_n\) in \(bY_n\) is a \(q\)-unit. It follows that for
$$
                  m=1+\frac{q^2-qb-1-b}{bM}
$$
the integer \(\det(Z_{i+j})_{0\le i,j<m}\) is a \(q\)-adic unit by its last nonzero antidiagonal. This auxiliary nonvanishing uses no information about the usual group at \(q\).

For each retained inert \(r\notin G\) the mod-\(r\) polynomial cutoff for \(Y_n\) remains \(r^2-6r\). Thus the rank of this same marked integral matrix modulo \(r\) is at most
$$
 \min\!\left(m,\max\!\left(0,\left\lceil
                (r^2-6r-b)/(bM)\right\rceil\right)\right).
$$
It is zero at a retained inert or split \(r\notin G\) if \(r-\chi(r)\mid b\). The analytic native data and their indices are unchanged by the choice of \(M\). The integer weights from the other primes can still vary with \(j\); integrality on this progression does not establish a divided-difference bound for those weights. The Archimedean height and the net gain from the native conditions remain to be controlled on the same determinant.
