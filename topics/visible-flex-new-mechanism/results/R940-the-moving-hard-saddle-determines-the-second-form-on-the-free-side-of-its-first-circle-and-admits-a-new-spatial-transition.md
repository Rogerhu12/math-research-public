# The moving saddle determines the second form on the free side of its first circle

Take the exact scale-one Enneper disk with the registered motion \(X_t(z)=U_{-t}P(e^{it}z)\), \(0\le t\le\pi/2\), and true boundary \(|z|=q>0\). An exact common metric fixes the exterior second form along the entire first material circle, provided the two surface pieces have the same oriented tangent planes there and their exterior Gaussian curvatures have one-sided traces determined by the common metric. This last trace condition holds, for example, for a smooth common exterior material metric up to the circle. It concerns the exact analytic hard disk. Individual nonanalytic continuations on a larger circle have their own actual second forms.

Choose the common unit tangent \(e\) to the circle and its exterior unit conormal \(A\). In the convention \(II=N\cdot D^2X\), write \(k_t=II(e,e),m_t=II(e,A),n_t=II(A,A)\). Equality of the oriented tangent planes on this circle gives a single unit normal there. Its derivative along the circle agrees from both sides, so \(k_t,m_t\) are the true cap entries even when full transverse second derivatives have not yet been matched. On this minimal cap the shape operator has eigenvalues \(\pm\mu\), \(\mu=2/(1+q^2)^2\), hence \(k_t^2+m_t^2=\mu^2\). At each material angle \(u\), \(k_t\) is a signed multiple of \(\cos(2u+2t)\) with amplitude \(\mu\), as follows from the real constant Hopf differential and the polar unit tangent. There is at least one phase with \(k_t=0\).

Write \(K_+(u)\) for the one-sided exterior curvature fixed by the common metric. At the zero phase, Gauss gives \(K_+(u)=-m_t^2=-\mu^2\). Since this holds at every material angle, the other phases satisfy \(k_t(n_t+k_t)=0\) along the entire first circle. For each fixed phase the nonzero set of \(k_t\) is dense in that circle, so continuity gives \(n_t=-k_t\) everywhere. In particular a constant-radius circular normal fan starting immediately on this circle cannot use a meridian principal curvature of magnitude \(1/.4999\). The required two eigenvalues there have magnitude \(\mu\), about .653 for the specified cut. Allowing both side and cap to have different material clocks does not change the statement when their identified material tangent and conormal at the circle are used.

There is a higher order consequence under higher one-sided regularity. Use geodesic coordinates \(ds^2+p(s,u)^2du^2\) issuing from that circle, with \(s\) increasing outward. The value and first radial derivative of \(p\) agree with the natural cap continuation because the boundary arclength and its geodesic curvature agree. No angular independence of \(p\) is required. The equations are
\[
 p_{ss}=-Kp,\qquad
 k_s=m_u/p+(p_s/p)(n-k),\qquad
 m_s=n_u/p-2(p_s/p)m .
\]
Suppose derivatives through order \(j-1\) of the second forms and \(K\) agree with their natural continuations on the circle in every phase. The metric equation and the two Codazzi equations first give agreement of the \(j\)-th radial derivatives of \(k,m\). After \(j\) radial differentiations of Gauss, the remaining difference is \(\delta(\partial_s^jK)=k_t\,\delta(\partial_s^j n)\). The zero phase for each material point gives zero on the left, and the same density and continuity argument gives zero in each phase on the right. This proves agreement to every order for which these derivatives and tangential traces exist. It gives local equality in a radially analytic class; in the \(C^2\) problem it supplies the boundary second form and leaves room for nonanalytic continuations. The [integrated characteristic faces](R940-four-integrated-cartesian-saddle-disks-have-true-C2-outer-rims-and-a-certified-sub-ppm-metric-on-the-entire-hard-disk.md) provide actual finite nonanalytic inputs of that kind.

## A physical collar with independent phase fields

