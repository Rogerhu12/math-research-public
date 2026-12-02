# A single thick closed R938 material has a nonrigid spatial isometry jet through degree four

There is a member of the two-turn family with a genuine closed circular waist cylinder, two reflected caps, and a true unit spherical disk at each pole, whose fixed metric admits a nonrigid full spatial fourth-order isometry jet. Its initial reach is at least \(0.235\), and its initial Euclidean diameter is less than \(2.181073\). In particular, the jet lives on a closed initial surface with initial reach strictly greater than \(0.1D\).

The result concerns coefficients \(V_1,\ldots,V_4\) of a spatial family: \(F_0+\sum_{j=1}^4s^jV_j\) has the same three independent metric coefficients as \(F_0\) through degree four at \(s=0\). The first coefficient is nonrigid. The argument gives no finite-amplitude exact flex, no fifth-order compatibility, and no macroscopic displacement on an isometric path.

## The four-coordinate physical problem

Fix disk angle \(d=.44\), second valley angle \(.19\), first negative bend bound \(3.85\), zero shelf, primary rise fraction \(.58\), primary fall fraction \(.07\), recovery bound \(3.9\), second negative bend bound \(3.7\), cone length \(.023\), shoulder length \(.022\), and waist half-width \(.1175\). All decimals in the mathematical input are exact. The piecewise angles and widths are those of [the two-turn construction](../scripts/r938_two_separated_negative_turns_and_a_new_small_polar_disk.py), with the primary length imposed by the physical radius equation below rather than by a numerical quadrature. More explicitly, at local parameter \(x\in[0,1]\) the first three widths are \(T e,T(1-e-f),Tf\), \(e=.58,\ f=.07\). Put \(C=(1-2e/3-f/2)^{-1},\ \Delta=\pi/2-v\). The three angles are
\[
 \pi/2-\Delta C e x^3/3,\quad
 \pi/2-\Delta C(e/3+(1-e-f)x),\quad v+\Delta C f(1-x)^2/2 .
\]
The next three angles interpolate \(v\to b\to .19\to d+.011\) with transition function \(9[x-((2x-1)^9+1)/18]/8\) and widths \(9|b-v|/(8\cdot3.85),\ 9|b-.19|/(8\cdot3.9),\ 9|d+.011-.19|/(8\cdot3.7)\). The cone has angle \(d+.011\); the shoulder has angle \(d+.022(y-y^3+y^4/2)\), \(y=1-x\). With inward arclength \(t\), \(p_t=-\cos\beta=h,\ z_t=\sin\beta=\sigma,\ l_0=\sigma/p,\ n_0=-\beta_t\); start at \(p=1,\ z=.1175\). The shoulder ends with the slope and curvature of the genuine unit sphere at \(r=d\). It is attached exactly when \(p_{\rm end}=\sin d\).

Use four unknown real numbers \((b,v,T,c_4/64)\). Define \(A_k=p\sigma L_k,\ F_k=kp^2M_k\) for the cosine/sine coefficients \(L_k,M_k\). For each forced mode the exact annular system is
\[
 A'_k=\frac{\sigma F_k}{p^2}+\sigma hE_k,\qquad
 F'_k=k^2p\left(\frac{n_0 A_k}{\sigma^2}-E_k\right).
\]
The script evolves the first \(k=2\) pair \((A,F)\), the degree-two forced \(k=4\) pair \((B,G)\), and the degree-three forced \(k=2\) pair \((C_3,J)\). Waist values are \((1,0),(c_4,0),(0,0)\). The first forcing is zero. Set \(l=A/(p\sigma),m=F/(2p^2),n=-n_0l/l_0,\ l_4=B/(p\sigma),m_4=G/(4p^2)\), and use
\[
 l_{20}=\frac{(hl+m)^2-(hl-m)^2/3}{8l_0},\quad
 n_{20}=\frac{-n_0l_{20}+(m^2-ln)/2}{l_0},\quad
 E_4=\frac{-m^2-ln}{2l_0},\quad n_4=-n_0l_4/l_0+E_4 ,
\]
\[
 E_{32}=\frac{m m_4-l(n_{20}+n_4/2)-n(l_{20}+l_4/2)}{l_0}.
\]
These are the forced Gauss terms derived in [the quadratic and cubic theorem](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md). Computing with \((B,G)/64,(C_3,J)/4096\) changes only the state units. The four residuals are
\[
 \mathcal F=\left(p_{\rm end}-\sin d,\ F+2A,\ (G+4B)/64,\
 (J+2C_3-\mathcal R(A,B))/4096\right)_{\rm end}.                 \tag{1}
\]

