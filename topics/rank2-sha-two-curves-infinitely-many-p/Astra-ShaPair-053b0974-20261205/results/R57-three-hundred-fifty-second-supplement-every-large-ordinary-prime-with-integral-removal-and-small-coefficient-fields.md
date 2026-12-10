# No study-prime exceptions in the integral ordinary triple, and smaller coefficient fields

R57 Supplement 352. For both original curves and **every sufficiently large** \(p\equiv1\bmod4\), R351's conclusion holds with a single common moving prime
\[
                            q\le(1+o(1))\log p .                    \tag{1}
\]
All six auxiliary usual Selmer groups vanish integrally. The coefficient fields of the finite inducing characters can simultaneously have degrees \(o(\log p/\log\log p)\). If one allows \(q\ll_\epsilon\log p\) instead, the degrees can even be \(O_\epsilon((\log p)^{3/4+\epsilon})\) for any fixed \(\epsilon>0\). In both versions the levels have lcm \(O(\log p)\), with a constant allowed to depend on \(\epsilon\) in the second. The integral cohomology conclusion refers to the induced lattices of R351 and their usual propagated conditions. These estimates do not give nonvanishing of either original specialized generalized Kato class.

We use the anchored character \(\lambda\) of R350 and its ring class quotient \(\phi=\lambda/\lambda^c\). We lower the order of \(\lambda\) by a large divisor of \(q-1\). Two different prime divisors suffice to ensure at least one choice preserves distinction. The proof of the uniform unit assertion uses the norm in the **smaller** field, after taking the indicated power of the elliptic-unit derivative, not merely the smaller number of test characters.

## A uniform moving-exponent nonvanishing range

Fix \(0<\beta<1/4\). On a dyadic interval \(Y/2<q\le Y\) of split primes, apart from \(o(Y/\log Y)\) primes, the values \(V_{d,e}\) of R350 (3) are nonzero for both curves, every
\[
                         1\le e\le 12Y^\beta                       \tag{2}
\]
and all choices of the faithful anchored character. As in R351 put \(Q_e=q\) for \(4\mid e\) and \(5q\) otherwise. In this range \(e<q-1\). Thus the conductor, old marking, signs, Galois transfer and main terms of R350 hold without change. We supply the required uniform error argument.

Choose \(\beta<A<1/2-\beta\). Directions with first minimum \(>Y^A\) contribute at most \(Y^{\beta-A+o(1)}\) in absolute value, uniformly by R350's direction bound \(2e\tau(q-1)\). For the other directions we estimate their **aggregate over primes**. Fix \(v\in\mathbf Z[i]\) with \(0<|v|\le Y^A\), \(v/\bar v\notin\mu_4\). At the chosen place above \(q\) let \(H_q(v)\) be the order of \(v/\bar v\). The ratio is defined since \(\mathrm N v<q\). The order after applying the \(e\)-th power of the faithful moving character is \(H_q(v)/\gcd(e,H_q(v))\). The factor at 5 is fixed under the Galois averaging. Hence for all (2) the absolute value of the averaging coefficient is at most
\[
             Y^{o(1)}\min(1,12Y^\beta/H_q(v)).
\]
For \(1\le T\le\sqrt Y\) the number of these \(q\)'s with \(H_q(v)\le T\) is \(O(T^2)\): each divides the nonzero product of the norms of \(v^s-\bar v^s\), \(1\le s\le T\), of logarithm \(O(T^2\log Y)\). This counts both possible choices above \(q\). Summing over dyadic order intervals below \(\sqrt Y\) and using the trivial count above it gives
\[
     \sum_q\min(1,12Y^\beta/H_q(v))\ll Y^{1/2+\beta}.
\]
Indeed each dyadic interval with upper endpoint \(T\) costs \(O(Y^\beta T)\), and there are at most \(Y\) remaining primes.

Use one shortest vector per short direction. The radial estimate of R350 gives weight \(O(\log Y/|v|)\), including the \(q^{-1/2}\) term. Summing instead over all these vectors only increases the absolute bound. Since \(\sum_{0<|v|\le Y^A}1/|v|\ll Y^A\), the sum over \(q\) of the **supremum** of the off-axis short-direction errors is at most
\[
                           Y^{1/2+\beta+A+o(1)}=o(Y).
\]
The strict exponent saving makes this \(o(Y/\log Y)\) as well. The special directions give the same strictly positive limits of R350, with only two choices of the fixed 5-depletion and the two original conductors. In particular a fixed positive lower bound for these main terms suffices. By the preceding aggregate estimate only \(o(Y/\log Y)\) primes can miss it by half or more. This proves the simultaneous assertion by algebraic transport. It is the estimate of a common upper bound that avoids a further cost equal to the number of exponents.

## Two divisors, with their frequency

