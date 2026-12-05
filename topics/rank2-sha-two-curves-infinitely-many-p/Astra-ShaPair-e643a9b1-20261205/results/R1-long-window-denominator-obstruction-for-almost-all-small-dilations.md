# R1 — Long-window repeated denominators for almost every small prime dilation

**Proved intermediate result, not a Sha finiteness theorem.** This strengthens 9336b16f R1 in the actual long window of 93e06dda R32/R37, by averaging over the same small prime dilations before choosing one. It concerns common denominators of all maximal minors of one actual native shifted family, not a selected minor or a joint image.

## Statement

Fix either original Robert derivative \(f=f_d\), \(d=137,219\), with fixed number field \(K\) of definition, fixed old marking multiple \(N\), and invariant formal coordinate \(z\) on \(y^2=x^3-x\). Put \(u=t^2\), \(t=-x/y\), \(\xi=z^2\), and use the notation of [9336b16f R1](../../Astra-ShaPair-9336b16f-20261205/results/R1-repeated-cyclotomic-denominators-in-actual-native-shifted-minors.md), commit f8a03658153d2cc067252d18a953045d9fb8937f:
\[
 f(z)=\sum_{s\ge1}a_s z^{2s},\qquad Y_{r,b}(z)=\sum_{s\ge1}\frac{a_s z^{2s}}{(b^{2s}-1)^r},
 \quad T_{i,a}=[u^i](u^aY_{r,b}(z(t))).
\]
Here \(r\ge1\) is fixed, \(0\le a\le L\), \(0\le i\le J\), \(0\le L\le J/4\). Let \(D_{J,L}(b)\) be the least positive rational integer clearing all maximal minors of \(T\) into \(\mathcal O_K\).

Fix \(a_0>0,C>6\) and let \(X\to\infty\), \(J=\lfloor X^{a_0}\rfloor\), \(y=(\log X)^C\), and
\[
 \mathcal B=\{b\text{ prime}:y/2\le b\le y,\quad b\equiv1\bmod N\}.
\]
This is the same ray family as R37 (its \(C>18\) suffices). Let
\[
 \mathcal K=\{k:J/2<k\le3J/4,\ a_k\ne0\}.
\]
For all but \(o(|\mathcal B|)\) of the bases \(b\in\mathcal B\), uniformly for all \(0\le L\le J/4\), we have
\[
 \log D_{J,L}(b)\ \ge\ (L+1)
 \left(2r\log b\sum_{k\in\mathcal K}\varphi(k)-o(J^2)\right).
 \tag{1}
\]
In particular this is \(\gg_{d,r}(L+1)J^2\log b\) in the long window itself. For the two actual rows and any fixed finite list of \(r\)'s the exceptional sets can be united. Any positive-proportion subset of the ray (even if defined by additional arithmetic requirements) therefore still contains a base satisfying (1), for large \(X\). This last assertion does not claim the existence of a positive-proportion subset satisfying an arbitrary new requirement.

## 1. Prior actual coordinate and determinant facts, with a capped loss

The cited R1 §1 gives \(\sum_{k\in\mathcal K}\varphi(k)\gg_d J^2\) using the nearest actual simple poles of the two original meromorphic rows (not a freely assigned Taylor series). Its §2 gives one positive integer \(A_J\), independent of \(b\), with
\[
 \log A_J=O_d(J\log J),\quad A_Ja_k\in\mathcal O_K,\quad
 \log|N_{K/\mathbf Q}(A_Ja_k)|=O_d(J\log J)\quad(k\in\mathcal K).
\]
It also clears the native coordinate transition \(\xi=u h_0(u)\) and the powers \(h_0^e\), including negative integers \(e\), through degree \(J\). Put
\[
 B_k=|N_{K/\mathbf Q}(A_Ja_k)|A_J^2\in\mathbf Z_{>0}.
\]
Then \(\log B_k=O_d(J\log J)\) uniformly, and \(B_k\) is independent of the base and of \(L\).

For every odd primitive rational prime \(\ell\) of \(b^{2k}-1\), by which we mean \({\rm ord}_\ell(b^2)=k\), let \(m=v_\ell(b^{2k}-1)\). Since \(k>J/2\), no other \(s\le J\) is a multiple of \(k\). The complete triangular block of R1 §3 and the specialization proof §4 give, for any prime \(\mathfrak l\) of \(K\) over \(\ell\) and valuation normalized by \(v_{\mathfrak l}(\ell)=1\),
\[
 v_\ell(D_{J,L}(b))\ge (L+1)\max(0,rm-v_{\mathfrak l}(A_Ja_k)-2v_\ell(A_J)).
\]
The norm bounds each individual nonnegative valuation \(v_{\mathfrak l}(A_Ja_k)\) above by \(v_\ell(|N(A_Ja_k)|)\). Hence the same lower bound with \(\max(0,rm-v_\ell(B_k))\) holds. For nonnegative integers \(v,m\), \(\max(0,rm-v)\ge rm-r\min(m,v)\). We thus need only control the **capped** loss
\[
 G_k(b)=\sum_{\ell:\,{\rm ord}_\ell(b^2)=k}\min(v_\ell(B_k),v_\ell(b^{2k}-1))\log\ell .
 \tag{2}
\]
Primitive prime sets for distinct \(k\)'s are disjoint for each fixed \(b\). The nonprimitive contribution to \(\log|\Phi_k(b^2)|\) is at most \(\log k\) by R1 §4 (including the prime 2); and \(\log|\Phi_k(b^2)|=2\varphi(k)\log b+O(1)\) uniformly. Summing the capped inequalities gives
\[
 \log D_{J,L}(b)\ge (L+1)r
 \left(2\log b\sum_{k\in\mathcal K}\varphi(k)
       -O(J\log J)-\sum_{k\in\mathcal K}G_k(b)\right).
 \tag{3}
\]
The distinction from the previous short-window bound is the cap in (2); summing the entire norm of each numerator at this stage would not work.

