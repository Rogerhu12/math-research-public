# R1503 — analytic waist-curvature switching with a globally regular closed bending mode

This constructs genuinely different closed initial surfaces and exact equal-metric endpoint pairs. It is not an all-time common-metric movie. The previous finite fourth-order jets, strict tubes and numerical controls are not transferred to these new surfaces.

## A regular single formula through the waist and both poles

Let x in[-1,1], z=1-x², r=sqrt(z)U(x), B=z^(3/2)L(x), with U,L positive even real analytic functions through the endpoints. Let f be odd analytic with f'>0 and h=f''/f'. Assume
B''+3(r''/r)B=hD, where D=B'+3(r'/r)B.
The exact R1499 mothers supply such regular k=2 modes. Define the everywhere analytic functions
d=-6xL+z(L'+3LU'/U), c=-x+(z/2)(L'/L-U'/U).
Thus D=sqrt(z)d and c=z(B'/B-r'/r)/2 in the open cylinder.

Choose any integer m>=2, gamma>0 and even analytic real p(x). Set
G=z^m+gamma*d², alpha=z^m/G,
psi'=z^(m-1)c/G+z*d*p, psi(0)=0,
Gamma=12[-gamma*z^(m-1)*L*d*c²/G²+(2alpha-1)z*L*c*p+z³*L*d*p²].
Here Gamma is a log-slope derivative, not Gaussian curvature. The denominator is positive on the ENTIRE closed interval: z>0 inside, while d(±1)=∓6L(±1) !=0 at the poles. No division by D occurs. All displayed functions extend analytically; psi' and Gamma are odd.

Put
r1=r exp(psi), B1=B exp(-3psi),
f1'=H1 exp(integral_0^x(h+Gamma)), f1(0)=0, H1>0.
Their polar factors remain positive and even analytic; f1 is odd and strictly increasing.

