# A family of physical changes on the complete positive chiral cap

The fixed parabolic port admits a convex family of forty explicitly priced support changes. Every physical cap in their simplex has the same prescribed rim and second form, regular curvature radius greater than .29602587089, centered radius below 1.41267529, and positive \(P=\mathrm{diag}(1,1,1/100)\) flow margin greater than .00004752759 at offset .286. A further 34 signed Fourier coefficients change the cap arbitrarily near its rim while preserving its two position traces after an explicit material correction. With the coefficient budget below, the whole cap has rolling radius greater than **.29440012458**, centered radius below **1.412675730**, and \(P\) margin greater than **.00004708855**. These statements concern the positive cap with its convex auxiliary continuation. A closed sphere containing the actual negative belt requires its own cross-region normal-tube verification.

## Forty physical support functions

Let \(h\) be the [explicit thermal support](R940-one-explicit-continuum-thermal-cap-matches-the-entire-chiral-parabolic-rim-and-has-a-directed-complete-rolling-radius.md). Write \(h_d=c\cdot n+r_d+\sqrt{n^TMn}\), where \(M\) is the rotated positive diagonal matrix specified by a candidate's three semiaxes and horizontal rotation. For \(d=h_d-h\), let \(S(d)\) be the integral from \(-w\) of the quintic smoothstep of \((d+w)/(2w)\), continued with slope zero and one at its ends. Use \(h^+=h+S(d)\). Write \(f=S'(d)\), \(b=S(d)-df\). Then \(0\le f\le1,\ S''\ge0,\ b\ge0\). The last assertion follows from \(b'=-dS''\) and \(b=0\) at both ends. The overshoot over \(\max(h,h_d)\) is at most \(S(0)=5w/32\). For \(Q=\nabla^2 h+h\sigma\) and \(X=hn+\nabla h\),
\[
 Q^+=(1-f)Q+fQ_d+b\sigma+S''\,dd\otimes dd,\qquad
 X^+=(1-f)X+fX_d+bn .
\]
The identities hold weakly across lower nonsmooth support directions. Each summand's auxiliary body contains its prescribed interior tangent ball. Equivalently \(Q-r\sigma\ge0\) in distributions on the whole normal sphere, so \(h-r\) is the support of a convex body and the original body is its parallel body at distance \(r\). On the upper normal disk \(X^+\) is a regular surface in the interior. The sharp opening is described in the thermal result in the material variable \(s=\sqrt{v-b(\phi)}\).

Run 48468781704/job 148887422906, source and exact parameters at commit 2e9e1b7bb610e0eb8d139f50d666a6204303fec0, enclosed every prescribed rim direction in 6,144 Arb boxes on member SHA256 0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1. For each candidate it tested \(h(N)-h_d(N)-w>0\) over every box. It bounded \(h_d\) on the whole normal sphere and \(n\cdot P(X_d-.286n)\) on all upper directions using 512 latitude intervals and the extremal horizontal semiaxes. Forty of the 55 candidates passed. Their minimum strict rim inactivity exceeds .00804612. For the original raised donor alone this margin exceeds .29249770. The parameters, accepted indices and individual bounds are in artifact 16363952920, 2,129 bytes, ZIP SHA256 3429bf1f19ecbb74aa1843c1b9c6de39a1d8471337f4a9211112ab20a7075588. Every convex combination of \(h\) and the forty accepted \(h^+\) inherits the stated global bounds and equals \(h\) on a neighborhood of the entire seam.

## Physical directions meeting the common boundary

Put \(y=v-b(\phi)\), \(W=.03\) exactly and
\[
 d_h=B_0(\phi)y^2(1-y/W)^5_+
       +B_1(\phi)y^2\sqrt{y/W}(1-y/W)^5_+
 \quad(0<y<W).
\]
Set \(d_h=0\) elsewhere, with its continuous first derivative. Each \(B_i\) has a constant and real sine/cosine coefficients of orders 1 through 8. The total sum of all 34 absolute coefficients is at most \(2^{-14}\). Use the same physical support \(h_\mathrm{mix}+d_h\) throughout the cap. The angular controls have \(\|B_i'\|_\infty\le8\|\mathrm{coeff}(B_i)\|_1\) and \(\|B_i''\|_\infty\le64\|\mathrm{coeff}(B_i)\|_1\).

For each radial profile \(F\), its complete curvature change per unit coefficient is bounded by
\[
 |F''|G^2+|F'|H+2|F'|\,8G/\cos v
   +|F|\bigl(1+64/\cos^2v+8|\tan v|/\cos v\bigr),
\]
where \(G=\|dy\|,\ H=\|\nabla^2y\|\). The position bound is \(|F|+|F'|G+8|F|/\cos v\). In the active strip \(G\le\sqrt{1+(2.148/\cos v)^2}\) and \(H\le3217/\cos^2v+|\tan v|+2.148|\tan v|/\cos v\), using the original directed rim bounds and \(-.562\le v\le-.044+.03\). Each expression stays bounded up to the rim. The extension to \(y<0\) has no gradient jump, so the weak second derivative acquires no singular measure there.

The \(B_0\) term changes the position by \(2B_0s^2\nabla y+O(s^4)\), and the \(B_1\) term begins at \(O(s^3)\). The base \(X_s(\phi,0)=\tfrac32 C(\phi)\nabla y\) follows from its actual support term \(C y^{3/2}\). Use the material correction at fixed \(\phi\)
\[
 s'=s-\frac{4B_0(\phi)}{3C(\phi)}
            s^2(1-s/\sqrt W)^5_+ .
\]
Evaluate the changed physical position at \(s'\). Its order-\(s^2\) change cancels exactly. Both maps have the same boundary position and \(s\) derivative for every \(\phi\), hence the \(\phi\phi\) and \(s\phi\) traces agree by differentiating the shared boundary values. The \(\phi\) derivatives of the depth correction are \(O(s^2)\), and its mixed first depth derivative is \(O(s)\). The true \(C\) has the already certified lower bound .277 and bounded first and second angular derivatives. Thus this is one \(C^2\) material chart, identical beyond the strip, with triangular derivative and positive determinant. The known change between arc parameter and \(\phi\) is regular around the entire port.

At commit 43ce092dd6f43183af9a4f62eaa8fdabe8880e14, run 48469631297/job 148890269343 read the previous directed thermal report, SHA256 aa67232cd8cc1131e9ecf42893ce7799a09186b95b363f0294733035e4fa924e. The 192-bit, 1,024-cell polynomial bounds in \(x=\sqrt{y/W}\) give, respectively for \(B_0,B_1\), tensor prices at most 26.63623 and 9.13619, position prices at most .00719327 and .00354009. The far cutoff, all covariant angular terms and all mixed derivatives are included. The complete \(\partial s'/\partial s\) exceeds .99999559347. The new cap bounds in the opening follow after multiplying by the single dyadic coefficient budget. Artifact 16364303304, 755 bytes, ZIP SHA256 2519654c694a4205d1b3951288b1526673862e6cf2c158e65a6b3f3f5bbef619.

## Independent spatial meshes and the actual attained support

For a centered spatial ray \(O+t\omega\), sampled physical contact points give an inner convex hull. Their true supporting planes give an outer polytope. The radial function of each polyhedron is the minimum of its facet support divided by the positive directional cosine. The same construction handles lower multiple maximizers by retaining genuine individual support points. This scheme uses the frozen continuum thermal equation on the positive cap and avoids choosing an inverse branch on a narrow high-curvature-radius region. The numerical planes/contact points in the following two runs use the physical quadrature; the reported bracket widths are numerical diagnostics.

Run 48468503438/job 148886528481 at b3588224a133829c83cf6fffd554651b163eaf15 saved independent 1,408/3,960-node spatial disks for the raw and original raised shapes. Terminal pools contain 19,791/19,896 supporting normals. Maximum sampled radial gaps were below \(7.05\,10^{-6}\) and \(2.74\,10^{-5}\), respectively. On the finer mesh the generalized first twelve boundary Dirichlet energy ratios were [.71380,1.40172] and [.79804,1.25402]. Boundary data are normalized sines and cosines of orders 1–6; the reference is the corresponding flat polygon discretization. Artifact 16365451647, 3,638,431 bytes, ZIP SHA256 9a85b7167f569fc94b19438ebd45bc5a557e152d9da2418647f4615fd217c99a.

Run 48469251888/job 148889005360 at 3af4eba8c427b7235479642b5d674b36d8601443 evaluated all forty actual donors and the base on both disks. On the true physical support simplex it used the boundary-energy shape derivative and eleven accepted changes, storing nonnegative dyadic weights with denominator \(2^{36}\). The five nonzero weights are given by the following (original candidate index, integer numerator) pairs: (37, 2891341822), (39, 14367168917), (40, 3675474429), (41, 29718426415), (42, 18067065138). Assign the unused weight to the base support. With 23,528 support normals, the independently repriced finer disk gives energy ratios [.83046,1.20547], full element metric eigenvalues [.21742,2.97306], numerical radial spread below .000324 and two first-harmonic diagonal energies 2.64936 and 3.73284. For the working optimization the worst sampled absolute log energy fell from .20464 (best individual donor) to .18760; the final finer mesh midpoint price is .18687. All continuous geometric bounds apply to the actual dyadic support mixture. The finite element spectral prices do not prove a continuum rate or a common metric. The 34 boundary fields were zero in this run. Artifact 16364877861, 1,479,384 bytes, ZIP SHA256 fda5514c02fbd45bdc8f4348a6630519720d22050cb718c19e9f5f54a6ceb170.
