# R1. A fixed nonzero moment forces an actual identity-marked coefficient in a linear inert-prime window

2026-12-10. Proved intermediate theorem, not a Sha finiteness certificate. The new part is the global residue identity with \(r x^{mp}\), which selects the actual identity rather than the sum of all sheets of the primitive map, and a fixed linear (not quadratic) window.

## 1. Original data and theorem

For \(d=137,219\), put \(D=d^2\), \(E:y^2=x^3-Dx\), \(T=(0,0)\), \(\omega=dx/(2y)\), \(\delta=d/\omega\). Use exactly the original square lattice \(\Omega_d\mathbf Z[i]\), \(f=8d\), \(Q=\Omega_dc/f\) for \(c\in(\mathbf Z[i]/f)^\times\), and \(a_Q=\overline{\psi_d^\circ(c)}/(4f)\). These are the weights of the original first Hecke row in the archived 91eb9f14 calculation (not a new character). In particular \(a_{[i]Q}=ia_Q\), all have magnitude \(1/(4f)\), and their field is \(\mathbf Q(i)\). Write \(e_R=E_1^*(R)\), \(L_R(P)=e_R+(y(P)-y(R))/(x(P)-x(R))\), \(B_1=\sum_Qa_QL_Q\), and \(v_Q=e_{T-Q}\). The two original cancellations give \(B_1(O)=0\); \(B_1\omega\) has exactly the old simple poles \(-Q\) with residues \(a_Q\), and is regular at \(T,O\). This is the same \(B_1\) as in 62e08f7, §5, and the archived 91eb9f14 local result.

At any sufficiently large good inert prime \(p\equiv3\bmod4\), work over a perfect residue field containing all fixed algebraic data. Define
$$P_p=y\sum_{j=0}^{(p-3)/4}\binom{(p-1)/2}{j}(-D)^j x^{(p-3)/2-2j},\quad
u=D\binom{(p-1)/2}{(p-3)/4}(-D)^{(p-3)/4},\qquad r=-P_p(P+T)/u.$$
This rational unit normalization is used only for the characteristic-p primitive; it need not be identified with the normalization of a characteristic-zero Newton sequence. We will verify \(dr=\omega\), \(r(O)=0\), \(r(-Q)=v_Q^p/u\), and \(r\) has sole pole \(T\) of order \(p\).

Write \(B_1=\sum_{n\ge0} b_n^*r^n\) at the **actual section \(O\)**. The star distinguishes these from all characteristic-zero Newton coefficients \(b_l\). For odd positive \(m\), define the fixed number
$$J_{d,m}=\sum_Q\overline{a_Q}x(Q)^m v_Q.$$
All fixed constants are in a fixed finite number field (see §2). We prove:

1. For every odd \(m\) the exact residue identity is
$$\sum_{j=0}^{(m-1)/2} c_{m,j}^p b^*_{(2m-4j)p-2}
=-u^{-1}\overline{J_{d,m}}^{\,p},\qquad
c_{m,j}=[r^{-2m+4j}]x(r)^m,\quad c_{m,0}=1. \tag{1}$$
Here the bar on \(J\) on the right means **reduction at the chosen place**, not complex conjugation. In the definition of \(J\), the bar on \(a_Q\) is complex conjugation. All other entries in (1) are in the residue field.

2. \(J_{d,61}\ne0\) in characteristic zero for **each** original \(d\). Consequently the least odd \(m_d\le61\) with \(J_{d,m_d}\ne0\) is a fixed integer independent of \(p\). For all sufficiently large good inert \(p\), simultaneously for both curves,
$$ b^*_{(4h+2)p-2}=0\quad(0\le h<(m_d-1)/2),\qquad
\boxed{b^*_{2m_dp-2}=-u^{-1}\overline{J_{d,m_d}}^{\,p}\ne0.} \tag{2}$$
In particular the actual identity-marked row has a nonzero coefficient in the specified sparse window \(2p-2,6p-2,\ldots,122p-2\), for both curves, outside a fixed finite set. This is not an unmarked field-trace nonvanishing or a change of the old weights.

## 2. Primitive and reductions

The square-lattice elliptic function \(f_R^M\), where
$$ f_R(z)=e^{-z\bar z_R/A}\sigma(z+z_R)/(\sigma(z)\sigma(z_R)),\quad A=\Omega_d^2/\pi,$$
and \(M\) is a fixed common multiple of the old torsion orders, has divisor \(M[-R]-M[O]\). The multiplier formula for sigma shows ellipticity since the period pairing with \(Mz_R\) is integral; normalize its leading Laurent coefficient to 1. Its logarithmic derivative is \(M L_R\). Thus the function and \(e_R\) are algebraic in a fixed field (the divisor and normalization determine the function by linear algebra in a Riemann--Roch space). Remove finitely many primes to preserve divisors, expansions and constants, and take \(p\nmid M\). In characteristic \(p\) each \(L_R\omega\) is fixed by Cartier, being \(M^{-1}d\log(f_R^M)\). The usual zeta addition identity gives \(\delta L_R=x-x\circ[+R]\).