To verify the new mode equation, write w=r'/r, b=(B'/B-w)/2 and xi=sqrt(z)p temporarily inside the cylinder. Then psi'=alpha*b+D*xi. Product differentiation gives
B1''+3(r1''/r1)B1
 =exp(-3psi)[hD+6(wB-B')psi'+12B(psi')²],
B1'+3(r1'/r1)B1=exp(-3psi)D.
Since wB-B'=-2Bb, the additional quotient is
12B[alpha(alpha-1)b²/D+(2alpha-1)b*xi+D*xi²]=Gamma.
Replacing D,b,xi by their regular displayed expressions proves the identity across every zero of D by analytic continuation, or by multiplying out before cancellation. Thus the exact same-mode equation holds globally on the new mother.

## The waist changes its actual curvature sign

Let a=r''(0)/r(0). Evenness and the base equation give B''(0)/B(0)=-3a, D(0)=D'(0)=b(0)=0 and b'(0)=-2a. Since alpha(0)=1, psi''(0)=-2a. Consequently
r1''(0)/r1(0)=-r''(0)/r(0).
At a nonflat waist the Gaussian-curvature sign of the generating surface reverses. The waist values r(0),B(0) themselves are unchanged. This is a genuine change of the physical meridian, beyond the near-identity compact moment family of R1497.

## An independent analytic modification of the bending amplitude

One may also take an odd analytic v0, define
v=v0/[1+(BDv0)²], chi'=D²v, chi(0)=0,
and replace B1 by Bnew=exp(chi-3psi)B, leaving rnew=r1. Set
hnew=[h+Gamma+B(2D'v+Dv')+2B'Dv+BD³v²-6BD*psi'*v]/(1+BDv),
then prescribe fnew'=H1 exp(integral_0^x hnew), fnew(0)=0.
For t=BDv0, BDv=t/(1+t²)>=-1/2, so the denominator is at least1/2. Terms such as BD'=-xzLd+z²Ld' extend analytically through the poles; D²=zd² and BD=z²Ld are analytic as well. The same parity and positive polar factors hold.

The product rule adds Bchi''+2B'chi'+B(chi')²-6Bpsi'chi' to the preceding numerator. Factoring D yields exactly the displayed hnew and the denominator1+BDv. This verifies the new mode equation without dividing at a zero of D. Since chi'=O(x^7) at a nonflat even waist, the curvature-sign change is preserved.

## Actual global maps and equal endpoint metrics

Use the new functions in
X=(r cos q,r sin q,f),
Y=(-2B cos³q,2B sin³q,Z cos2q),
Z=(rB'+3r'B)/(2f').
Here and below r,B,f mean the NEW functions. The original U,L factors are not substituted back.

The mother X is a regular embedded sphere: f'>0, r>0 in the interior and each pole has a positive Cartesian radial tangent factor. At a pole use u=sqrt(z)cos q,v=sqrt(z)sin q. Then X_h=Unew(x)(u,v), Y_h=(-2Lnew(x)u³,2Lnew(x)v³), and Z=zEnew(x), so Y_z=Enew(x)(u²-v²). These are analytic Cartesian maps at both poles.

The mode equation gives Z'=2r'B'/f'. Direct differentiation of X,Y now makes all three mixed Gram entries vanish:
sym(dX^T dY)=0.
For any fixed invertible M, fixed skew matrix V and amplitude A, let
Dfield=A M^(-T)Y+VMX, F_s=MX+sDfield.
Its first form is I(MX)+s² I(Dfield), hence positive for every real s. The ENTIRE affine family is immersed. F+ and F- have one exact common material metric. Small amplitude in the unskewed case gives embedded endpoints by openness; neither a macroscopic amplitude nor a full tube follows from this argument. The affine connection generally has varying intermediate metrics.

## Positive mode, signed volume and correct image scope

The whole [regular-mode and two-function source package](../scripts/r1503/positive-mode-and-two-function-complete-source-and-prior-returns.json) contains the162-bit Jost kernel. All four original runs in48343835230 ended: orders52/64 with8/24 subcells on each of337 Taylor cells for each R1499 mother. Their complete directed integers are in the [analytic-switch package](../scripts/r1503/analytic-waist-switch-and-four-complete-jost-returns.json). Root reviewed the whole kernel and checked all integer signs and scales. The fine normalized regular mode lies in(.99999998,1.88830) for the degree-eight mother and(.99999996,1.65057) for degree twelve. Thus L>0 throughout both exact root boxes. The fine B/r upper bounds are respectively.500162841 and.500162860. The two coarser runs also pass and remain recorded.

Every new positive profile therefore has integral rBf' dx>0. For positive diagonal M=diag(mx,my,mz), V=0, the odd part of signed enclosed volume is
[V(F+)-V(F-)]/2
 =-(3pi/2)A det(M)(mx^(-2)-my^(-2)) integral rBf' dx.
The linear term follows by integrating the normal variation; the cubic Y term integrates to zero since its angular factor is proportional to cos(2q)sin²(2q). This is nonzero for A!=0,mx!=my. If 2|A|B/r<min(mx²,my²), the vertical axis meets only the poles. Whenever the endpoints are embedded, their common north pole has exterior normal pointing upwards, so these signed volumes use the same exterior orientation. Unequal absolute volumes then exclude full O(3) image congruence. Embeddedness and the inequality remain separate conditions for any selected large-amplitude word.

## Exact one-dimensional diameter and material reductions

For the unskewed positive diagonal case, write c0=cos²q. For either sign,
d²|F±|²/dc0²
 =24A²B²[c0/mx²+(1-c0)/my²]+8A²Z²/mz² >=0.
Indeed the two horizontal cross terms sum to a linear function ±4ArB(1-2c0), and the vertical cross term is also linear. Thus the maximum position norm at each latitude occurs on a coordinate-axis meridian. Even/odd parity makes each endpoint centrally symmetric. Its diameter is exactly twice its maximum norm, not a substitute enclosing-ball diameter.

In particular, if F+ is chosen as the actual first endpoint and r=sqrt(z)Unew,B=z^(3/2)Lnew,Z=zEnew, then D0² equals4 times the maximum over x of the TWO expressions
z(mx Unew-2Az Lnew/mx)²+(mz f+Az Enew/mz)²,
z(my Unew+2Az Lnew/my)²+(mz f-Az Enew/mz)².
The minus endpoint uses the reversed signs. These formulas include both poles and remove angular sampling from the diameter problem. Reversing an actual movie is permitted, but its selected initial endpoint and D0 must then be changed consistently.

The squared identity displacement |F+-F-|² is also convex in c0. If the two endpoints have matching signs in all three Cartesian coordinates at every common material point, their full Euclidean material quotient EQUALS the maximum identity displacement. Proof: each point's eight coordinate-reflection orbit has centroid zero and diagonal cross covariance. Its best O(3) RMS discrepancy is sqrt(sum_i(|F+_i|-|F-_i|)²), which equals the identity discrepancy under the sign condition. This is a lower bound on the whole maximum for every rigid motion; the identity gives the converse. Sufficient sign conditions are the preceding horizontal inequality and |AZ|<mz²|f| for x!=0. The waist and poles follow by continuity. The full material maximum then also reduces to the two axial meridians. No such reduction is claimed for nonzero skew V.

## All original finite budgets

The [whole source and terminal receipts](../notes/2026-12-09-complete-two-function-and-switched-mother-budgets.json) retains every original job, artifact identity, source and independent final audit. The eight two-function budgets each completed658 trials plus80x40/160x80 audits after an initial parent-log302 failure BEFORE any shape step. The unchanged original budget was recovered with the redirect reader fixed. Their closest same-word audit had material ratio.1985366409 and C*D9.92184861, still below the material target.

The eight switched budgets each completed384 initial candidates,168 local trials and72x36/144x72 audits. None passed all endpoint requirements. One word attained sampled material.2045459533 but C*D21.722815 and a positive-K sign conflict. The least-C*D sign-compatible selected word had11.084164 and material.1214053. These are different physical words; their prices cannot be combined.

The earlier one-function parent search also retains all eight original320+90 budgets in the first package; its closest selected ratio was.197346465 with C*D9.963640, below target. No failed original is replaced by a later run. These first three complete packages total61829 bytes, all pure source/proof/scalars. Chosen coefficient arrays stay in the listed Actions artifacts.

## A further actual endpoint word and its complete failed movies

The [eight new pointwise endpoint budgets and genuine whole-position movie source](../notes/2026-12-09-eight-pointwise-endpoint-budgets-and-locked-movie-source.json) retain all eight jobs of48346373786, with all original terminal outcomes and artifacts. Level6/job148454472803 is one physical word, selected with35 controls on54x19 after16 accepted of22 steps. Its independent96x48 and192x96 audits, including genuine Cartesian poles, gave respectively material ratios.2040571347/.2040568660 and C*D9.94132877/9.94133905. The latter used the sampled initial diameter2.81826504065, mark.5750863316556, curvature3.52746775162 and support.577898186128. The endpoint Gram discrepancy was1.11e-15 and the sampled positive-K opposed-sign score was zero. These are sampled endpoint prices, not continuous tube or sign certificates. The other seven words, including all nonpassing ones, remain in the whole receipt.

The [five subsequent whole original budgets and interval diameter source](../scripts/r1503/five-complete-locked-movie-returns-and-directed-diameter-source.json) contain all jobs of48347625450. The76x96 and152x192 cubatures gave directed mean-curvature differences+.02158549169 and+.02140104302, with equal sampled endpoint areas and signed volume differences-.40308371047 and-.40308586630. These are numerical cubatures. A mean-curvature invariant for sufficiently time-smooth exact isometries alone would not rule out every merely time-continuous strong-C² path.

Three genuine end-locked XYZ paths used9/11/13 original Gauss-Newton rounds and independent17-time audits. Final maximum metric errors were.07948351976/.05463383168/.05237896553, with C*D12.03422871/9.87986434/9.87986434. All are far above1ppm. Their coefficient arrays stay in Actions artifacts; scalar returns preserve every original outcome. The identity and all coordinates are integrated in actual regular spherical position fields. No numerical parameter branch, endpoint pair or curvature price is substituted for a common-g movie.

## Directed initial diameter and a full-E(3) material lower bound for that same word

The [two complete original diameter returns](../notes/2026-12-09-both-original-directed-endpoint-diameter-returns.json) apply the preceding one-dimensional formula to exactly the level-six analytic input, whose artifact-member SHA256 is f752269651d26db67b16544dc0fbc5004d13d05a8ae704ef100cb8b92bad05c9. The source encloses the regular mother mode with162-bit integers, then uses directed binary64 interval arithmetic for the transformed profiles, all logarithmic integrals and the two squared position norms. Exponentials use an explicit Taylor remainder and repeated squaring; height integration includes the full cell midpoint remainder. Both whole original budgets ended:52/8 covers2696 cells and64/32 covers10784.

The coarse result is Dplus<=2.831667090 and Dminus<=3.070576696; it fails the separate2.825 internal target and is retained as such. The fine result gives
D0=Dplus<=2.821586857, Dminus<=3.058339694.
Its pole height lies in[1.301087354331022,1.3010917832020346]. These are actual image-diameter bounds, with no angular mesh and no transferred curvature or tube estimate.

Only waist antipodal marks are needed for a rigorous material lower bound. At x=0,r=1,B=1/2,f=Z=0. The two coordinate-axis pairs have positive endpoint radii1±A and my±A/my. The original optimizer caps A<=.9995 min(1,my²)/3 at EVERY accepted move, and the frozen word accepted16 moves, so positivity is strict. For any translation and any orthogonal map, taking the difference of a pair cancels translation; the reverse triangle inequality gives maximum point error at least half the chord-length difference. Taking the stronger of the two pairs gives
material quotient >=2A/min(1,my)>=.5750863316555942.
The fine interval division yields a ratio>=.20381663261743987, in particular>.20381663 D0. This lower bound does not assume the whole-surface coordinate-sign condition used earlier for equality with the identity maximum.

The original scientific workflows downloaded SHA-checked sources and named Actions artifacts only; they did not perform git pulls. Their receipt explicitly records that fact, without fabricated README-read timestamps. The main publication performs its own actual pull and rule comparisons. Full endpoint tube and positive-K compatibility still require separate certificates, and no common-g movie has been obtained.
