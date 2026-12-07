# R57. Eighteenth supplement: large factors in each fixed genus ray

**Status: proved intermediate result.** Neither original usual primary-group finiteness target is proved here. The two short-sign supplies are counted separately; the two longer-sign supplies occur at the same study prime.

Put \(K=\mathbf Q(i)\), \(K_0=\mathbf Q(\sqrt{-30003})\), \(E=E_1:y^2=x^3-x\), and \(E_d:y^2=x^3-d^2x\). Choose two independent rational points \(P_1,P_2\) on each of \(E_{137},E_{219}\). Use the fixed primary Gaussian ray of [R57’s sixteenth supplement](R57-sixteenth-supplement-joint-short-rank-one-admissible-primes.md), committed in `cbcac5042e895afa312525dd9c3aad1d720ef316`, for either prescribed sign \(e\). Its ideal modulus is \(\mathfrak f=(1+i)^3(30003)\); its unit residue \(z_e\) is primary and satisfies \(\chi_{137}(\mathrm Nz_e)=e,\ \chi_{-219}(\mathrm Nz_e)=-e\). The Chinese remainder theorem and surjectivity of the local norms at \(3,73,137\) give such residues. The curve visible at a prime in this ray is \(E_{137}\) for \(e=+1\) and \(E_{219}\) for \(e=-1\).

Fix
\[
 \tfrac12<\theta<1-\tfrac12 e^{-1/4},\qquad
 0<\delta<(2\theta-1)/4,\qquad \tfrac13<a<\tfrac12 .
\]
For each of the two rays separately there are constants \(c,\eta>0\) such that for all large \(X\), at least \(cX/\log X\) rational primes \(\eta X<q\le X\) have a prime \(p>X^\theta\) with all the following properties.

