# R468. The narrow supporting plane of the gripped disk excludes a positive polar cap from its visible ball

Take the actual gripped disk in [R464](R464-a-longer-gripped-negative-shoulder-with-oblique-displacement-above-03434.md). One can choose its grip and entrance connector and adjoin an arbitrarily thin, genuine, fourfold symmetric radial transition ending at strictly positive Gaussian curvature. On the new rim let $X$ be the positive narrow-axis point and let $Y$ be the positive wide-axis rim point rotated onto the narrow axis through $\pi/4$.

**Any strictly positive-curvature rotational-metric regular polar disk matching this full terminal rim and its frame lies on the inward side of the tangent plane at $X$.** In particular its distance from $Y$ exceeds $.346$. The complete lower disk, including the thin transition, stays at distance $>.343$ from $Y$. Consequently, if this particular lower end is matched to such an upper disk, their entire joined image has Hausdorff distance $>.343$ from its rotation by $\pi/4$, irrespective of the upper cap's height or diameter. The upper Cauchy matching, a closed embedding, the diameter and reach of that embedding, and its marked isometric family still require proof.

## The terminal Gauss curve

Use the exact R464 symbols $U,V,N,Q,P,c,q_r,\alpha,\beta,\chi$, with $d\chi=c\,d\tau$ and $0\le\chi\le T=.141232064418$. The input boxes of its signed mesh give
$$
 \max_{\theta}\max\left(\left|\frac{P+\kappa_0}{Q}\right|,
                  \left|\frac{P-\kappa_0}{Q}\right|\right)
 \le \frac{795179843616}{2^{40}}<.72322.
$$
The [small verifier](../notes/2026-12-06-e68bc6c3-amplitude-positive-cap-support.mjs) reconstructs the R464 intake, checks its full published digest, reads the four signed integer bounds on every physical interval, and checks the scalar inequalities below by rational arithmetic. The [receipt](../notes/2026-12-06-e68bc6c3-amplitude-positive-cap-support-receipt.json) gives the maximum and the resulting constants. It uses the existing whole-strip R464 certificate.

Put $A=\tan\alpha$, $B=\tan\beta$. Along the respective characteristic through a point, the R450 integral equations, divided by their positive $\chi$ clock derivatives, give
$$
 \frac{dA}{d\chi}=g B(1-A^2),\qquad
 \frac{dB}{d\chi}=g A(1-B^2),\qquad g=\frac{xy}{1+x^2}\ge0 .
$$
The initial tangent bounds are less than $4.35$ because $c_0=.14/\sqrt{12/17}>.1664$. A scalar supersolution for both moduli is given by $b'=g b(b^2-1)$, $b(0)=4.35$. Indeed, at a positive first contact of either modulus with $b>1$, the other modulus is at most $b$ and its outward derivative is at most $g b(b^2-1)$. One can first use a strictly larger initial value and strictly larger right-hand side and then take the limit. With $x'=y$,
$$
 b(\chi)^{-2}
 =1-(1-4.35^{-2})\,\frac{1+x(\chi)^2}{1+x(0)^2}.
$$
Here $x(0)^2=5/12$, $y(0)=119/600$. The endpoint upper bound $x(T)\le .645498(1-T^2/2+T^4/24)+(119/600)T$ puts the ratio below $1.020$, so $b<5.52$ on the entire strip. Since $c\le c_0<.167$, the R450 curvature formulas yield
$$
 |P/Q|=\tfrac12c|A+B|<.923,\qquad
 Q U_z-P V_z>Q(.789-.923\cdot.237)>.57Q.
$$

The horizontal Gauss azimuth derivative equals $(QU_z-PV_z)/|N_h|^2$, since $N_\theta=-P U-Q V$. Also $|N_h|\ge U_z>0$. On the terminal horizontal strictly convex parallel, with outward planar unit normal $m$, one has $N_h\cdot m=-U_z/|V_h|<0$. Thus $N_h/|N_h|$ is homotopic to $-m$ and has winding number one. Its strictly positive azimuth derivative makes the boundary Gauss curve simple, a graph of its vertical component over horizontal azimuth.

## The physical supporting plane

