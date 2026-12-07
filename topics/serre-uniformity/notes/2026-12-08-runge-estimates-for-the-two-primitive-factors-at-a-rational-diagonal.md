# Cubic activity of the two primitive factors near a rational diagonal

Let \(p>37\) be prime, \(p\equiv2\pmod3\), and let \(X,Y\) be distinct positive coprime integers prime to \(6p\). In the original negative-square-pole family one takes \(X=x^{p^{j-1}},Y=y^{p^{j-1}}\) for any \(1\le j\le h\), where \(u=x^{p^h},v=y^{p^h}\). Write
\[
 H_+(X,Y)=\frac{X^p-Y^p}{X-Y},\qquad
 H_-(X,Y)=\frac{X^p+Y^p}{X+Y}.
\]
Let \(e_\pm=v_p(H_\pm)\) and \(B_\pm=H_\pm/p^{e_\pm}\). The valuation is one on the sign where \(X\equiv\pm Y\bmod p\), if any, and zero on the other sign. Each \(B_\pm\) is a positive integer prime to \(6pXY\). In particular it fails to be a cube precisely when it has a prime divisor of valuation nonzero modulo three. Such a divisor is an actual active prime of this primitive layer: \(X/(\pm Y)\) has order \(p\) in its residue field, and \(x/(\pm y)\) has order \(p^j\). Here and below the sign on \(Y\) agrees with the definition of \(H_\pm\).

Suppose first that \(X\equiv Y\bmod p\) and put \(\Delta=X-Y\), \(k=(p-2)/3\), \(D_k=3^{k+v_3(k!)}\).

1. If \(Y>1\) is a cube and
   \[
   Y^{2/3}>4D_k(8p|\Delta|)^{k+1},
   \tag{1}
   \]
   each of \(B_+, B_-\) has an active prime.

2. For arbitrary \(Y\), if
   \[
   Y>(100p)^{7p}|\Delta|^{p},
   \tag{2}
   \]
   at least one of \(B_+, B_-\) has an active prime.

There is also a one-sided conclusion near the rational axis. Suppose \(X>Y\), \(X\) is a cube, and
\[
 X^{2/3}>4D_k(8Y)^{k+1}.
 \tag{3}
\]
Every sign with \(e_\pm=0\) has an active prime. Interchanging the endpoints gives the other axis. These conditions make no class-number or single-prime-support assumption. The numerical constants provide upper bounds for the errors in the proof and have not been optimized.

## The diagonal with a cubic endpoint

Set \(D_+(T)=H_+(1+T,1)/p\) and \(D_-(T)=H_-(1+T,1)\), so both have constant term one. On \(|T|\le1/(8p)\), \(D_+\) is the average of \(1,(1+T),\ldots,(1+T)^{p-1}\), whence \(|D_+-1|\le e^{1/8}-1<1/4\). For the other sign use
\[
 D_-(T)=\frac{(1+T)^p+1}{2+T},\qquad
 |D_--1|\le\frac{e^{1/8}-1+1/(8p)}{2-1/(8p)}<1/4.
\]
Their analytic cube roots with constant term one have absolute value less than two throughout the disk. If \(T_\pm\) denotes the Taylor polynomial of the corresponding cube root through order \(k\), the coefficient bound from Cauchy's formula and summation of a geometric series give
\[
 |D_\pm(t)^{1/3}-T_\pm(t)|\le4(8p|t|)^{k+1}
 \quad (|t|\le1/(16p)).
\]
Hypothesis (1), \(|\Delta|\ge1\) and \(k\ge13\) imply \(Y>16p|\Delta|\). Thus \(t=\Delta/Y\) is in the stated range.

