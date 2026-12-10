# R57 Supplement 278 — Sparse tame moments and the actual ordinary p-curvature

Session: Astra-ShaPair-053b0974-20261205. Status: proved scope test; both original goals remain open.

This records the connection at the same original marked ordinary point, and tests the precise inference from sparse tame moment estimates to whole p-curvature. The examples do not replace the original curves or disprove a possible proof that uses their exact rank two and original global Selmer conditions. The four historical rational point witnesses are included explicitly; no new numerical scan or rerun is claimed.

Root and global review read the full proof. Raw UTF-8 SHA-256: 8268fd1a95e73c42cbc99a3dbe82272050febc4e5a48a16ed8dbbddd717ad835 (8572 bytes). The fixed algebraic maps and full reference-unit normalization are those already proved in R272–274.

---

# The tame moment inequalities and the ordinary curvature at the actual marked point

Suppose the two normalized integral target series in the fixed proper-curve construction have a double zero at the identity for a sufficiently large split \(p\). For the corresponding fixed weight-two differentials and all \(n>0\), \(p-1\mid n\), their undivided spatial derivatives then satisfy
\[
                   v_p(n!c_{d,n})\ \ge\ 2(1+v_p(n)).                   \tag{1}
\]
This follows from the actual reference-unit comparison at every such index. These are moments of the restriction to the units followed by its one specified tame character projection. They do not include the coefficients in the other \(p-2\) tame characters, or the nonunit strata at positive precision. The corresponding analytic assertion is divisibility by \(T^2\) in the one-dimensional completed ring of that particular projected measure, separately at each \(p\).

On the original ordinary elliptic deformation space one can compute the \(p\)-curvature directly. In the ordinary canonical Serre–Tate frame of Katz there is a horizontal unit root vector \(\eta\) and an integral canonical Hodge vector \(\omega\) with \(\nabla\omega=\eta\otimes d\log(1+U)\), \(\nabla\eta=0\), up to a nonzero unit change of the two frames. This is the same divided-power formula giving \(v=C_p^{-1}\log(1+U)\) on the fixed marked disk. Reduce the integral connection, put \(D=(1+U)\partial_U\), and observe that \(D^{[p]}=D\) in characteristic \(p\). In the normalized frame, \(\nabla_D^2\omega=0\) and hence
\[
                 \psi_p(D)\omega=
                 (\nabla_D^p-\nabla_{D^{[p]}})\omega=-\eta\ne0 .
\]
This already concerns the *same* universal elliptic Gauss–Manin connection at the original Gaussian CM point. The ordinary point is not a vanishing-\(p\)-curvature fiber. A conjectural criterion requiring zero \(p\)-curvature of a whole connection cannot be invoked solely on (1).

For an unconditional geometric test of the inference, take the previous actual reference parametrization \(G_0:X\to E_1\) and the rational Gaussian rotation \(\rho\) fixing \(i\) with \(v(\rho\tau)=\alpha v(\tau)\), where \(\alpha=(2+i)/(2-i)\). Take the common finite modular cover on which the three pullbacks of \(G_0\) by the identity, \(\rho\), and \(\rho^2\) are morphisms. Set
\[
            H=[N]\bigl([\alpha^{-2}]G_0\circ\rho^2
                  -2[\alpha^{-1}]G_0\circ\rho+G_0\bigr),
\]
where \(N\) clears the fixed denominators in \(\operatorname{End}(E_1)\otimes\mathbf Q=K\). The bracketed combination uses the additive elliptic group law, with the indicated complex embedding on differentials. The coefficient of \(v^n\,dv\) in \(H^*\omega_0\) is exactly
\[
                         h_n=N(\alpha^n-1)^2c_{0,n}.
\]
The factor \(\alpha^{-1}\) in one pullback cancels the derivative of the disk rotation. The number \(\alpha\) has infinite multiplicative order. The characteristic-zero high toric coefficients of the reference remain nonzero in this new map whenever they were nonzero before. Nevertheless for *all* sufficiently large split \(p\) and *all* \(n>0\) with \(p-1\mid n\), \(v_p(n!h_n)\ge2(1+v_p n)\): the reference derivatives at these indices are units, and \(\alpha^{p-1}\in1+p\mathbf Z_p\). Indeed the projected principal-unit germ has the extra exact factor
\[
                      \big((1+T)^{b_p}-1\big)^2,\qquad
        b_p=\log_p\langle\alpha\rangle/\log_p D_0(\gamma)\ne0 .
\]
Here this is the bounded angular interpolation of the raw moments, with the common reference period and study stabilizations. The analytic identity follows at all the indicated integral exponents and hence near the identity. Thus these full sparse estimates can coexist with a genuine ramified algebraic elliptic morphism and the nonzero \(p\)-curvature just computed. The finite transform introduces an extra old toric factor vanishing at 5 in the central component; the two original rows have nonzero central local linear tests there and at every old place. The example specifies the scope of (1), and makes no statement about the original two residual pairings.