The source uses the retained material disk \(p\le q_* = .865766+ .75(.0004)=.866066\) of the stored positive-amplitude, level-64 \(C^2\) Face at all five phases \(0,\pi/8,\pi/4,3\pi/8,\pi/2\), at height 2.15. The new band uses \(s\in[0,.48]\) in native outward meridian arclength. Let \(\gamma,N\) be the natural Enneper rim and its unit normal, \(C=\gamma-RN\) with \(R=.4999\), \(T=C_u/|C_u|\), \(B=T\times N\), and \(A\) the native outward unit meridian tangent. Define
\[
 \alpha=\frac{1}{R B\cdot A},\qquad
 \beta=-R\alpha\,\frac{B\cdot\gamma_u}{|\gamma_u|^2}.
\]
Evaluate the actual circular arc \(C(u')+R[\cos\theta\,N(u')+\sin\theta\,B(u')]\) at \(u'=u+s\beta(u)\), \(\theta=s\alpha(u)\). At the beginning its position is \(\gamma\) and its material radial derivative is exactly \(A\). Through the first .288 of true radial parameter a seventh-degree smooth cutoff blends the natural cap continuation into this spatial arc; it vanishes with three derivatives at zero. The blend therefore has the original natural cap's full second jet at the start. This changes the entire starting portion of the old fan.

Add the actual Face minus natural cap at a stopped meridian arclength \(s_*+d\tanh(s/d)\), with \(s_*=q_*+q_*^3/3\) and \(d=s(.866166)-s_*\). Its first two derivatives at the starting section are 1 and 0. Its argument stays within the previously stored Face. Both parts use their actual angular derivatives and both radial derivatives. Applying \(U_{-t}\) after evaluating the complete surface at shifted bearing \(u+t\) gives starting spatial fields. Independent Cartesian quintic radial splines and angular modes through four at each phase, including the initial phase, then change the shapes themselves. The spline values and their first two radial derivatives vanish at the retained circle. Diffusion of a stationary material label or a rigid placement of the old entire fan is not used as a substitute for the new second form.

The initial comparison tensor in this trial is always the true induced tensor of the simultaneously updated initial surface. The exterior end of this band remains a freely moving spatial circle for subsequent connection. The stationary lower body and the intermediate connection are outside this band. A whole-sphere reach claim requires the missing regions and all cross-region point pairs.


At each fitted phase the independent layout evaluates the complete spatial two-jet and both generalized principal curvatures. The finite ball check considers both signs against the entire sampled moving ribbon and its retained moving disk. It excludes the lower static pieces and the still undetermined central bridge.

| Phase | Independent seed metric error | Final metric error relative to the updated initial form | Maximum final absolute curvature | Largest final ball penetration \(1-d/r\) |
| --- | ---: | ---: | ---: | ---: |
| \(0\) | 0 | 0 | 3.454146 | .105374 |
| \(\pi/8\) | .690636 | .232973 | 3.294416 | .037653 |
| \(\pi/4\) | 1.161921 | .378996 | 3.665517 | .061055 |
| \(3\pi/8\) | 1.350221 | .450419 | 3.223189 | .045794 |
| \(\pi/2\) | 1.396708 | .457377 | 4.162828 | .070325 |

All five joint increments were accepted, at amplitudes \(1,1,1/4,1/2,1/2\). Each actual patch passed the incoming six-jet equality check (absolute tolerance \(10^{-8}\)) and the off-grid derivative check (relative tolerance \(5\,10^{-5}\)). The finite principal-curvature maximum across the five phases was initially 6.203667. The independent minimum coordinate area element of the updated fields is above 1.4326. The terminal common-metric error, curvature excess and sampled inward/outward ball penetrations remain large. The computation includes five actual phases and does not certify the intervening times.

Numerical source 100fa5651d2cfab36fe1f36ef26973d370bd4cd1. Run 47632713541, job 146028692116, stored three initial and three final layouts, all five physical six-jet fields and the actual spatial coefficients in artifact 15980032947, 22614011 bytes, SHA256 8558c4acdfefcee665c99be15916eaa8360dbadc3edc23d405af484651ec3027. Its input is the stored positive 0.006, level-64 Face from run 47620678498. No previous characteristic integration was repeated.