The coefficients of \(D_-\) are integral. The sole possible denominator in \(D_+\) is the coefficient of degree \(p-1\). Indeed the lower coefficients are \(\binom{p}{a+1}/p\) for \(0\le a<p-1\). Consequently every coefficient of \(T_\pm\) has denominator dividing \(D_k\). To verify this, use the binomial expansion of \((1+(D_\pm-1))^{1/3}\). For \(j\le k\) the denominator of \(\binom{1/3}{j}\) divides \(3^{j+v_3(j!)}\): away from 3 this is a binomial coefficient with argument in \(\mathbf Z_\ell\), and at 3 the numerators \(1-3i\) are units.

If \(B_\pm\) were a cube, its positive cube root would be \(Y^{k+1/3}D_\pm(t)^{1/3}\). The truncation \(Y^{k+1/3}T_\pm(t)\) lies in \(D_k^{-1}\mathbf Z\), since \(Y^{1/3}\) is integral. Their difference has absolute value at most \(4(8p|\Delta|)^{k+1}Y^{-2/3}<D_k^{-1}\). They must coincide. But \(p^{e_\pm}D_k^3(D_\pm-T_\pm^3)\in\mathbf Z[T]\) has degree \(p-1>3k\) and leading coefficient exactly \(D_k^3\). The reduced denominator \(Y\) of its proposed root \(t=\Delta/Y\) would divide \(D_k^3\). This contradicts \(Y>1\) and \(3\nmid Y\).

## Two factors with arbitrary endpoints

Put \(d=p-1\), \(G(T)=D_+(T)^2D_-(T)\), and let \(T_d\) be the Taylor polynomial of the analytic cube root \(G^{1/3}\) through degree \(d\). The preceding disks give \(|G^{1/3}|<2\). Set \(D=p^d3^{d+v_3(d!)}\le(6p)^d\). The coefficients of \(T_d\) have denominators dividing \(D\): equivalently multiply the expansions of \(D_+^{2/3}\) and \(D_-^{1/3}\); terms of total binomial order at most \(d\) have 3-part bounded by \(3^{d+v_3(d!)}\), and all other denominators divide \(p^d\). Also \(p^2G\) has integral coefficients.

If both normalized factors were cubes then
\[
 Y^dG(\Delta/Y)^{1/3}=(B_+^2B_-)^{1/3}\in\mathbf Z.
\]
The rational \(Y^dT_d(\Delta/Y)\) lies in \(D^{-1}\mathbf Z\) for every integral \(Y\). As \(Y>16p|\Delta|\) by (2), the absolute difference is at most \(4(8p|\Delta|)^{d+1}/Y<D^{-1}\). Equality is impossible. Indeed \(p^2D^3(G-T_d^3)\) is integral; if \(a_d\) is the coefficient of \(T^d\) in \(T_d\), its coefficient of \(T^{3d}\) is \(D^3(1-p^2a_d^3)\). This is nonzero because \(p^{-2}\) is not a rational cube. By the preceding Cauchy estimate \(|a_d|\le2(8p)^d\), and the absolute value of that leading coefficient is bounded by
\[
 (6p)^{3d}\big(1+8p^2(8p)^{3d}\big)<(100p)^{7p}<Y.
\]
The rational-root theorem therefore rules out \(\Delta/Y\).

## Near the rational axis

Use \(D_\pm(T)=H_\pm(1,T)\), with constant and leading coefficients one and integral coefficients throughout. On \(|T|\le1/8\) their difference from one has absolute value at most \(\sum_{i\ge1}8^{-i}=1/7\). Apply the first proof with \(t=Y/X\), Cauchy radius \(1/8\), Taylor degree \(k\), and the same \(D_k\). Inequality (3) implies \(X>16Y\) and gives an error smaller than \(D_k^{-1}\) after multiplying by \(X^{k+1/3}\). Exact equality would make \(Y/X\) a root of an integral polynomial of degree \(p-1\) with leading coefficient \(D_k^3\), contrary to \(X>1\) and \(3\nmid X\). When \(e_\pm=0\), the integer being tested is exactly the original normalized primitive factor.