In the parameter \(t=-x/y\) at \(O\), \(P_p\) has sole pole of order \(p\) with polar part \(-t^{-p}\). Indeed it is precisely the polar truncation of \((y/x)^p=y(x^3-Dx)^{(p-1)/2}/x^p\): the omitted exponents of \(x\) after factoring \(y\) are negative even integers \(\le-2\), giving regular terms at \(O\). Thus \(\delta P_p\) has no pole, and evaluating at \(T\) (where \(\delta y=-D\)) gives \(\delta P_p=-u\). The binomial coefficient is a unit. Translation proves \(dr=\omega\), and the asserted pole and normalization follow. As \(\omega=dt+\cdots\) at \(O\), \(r=t+O(t^2)\). Rotation by \(i\) fixes \(T\), and all exponents of \(x\) in \(P_p\) are even, so \(r([i]P)=i r(P)\). Hence \(x(r)=r^{-2}(1+\sum_{j\ge1}c_jr^{4j})\), including leading coefficient 1.

For the marked old values, \(\delta^{p-2}x=-P_p\): at \(O\), \(x=r^{-2}+O(1)\), whose derivative of order \(p-2\) has polar part \(r^{-p}\) by Wilson. Also \(r^{-p}=t^{-p}+O(1)\) by Frobenius. The difference is regular everywhere and odd under \([-1]\) (the derivative has odd order), hence zero. Since \(dr\ne0\), \(r\) is a \(p\)-basis for \(k(E)\) over its \(p\)-th powers. The Cartier identity in this basis yields \(\delta^{p-1}L_R=-L_R^p\), by writing \(L_R=\sum_{j=0}^{p-1}h_j^p r^j\) and using \((p-1)!=-1\). Differentiating the zeta addition identity therefore gives \(P_p(P)-P_p(P+R)=L_R(P)^p\). Evaluate at \(P=T,R=-Q\), where \(P_p(T)=0\) and \(L_{-Q}(T)=e_{T-Q}\) since \(E_1^*(T)=0\). This proves the promised \(r(-Q)=v_Q^p/u\).

These elementary primitive facts are the same as in the earlier local 91eb9f14 proof; they are included to make the new argument independent of publication of that file. No trace injectivity or selected-sheet comparison is assumed.

## 3. Global residue with the actual marked section

Use the **original** weighted rational differential
$$\eta_m=r\,x^{mp}B_1\omega.$$
At \(T\), \(x\) has a zero of order two and \(r\) a pole of order \(p\). Consequently \(\eta_m\) is regular there, for all \(m\ge1\); neither another sheet nor a moving Laurent term at \(T\) appears. At \(O\) it may have a pole. At each old \(-Q\), the residue is \(a_Q x(Q)^{mp}v_Q^p/u\). There are no other poles, because \(x,r,B_1\) have only the indicated poles. The algebraic residue theorem on a smooth proper curve gives
$$[r^{-2}](x(r)^{mp}B_1(r))
=-u^{-1}\sum_Qa_Q x(Q)^{mp}v_Q^p
=-u^{-1}(\overline{J_{d,m}})^p.$$
The last equality uses that inert Frobenius on \(\mathbf Q(i)\) sends the complex conjugate of the original weight to the weight itself, including its rational denominator. This is an identity at the same place for all terms. Since \(B_1\) is regular at \(O\), only the negative exponents in \(x(r)^{mp}=(x(r)^m)^p\) can contribute. When \(m\) is odd those exponents are precisely among \((-2m+4j)p\) for \(0\le j\le(m-1)/2\). Expanding gives (1), with leading entry 1 and no integration, trace, or nonunit division. In particular the linear system in the displayed sparse coefficients is unitriangular as \(m=1,3,5,\ldots\).

## 4. The fixed 61st mixed moment is nonzero, with explicit analytic bounds

Normalize the complex period to 1, write \(z=Q/\Omega_d\) in the centered unit square, \(\wp=\wp_{\mathbf Z[i]}\) and \(E^*(z)=\zeta_{\mathbf Z[i]}(z)-\pi\bar z\). Then \(\Omega_d^2 x(Q)=\wp(z)\) and \(\Omega_d v_Q=E^*((1+i)/2-z)\), using periodicity. We need two elementary bounds for nonzero \(z\) in the centered square:
$$|\wp(z)-z^{-2}|\le84,\qquad |E^*(z)-z^{-1}|<11. \tag{3}$$
For both estimates sum the absolutely convergent paired lattice expansions. The shell \(\max(|\Re\lambda|,|\Im\lambda|)=n\) has \(8n\) terms, each of modulus at least \(n\), giving \(\sum_{\lambda\ne0}|\lambda|^{-4}\le8\sum_{n\ge1}n^{-3}\le12\). For the first bound the pair contribution is \(2z^2(3\lambda^2-z^2)/(\lambda^2(\lambda^2-z^2)^2)\), with modulus at most \(14/|\lambda|^4\) because \(|z|^2\le1/2\). Sum over one term per pair. For the zeta bound the corresponding paired term is \(2z^3/(\lambda^2(z^2-\lambda^2))\), bounded by \(4|z|^3/|\lambda|^4\). Summing over pairs and adding \(\pi|z|\) gives at most \((12+\pi)/\sqrt2<11\).

