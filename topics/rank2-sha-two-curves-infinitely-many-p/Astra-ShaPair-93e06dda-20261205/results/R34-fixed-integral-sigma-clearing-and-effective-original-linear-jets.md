# R34. One ordinary-integral sigma section clears the poles of all eight original divided germs

**Proved intermediate result.** For the germs \(Y_{j,d}\) of R32–R33, one fixed entire function \(S_D\), independent of the prime, the integer dilation \(b\equiv1\bmod N\) and the level \(j\), clears every pole. It is a unit in the algebraic local parameter at every sufficiently large split prime. For \(1\le j\le r\) the entire functions \(S_DY_{j,d}\) satisfy a common order-two growth estimate uniform in \(b\ge2\). Consequently their invariant-coordinate coefficients at index \(k\) are bounded by \(\exp(O_r(k))k^{-k/2}\). A separate elementary calculation gives an explicit, albeit coarse, bound \(O_D((L+1)b^{16})\) for the first nonzero jet of a linear Padé test of the eight functions with polynomial coefficients of degree at most \(L\) in \(1/x\). No net archimedean and nonarchimedean inequality proving nonvanishing of the original quadratic coefficient has been obtained.

Let \(E:y^2=x^3-x=\mathbf C/\Lambda\), \(z\) the parameter dual to \(dx/(2y)\), and \(t=-x/y\). Thus \(x(z)=\wp(z)\), \(z=t+O(t^5)\). Use the two actual even \(f_d=D_E\log R_d\) and the two disjoint reduced pole sets \(D_d\) from R33; here \(D_E=d/dz\). Let \(D=D_{137}\cup D_{219}\) and \(2h=|D|\). Every member of \(D\) has nontrivial odd annihilator, so each pair \(P,-P\) has two distinct members and \(y(P)\ne0\). The old marking field \(K_0\) contains their coordinates. Choose \(N\) annihilating \(D\). Write \(\sigma_\Lambda(z)\) for the classical Weierstrass sigma function normalized by \(\sigma_\Lambda(z)=z+O(z^3)\).

## The fixed entire function and all ordinary completions

