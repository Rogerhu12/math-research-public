# A local physical metric control with an exact derivative of the waist Robin trace

Take the fixed two-turn meridian in [the verified direction result](R938-validated-Pruefer-comparison-for-the-two-turn-cap-and-its-quadratic-jet.md), or any inward unit-speed rotational annulus with a conical subarc \(I\), \(p>0\), \(p'=h\) constant, \(\sigma=\sqrt{1-h^2}>0\). At and beyond the inner end of that subarc the examples have a short shoulder with \(n_0\ge0\) followed by the true unit spherical disk \(r\le d\). Additional zero-curvature conical length is allowed. Use the genuine material \(t\) and the same disk coordinates throughout.

**Physical control.** Let \(f\in C_c^\infty(I)\), let \(p_\lambda=p+\lambda f\), and take the positive vertical speed \(z_\lambda'=\sqrt{1-p_\lambda'^2}\) with the old waist height. For all sufficiently small \(\lambda\) this gives another true surface of revolution with metric \(dt^2+p_\lambda^2du^2\). The width, seam radius, both seam slopes, disk angle, cap arclength, and prescribed circular middle belt are exactly preserved. The inner original geometry beyond the support is vertically translated by the accumulated change in height. The polar disk completes it smoothly in the same material coordinates. The reflected lower cap gives a closed initial surface. These references converge to the starting reference in \(C^2\); strict initial reach and normalized diameter margins persist by the normal-tube argument in [the finite trace lemma](R938-finite-angular-monodromy-removes-the-constant-polar-seam-condition.md). This is a change of the common *initial* metric. Once the control is chosen, it is fixed during any subsequent deformation calculation.

Write \(A,F\) for the homogeneous frequency \(k\) solution from the waist, \(A(0)=1,F(0)=0\). Its equations and seam Robin trace are
\[
 A'=UF,\quad F'=VA,\qquad U=\sigma/p^2,\quad
 V=-k^2p p''/\sigma^3,\qquad R_k=F_d+kA_d .
\]
Define \(Z_A,Z_F\) by integrating the same homogeneous equations backwards with \(Z_A(d)=1,\ Z_F(d)=-k\); the subscript \(d\) indicates the true spherical seam, not an artificial equal-radius boundary of a changed metric. The \(\lambda\) derivative at zero exists by elementary parameter dependence of a linear ODE. The Wronskian of \(Z\) with \(\dot A,\dot F\) gives
\[
 \dot R_k=\int_I \left\{Z_A A\,\dot V-Z_FF\,\dot U\right\}\,dt .
\]
Both initial variations vanish and the material integration endpoints are fixed.

**Cone formula.** On \(I\), \(F\) and \(Z_F\) are constants and
\[
 \left.\frac{dR_k}{d\lambda}\right|_0
  =-\frac{2(k^2-1)F_I Z_{F,I}}{\sigma}
       \int_I \frac{f(t)}{p(t)^3}\,dt .                         \tag{1}
\]
Indeed \(\dot V=-k^2p f''/\sigma^3\) and
\(\dot U=-hf'/(\sigma p^2)-2\sigma f/p^3\). Since \(A'=\sigma F_I/p^2,\ Z_A'=\sigma Z_{F,I}/p^2\),
\[
 (p A Z_A)''=2\sigma^2 F_I Z_{F,I}/p^3 .
\]
This follows by twice differentiating the product and using \(p'=h,\ p''=0\); it also covers \(h=0\). Twice integrating the \(f''\) term by parts and once integrating the \(f'\) term gives the coefficient \((-2k^2+2h^2+2\sigma^2)F_I Z_{F,I}/(\sigma p^3)\), which proves (1).

At a regular waist mode \(R_k=0\), \(A_d\ne0\) by uniqueness for the two-dimensional initial-value problem and \(Z=(A,F)/A_d\). For \(k\ge2\), every nonnegative nonzero \(f\) then gives
\[
 A_d\dot R_k=-\frac{2(k^2-1)F_I^2}{\sigma}
                     \int_I f(t)p(t)^{-3}\,dt<0.                 \tag{2}
\]
Here \(F_I\ne0\) follows from the actual inner shoulder. Starting at its sphere end with \(Z_A=1,\ -Z_F=k>0\), run backwards in \(t\). The vector \((Z_A,-Z_F)\) satisfies a linear system with off-diagonal coefficients \(U>0,\ V=k^2pn_0/\sigma^2\ge0\). Both components remain positive up to the cone, where \(Z_F\) is constant. This also permits any number of intermediate nonnegative-curvature or conical portions. For the actual verified \(k=2\) initial material the coefficient in (2) is \(-6F_I^2/\sigma\).

**Consequences for joint metric design.** On every regular first root in this class a single fixed positive cone bump provides a transverse physical material coordinate. If any further finitely many \(C^2\)-small rotational controls away from the pole depend \(C^1\) on their parameters, preserve the true circular disk interface and remain genuine unit-speed profiles, the implicit function theorem determines a unique small amplitude of this bump which keeps \(R_k=0\). Nearby strict nonresonance and tube margins are preserved. In particular a moment-zero cone profile \(\int f/p^3=0\) alters no homogeneous transfer \(R_j\) to first order, for *any* \(j\), by (1). Separate bumps in one exact cone therefore cannot create independent first-derivative rows for distinct homogeneous Robin traces. An independent response of the cubic or fifth nonlinear trace still has to be evaluated or proved. No finite flex is asserted.