A second test keeps the old local linear functionals nonzero, while deliberately changing the rational Mordell–Weil rank. The squarefree \(d_*=330881=409\cdot809\) has both factors \(1\bmod8\). David Renshaw's four explicit witnesses are recorded in ICARM, curve 5037, https://elliptic-rank.icarm.cloud/curve/5037 . The ordered witnesses are
\[
\begin{aligned}
P_1&=(-263169,\ 102887280),\\
P_2&=(-3681,\ 20073720),\\
P_3&=\left(-\frac{370765741640239758400}{1173417425342761},
  \frac{2218938482319979433200266368520}{40195626293670265094741}\right),\\
P_4&=\left(-\frac{86544400}{289},\ \frac{378359511420}{4913}\right).
\end{aligned}
\]
Substitution verifies all four on \(y^2=x(x-d_*)(x+d_*)\). In the given order their two-descent squareclasses \((x,x-d_*)\) are
\[
             (-1,-2),\quad(-409,-2),\quad(-1,-409),\quad(-409,-1).
\]
The independent rational two-torsion points \((0,0),(d_*,0)\) give \((-1,-409\cdot809),(409\cdot809,2)\). These six pairs are linearly independent modulo squares: the last two alone carry the 809 components in distinct coordinates; among the four remaining pairs, subtraction of the first two isolates 409 in the first coordinate, subtraction of the second and fourth isolates 2 in the second coordinate, and the third then gives the independent second-coordinate 409. Thus the rational rank is at least four, requiring no floating-point regulator.

The rank-four lower bound can be used directly in the ordinary rank-one CM control argument already used in R192. The rational twist has global sign \(+\), since \(d_*\equiv1\bmod8\) and its discriminant is prime to 32. The full ordinary compact dual at this single Katz anticyclotomic branch is torsion with its rational characteristic ideal given by Castella, §4.1, Th. 4.1.3 (Agboola–Howard, Th. 2.4.17). At augmentation its rational local conditions are the ground Bloch–Kato conditions, Castella, Remark 4.1.2. The four independent rational points contribute four independent vectors on the CM half over \(K\): complex conjugation fixes their rational span, and \([i]\) gives its independent minus copy. Restriction to the tower has zero rational kernel, by the nontrivial CM tame inertia at one of the split places. Equivalently use the same control injection as R192, with four rational points instead of the original two. Hence the characteristic order of this positive-weight-one Katz factor at the ground character is \(\ge4\).

The quadratic twist at 2 is locally trivial; the original full compact dyadic test of the reference therefore applies. At 409 and 809 the torus is split, and the primitive quadratic Gauss translate has a nonzero local linear functional. At other finite old places the spherical local factor is nonzero. The two infinite types in the positive weight-one test and their signs agree with the untwisted local choices since both twists have discriminant \(1\bmod8\) and every odd bad prime is split. The relative square interpolation against \(E_1\) now uses this order-\(\ge4\) Katz factor multiplied by the bounded integral cubic factor. Only integrality of the numerator cubic is needed: a further zero or positive valuation there strengthens the lower bound. The characteristic-zero functional is not identically zero: both primitive Hecke lines have bounded conductor and the compatible weight progression preserves their signs, so the established Greenberg theorem applies at sufficiently large positive weights. The two reference Katz series, the fixed old constants and the common Euler ratio have the same unit properties used in the original comparison for all sufficiently large \(p\). It follows that the *genuine spherical* moments of this marked modular parametrization have (1) at every sufficiently large split \(p\), with true nonzero local toric functionals throughout the old set. This is a rank-four example, not either original rank-two curve, and it does not address a possible argument using their exact rank-two global Mordell–Weil subspace or the original Selmer excess.

At the original marked \(x\), the primary \(p\)-curvature is therefore already determined independently. The more delicate actual test is still the common residue functional on two specified columns, or equivalently their canonical divided primitive \(p\)-th jet; for the original rows (1) only controls one tame component. None of the examples gives the value of that test at a single original study prime.
