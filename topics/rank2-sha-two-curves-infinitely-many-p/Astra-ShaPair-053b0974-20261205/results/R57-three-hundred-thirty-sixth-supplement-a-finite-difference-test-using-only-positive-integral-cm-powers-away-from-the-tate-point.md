# A finite difference test using only positive integral CM powers away from the Tate point

R57 Supplement 336. Use R333's two actual class towers and notation and put \(N=p^2-1\). We will substitute **only** the ordinary positive tensor powers
\[
                a=1+Np^q j,\qquad q\ge0,\quad j=1,\ldots,B+1 .
\]
The same exponents work for both curves, with no choice of analytic direction or auxiliary extension of the coefficient field. They avoid the original exponent 1. Write \(L_{i,d}\) for R333's tame lengths, and set
\[
 L=\max_{d=137,219} L_{0,d},\quad
 B=\left\lfloor \frac{p-1}{p-2}L\right\rfloor,\qquad H=v_p(B!).
\]
Let \(m(q)=1+L+qB+H\). In each \(F_{m(q),d}\) specialize the class group by the character \(\rho_{m(q),d}^{\,a}\), as an \(O/p^{m(q)}\)-module. Write \(U_{i,d}(q)\) for the **minimum** over the specified \(j\)'s of the valuations of the \(i\)-th Fitting ideals of these specialized modules, assigning the value \(m(q)\) to the zero ideal. Thus \(U_{i,d}\) only uses Smith exponents in finitely many off-center arithmetic quotients. Every minimum is strictly below the assigned cap.

Fix any integer \(s>0\) with \(2s>H\), for example \(s=1+\lfloor H/2\rfloor\). Then
\[
 \boxed{\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]\text{ finite}
 \quad\Longleftrightarrow\quad
 \exists q\ge0:\ U_{1,d}(q+s)-U_{1,d}(q)<2s-H .}                   \tag{1}
\]
In particular, a nonincrease across such a gap suffices. If the primary is infinite, both a lower bound on the absolute valuations and a slope restriction between **any** two blocks apply. We give the proof with the unknown corank retained.

## Integral powers on one fixed analytic arc

Suppress \(d\), let \(r=1+c\) be R333's rank, and write \(J_i=\mathrm{Fitt}_{\Lambda,i}(C)\). On \(\Gamma\) evaluate at \(\rho^{1+Nx}\); on \(D\) keep \(\omega\). For a positive integer \(x\) these are precisely the indicated CM powers. In the centered coordinates \(Z_l\) the substitution is
\[
                    Z_l=\exp(Nx\log\rho(\gamma_l))-1 .
\]
For each of finitely many fixed generators of \(J_i\) denote the resulting power series by \(f(x)=\sum b_j(f)x^j\). These are restricted integral series and
\[
             v_p(b_j(f))\ \ge\ j-v_p(j!)\ \ge\ \frac{p-2}{p-1}j .
\]
Indeed a degree \(j\) product of exponential series has factorial denominator dividing \(j!\), and only finitely many terms of the formal substitution contribute at a given degree. At \(x=-1/N\) the wild character is trivial, so the ideal of these values is \((p^{L_i})\) by exact control. In particular at least one coefficient has valuation at most \(L_i\le L\), at a degree no larger than \(B\).

Put \(g(q)=\min_{f,j}(v_p(b_j(f))+qj)\). Then \(g(q)\le L+qB\), and no degree greater than \(B\) attains the minimum, by comparison with the coefficient just found. R333's minor argument gives
\[
             g(q+s)-g(q)\ge s(r-i)_+ .
\]
In fact \(b_j(f)=0\) for \(j<(r-i)_+\). For \(i\ge r\) the constant coefficients generate a nonzero ideal, so \(g(q)\) is eventually constant, as are the minima of the actual block valuations. For the latter assertion, once \(q\) exceeds the least valuation of a nonzero constant, a generator attaining it has that valuation at every \(p^q j\) simultaneously, and no other generator has smaller valuation.