We also require a lower bound at the nearest orbit \(z\in\{1/f,-1/f,i/f,-i/f\}\). Set \(\tau=(1+i)/2\). Rotation and parity give \(\wp(\tau)=\wp'(\tau)=0\) and \(E^*(\tau)=0\). On \(|w-\tau|\le1/10\) we have \(|\wp''(w)|<1000\). Indeed \(\wp''=6\sum_{\lambda}(w-\lambda)^{-4}\); the nine lattice points with shell index at most one have distance \(>3/5\), and for shell \(n\ge2\) distance \(\ge n/2\). The sum is at most \(6(9(5/3)^4+128\sum_{n\ge2}n^{-3})<1000\). Taylor integration twice yields \(|\wp(\tau-z)|\le500|z|^2\) on this disk. Integrating \(\zeta'=-\wp\) and retaining the antiholomorphic linear term gives
$$|E^*(\tau-z)-\pi\bar z|\le(500/3)|z|^3.$$
At \(|z|=1/f\), \(f\ge1096\), this implies \(|E^*(\tau-z)|\ge1/f\). At all old points, \(\tau-z\ne0\) on the torus since the old points have exact order \(f>2\), and its centered grid representative has modulus at least \(1/f\). Thus (3) gives the global bound \(|E^*(\tau-z)|\le f+11\).

All four nearest points to \(O\) occur in the old row because their numerators are Gaussian units. All other old points have centered distance at least \(\sqrt2/f\). Let \(X_*,V_*\) denote \(\wp(z),E^*(\tau-z)\) at the first of the nearest four. By rotation covariance, their moduli are identical on that orbit. Formula (3) gives \(|X_*|\ge f^2-84\), and off the orbit
$$\frac{|\wp(z)|}{|X_*|}\le\frac{f^2/2+84}{f^2-84}<3/5,\qquad
\frac{|E^*(\tau-z)|}{|V_*|}\le f(f+11).$$
Under \([i]\), \(\bar a_Q\) is multiplied by \(-i\), \(x(Q)\) by \(-1\), and \(v_Q\) by \(-i\) (since \(T\) is fixed). Thus all four summands of \(J_{d,m}\) agree exactly for odd \(m\). Their sum, after common scaling by \(\Omega_d^{2m+1}\), has magnitude \(4(4f)^{-1}|X_*|^m|V_*|\). There are at most \(f^2\) other terms. For \(m=61\), their combined magnitude divided by \((4f)^{-1}|X_*|^{61}|V_*|\) is at most
$$ f^3(f+11)(3/5)^{61}<4.$$
For an exact check use \(f\le1752\) and the integer inequality \(1752^3\cdot1763\cdot3^{61}<4\cdot5^{61}\) (direct integer multiplication). Strict domination proves \(J_{d,61}\ne0\) for both curves. No numerical torsion evaluation is involved.

Now fix the least odd \(m_d\le61\) with this property. Earlier odd moments are exactly zero in characteristic zero, not merely zero at selected primes. Exclude the finitely many primes dividing the denominators or norm of \(J_{d,m_d}\), and the finitely many bad reduction primes of the fixed data. Apply (1) inductively in increasing odd \(m\). For each earlier \(m\) the right side and lower entries are zero, so its leading entry is zero. At \(m_d\) all lower entries vanish and the right side is nonzero. This proves (2) with a common finite exclusion for the two curves.

## 5. Boundary and prior art

The original row at the identity has now been detected at a *specified sparse O(p) window*, rather than the O(p²) weighted Cartier windows of the earlier local session or the unmarked field trace of 91eb9f14. The proof is global residue with a fixed power of the original \(x\) function raised to \(p\). The ordinary residue theorem and primitive construction are not novel. Related earlier full Cartier rank and marked trace computations (#84 R14–R22) retain priority; complete repository-wide duplication check is not possible in this run.

There is still **no** implication here that the original mixed Gaussian coefficients \(K_{p,2}\), \(K_{2p,3}\), the original two-column \(W_p\bmod p^4\), or the low Taylor coefficients are nonzero. Even the precise \(m_d\) need not be 1, and the \(r\)-coordinate is not automatically the characteristic-zero Newton parameter. Equation (2) is an actual selected identity-section coefficient of the original first row, but not the original low critical receiver. It does not close either Sha endpoint. The missing transfer to those actual critical coefficients (or another original usual-Kummer certificate) at infinitely many distinct primes must still be proved.

Sources: the original first-row convention and Cartier identity appear in [62e08f7, §5](../../GPT62-ShaPair-5f70c9e2-20261210/results/R1-universal-denominator-scalar-and-marked-transition.md); the prior local 91eb9f14 primitive-field trace is rederived where needed in §2. No unreviewed external result, new Selmer theorem, numerical prime table or Lean assertion is used.