Here the last term is the actual regular disk Robin trace, including its nonholomorphic particular. To verify its formula put \(R=\tan(d/2),\ \rho=\tan(r/2),\ a=A_{\rm end},\ b_4=B_{\rm end}\). Once the first three equations of (1) hold, the disk has first \(l=-m=-n=a(1+\rho^2)^2/(4R^2)\) and second fourfold \(l_4=-m_4=-n_4=b_4\rho^2(1+\rho^2)^2/(4R^4)\). Substitution in the displayed forcing gives
\[
 E_{32}=\rho^2(1+\rho^2)^4(c_0+c_1\rho^2),\qquad
 c_0=(a b_4/8-a^3/32)/R^6,\quad c_1=-a^3/(48R^6).
\]
Writing \(U=F_{32}+2A_{32}\) on the sphere, \(h=-\cos r,\ n_0=1,\ p=\sigma=\sin r\) gives \((\rho^2 U)_\rho=(4-2h)\rho p^2 E_{32}\). The integration constant vanishes for a regular pole. If \(H_j\) are the coefficients of \((1+x)(3+x)(c_0+c_1x)\), then
\[
 \mathcal R(a,b_4)=8R^4\sum_{j=0}^3\frac{H_j R^{2j}}{6+2j}.
\]
A homogeneous regular twofold solution changes \(A_{32}\) freely at the seam without changing \(U\). Consequently (1) closes the true twofold cubic tensor, including its remaining free disk coefficient. Away from a simultaneous root it suffices that this very same formula defines a smooth map of the annular traces. No off-root disk is assumed to glue.

## Validated simultaneous zero

The [fixed verification source](../scripts/r938_rigorous_simultaneous_cubic_and_radial_moment_for_the_two_turn_material.py) integrated a single CAPD C¹ doubleton, with the three material coordinates represented by constant states, across all eight nonautonomous analytic subintervals. Carrying the same set without reinitializing its variational matrix preserves dependence on all input coordinates. The fourth variable is its exact initial scaled fourfold coefficient. The physical widths multiply the local vector fields. Source constants are rational or enclosed with directed MPFR evaluations. The endpoint Jacobian is the derivative of (1) times the propagated state Jacobian restricted to the four input columns.

The following are the exact decimal center coordinates and half-widths used for the accepted box \(X\).

| coordinate | center | half-width |
|---|---|---|
| \(b\) | \(.40529881404883278358295466280330541504584706441914204679393677452\) | \(2\cdot10^{-10}\) |
| \(v\) | \(.081560209914781772342250098992886106243352254337660290230561319013\) | \(8\cdot10^{-11}\) |
| \(T\) | \(.74120113249613396171678612461680260452723756054983080350389857582\) | \(3\cdot10^{-10}\) |
| \(c_4/64\) | \(.57696355247683963499894421848149154564400935645939975508539834738\) | \(10^{-7}\) |

Let \(x_c\) denote this center, \(r_i\) the half-widths and \(P\) the binary-rational four-by-four preconditioner in the certificate. Center evaluation encloses \(\mathcal F(x_c)\); another evaluation encloses \(D\mathcal F(X)\). The integral mean-value identity gives
\[
 x-P\mathcal F(x)-x_c\in-P\mathcal F(x_c)
       +(I-P D\mathcal F(X))(X-x_c) .
\]
The worker converts interval endpoints one binary64 value farther out; all following bound arithmetic uses exact rational endpoints. The four magnitudes of the right-hand box divided by \(r_i\) are, respectively, strictly less than
\[
 .000644793,\quad .000137366,\quad .000587241,\quad .000010045.
\]
Thus the continuous map \(x\mapsto x-P\mathcal F(x)\) maps the box strictly into itself. The same row sums bound the weighted sup norm of \(I-P D\mathcal F(x)\) by less than one. This makes \(P D\mathcal F(x)\), hence \(P\), nonsingular and gives a contraction on the complete box. Its unique fixed point \(x_\ast\in X\) satisfies (1) exactly. A small decimal numerical residual alone would not imply this fact.