At the positive narrow mirror point write $U_X=(\cos\gamma,0,\sin\gamma)$, $N_X=(-\sin\gamma,0,\cos\gamma)$. R464 gives $\sin\gamma>.87963$, $\sin\gamma<.88262$, $.4700<\cos\gamma<.476$. Its whole shoulder bounds give
$$
 U\cdot U_X>.789\cdot.879-.615\cdot.476>.400,\qquad
 N\cdot U_X>.422\cdot.879-.907\cdot.476>-.061 .
$$
Since $Q>.179$ and $0<u<1$, $(V\times V_\theta)\cdot U_X=(uN+QU)\cdot U_X>0$. Rotating the projection normal from vertical towards $U_X$ preserves this strict turning inequality: at intermediate tilts the vertical component increases and the absolute horizontal component decreases in the displayed lower bounds. Thus the terminal curve projected onto $U_X^\perp$ has nonvanishing tangent and positive turning of degree one. It is strictly convex. Reflection makes the two narrow-axis points stationary for the functional $F\cdot N_X$ on this projection. They have opposite horizontal coordinates and the same height, so its unique minimum is at $X$. Hence
$$
 (F-X)\cdot N_X\ge0\qquad\text{on the entire boundary.}
$$
Write $d_0=R_Y-R_X$ and $a_0=z_X-z_Y$. The independently integrated R464 heights and axial oblique supports give $a_0>.18538$ and $d_0+.4a_0>.36994$. The distance of the witness $Y$ from the supporting plane, on its exterior side, therefore satisfies
$$
 -(Y-X)\cdot N_X
 =\sin\gamma(d_0+.4a_0)+(\cos\gamma-.4\sin\gamma)a_0
 >.36994\cdot.87963+(.4700-.4\cdot.88262)\cdot.18538>.347.
$$

## A short smooth transition through zero curvature

The input has an actual analytic angular strip. For the zero-perturbation donor one uses the fixed positive analytic outer buffer of [R435, Section 4](R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md) as in R460. This places the incoming unit circle in the interior of the positive elliptic annulus after inserting the grip. The resulting traces are angularly analytic. Across the finite negative shoulder the R450 two-family integral system preserves this property on some strip at every fixed compact cut: complexify the common angular shift of the two real characteristic labels. On each of a finite subdivision into sufficiently small characteristic rectangles the same integral iteration is a contraction on a complex neighborhood of its compact real field. Analytic shifted incoming data produce analytic shifted outgoing data. Shrink the common shift strip a positive amount at each of the finitely many steps if needed. The nonzero physical Jacobian gives local analytic inverse coordinates on the terminal cut, and compactness gives one positive angular strip there. Fix the gripped disk before shortening the new outer transition.

Here is a spatial analytic estimate for a curvature control which is merely smooth in real time. Put $t=\tau-\tau_{\rm start}$, $k=w^2K$, $u_t=-k$, $w_t=u w$. The radial Codazzi equations for $V=(Q,P)$ are
$$
 Q_t=P_\theta+u(P^2+k)/Q,\qquad
 P_t=(2P/Q)P_\theta-[(P^2+k)/Q^2]Q_\theta-uP.
$$
Let $\|f\|_\rho=\sum_j |\widehat f_j| e^{\rho |j|}$ at material angle $\theta$, using the sum of component norms for pairs. This is a Banach algebra for scalars. At the analytic incoming $V_0$, $Q_0$ is strictly positive on the real circle. Take $\rho_0>0$ sufficiently small that $V_0,\partial_\theta V_0,1/Q_0$ have finite $\rho_0$ norm. Solve for the finite Fourier correction $\eta_N$ starting at zero by applying the projection $|j|\le N$ to the right-hand side evaluated at $V_0+\eta_N$; the base $V_0$ is retained in full. On a ball $\|\eta_N\|_{\rho}\le\varepsilon<1/(2\|1/Q_0\|_{\rho_0})$, the Neumann series bounds $1/Q$ uniformly. For a prescribed common bound on $|k|,|u|$, the displayed equations and the algebra product give
$$
 \|{\rm RHS}\|_{\rho}
 \le C_0+C_1\sum_{\text{components}}\||D|\eta_N\|_{\rho},
 \qquad (|D|f)^{\wedge}_j=|j|\widehat f_j .
