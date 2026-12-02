# Validated direction comparison for a thick two-turn cap and its complete quadratic pole jet

Consider the new two-negative-layer material of [the two-turn computation](../scripts/r938_two_separated_negative_turns_and_a_new_small_polar_disk.py), with a genuine unit spherical polar disk. Fix \(d,b,u,B_1,S,a\) and vary only the first valley angle \(v\). The physical meridian is parametrized inward by arclength \(t\); \(p'=-\cos\beta,\ z'=\sin\beta,\ n_0=-\beta'\), with its central radius one and upper half-belt height \(z_0=.1175\). No numerical cone transfer from an older material is used.

The following theorem supplies a sign certificate from elementary real enclosures. If the two endpoint signs for \(k=2\) are opposite, and the full interval has a nonzero common sign for \(k=4\), one continuum value of \(v\) has a regular, nonrigid twofold first isometry jet and the entire spatial second isometry jet, including both true poles. Simultaneous uniform upper bounds \(D<2.35\) and \(|\kappa_i|<1/.235\) give this same closed initial embedding reach at least \(.235\). The subsequent finite waist path can retain the original marked terminal oval. No exact cubic or finite isometric branch follows from this direction certificate.

## Exact meridian data and small-interval enclosures

Write \(f=.07\), \(C=(1-2a/3-f/2)^{-1}\), \(\epsilon=.022\), \(d_c=d+\epsilon/2\), and \(S_4(x)=\frac98[x-((2x-1)^9+1)/18]\). The initial positive turn descends from \(\pi/2\) to \(v\), its normalized angular speed being \(C(x/a)^2\) for \(0\le x\le a\), \(C\) through \(1-f\) and \(C(1-x)/f\) thereafter, multiplied by \(\pi/2-v\). Reparametrize each of these three pieces by its own unit interval. Their lengths are \(aT,(1-f-a)T,fT\). The angle then rises from \(v\) to \(b\) and descends to \(u\), using \(S_4\) for each interpolation and lengths \(\frac98(b-v)/B_1,\frac98(b-u)/3.9\). A straight segment of length \(S\) at \(u\) precedes the rise \(u\) to \(d_c\), with length \(\frac98(d_c-u)/3.7\). A true cone of length \(.023\) follows. On the final shoulder, of length \(\epsilon\), \(\beta=d+\epsilon(y-y^3+y^4/2)\) with \(y=1-x\). Its meridional curvature is \(x^2(3-2x)\), reaching one at the spherical seam \(p=\sin d\). All joins match position, tangent and second derivative. The radius equation determines \(T\) exactly from the integral of \(\cos\beta\) over all pieces, provided \(T>0\). Reflect the upper meridian across the middle of its true cylindrical belt to close the sphere.

For an interval of possible \(v\), compute \(T\) by interval arithmetic on this closing integral. Each normalized piece has monotone angle. Endpoint hulls enclose its entire sine and cosine on a cell. For the integral one may use a narrower midpoint enclosure. On the parameter ranges guarded by the [certificate worker](../scripts/r938_verified_prufer_enclosure_for_the_thick_two_turn_waist_mode.py), \(|\beta_x|<4,\ |\beta_{xx}|<28\) on each separately normalized piece: the middle constant-rate portion is affine, the two positive shoulders have the displayed cubic and quadratic primitives, \(S_4'\le9/8,\ |S_4''|\le18\), and the final shoulder is multiplied by \(\epsilon\). Consequently both normalized velocity components have second derivative bounded by \(100\). Their cell means differ from their midpoint values by at most \(100\,\Delta x^2/24\). Subtract each enclosed radial decrement from the initial unit radius; since \(p\) decreases, the hull of two consecutive endpoint intervals encloses the entire cell. Similar addition encloses \(z\).

The exact scalar meridional bounds are \(\max\{(\pi/2-v)C/T,\ B_1,\ 3.9,\ 3.7,\ 1\}\), also valid when a constant-angle piece has zero length. The parallel curvature is \(\sin\beta/p\) and equals one on the genuine unit sphere. The top-right rectangle \((p_{\rm left},z_{\rm right})\) bounds the ball norm throughout each cell. On the disk \(p^2+z^2=1+z_c^2+2z_c\cos r\), where \(z_c\) is the signed sphere-centre height. The maximum is at the seam or apex, including \(z_c<0\). Twice the maximum ball radius bounds the full reflected diameter.

For the unmodified initial reference these curvature checks prove the global normal tube. The upper signed parallel at distance \(b_0\) has radius \(p_{b_0}=p+b_0\sin\beta\) and height \(z_{b_0}=z+b_0\cos\beta\), derivative \(z_{b_0}'=\sin\beta(1+b_0 n_0)>0\) away from the pole when \(|b_0|<.235\). Its radius remains positive off the pole. At a fixed regular height its derivative with respect to \(b_0\) is \(1/\sin\beta>0\). The feasible signed offsets at that height form an interval specified by \(z_0\le z\le z_{\rm pole}+b_0\). Thus distinct parallels cannot meet. The spherical pole is regular and two offsets reach different pole heights. The flat belt and reflected lower cap occupy disjoint open height ranges and agree only across their actual common seam labels. These statements exhibit an injective normal map for the closed surface for every signed distance in the open \(.235\)-tube. A nearest-point minimizer is normal by compactness and regularity, giving the asserted reach.

## Ordered comparison without loss of a winding

Let \(A,F\) solve the unit waist homogeneous system at frequency \(k\) with \(A(0)=1,F(0)=0\). For arbitrary fixed \(\lambda>0\) take a continuous argument of \((A,F/\lambda)\). It exists since the homogeneous fundamental matrix is invertible. On a normalized unit cell in which the true arclength increment is \(w\,\Delta x\), set
\[
 U=\lambda\,\Delta x\,w\frac{\sin\beta}{p^2},\qquad
 V=k^2\,\Delta x\,\frac{p(-\beta_x)}{\lambda\sin^2\beta}.
\]
The subinterval-normalized system for \((A,F/\lambda)\) has off-diagonal entries \(U,V\). Its angle obeys
\[
 \theta'=V\cos^2\theta-U\sin^2\theta .
\]
Use \(U_{\max},V_{\min}\) for the lower comparison field, \(U_{\min},V_{\max}\) for the upper one. Their scalar inequalities hold for every real \(\theta\); uniqueness and one-dimensional comparison preserve ordered lifted angles up to each cell end. The signed-rate intervals enclose every value, including the unique extremum of \(S_4'\) at the midpoint of either negative transition or the intervening positive one.

Each comparison flow is a constant real matrix exponential. For \(w_0=UV\) it maps \((A,Y)\) to \((cA+sUY,cY+sVA)\), with \(c=\sum w_0^j/(2j)!,\ s=\sum w_0^j/(2j+1)!\). The binary64 worker outward-encloses degree five in \(w_0\), adding \(3\cdot10^{-19}\) on each side when \(|w_0|\le .02\). It rejects wider steps. This remainder follows from the absolute series tail dominated by \(2(.02)^6/12!\). A determinant and a positive dot product certify a tiny one-sided rotation from the enclosed endpoint to a new exactly represented exterior ray. Positive power-of-two normalization keeps its size bounded. No propagated roundoff interval is collapsed to a point without this enclosing rotation.

For each cell the exact angular change of either comparison flow has magnitude at most \(\max(|U|,|V|)<.25\), and the additional certified rotation has magnitude below \(.001\). Both bounding rays start equal, and the worker verifies a strictly positive mutual dot product at every new pair of endpoints. Induction gives an opening smaller than \(\pi/2\): a cell cannot jump from the first positive-dot component to a different \(2\pi\)-translate with these change bounds. This prevents a full unnoticed turn. If the linear functional \(kA+\lambda Y\) has the same strict sign on both final rays, it has that sign on the entire sector and hence on the true final solution. At the spherical boundary this is exactly \(F+kA\). Distinct extreme rays may have different arbitrary positive scalings; their Robin values are used only for sign.

The implementation uses outward-rounded basic IEC 60559 binary64 operations with contraction and fast-math disabled. It encloses sine up to degree \(25\) on \([0,1.571]\) with a \(10^{-20}\) remainder, uses monotonicity for sine and cosine on the true angle domain, and independently brackets its \(\pi/2\) floating constants by the alternating rational Machin series. Every sign or nonresonance assertion requires a strict interval comparison. A rejected or inconclusive cell furnishes no sign.

The true Robin function varies continuously in the real material parameter \(v\) by continuity of the exact closing moment and of each nonsingular linear initial-value problem. Opposite strictly certified signs give a continuum \(k=2\) zero by the intermediate value theorem. A full cover with one strict \(k=4\) sign excludes its simultaneous resonance, even if the \(k=2\) root is multiple. The [quadratic closure theorem](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md) then constructs the true full closed-surface second jet and the compensating marked waist acceleration. The nonconstant curvature variation of the initial circle excludes an infinitesimal Euclidean rigid motion.


## Certified closed reference and complete second jet

For the exact decimal material
\[
 (d,b,u,B_1,S,a)=(.44,\ .405298814029528,\ .19,\ 3.85,\ 0,\ .58)
\]
there exists a true valley angle
\[
 .07856020990661188 < v < .08456020990661188
\]
with a regular nonrigid frequency-two first isometry jet and a complete global second isometry jet on the same closed marked \(C^2\) initial sphere. Its reach is at least \(.235\) and its diameter satisfies
\[
 2\ \le D\ \le\ 1229254341640111/562949953421312 <2.184 .
\]
In particular \(.235>.1D\); the existing terminal-waist material lower bound \(.718175\) would exceed \(.3D\) if that waist is reached by a complete family. The certified second jet alone does not reach that terminal configuration.

At \(N=2048\) physical subintervals per normalized piece, the frequency-two left endpoint had strictly negative Robin sign and the right strictly positive. Over the entire real parameter interval the certified frequency-four sign was strictly positive; the two separately normalized direction-ray Robin values at the final bracket were \(14.089648338684379\) and \(2.40688971432596\). Their signs are the invariant quantities. The full-interval ball-radius upper bound was \(1.0917971785674316\) and the principal-curvature upper bound was \(3.900000000000001\). The worker returned \(\texttt{verified=true}\). This certifies an exact first root and nonresonance at four; it leaves the cubic coefficient at that continuum root undetermined.

The input was the retained three-candidate summary, SHA-256 \(\texttt{f20a8571d5fb75471fa9ac2d119ba283a2f1c629bca95a58623d5f508e0b92a0}\). The validation used its original fixed peak \(.405298814029528\). The nearby peak later repositioned for a floating cubic calculation is a different real parameter. The verified summary has 7,820 bytes and SHA-256 \(\texttt{128849d07601a2c4d6e5f52f7fea7dc28f2b936ec639202bd0234534b9202a24}\). Artifact 15622689168 has 2,330 ZIP bytes, SHA-256 \(\texttt{410941522316704334e0a53e475de4d07d245881b0f0c924509c0670527a130b}\). Measured external time was \(5\,365\,699\,191\) ns. The script's \(5\,258\,725\,600\) ns includes compilation and is part of that external time. [Public validation job](https://github.com/Rogerhu12/math-research-public/actions/runs/46915609916/job/143582608721)