Put
\[
       S_D(z)=\sigma_\Lambda(z)^{2h}
                \prod_{P\in D/\{\pm1\}}\big(\wp(z)-x(P)\big).
\]
The poles at lattice points cancel, and \(S_D(0)=1\). The other zeros are exactly the simple zeros at \(D+\Lambda\): \(\wp'\ne0\) there and \(x\) has just the two indicated preimages. In particular \(S_D\) is entire. Its formal germ is over \(K_0\), since the elliptic function, invariant logarithm and classical sigma power series are defined over the characteristic-zero model. For sigma this also follows by solving \(-D_E^2\log \sigma_\Lambda=x\) with odd normalized solution in \(t\).

At \(p\ge5\) of good ordinary reduction choose a place of \(K_0\) over \(p\), omitting the fixed primes of any old coordinate denominators. The original curve is \(j=1728\), so \(p\) splits and \(i\in\mathbf Z_p\). [Mazur, Stein and Tate, *Computation of p-adic heights and log convergence*, Theorem 1.3, p. 588](https://www.wstein.org/papers/pheight/pheight.pdf#page=4) gives a unique pair consisting of a normalized odd \(s_p(t)\in t\mathbf Z_p[[t]]\) and \(c_p\in\mathbf Z_p\) such that \(-D_E^2\log s_p=x+c_p\). The action of \([i]\) takes \(t\) to \(it\), \(x\) to \(-x\), and multiplies the differential by \(i\). Hence \(i^{-1}s_p(it)\) is another normalized odd integral solution with constant \(-c_p\). Uniqueness gives \(c_p=0\). The ratio of two characteristic-zero solutions for \(c=0\) with equal leading term is \(\exp(az)\) for a scalar \(a\), by logarithmic differentiation. Since their ratio is even, \(a=0\). Thus the actual fixed \(\sigma_\Lambda(z(t))\) is \(s_p(t)\). In particular
\[
     S_D(z(t))=(s_p(t)/t)^{2h}\!
                 \prod_{P\in D/\{\pm1\}}t^2(x(t)-x(P))
                       \in 1+t\mathcal O_{K_0,p}[[t]] .
\]
Multiplication by this same section preserves the full integral local conclusions of R32, including the distinction between the two unconditional and two further conditional levels on each row.

## Uniform complex growth

For \(b\ge2\), \(b\equiv1\bmod N\), R33 gives
\[
    Y_{j,d}(z)=\sum_{k\ge j}\binom{k-1}{j-1} f_d(z/b^k).
\]
All potential poles have the form \(b^k(D_d+\Lambda)\subset D_d+\Lambda\), with each at most simple. At any given point only finitely many terms can have a pole. Thus \(S_DY_{j,d}\) is entire.

Fix small disjoint disks of a common radius \(\delta>0\) around all points of the discrete periodic set \(D+\Lambda\). By simple poles and compactness of a fundamental parallelogram,
\[
 |f_d(u)|\ll_D 1+\operatorname{dist}(u,D+\Lambda)^{-1}.
\]
If \(z\) lies outside the disks then \(\operatorname{dist}(z/b^k,D+\Lambda)\ge\delta/b^k\). Also \(|f_d(u)|\ll_D|u|\) for \(|u|\le\varepsilon_0\), since the actual \(f_d(0)=0\). On \(|z|\le R\), \(R\ge2\), sum the first bound for \(b^k\le R/\varepsilon_0\) and the second bound \(O_D(R/b^k)\) afterwards. Since \(b\ge2\), the resulting \(|Y_{j,d}(z)|\ll_{D,r}(1+R)(1+\log R)^r\) for \(1\le j\le r\) is uniform in \(b\). Quasiperiodicity of \(\sigma_\Lambda\), whose period constants grow at most linearly in the lattice vector, and ellipticity of the \(x\)-product give \(\max_{|z|\le R}|S_D(z)|\le \exp(C_D(R+1)^2)\) by reduction to a fixed fundamental parallelogram. The bounds for the entire \(S_DY_{j,d}\) extend across the deleted disks by the maximum principle, replacing \(R\) with \(R+2\delta\). Cauchy's estimate on a circle of radius proportional to \(\sqrt{k}\) now gives
\[
       |[z^k](S_DY_{j,d})|\le \exp(C_{D,r}(k+1)) k^{-k/2}
       \qquad (k\ge1).
\]
This is an estimate in the invariant coordinate \(z\). The integral assertion at ordinary primes uses the algebraic parameter \(t\). The same estimates hold at every complex embedding of the fixed marking field: there are finitely many conjugate old rational functions and pole sets, so one takes the largest of their constants. No constant here is required to be uniform in the number of levels \(r\).

## An effective linear Padé order on the actual even quotient

Fix \(r=4\), and write \(\mathbf Y=(Y_{1,137},Y_{1,219},\ldots,Y_{4,137},Y_{4,219})\). Use \(u=1/x\), a parameter on the quotient \(E/\{\pm1\}\) at the origin, with \(u=z^2+O(z^6)\). Let \(P=P_0(u)+\sum_{\nu=1}^8 P_\nu(u)Y_\nu\) be nonzero with \(\deg P_\nu\le L\). Write \(\tau h(z)=h(bz)\). On the nine-dimensional space of affine linear polynomials in \(\mathbf Y\) over \(\mathbf C(E)\), \(\tau\) acts semilinearly by an upper or lower triangular matrix according to the variable order: \(\tau Y_{1,d}=Y_{1,d}+f_d\) and \(\tau Y_{j,d}=Y_{j,d}+Y_{j-1,d}\). The leading coefficient of a monic affine linear polynomial remains one if monomials are ordered with higher levels larger than lower levels and \(1\) smallest.

The span of \(P,\tau P,\ldots,\tau^8P\) is forward stable. If its nine vectors are independent this is the whole space. Otherwise at the first failure to increase dimension, applying \(\tau\) introduces no further independent vector because \(\tau\mathbf C(E)\subset\mathbf C(E)\). Choose in that nonzero span a monic polynomial \(Q\) with smallest possible leading monomial. The difference \(\tau Q-Q\) is either zero or has smaller leading monomial. It therefore vanishes. As actual meromorphic germs the only \(\tau\)-invariants are constants, and R33 guarantees that evaluation detects zero in this polynomial space. Hence \(1\) belongs to the span.

Every coefficient of every \(\tau^kP\), \(0\le k\le8\), has a common possible pole divisor bounded by
\[
  B=\sum_{k=0}^8[b^k]^*(L\,\operatorname{div}_\infty u)
         +\sum_{k=0}^7[b^k]^*D .
\]
Indeed the coefficient factors \(P_\nu(u\circ[b^k])\) occur only to the first power in each expression, and the only extra functions in \(\tau^kY_\nu\) are constants and linear combinations of \(f_d\circ[b^a]\) for \(0\le a<k\). The degree of \(B\) is at most \(C_D(L+1)b^{16}\), since \(\deg[b]=b^2\). Expressing \(1\) as a linear combination of a basis among the nine rows by a nonzero coordinate minor gives \(1=\sum_{k=0}^8 c_k\,\tau^kP\), with each nonzero \(c_k\) a quotient of determinants of size at most nine. Every such determinant has poles bounded by \(9B\). The denominator's zeros have total degree at most \(9\deg B\), so \(\operatorname{ord}_{O}c_k\ge-18\deg B\). All \(\tau^kP\) have the same vanishing order at \(O\), since \(z\mapsto b^kz\) has nonzero derivative. It follows that \(\operatorname{ord}_z P\le18\deg B\). Dividing by two gives the bound in \(u\). This estimate is uniform in the polynomial coefficients and explicit in \(b\); it does not estimate the height of the first nonzero coefficient.


## Source and scope

The actual inverse germs and their integral local conditions are R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f; their algebraic independence over all finite elliptic covering fields is R33, commit bc8bc9360d568cf3723bc2744c6190ab383694a4. The use of Mazur–Stein–Tate above is only their published ordinary sigma existence and uniqueness theorem; the CM specialization (c_p=0), common section, growth bound and linear jet calculation are proved here. The jet bound controls an order of vanishing in characteristic zero. It supplies neither a unit reduction of that jet nor the global denominator of a Padé determinant.