The [validated direction comparison](R938-validated-Pruefer-comparison-for-the-two-turn-cap-and-its-quadratic-jet.md) was applied to the entire rectangular projection of \(X\) in \((b,v)\), recalculating an outward enclosure of the physical length from the radial moment. Since (1) enforces that very moment and its coefficient is positive, this covers the true \(T_\ast\). At 2048 cells per phase the lower- and upper-direction Robin values were both strictly positive for \(k=4,6,8\). Respectively their outgoing comparison-ray values were \((8.11450,7.64088)\), \((18.48981,18.50753)\), \((18.17046,18.58165)\), rounded here for display. Each ray has its own positive normalization; these are sign witnesses. The same verified enclosures give radius about the origin strictly below \(1.090536240924\) and absolute principal curvature strictly below \(3.900000000001\). The global signed normal argument of the direction theorem then gives initial reach at least \(0.235\). Doubling the radius bound gives the diameter claimed above.

## Integrating the jet on that one metric

Choose the single real root \(x_\ast\). Its metric, waist and disk registration are held fixed from here on. The physical radius condition closes its two true initial caps. The first Robin condition gives the regular first mode with waist frequency two. At second order the certified fourfold equation fixes the actual \(c_4\); the spherical particular and the regular fourfold homogeneous term then match. The constant second mode agrees by angular monodromy. At degree three, the fourth equation in (1) matches the twofold shape. The sixfold cubic forcing is independent of the new degree-three sixfold waist coefficient. The certified nonzero homogeneous \(k=6\) Robin transfer uniquely fixes that coefficient, and the remaining holomorphic disk coefficient matches its \(A\) trace. This is the full tensor match at both poles and both copies of the waist cylinder.

At degree four apply [the mean-mode and fourth-order extension theorem](R938-the-mean-polar-mode-at-every-order-and-the-fourth-to-fifth-waist-jet.md). Its hypotheses now concern this same fixed \(x_\ast\): the first mode is regular, cubic compatibility holds, and the three indicated homogeneous Robin responses are nonzero. The two fourth-order waist coefficients at frequencies four and eight fix the two nonconstant irregular disk traces. The closed waist and the actual polar disk have identity angular monodromy, which forces agreement of the remaining constant component. The degree-four Gauss–Weingarten connection is flat through this order. Its Euclidean monodromy starts trivial on the actual closed waist and stays trivial across the annulus; on the simply connected disk it is also trivial. Aligning one frame and position at each seam integrates the matched tensors to global spatial coefficients \(V_1,\dots,V_4\) of class \(C^2\), with the reflected lower cap and common cylinder. This proves the asserted metric jet on the closed manifold.

The earlier one-parameter Prüfer result fixed a different exact decimal peak and obtained an exact first root with a second-order jet. Its root is not identified with \(x_\ast\). The floating fifth calculation used the nearby fixed decimals of the finite position run. Neither its nonzero numerical fifth obstruction nor its terminal oval witness is being transferred as a theorem about a finite path on \(x_\ast\).

## Reproduction record

The certified executable is from public main commit `f0e0cea87d48aa0b38ef7b027db39b6e7b27758e`, source Git blob `6af29575ea244585dcf88fd9546b452cf8430fb1`, source SHA-256 `2c8f5a3e970f845ec337974e3dda3e3785f621695bd865d0a1831de3559bf868`. CAPD was pinned at `37057e5899bccaa6cd5701057b7e6ea5e232ef8b`, using 112-bit MPFR and Taylor order 22. The exact preconditioner, strictly outward center values, full sixteen Jacobian intervals, Krawczyk images and geometric comparison values are in the 17,408-byte summary, SHA-256 `ce5ca3da25b26b3ed34384251a1a3587782e42393cba3bbf6727af138bcc1269`. Official artifact `15633961271` contains a 5,462-byte ZIP with SHA-256 `3ffe0d84bea42bfdfb2de8bb1bff0737ba3adb1088e5d7d921fdab34dcfec744`. The outer scientific entry took 329,186,198,995 ns; the included inner time was 328,998,107,217 ns. The dependency build is outside these scopes. [Run 46928487508, job 143630102862](https://github.com/Rogerhu12/math-research-public/actions/runs/46928487508/job/143630102862).