For primes \(q\equiv1\bmod4\) in the same window put
\[
 Z(q)=\sum_{\ell\in I}\mathbf1_{\ell\mid q-1},\quad
 I=\{\ell\text{ prime}:L<\ell\le Y^\beta\},\qquad
 B=\sum_{\ell\in I}\frac1{\ell-1}.
\]
We shall use \(L=(\log Y)^2\) or \(L=Y^\gamma\), \(0<\gamma<\beta\). With uniform probability over these split \(q\),
\[
 \mathbb E Z=B+o((\log Y)^{-2}),\quad
 \mathbb E[Z(Z-1)]=B^2-\sum_{\ell\in I}\frac1{(\ell-1)^2}
                                  +o((\log Y)^{-2}).
\]
Indeed the modulus for one event is \(4\ell\), for two distinct events \(4\ell\ell'\), always in the class 1. Apply the classical Bombieri–Vinogradov theorem at the two endpoints with arbitrary logarithmic saving, since \(4Y^{2\beta}<Y^{1/2-\xi}\) for some fixed \(\xi>0\). In the ordered pair sum a modulus occurs at most twice. The denominator is the prime count in the progression \(1\bmod4\) on this window, with arbitrary logarithmic saving by the same theorem. This gives the displayed moments. See, for instance, [Maynard, *Small gaps between primes*, Annals 181 (2015), §1, (1.3) and the ensuing discussion](https://annals.math.princeton.edu/wp-content/uploads/annals-v181-n1-p07-p.pdf) and the classical theorem with prime-counting error as in Iwaniec–Kowalski, *Analytic Number Theory*, Theorem 17.1 (equivalently by partial summation from the weighted form).

In the logarithmic case \(B\to\infty\) by the prime reciprocal sum, and the variance is at most \(B+o(1)\). Thus a proportion \(1-o(1)\) have \(Z\ge2\). In the power case \(B\to\log(\beta/\gamma)>0\), and \(Z\le1/\gamma\) by multiplying the distinct prime divisors. The second factorial moment gives a positive proportion with \(Z\ge2\), bounded below solely in terms of \(\beta,\gamma\). In both cases the moving-exponent exclusions can still be removed.

## The smaller field forces units at every place

Take a good \(q\) as above and any prime divisor \(\ell\) counted by \(Z(q)\), so \(\ell\) is odd. Put \(n=q-1\). For \(e=j\ell,\ 1\le j\le12\), the values of the weight \(\rho_e\) of R350 lie in \(\mu_{n/\ell}\), including the fixed 5-factor, since \(4\mid n/\ell\). Hence
\[
          (C_d V_{d,e})^{n/\ell}\in K(\mu_{n/\ell}) ,
\]
with the same fixed integer \(C_d\) as in R350. Indeed an automorphism fixing this field only reindexes the \(Q_e\)-division generator, introducing a value of \(\rho_e\), which the displayed power kills. The integrality and the \(O_d(q^3)\) archimedean estimate in R350 are uniform, since the points and function are unchanged and all character weights have modulus one. Consequently
\[
 \frac{\ell}{n}\log\left|
     N_{K(\mu_{n/\ell})/\mathbf Q}\big((C_d V_{d,e})^{n/\ell}\big)\right|
        \ll_d \frac q\ell\log q.                                   \tag{3}
\]
The left side is finite by (2). At an unramified study prime \(p>5q\) away from the fixed exclusions, a nonunit in even one embedding costs at least \(\log p\) here, since the field before taking powers, \(K(E_d[Q_e],\mu_n)\), is unramified at \(p\). For \(q\ll\log p\) and either choice of \(L\) the right hand side is \(o(\log p)\). Thus **every** indicated value is a unit at every place over \(p\); no study-prime exceptional set is involved.

For the logarithmic cutoff take all good dyadic windows up to \(y=(1+\delta)\log p\), for any fixed \(\delta>0\), retaining the upper endpoint \(Y\) of the corresponding window when imposing its divisor conditions. We can discard \(q\le\sqrt y\). The remaining weighted sum of \(\log q\) is \((1/2+o(1))y\) by the progression theorem and the first proportion result, summing geometrically. By R350 (2) the \(q\)'s with \(\phi(\mathfrak p)=1\) cost at most \(\tfrac12\log p+O(1)\). Thus at least one good \(q\) remains. Taking all fixed \(\delta>0\) proves (1) for the least usable prime. With the power cutoff take just \(Y=C\log p\) for a sufficiently large constant depending on \(\gamma,\beta\). The positive proportion on this one window leaves more than the same exclusion cost.

## Distinction, the order-three case and integral removal

Of two distinct eligible prime divisors of \(q-1\) at least one, say \(\ell\), has \(z=\phi(\mathfrak p)^\ell\ne1\), since a group element killed by both would be trivial. Reduction preserves this order. Apply the choice of \(u,v\) in R351 to \(z\). There is actually **no** Pell exception in that choice for these curves. Indeed full rational 2-torsion gives \(a_p(E_d)\equiv p+1\equiv2\bmod4\). In R351 write \(a_p(E_d)=\pm2a,\ p=a^2+b^2\); thus \(a\) is odd. Then \(4a^2\pm2a+1\equiv3\bmod4\), so if \(p\) divides it the positive quotient, less than 5, must be 3. This is impossible by \(3b^2=(a\pm1)^2,\ b\ne0\). The order-three choice \(1,2\) therefore always works.

Use \(\lambda^{\ell u},\lambda^{\ell v}\) in the two finite slots. The three other products use the exponents \(\ell u,\ell v,\ell(u+v)\) covered by (3). At 5 the same conductor rule holds as before; at \(q\) all these exponents are less than \(q-1\), with complete ramification support for the ratio characters and one-sided conductor for the slots. At \(p\) (1) of R351 holds by design with \(z\) as above. The proof of R351 from the full-ray jet onwards now applies literally. The two integral tensors retain just the full original usual groups. All finite inducing values belong to \(\mu_{n/\ell}\), so the claimed degree bounds follow from the two cutoffs, taking \(1/4-\epsilon<\gamma<\beta<1/4\) with \(\gamma>0\) in the second. The divisor and cohomological arguments here give no lower bound on the localization or nonvanishing of the original class.
