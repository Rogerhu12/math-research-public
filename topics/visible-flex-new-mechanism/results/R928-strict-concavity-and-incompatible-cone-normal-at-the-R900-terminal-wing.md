# R928. The terminal interpolation wing of the R900 material forces the wrong normal on the actual oblique cone

## 1. Both complete boundary traces

Use the unchanged fourth wing of R900 §4. Write \(L=.65,\ \rho_o=.503,\ R_c=.895,\ q=\Gamma_o/(2\pi)\). The arclength \(s\in[0,L]\) increases from the final edge of the actual outgoing cone to the beginning of the stationary centered return. The assigned metric is \(ds^2+D^2d\phi^2\). At zero its prescribed radius, slope and acceleration are \((q\rho_o,q,0)\). At \(L\) they are \((R_c,0,0)\). The full stationary trace has horizontal center zero and vertical axial unit transverse derivative. These are physical Cauchy data at every labeled angle. At the opposite end R897 gives the exact full curve and its transverse derivative. The two real caps cannot be moved independently in the specified problem.

On the outgoing cone put \(a_o=.788,\ b_o=.21,\ m=1/50,\ d_o=a_o-b_o\cos\theta\). With \(k\) vertical and \(n_h=(\cos\theta,\sin\theta,0)\), the positive chart normal used in R897 is
\[
 n={-m n_h+d_ok\over\sqrt{d_o^2+m^2}} .
\]
The physical exterior uses \(-n\); below only its absolute vertical component is needed. The normal is independent of the meridian label. The amplitude adding a horizontal translation has zero differential. The other plateau change adds \(V=g n_h+g't_h\), whose derivative \((g+g'')t_h\) lies in the same tangent plane, and the determinant stays positive throughout the four-parameter domain of R897 §3. Consequently the exact normal above holds at all allowed amplitudes. For each complete circle \(\rho_o=.503\), R897 proves that the inverse angular label \(\theta(\phi)\) sweeps the full period with positive degree one. The two strictly different numbers \(d_o(0)=.578\) and \(d_o(\pi)=.998\) thus occur on that one material circle. Since \(m>0\), the absolute vertical normal component \(d_o/\sqrt{d_o^2+m^2}\) differs at these two physical points.

## 2. A rational sign calculation on the entire wing

Set \(x=s/L,\ y=\log(D/(q\rho_o)),\
 a=L/\rho_o,\ d=\log(R_c/(q\rho_o)),\
 b=a-a^2/4,\ c=5d-2a+a^2/4\).
The boundary conditions for the assigned quintic \(y\) at zero are \(0,a,-a^2\), and at one they are \(d,0,0\). Hence its derivative \(p=y_x\) has degree-four Bernstein controls \((a,b,c,0,0)\). The middle value follows also by integrating the five controls: their sum is \(5d\).

In R897 §2, \(.00116<2\pi-\Gamma_o<.0076\), hence \(.9987<q<1\). The following rational bounds will suffice:
\[
 1.292<a<1.293,\quad .573<d<.582,\quad
 .874<b<.877,\quad .69<c<.75 .
\]
For the lower bound on \(d\), \(e^{.573}<.895/.503\) follows by summing its first seven nonnegative powers through degree six and bounding the remaining tail by \((.573)^7/[7!(1-.573/8)]\). The first five powers through degree four already give \(e^{.582}>.895/(.503\cdot .9987)\). For \(b\), \(a-a^2/4\) increases on the displayed range, so its two endpoint values suffice.

The sign of \(D_{ss}\) is that of \(p_x+p^2\). With \(t=x/(1-x)\) and \(P=a+4bt+6ct^2\), one has \(p=P/(1+t)^4\). Multiplying \(p_x+p^2\) by the positive \((1+t)^8\) gives
\[
 P^2+\{-a^2+12(c-b)t-12ct^2\}(1+t)^5.
\]
The constant coefficient is zero. Upper bounds for the coefficients of powers one through four, omitting only nonpositive terms, are respectively
\[
\begin{split}
&8(1.293)(.877)-5(1.292)^2+12(.75-.874)<0,\\
&16(.877)^2+12(1.293)(.75)-10(1.292)^2+60(.75-.874)-12(.69)<0,\\
&48(.877)(.75)-10(1.292)^2-60(.69)<0,\\
&36(.75)^2-120(.69)<0.
\end{split}
\]
All higher coefficients of this degree-seven polynomial are strictly negative because \(c>0,\ c-b<0\) and \(P^2\) has degree four. Thus \(D_{ss}<0\) on the entire open wing. The prescribed radius is positive, \(D_s\) decreases strictly from \(q<1\) to zero, and \(K=-D_{ss}/D>0\). In particular the rotational reference has a nonvanishing circumferential normal curvature here. At the stationary end the leading \(t^7\) term has coefficient \(-12c\ne0\), so \(K\) has a simple one-sided zero there.

## 3. Consequence for the specified full matching problem

Integrate the reference surface of revolution from the stationary circle with its exact registered position and axial derivative, using \(Z_s=+\sqrt{1-D_s^2}\). Its outward or inward normal at a given \(s\) has vertical component of absolute value \(|D_s|\), independent of \(\phi\). The weak \(C^2\) positive-curvature Cauchy uniqueness theorem of R883 §3 applies when entering the wing backwards from the stationary circle. The simple zero just verified suffices for that theorem directly. The full finite-layer formulation and the labeled position reconstruction are also given in R927 §1. Continue over the compact wing since \(\sqrt{1-D_s^2}\ge\sqrt{1-q^2}>0\). If there were an exact \(C^2\) isometry matching the specified boundary data, its whole terminal cone-rim normal would therefore have constant absolute vertical component \(q\). Section 1 gives two different absolute values on this very same material circle. This contradiction already occurs on the fourth wing.

The contradiction applies to all eight R900 plateau amplitudes and arbitrary spatial corrections to the interiors of the interpolation wings that preserve the displayed target and both complete physical ports. R900's two actual developed annuli, full spatial seed, and physical separation estimates remain valid. The proof does not quantify a strictly positive lower bound at the \(10^{-6}\) Gram tolerance. The 138-binding connector is a held input. Its 122-binding parent completed as a separate numerical experiment and its observations and costs retain that identity.