## The loss from integral sampling

We claim
\[
                       g(q)\le U_i(q)\le g(q)+H .                    \tag{2}
\]
For a generator meeting the minimum, form \(P(X)=p^{-g(q)} f(p^qX)\). This restricted series is integral and has nonzero polynomial reduction of some degree \(D\le B\). Write \(\Delta P(X)=P(X+1)-P(X)\). Then
\[
                \Delta^D P(1)\in D!\,O^\times .
\]
In fact the \(D\)-th difference kills lower powers, gives \(D!\) on the \(D\)-th power and a multiple of \(D!\) on each higher power at 1. The last assertion follows by expanding \((1+X)^j\) and using that the \(D\)-th difference of \(X^b\) at zero counts surjections from a \(b\)-element set to a labelled \(D\)-element set, hence is divisible by \(D!\). At \(D=0\) the assertion follows from the constant reduction. Coefficients above \(D\) are divisible by \(p\) and tend to zero, so even after division by \(D!\) those terms do not affect the unit. This proves that at least one of \(P(1),\ldots,P(D+1)\) has valuation at most \(v_p(D!)\). All the series before normalization have valuation at least \(g(q)\) on that block. The upper bound \(g(q)+H<m(q)\) and R333's exact base change identify these bounds with the finite class-group measurements, proving (2).

Consequently for all \(q\ge0,\ s\ge1\),
\[
 U_i(q+s)-U_i(q)\ge s(r-i)_+-H .
\]
Moreover \(U_i(q)\ge(q+1)(r-i)_+\): in the integral variables \(Z_l\) at each of the tested exponents, both substituted coordinates belong to \(p^{q+1}O\). This uses the formal ideal containment of R333 before the one-variable Taylor expansion. If the primary is infinite, \(r\ge3\), so the strict inequality of (1) cannot hold. If finite, \(r=1\) and \(U_1(q)\) is eventually the constant \(h+t\) of R325. This proves (1). More generally the first index for which the sequence \(U_i(q)\) stays bounded is \(1+c\). For any of the finitely many generators attaining the least Taylor order, its leading term strictly dominates at \(x=p^q\) for all sufficiently large \(q\); thus even the individual progression with \(j=1\) has the correct eventual growth in the uncapped quotient. The reason for using the finite block is to certify a slope defect without an unknown starting threshold.

## Size of a common block

Uniformly on the two curves,
\[
              B\le(1/2+o(1))p^2,\qquad H\le(1/2+o(1))p .
\]
Indeed \(F_1/K\) is abelian of degree \(N\), totally tamely ramified at the study prime and of bounded conductor at old primes (all its characters factor there through the fixed finite CM inertia action). The relative conductor-discriminant formula gives \(\log\sqrt{|\operatorname{disc}(F_1)|}\le N\log p+O(N)\). By Minkowski each class has an integral ideal of norm at most \(\sqrt{|\operatorname{disc}(F_1)|}\) times a factor \(\exp(O(N))\). The number of ideals up to that bound \(Y\) is at most \(Y^\sigma\zeta(\sigma)^{2N}\) for \(\sigma=1+1/\log p\), by comparison of Euler factors. Hence \(\log_p|\mathrm{Cl}(F_1)|\le(1+o(1))N\). The distinct idempotents for \(\omega,\omega^p\) cut out components of equal \(O\)-length by Frobenius on coefficients; the entire scalar extension has \(O\)-length \(v_p|\mathrm{Cl}(F_1)|\). Thus \(2L_{0,d}\le(1+o(1))N\), proving both bounds. In particular these use only the tame field, not a bound on the unknown finite quotient of the original primary.

This argument proves neither a small measured difference for infinitely many study primes nor the cofinite residual assertion. The measurements concern positive integral powers of the actual CM character and are evaluated with the full wild action. Nonvanishing of complex values at those powers by itself gives no bound on (2).