* \(p\) splits in \(K\), \(p\parallel\#E(\mathbf F_q)\), \(q\) splits in \(K\), is inert in \(K_0\), satisfies \(q\not\equiv\pm1\bmod p\), and \(a_q(E)\equiv1+q\bmod p\). In particular \(q<p^{1/\theta}<p^2\).
* Every nonzero \((b_1,b_2)\in\mathbf Z^2\) with \(\max |b_j|\le X^\delta\) gives a nonzero class of \(b_1P_1+b_2P_2\) in the visible \(E_d(\mathbf F_q)/p\). This group has order \(p\).
* At this same \(p\), each of the two signs also admits \(\gg_a p^{1/a-1}/\log p\) primes \(q'\asymp_a p^{1/a}\) with the local properties of R57's sixteenth supplement and a nonzero image of its corresponding fixed Mordell–Weil span. The two signs in this third assertion occur at the same \(p\). The first assertion counts short primes separately in each ray.

## Logarithmic mass in a fixed primary ray

Let \(\pi=\psi_E(\mathfrak q)\) be the generator congruent to \(1\bmod(1+i)^3\). It is unique. At a Gaussian prime ideal of degree one, \(q=\mathrm N\mathfrak q,\ a_q(E)=\pi+\bar\pi,\ \#E(\mathbf F_q)=\mathrm N(\pi-1)\). Sum over ideals with \(q\le X\) in the specified ray and degree one; denote their set by \(\mathscr P\). With \(H=h(\mathfrak f)\), the prime ideal theorem in the fixed ray and Hasse's bound give
\[
 \sum_{\mathscr P}\log\mathrm N(\pi-1)=X/H+o(X).
\]
Indeed the difference from the sum of \(\log q\) is \(O(\sum_{q\le X}q^{-1/2})\) apart from finitely many terms; degree-two primes omitted from the prime ideal theorem have total log weight \(O(\sqrt X\log X)\).

Expand the logarithm as the sum of \(\log\mathrm N\lambda\) over prime ideal powers \(\lambda^j\mid\pi-1\). If \(\lambda\nmid\mathfrak f\), the divisibility condition specifies one ray modulo \(\mathfrak f\lambda^j\), with ray class number \(H\varphi_K(\lambda^j)\). The unit images inject already modulo \(\mathfrak f\). The terms \(j=1,\lambda\mid\mathfrak f\) cost \(O_{\mathfrak f}(X/\log X)\).

All powers \(j\ge2\) together cost \(o(X)\). For \(\mathrm N\lambda^j\le X^{1/4}\) one can forget the fixed ray and bound the primary generators congruent to 1 by the principal-ray prime count modulo \(\lambda^j\). The prime ideal Brun–Titchmarsh inequality gives \(O(X/(\log X\,\mathrm N\lambda^j))\), since the unit group has size four. Sum with \(\log\mathrm N\lambda\), using the convergence of \(\sum_\lambda\sum_{j\ge2}(\log\mathrm N\lambda)/\mathrm N\lambda^j\). For \(X^{1/4}<\mathrm N\lambda^j\le(\sqrt X+1)^2\), use the disk count
\[
 \#\{\pi:|\pi|\le\sqrt X,\ \pi\equiv1\bmod\mathfrak b\}
 \ll 1+X/\mathrm N\mathfrak b .
\]
Every Gaussian ideal is a rotated square lattice of mesh \(\sqrt{\mathrm N\mathfrak b}\). On this range the bound is \(O(X/\mathrm N\lambda^j)\), so the convergent tail contributes \(o(X)\).

For first powers of norm at most \(Z=\sqrt X/(\log X)^B\), take \(B\) sufficiently large to include the fixed modulus in Huxley's Bombieri–Vinogradov range. Upper bound degree-one counts by the counts of all prime ideals. The sum of errors with weight \(\log\mathrm N\lambda\) is \(O(X/(\log X)^2)\) by increasing \(B\). The unit weight \(1/T(\mathfrak b)\) costs at most four. The prime ideal theorem and partial summation give
\[
 \frac{\mathrm{li}(X)}{H}\sum_{\substack{\mathrm N\lambda\le Z\\\lambda\nmid\mathfrak f}}
 \frac{\log\mathrm N\lambda}{\mathrm N\lambda-1}
     \le\frac{X}{2H}+o(X).
\]
For \(Z<\mathrm N\lambda\le X^\theta\), Hinz–Lodemann's ray Brun–Titchmarsh bound has leading constant 2, uniformly since \(\mathrm N(\mathfrak f\lambda)\ll X^\theta\). Applying it to the *same single ray class* bounds the weighted sum by
\[
 \begin{split}
 &(2+o(1))\,\frac{X}{H}
 \sum_{Z<\mathrm N\lambda\le X^\theta}
 \frac{\log\mathrm N\lambda}{(\mathrm N\lambda-1)\log(X/(\mathrm N\mathfrak f\,\mathrm N\lambda))}\\
 &\hspace{20mm}=\left(2\log\frac{1/2}{1-\theta}+o(1)\right)\frac{X}{H}.
 \end{split}
\]
The last sum is the prime ideal theorem integrated against \(dt/(t\log(X/t))\); the fixed shift \(\log\mathrm N\mathfrak f\) changes the result by \(o(1)\). Both analytic estimates are given in A. Akbary, *On the Greatest Prime Divisor of \(N_p\)*, Theorems 2.1 and 2.2. Its §5 treats the unrestricted CM count. Here the main terms share the same ray factor \(1/H\), needed for a prescribed genus sign.

Consequently prime ideals with norm \(>X^\theta\) account for at least
\[
 \left(\tfrac12-2\log\frac{1/2}{1-\theta}+o(1)\right)X/H
\]
of the log weight. The coefficient is positive. The degree-two ideals \((r)\) here contribute \(o(X)\), by the disk count and the convergent tail \(X\sum_{r>X^{\theta/2}}2\log(r)/r^2\). Each remaining large divisor is a degree-one prime over a split rational \(p>X^\theta\). The full log weight of one \(\mathfrak q\) is at most \(\log((\sqrt X+1)^2)\), and at most two such ideals lie over a given rational \(q\). This gives \(\gg X/\log X\) distinct rational primes. Discarding \(q\le\eta X\) for a sufficiently small fixed \(\eta>0\) preserves that bound by the rational prime number theorem.

As \(p^2>(\sqrt X+1)^2\) for large \(X\), the rational valuation of \(\mathrm N(\pi-1)\) is exactly one. If \(q\equiv1\bmod p\), then \(\pi\equiv1\bmod\lambda\) and \(\bar\pi\equiv q\equiv1\bmod\lambda\), forcing \(p^2\mid\mathrm N(\pi-1)\). If \(q\equiv-1\bmod p\), then the integer \(a_q\equiv0\bmod p\) would be zero since \(p>2\sqrt X\). An ordinary Gaussian prime of odd prime norm has nonzero trace. Also \(q=p\) is impossible because the trace would be 1 by Hasse, whereas it is even. The fixed ray supplies both quadratic characters. At \(q\) the visible twist is locally isomorphic to \(E\).

## Bounding short relations among the two fixed rational points

Put \(Y=C X^{1-\theta}\) so that \(\#E_d(\mathbf F_q)/p\le Y\). Fix \(b=(b_1,b_2)\ne0\), \(\max |b_j|\le D=\lfloor X^\delta\rfloor\), and write \(P_b=b_1P_1+b_2P_2\). If its reduction belongs to \(pE_d(\mathbf F_q)\), then the same is true of \([i]P_b\), since \(q\) splits in \(K\). Their reductions generate a group of order at most \(Y\). Two distinct pairs of integers in \([0,\lceil\sqrt Y\rceil]^2\) must therefore give the same reduction. A nonzero Gaussian integer \(w\) with both coordinates \(O(\sqrt Y)\) satisfies \([w]P_b=O\bmod\mathfrak q\). The point \([w]P_b\) is nontorsion. Its canonical height is \(\mathrm N(w)\hat h(P_b)\ll YD^2\), and twice the absolute height of its \(x\)-coordinate bounds the log norm of its denominator ideal over \(K\). Reduction to the origin at a good prime gives a factor of this denominator. There are \(O(Y)\) possible \(w\) and \(O(D^2)\) possible \(b\); hence the sum of \(\log q\) over all such bad primes is \(O(Y^2D^4)=o(X)\). Since \(q>\eta X\), their number is \(o(X/\log X)\).

## Joining the two prime ranges

In the sixteenth supplement one may bound the exceptional primes \(P<p\le2P\) by \(O_{a,B'}(P/(\log P)^{B'})\) for every fixed \(B'\). To see this, put \(X'=P^{1/a}\). The ray main term per prime is \(\asymp X'/(P\log X')\); Huxley's estimate at the two ends gives a total error \(O_C(X'/(\log X')^C)\) with arbitrary \(C\). The square-modulus disk counts and the degree-two prime errors are \(o\) of the main term uniformly. The failure of the two-point test costs at most \(O((X'/P)^{3/2}/\log X')\) pairs by the rank-four height bound there. Dividing by the per-prime main term gives \(O(P(X')^{(1-3a)/2})\) exceptional \(p\), with a fixed power saving. The same estimates hold for the union of the two signs.

