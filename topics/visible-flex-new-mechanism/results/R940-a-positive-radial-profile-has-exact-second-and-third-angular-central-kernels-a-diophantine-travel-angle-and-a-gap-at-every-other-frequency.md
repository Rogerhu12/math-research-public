# Simultaneous angular orders two and three on a radial central model

There is an explicit family of smooth positive meridian slopes on a central radial region with two simple real angular height kernels, orders 2 and 3. Its sole interval of negative type has a Diophantine travel angle. In the decaying whole-line model there is a uniform spectral gap at zero at all remaining positive integral angular orders. Here “central” describes the whole-line oscillator used to design a finite middle section. This theorem does not supply zero boundary data at any chosen finite hard circle. The two accumulating tails, their exact two-mode matching, a nonlinear inverse covering odd as well as even modes, and the finite tilt of a thick physical annulus remain additional problems.

We use the Liouville dictionary and the central harmonic oscillator in Hu's Lemma 4.3 and §4.5. In its notation choose \(\mathcal P=e^{-2aX}\) with \(a^2=6/5\) and \(A_0=9/5\). Set \(\rho_0=A_0-X^2\). The scalar radial operator \(L_{j,w}h=(wh_r)_r-j^2 w'h/r\) is conjugate to
\[
 H_j=-\partial_X^2+a^2-j^2\rho .
\]
Specifically \(r=e^{aX}\psi_1\), where \(H_1\psi_1=0\), \(w(r(X))=e^{-2aX}r_X\), and \(h=e^{aX}\psi\) for \(H_j\psi=0\). Positive increasing \(r\) is established below. This is the stated radial metric \( (1+w^2)dr^2+r^2du^2\), independent of the height mode. [Hu, §§3.2, 4.4–4.6](https://hexagonmath.org/pdf/2611.00534v1)

At \(\rho=\rho_0\) the eigenvalues are \(j(2m+1)+6/5-9j^2/5\), \(m\ge0\). A zero forces \(j\mid6\); the only solutions are \((j,m)=(2,1),(3,2)\). Their eigenfunctions are proportional to \(Xe^{-X^2}\) and \((6X^2-1)e^{-3X^2/2}\), respectively. Every other eigenvalue is at distance at least \(1/5\) from zero. The travel angle at this stage is \(9\pi/10\), giving resonant characteristic returns.

**Tuning the eigenvalues outside the region of travel.** For an arbitrary sufficiently large positive integer \(q\), put
\[
 A=A_q=\sqrt{(81q+1)/(25q)} .
\]
It is irrational since \(q(81q+1)\) lies strictly between \((9q)^2\) and \((9q+1)^2\). Choose two smooth compactly supported real bump functions on disjoint intervals contained in \((2,3)\). They can be chosen so that the two squared kernel functions above have independent integrals against these bumps: the ratio of their squares is analytic and nonconstant on that interval. Now use
\[
 \rho=A-X^2+t_1b_1(X)+t_2b_2(X).
\]
For each of orders 2 and 3 the oscillator has a simple isolated eigenvalue zero at \(A_0,t=0\). A bounded potential perturbation gives a locally analytic eigenvalue for that fixed order, for example by the resolvent series on a small contour enclosing only this eigenvalue. Its derivative in \(t_i\) is \(-j^2\int b_i\psi_j^2/\int\psi_j^2\). The ordinary two-variable inverse function theorem therefore chooses real \(t_i=O(|A-A_0|)=O(1/q)\) keeping both exact eigenvalues zero. For large \(q\), both bumps stay in the region \(\rho<0\), separated by a fixed distance from the turning points. The region \(\rho>0\) is unchanged from the new oscillator. Its travel angle is exactly
\[
 T=\int_{-\sqrt A}^{\sqrt A}\sqrt{A-X^2}\,dX=\pi A/2.
\]
Since \(T/\pi\) is quadratic irrational, \(|\sin(kT)|\ge c_q/k\) for all positive integers \(k\). This follows also by subtracting the squares of the rational approximant \(2m/k\) and \(A\).

**Other modes stay separated.** Before applying the two bumps, near-zero oscillator eigenvalues \(\omega=jh+6/5-Aj^2\), \(h=2m+1\), have
\[
 |\omega|\ \ge\ c/(qj^2).
\]
Indeed \(5jh+6\) is an integer, \((5Aj^2)^2=j^4(81q+1)/q\) is rational with denominator dividing \(q\), and equality of the two squares is impossible. Near zero the sum of the two positive factors in the difference of squares is \(O(j^2)\), uniformly in large \(q\).

If the perturbed order-\(j\) operator has a normalized eigenfunction \(\psi\) of \(|E|\le 1/10\), its mass on the bump supports has norm at most \(C e^{-c_1j}\), uniformly in large \(q,j\). Choose a fixed interval \(W\) containing the classically allowed interval and separated from the two supports. Outside \(W\), \(a^2-j^2\rho-E\ge c_2j^2\). Test the eigenvalue equation with \(e^{2f}\overline\psi\) using \(f\) a bounded Lipschitz truncation of \(\sqrt{c_2}\,j\,\operatorname{dist}(X,W)/2\), constant past the nearest support. Integration by parts gives
\[
 \int \left( |(e^f\psi)'|^2+
 (a^2-j^2\rho-E-|f'|^2)e^{2f}|\psi|^2\right)=0.
\]
The negative contribution on \(W\) is at most \(Cj^2\), with \(f=0\) there. On both supports \(f\ge c_1j\). This proves the claim. Returning this eigenfunction to the unperturbed new oscillator gives a residual at most \(Cj^2 e^{-c_1j}/q\). For all \(j\ge J_0\), with \(J_0\) independent of sufficiently large \(q\), this is smaller than \(c/(2qj^2)\). The spectral theorem thus excludes every eigenvalue in that smaller zero window. At the finitely many \(j<J_0\), continuity from the original spectrum and the gap \(1/5\) leave just the two selected simple resonances.

For a fixed such \(q\) the bound can be strengthened from a polynomial loss to an order-independent positive gap. For the unperturbed new oscillator,
\[
 A^2j^2-h^2=2A(a^2-\omega)-(a^2-\omega)^2/j^2.
\]
The left side belongs to \((25q)^{-1}\mathbb Z\). The point \(2Aa^2\) is irrational and therefore has a positive distance from this fixed discrete lattice. It follows that \(|\omega|\) is uniformly bounded below for all sufficiently large \(j\) (with cutoff depending on \(q\)). The preceding exponentially small residual transfers this uniform gap to the tuned operator. The finitely many remaining orders have already been treated. The tuned potential still tends to \(+\infty\) in \(H_j\), ensuring discrete spectrum for each positive \(j\).

**The physical radial coordinate.** Up to the first perturbation support use the positive left-decaying solution of the order-one equation
\[
 \psi_1=e^{-X^2/2}\int_0^\infty t^{\nu-1}
       e^{-t^2/2+\sqrt2 Xt}\,dt,\qquad
 \nu=(1+a^2-A)/2 .
\]
Integration by parts in \(t\) verifies its equation. If \(m(X)\) is the mean of \(t\) with this positive weight then \(m'(X)=\sqrt2\,\mathrm{Var}(t)>0\) and \((\log r)'=a-X+\sqrt2m(X)\). For \(X\le0\) this is positive. At \(A=A_0\), on \(0\le X\le\sqrt{A_0}\) it is at least
\[
 a-\sqrt{A_0}+2\Gamma(3/5)/\Gamma(1/10)>0.
\]
One elementary bound avoids relying on decimal gamma values. For \(\nu=1/5\) the denominator of \(m(0)\) is at most \(5+e^{-1/2}<5.61\). For its numerator integrate \(t^{1/5}(1-t^2/2+t^4/8-t^6/48)\) on \([0,1]\), use the four lower right rectangles of width \(1/4\) for \(e^{-t^2/2}\) on \([1,2]\), and add \(e^{-25/8}/2\) on \([2,5/2]\). Their sum exceeds 1. Thus \(\sqrt2\,m(0)>\sqrt2/5.61>\sqrt{9/5}-\sqrt{6/5}\). Strictness persists for nearby \(A\) by dominated convergence in this integral. At larger \(X\), the tuned \(\rho\) is negative. The initial positive logarithmic slope obeys \(v'=-v^2+2av-\rho\); its first downward zero would have positive derivative there. Equivalently, while \(r,r'>0\), the position equation gives \(r''=2ar'-\rho r>0\). Hence the radius stays increasing, including on and beyond both perturbation supports, and \(w>0\).

On any finite truncation this is a genuine common radial operator and a concrete middle-section input for a two-mode construction. Keeping the whole-line spectral conditions when attaching finite-radius tails requires two additional exact transfer matches. The direct endpoint-resonance theorem of Hu is for the even angular space and one order-two kernel. Its nonlinear estimates and endpoint choice cannot be imported unchanged for these two modes. Even after a nonzero leading tilt has been produced, macroscopic displacement and the full tube at finite amplitude need separate estimates.