$$
Here the sum on the right is taken once over the two component functions. The constants are independent of $N$ and of the time derivatives of $k$. Set $\rho(t)=\rho_0-Lt$, $L>C_1$. The upper time derivative of $\|\eta_N\|_{\rho(t)}$ has, in addition to its equation term, the term $-L\sum\||D|\eta_N\|_{\rho(t)}$. Hence this norm is at most $C_0t$ while $\rho(t)\ge\rho_0/2$ and $C_0t<\varepsilon$, uniformly in $N$. The finite ordinary differential systems exist on this interval. At any strictly smaller strip, exponential tails and equicontinuity in time give a uniformly convergent subsequence, with angular derivatives converging after one more strip decrease. The projected integral equations pass to the actual nonlinear system. Uniqueness on a smaller strip follows by the same decreasing-radius estimate for the difference: the first derivatives of a fixed solution are bounded on the smaller strip, leaving a bounded multiple of the difference norm in addition to its absorbable $|D|$ term. Gronwall with zero initial value gives equality. The estimate applies to the first short connector of R464 as well.

Choose a smooth bounded radial $k$ which initially follows the old negative coefficient and interpolates to a fixed small positive value. It can agree with the old germ on the first fraction of a layer of width $\epsilon$ and be constant near the far end. All its derivatives may depend on $\epsilon$. The estimate just proved gives the same existence time for these controls and $O(\epsilon)$ change in $Q,P$ on a fixed smaller strip. The radial orthonormal frame and position equations have bounded coefficients, so the entire rim, frame and angular traces converge to the old ones. Gauss follows from $S_2=(P^2+k)/Q$; the Codazzi solution with the old frame develops into the actual immersion, retaining symmetry and period by compatibility. The nondegenerate frame and its strictly convex nested horizontal parallels retain embeddedness of the short extension. This proves existence through the zero of $K$ on the genuinely fixed lower disk.

The strict inequalities $0<u<1$, $Q>0$, positive Gauss azimuth derivative, winding one and positive projected turning persist on the exit. Recompute $X,N_X,U_X,Y$ on the terminal circle with $K>0$. Symmetry and strict convexity give the exact supporting plane there, and the distance of $Y$ to it exceeds $.346$. The base lower disk and its selected rotated witness change by arbitrarily little in Hausdorff and Euclidean distance, respectively. Every added short-layer point is uniformly close to the original circle. The R464 lower witness therefore remains at distance $>.343$ from the extended lower disk.

## Why the upper cap stays in that half-space

Let $G$ be the Gauss map of a matching $C^2$ disk with $K>0$ and regular polar metric $ds^2+w(s)^2d\theta^2$, now taking $s$ from its north pole to the shared rim. Choose the common normal. At the rim $Q>0$, so its second form is positive definite throughout the connected disk. The Gauss map is a local diffeomorphism including the one-sided boundary charts. Its unsigned area counting all sheets is
$$
 \int K\,dA=-2\pi\int_0^{s_b} w''(s)\,ds
            =2\pi[1-w'(s_b)]<4\pi.
$$
Here $w'(0)=1$ at the regular pole and $w'(s_b)=-u_{\rm lower}>-1$ at the matched boundary.

The simple boundary Gauss graph divides the sphere into the two connected regions above and below it. The number of preimages of any point in either open region is constant there by compactness and local invertibility. When crossing the graph one boundary inverse sheet is added or lost: the rim is mapped injectively, and all interior inverse sheets persist on both sides. If both complementary regions had at least one sheet, integrating the sphere area over those sheets would give at least $4\pi$, contradicting the strict limit above. Thus one region has no sheet. In particular a point of the boundary Gauss curve cannot have an interior inverse image: its open image neighborhood would cover points in that empty region.

Apply this conclusion to $N_X$. An interior critical point of $(F-X)\cdot N_X$ would have normal $N_X$ or $-N_X$. The first is excluded. At the latter its intrinsic Hessian is the negative definite second form, so it is a strict local maximum. Its minimum on the compact upper disk is therefore on the physical rim, where the preceding section computed its value zero. The entire cap lies on the inward side, making the selected witness point at distance $>.346$ from every upper point. Combining it with the genuine lower disk gives the stated whole-image conditional displacement.