Partition the possible \(X^\theta<p\le(\sqrt X+1)^2\) into \(O(\log X)\) dyadic ranges \(P<p\le2P\), with \(P\gg X^\theta\). A single \(p\) accounts for \(O(1+X/P)\) small primes \(q\) in the count above: one of its two degree-one Gaussian primes must divide \(\pi-1\), and each disk count has that bound. Excluding the exceptional \(p\) over all ranges thus discards \(O_{a,B'}(X/(\log X)^{B'-1})\) small \(q\). Choosing \(B'>2\) proves the simultaneous short-and-long assertion. This counting argument gives one short sign and two longer signs for each resulting \(p\). The two longer finite localizations on a single rational summand can have the same kernel.

## Degree of the signed Hecke field on this range

For these \(p,q\) use the signed \(U_q=+1\) new block at level \(32q\) of [the even-ramification result](R195-eleventh-supplement-even-ramification-in-the-split-level-thirty-two-packet.md), committed in `ade57d39f953534c6916ba5850c8f4b0077c5c49`,, with trivial nebentype. The local new algebra is one DVR. If \(g\) is a characteristic-zero eigenform in it and \(F\) is the field generated by its Hecke eigenvalues, the involution \(w\) of the completed field restricts to an order-two automorphism of \(F\). Indeed it acts on the good generators by \(a_r\mapsto\chi_{-4}(r)a_r\), fixes \(U_q\), and \(U_2=0\). It acts nontrivially since a self-twist by \(\chi_{-4}\) would give an induction from \(K\), with no Steinberg local component at the split \(q\).

We claim that \([F^w:\mathbf Q]\ge2\). Otherwise every coefficient of \(G=(g+g\otimes\chi_{-4})/2\) is rational and integral: each odd coefficient is either \(a_n(g)\) or zero, and even coefficients vanish. At \(q\nmid n\), it is congruent at the chosen completion to \(a_n(f)\) for the level-32 form of \(E\), by the residual system, the Hecke recursions, and \(f\otimes\chi_{-4}=f\). This congruence includes coefficients whose index is divisible by the study prime \(p\). To justify the extra Hecke generator, the residual representation of \(E_1\) at this split \(p\) has distinct inertia characters \(1,\omega_p\) and a one-dimensional unramified quotient. The weight-two form \(g\) has level prime to \(p\). Fontaine’s nonordinary local description excludes \(a_p(g)\equiv0\), since it would give an irreducible local residual representation. In the ordinary description, the Frobenius eigenvalue on the unique unramified quotient is \(a_p(g)\bmod\mathfrak p\). The same quotient for \(E_1\) has eigenvalue \(a_p(f)\bmod p\). These agree, and the usual Hecke recursions give the asserted congruence at every index prime to \(q\). These two local descriptions are stated as Theorems 2.3–2.4 of [Joshi–Khare](https://arxiv.org/pdf/math/0110071), quoting Edixhoven’s Theorems 2.5–2.6. Only the weight-two, trivial-nebentype, level-prime-to-\(p\) case is used here.

For \(n\le8(q+1)\) these rational integers are equal. Indeed their absolute difference is at most \(2d(n)\sqrt n=o(X^\theta)<p\) uniformly (Deligne's bound and the divisor bound). If \(n=qm\le8(q+1)\), then \(q\nmid m\) for large \(q\), and \(a_{qm}(G)=a_m(G)=a_m(f)\) since \(U_q=+1\) and \(\chi_{-4}(q)=1\). Thus \(G\) agrees through \(8(q+1)\) with the level-\(32q\) old form \(f+(1-a_q(f))V_qf\), where \(V_qf(z)=f(qz)\). The weight-two valence bound is \([\mathrm{SL}_2(\mathbf Z):\Gamma_0(32q)]/6=8(q+1)\). Equality of all these coefficients forces equality of the forms; this contradicts \(q\)-newness of \(G\) and \(a_1(G)=1\). Thus the global coefficient field has degree at least four. This degree bound makes no assertion of local ramification degree at least four.

The prime counts and Hecke-field assertion leave open nonvanishing of either original marked period and finiteness of either usual primary group.

Sources: [Akbary, Theorems 2.1 and 2.2 and §5](https://www.cs.uleth.ca/~akbary/greatestrevised2.pdf), [Huxley, Theorem 1](https://doi.org/10.1112/jlms/s2-3.2.233), [Ribet, Theorems 5.2(b) and 6.4](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf).