## 2. A uniform small-base bound at a large primitive prime power

Write \(M=J^{3/2}\), \(t_0=\lfloor\log(M)/\log y\rfloor\); then \(t_0=(3/(2C)+o(1))\log J/\log\log J\). For a given \(k\in\mathcal K\) and odd prime power \(\ell^e>M\) with \(\ell\nmid k\), let \(n\) be the number of bases in \(\mathcal B\) with \({\rm ord}_\ell(b^2)=k\) and \(b^{2k}\equiv1\bmod\ell^e\).

Every product of \(t_0\) distinct such bases is a \(2k\)-torsion unit modulo \(\ell^e\). These positive integers are all distinct by unique factorization and are at most \(y^{t_0}\le M<\ell^e\), so they are distinct modulo \(\ell^e\). The odd-prime unit group is cyclic, with at most \(2k\le2J\) such roots. If \(n\ge t_0\), this gives
\[
 (n/t_0)^{t_0}\le {n\choose t_0}\le2J.
\]
For \(n<t_0\) the same upper bound \(n\le t_0(2J)^{1/t_0}\) holds trivially. Thus uniformly in the prime power,
\[
 n\le(\log J)^{1+2C/3+o(1)}.
\]
The prime number theorem in the fixed ray gives \(|\mathcal B|\asymp_N y/\log y=(\log J)^{C+o(1)}\), since \(a_0\) is fixed. Therefore the fraction of bases counted at each such prime power is at most
\[
 \varepsilon_J=(\log J)^{1-C/3+o(1)}. \tag{4}
\]
No uniform prime-distribution statement at the varying moduli \(\ell^e\) is used here. Only the size of the fixed-ray family and injectivity of products of distinct primes are needed. This is a subset version of the product idea in R37; unlike its common gcd bound it estimates the losses across individual bases.

## 3. All prime-power layers of the numerator loss

Expand the minimum in (2) as the sum over \(1\le e\le v_\ell(B_k)\) for which \(\ell^e\mid b^{2k}-1\), with the primitive restriction retained. Split these layers at \(M\). For the small layers \(\ell^e\le M\), a primitive \(\ell\) must satisfy \(\ell\equiv1\bmod k\); thus there are at most \(M/k+1=O(J^{1/2})\) possible rational primes. Each contributes at most \(\log M=O(\log J)\) to (2) from all its small layers. This part is \(O(J^{1/2}\log J)\) **for every base**, irrespective of the numerator.

For large layers, average over the bases and apply (4) to each layer separately. All weights are nonnegative. The sum of weights of every potential numerator layer is exactly \(\log B_k\), so
\[
 \frac1{|\mathcal B|}\sum_{b\in\mathcal B}G_k(b)
 \ll J^{1/2}\log J+\varepsilon_J\log B_k
 \ll_d J^{1/2}\log J+J(\log J)^{2-C/3+o(1)}.
 \tag{5}
\]
This estimate pays high powers of a fixed small prime if they are large as a prime power, rather than discarding their multiplicity. The primitive condition ensures \(\ell\nmid k\), and \(\ell=2\) cannot be primitive here (\(k>1\)); its nonprimitive cost was already subtracted in (3).

Since \(C>6\), the right side of (5) is \(o(J)\). Summing over at most \(J\) indices yields
\[
 \frac1{|\mathcal B|}\sum_{b\in\mathcal B}\sum_{k\in\mathcal K}G_k(b)=o(J^2).
\]
Markov's inequality, for example with the square root of the normalized upper bound as threshold, proves that \(\sum_k G_k(b)=o(J^2)\) outside \(o(|\mathcal B|)\) bases. This event is independent of \(L\). Substitute in (3) to prove (1). A union of finitely many exceptional sets has the asserted size.

## Scope

This closes the long-window positivity issue of 9336b16f R1 for almost every base of the actual R32/R37 ray. It does not assert a lower bound for every base, the denominator of a chosen nonzero Padé minor, or the saturated simultaneous image of several endomorphisms. In particular, an argument that uses R37's scalar gcd or R38's joint image must still pay for the actual chosen analytic functions and minors; (1) is not a refutation of a correctly constructed joint lattice. No original \(p\)-adic quadratic digit is proved nonzero by this theorem; neither target is complete.

Sources: 9336b16f R1 f8a03658153d2cc067252d18a953045d9fb8937f, especially §§1–4 (actual signed rows and native triangular block); 93e06dda R32 46fab499cfa58a69cb87482e519ea0d18d93b64f and R37 f5766f929f065ab0c5d39383efa3c3264ff34bba (fixed prime ray and product argument). Standard fixed-modulus PNT in arithmetic progressions and elementary cyclicity of odd-prime-power unit groups suffice. No assumption on Sha or unproved external result is used.
