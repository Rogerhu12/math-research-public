# A shifted nonround material wing forces a larger terminal sphere

Use the [thin eccentric lid and single Enneper disk](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md) with \(H=2.15,\ q=.865766,\ell=1.041,\ r_s=.5002,\ e=.002,\ r=.4997\). For \(0\le t\le\pi/2\) use the original material coordinate \(z=p e^{iu}\) and the original upper map
\[
 F_t(z)=(z-e^{-4it}\bar z^3/3,\ H+\mathrm{Re}(e^{2it}z^2)).
\]
Let \(S(x)=6x^5-15x^4+10x^3\) on \([0,1]\), extended by 0 on the left and 1 on the right. Extend the original round disk to the single fixed periodic material domain
\[
 0\le p\le q+(1.4-q)
 S((u+1.024)/.040)\, S((-.850-u)/.113).
\]
Use the displayed bump on \([-\pi,\pi]\) and its periodic extension. Its full-radius plateau is \([-.984,-.963]\). This gives an actual \(C^2\) material boundary. All original material points and their phase maps remain present. The common metric on the whole disk is \((1+p^2)^2|dz|^2\). The added meridian has physical length greater than \(1.23258881028\).

The initial union of the upper interior rolling balls and the static hard body with its required interior rolling balls has convex-hull diameter at most \(4.992856229\). The full phase interval satisfies the six cross-body ball tests for the extended upper domain. Its new internal opposite rolling balls pass at every phase and every pair, and the bare short-chord test between phases passes for all new pairs. At the terminal phase there are two actual surface points at distance greater than \(5.16542896356073\). Consequently **every completion with \(D_0\le4.99699\) has \(\delta_E>.08421948178036\)**, using the diameter inequality for the Hausdorff distance under every rigid motion. The previously certified material witness \(>1.49910153\) also persists at this same endpoint and is greater than \(.3D_0\) in that diameter window. The new diameter difference is witnessed on the whole closed surface independently of the position or topology of any unspecified free patch, subject to its initial diameter budget.

## A necessary diameter omitted by the first bay

Write \(N_t\) for the analytic upper normal, with \(N_z=(1-p^2)/(1+p^2)\). In a closed embedded sphere of reach at least \(r_0\), the entire radius-\(r_0\) ball centered \(r_0\) along the interior normal belongs to the closure of the bounded component. The diameter of that closure equals the diameter of its boundary, by intersecting lines with the compact body. The normal can also be left unoriented by testing both choices separately.

For any center \(C\) and outward radial direction opposite \(C_h\), the actual lower reflected quarter contains a point with horizontal projection at least \(\ell+r_s/\sqrt2\) in that direction and height at most \(-r_s-e-r_s/\sqrt2\). In particular its distance from \(C\) is at least
\[
 T(C)=\sqrt{(|C_h|+\ell+r_s/\sqrt2)^2+(C_z+r_s+e+r_s/\sqrt2)^2}
\]
for the positive heights used here. This follows by integrating the quarter up to the \(45^\circ\) normal, since its curvature is at most \(1/r_s\) and its total vertical and horizontal extent at each end is at least \(r_s\). The lower planar support in every direction is at least \(\ell\).

The first tested bay used corner angles \(-.945,-.906,-.815,-.730\). Its actual upper and lower hard points fit inside the earlier initial hard diameter. An initial hard chord \(T(F_0(q))>4.27573577845\) gives a necessary radius \(r_0=.42\) under the stated thickness condition. At \(p=1.4,u=-.815\) the two lower bounds \(T(F_0\pm r_0N_0)+r_0\) are respectively greater than \(5.06782917506\) and \(5.22667780531\). Either choice of the interior side excludes this former bay from the \(D_0\le4.99699\) window. The shorter terminal chord \(>5.03565044397\) and its diameter implication remain formally conditional for the first bay. The failure concerns this initial-size and material-witness combination.

## New diameter and six signed orders

In the new bay test the intended inward upper centers \(C=F_0-rN_0\), the same orientation as on the original upper disk. At fixed \(u\), \(\min_t F_t^z=H-p^2|\cos(2u)|\) on this sector. The entire stationary lower surface has maximum height zero, its positive normal offset has maximum at most \(r\), and its negative normal offset has maximum at most \(-r\). On the first roll this last bound follows from \(d\ge r_s(1-\cos\gamma)\); on the reflected roll the depth from the start of the roll increases by at least \(r_s|\cos\gamma|\), while its starting depth already exceeds \(r_s\). The intervening side and both horizontal portions satisfy the same bound. The most restrictive new inequality is \(F_t^z-rN_z>3r\); the other five are checked with their actual signs. For example the opposite choice of two centers needs only \(F_t^z+rN_z>r\). The smallest directed vertical surplus over these six tests is \(>.01447875600\). This sign distinction allows a genuine overhanging portion with \(p>1\).

At the initial time the entire upper interior ball is centered at the explicit \(C\). For the original lid enclosing hull its maximum possible distance to that ball is bounded by
\[
 r+r_s+\sqrt{(\ell+.0007+\max\{|C_h|,|C_h-(0,.05)|\})^2+
 (C_z+r_s+e+.001)^2}.
\]
The directed bound is \(4.975371263\). Bounding distances between the actual centers and adding \(2r\) gives upper bounds \(4.710478155\) from the added sector to any original upper ball and \(2.294992351\) within the added sector. The original hard hull supplies the largest remaining initial bound. The calculation covers 2400 new radial and angular boxes and 1280 boxes for the original upper disk. At \(p=1.4,u=-.984,t=\pi/2\), the terminal chord is at least \(T(F_{\pi/2})>5.16542896356073\).

## All new upper pairs

The [sharp normal-strip result](R940-the-entire-Enneper-disk-keeps-the-sharp-focal-normal-strip-through-the-optimal-parameter-radius-square-root-two.md) supplies ordinary signed point-to-ball inequalities on the analytic disk out to \(p=\sqrt2\), covering every new material point. For the additional opposite-center and intrinsic tests let \(z,w\) have radii \(p,q'\), \(c=\cos(\arg w-\arg z)\), and put \(A=1+p^2,\ B=1+q'^2,\ S=|w-z|^2,\ M=|(w+z)/2|^2,\ E=(p^2-q'^2)/2\). The phase chord \(D=F_t(w)-F_t(z)\) has minimum and maximum squared lengths
\[
 b^2=S(C-S/6),\qquad B_{\rm chord}^2=b^2+S^2/3,\qquad
 C=1+(M-S/12)^2+E^2/3+2M.
\]
Also \(|N_w-N_z|^2=4S/(AB)\). Writing \(\xi\) for the common phase angle gives
\[
 \frac{D\cdot(N_w+N_z)}{S}
   =\frac23\,\Re\!\left(e^{i\xi}(w-z)(\bar z/A+\bar w/B)\right).
\]
Thus a lower bound for each squared opposite-center distance minus \(4r^2\), divided by \(S\), is
\[
 C-S/6-\frac{4r^2}{AB}
 -\frac{4r}{3}\sqrt{S\,[p^2/A^2+q'^2/B^2+2p q' c/(AB)]}.
\]
The program retains the shared phase of the two terms when this triangle estimate is inconclusive. Its radial/angle domain includes the entire original and shifted bays, since it only assumes \(q\le p\le1.4\) for the added point and, for two added points, \(c\ge.97\). Both old-to-new and new-to-new parameter regions have exact certified volume fraction one. Scaled opposite-center surpluses exceed \(.0000444842\) and \(.59588467\), respectively. At coincident material labels the two opposite centers have exactly distance \(2r\).

For the bare short-chord test the verifier proves either \(b\ge2r\) or \(b^4\ge4r^2 S^2\). In the latter case \(2r\arcsin(b/(2r))\ge b+b^3/(24r^2)\ge\sqrt{b^2+S^2/3}\) whenever the short-chord rule applies. This compares *any* two phases at the same pair of hard labels. The tangent-extended tests are established below. A full compatible free bridge and a verified closed-sphere movie remain open.

## Receipts

* The first bay and all upper pairs used source `42ca3034764a6c7c0092f28ff73ac1625d97424a`, run 47637323334, job 146043417972, artifact 15982407116, 15798 bytes, SHA256 `a7f1ffb82b46c0257871bd95a222d5c87646d730515fc42bc6db4dca23eb546c`. The two covers tested 2953 and 3 boxes, with 1477 and 2 passing leaves, zero unresolved.
* The initial \(r_0=.42\) obstruction was saved in job 146046495952 of run 47638289917 before a nonfinite Euclidean-box upper stopped the new-sector calculation. The preserved artifact is 15983005457, SHA256 `a0de9a17c5424f851baf515bc0ba35aa1a5b3b6fc7284d5f6c880c417e619793`.
* A one-sided absolute-coordinate bound supplies the shifted-wing certificate in run 47638505421, job 146047202001, source `402865b158c6f534eb48d416676bbee5ca810ce4`, artifact 15982718926, 497 bytes, SHA256 `daadf2f4236b1d94436a2ee364d17799b2228447439baaeac883f8d80978d184`. These are the actual shifted-sector data with the original hard disk and the same thin lid.

## Endpoint tangent extensions at all phases

Use the test from [the round-domain proof](R940-two-ended-tangent-extensions-and-short-chords-cannot-exclude-the-thin-eccentric-lid-and-its-complete-moving-Enneper-disk.md). In the strong phase put \(D=F_t(w)-F_t(z)\), choose any steps \(v_i\) in the two true tangent planes, let \(\ell_i=|v_i|\), and form \(U=|D+v_1-v_0|+(\ell_0^2+\ell_1^2)/(2r)\). When \(U<2r\), the proposed distance upper bound is \(L=\ell_0+\ell_1+2r\arcsin(U/(2r))\). For any unit vector \(b\) and \(0<\eta\le1\),
\[
 \eta L\ \ge\ b\cdot D-\frac r2\sum_i (|\Pi_i b|-\eta)_+^2
       -2r\{\sqrt{1-\eta^2}-\eta\arccos\eta\}.
\]
Indeed the supporting line of \(\eta\,2r\arcsin(U/(2r))\) of slope one has the displayed constant term. Project the chord onto \(b\) and minimize \(|v|^2/(2r)+\eta|v|-|\Pi b|\,|v|\) on each plane. At \(\eta=0\), strict positivity on the right rules out \(U<2r\) directly.

The straight parameter segment in the extended analytic surface has length \(L_{\rm mat}=\sqrt S(1+M+S/12)\). Its true minimizing intrinsic geodesic is no longer. It exists on the complete conformal plane. In radial arclength coordinates \(d\sigma^2+f(\sigma)^2du^2\), \(f=p(1+p^2)\) is strictly increasing. Hence a minimizing geodesic between these two points has no interior radial maximum above their radii. If it passes through the pole the same conclusion holds separately on both sides. The full analytic realization of this route has \(|\kappa_i|\le2<1/r\) in every phase and has the correct tangent planes at its endpoints. It consequently realizes every endpoint-projection and turning-cost comparison using curvature along a geodesic. This is an auxiliary comparison in the larger analytic disk. It does not prescribe where a prospective closed completion sends intermediate material points of the extended path. When every proposed \(L\) is at least \(L_{\rm mat}\), no such endpoint lower bound at another phase can exceed \(L\). A common-metric relative tolerance further enlarges the transferable upper bound.

For the interval proof take \(b=D/|D|\). Write \(\theta=2t+2\arg(w-z)\) and \(y=|\cos\theta|\). The true two endpoint normal projections divided by \(S\) are the real parts of
\[
 e^{i\theta}\{1+2\bar z(w-z)/(3A)\},\qquad
 e^{i\theta}\{-1+2\bar w(w-z)/(3B)\}.
\]
If a coefficient is \(U_i+iV_i\), the absolute value of its real part after rotation is at least \((|U_i|y-|V_i|\sqrt{1-y^2})_+\). The denominator \(|D|^2/S=C+S/6-Sy^2/3\) uses the same \(y\). Twelve intervals covering \([0,1]\) bound the two actual tangent projections. For each box the verifier selects a rational \(\eta\in\{0,1/32,\ldots,1\}\) giving the required strict inequality. Simpler certificates can discard a box first.

In particular \(|D|>3r\) precludes \(U<2r\). For \(d=|D|\le3r\) put \(\ell=\ell_0+\ell_1\). Then \(U\ge(d-\ell)_++\ell^2/(4r)\). If \(\ell\le d\), the cubic term of \(\arcsin\) and \((d-\ell)^3\ge d^3-3d^2\ell\) imply
\[
 L\ge d+\frac{d^3}{24r^2}\left(1-\frac{3d}{8r}\right).
\]
The same bound follows for \(\ell\ge d\) from \(L\ge d+d^2/(4r)\). This scalar function is increasing for \(0\le d\le3r\). The identity
\[
 L_{\rm mat}^2-b_{\min}^2=S^2/3+S\,p^2q'^2(1-c^2)/3\ \le\ S^2(1+M)/3
\]
follows since \(p^2q'^2(1-c^2)\le MS\), where \(b_{\min}^2=S(C-S/6)\). Therefore \((b_{\min}^2/S)^2(1-3b_{\min}/(8r))>4r^2(1+M)\) suffices when \(b_{\min}<3r\). Near coincidence, \(\sqrt S\le1/8\) and \(p\ge.865766\) give \(\sqrt M>.80\), \(b_{\min}^2/S>2.27\), \(b_{\min}\le(1+1.4^2)/8=.37\), and \(M\le1.96\). These constants give the scalar inequality strictly, uniformly as \(S\downarrow0\). At exactly \(S=0\) the two labels coincide.

The lower-to-upper test uses the vertical projection estimate from the round-domain proof and the new height bound. It gives \(U\ge1.37985017654-r/2>2r\). Two unchanged lower labels compare in their unchanged hard geometry by the earlier argument.

Run 47638793952 (job 146048143378, source `1c6718f4da6773989c571566e449473270754ac5`) saved 22495 passing old-to-new leaves and ten remaining boxes, along with the entire new-to-new cover (1197 tested, 599 passing leaves, zero remaining, exact volume one). Artifact 15983650035 is 115576 bytes, SHA256 `0af2eeca1e4250b5d5b25169bd3bf9ffe1d5893e09f75b1af57a66c0b88414cd`. The continuation 47639129240 (job 146049201825, source `530494b7e6263dcadd84852f6c06eb5178e5137c`) treated only the ten remaining old-to-new boxes. Its 81542 tested boxes and 40776 additional passing leaves cover the exact remaining fraction \(105363/262144\), with zero undecided. The previous \(156781/262144\) fraction remains untouched. Artifact 15982993055 is 182450 bytes, SHA256 `63813aadc257758414c5a66eb8d7444e05d103c31ccb093b7c888a23ef30d13f`. These results concern all endpoint tangent-extension tests of the stated form.

## Larger invariant marked motion from the existing plateau

The same shifted wing increases the marked displacement at the quarter turn to **strictly more than \(1.501\)** under the full group \(O(3)\) and arbitrary translations. This uses the actual wing and the fixed lower section. No additional point, angular sector, or physical continuation is required.

Put \(A=q^2,\ x=q-q^3/3,\ T=H+r_s+e,\ L=\ell+r_s\), with the parameters in the first paragraph. The existing plateau point \(p=7/5,\ u=-.984\) has initial height \(H-B\), terminal height \(H+B\) and the same horizontal vector at both times, of length \(W\), where
\[
 B=-p^2\cos(2u)>.75820,\qquad
 W^2=p^2+p^6/9-(2p^4/3)\cos(4u)<2.143^2.
\]
For directed elementary bounds, the cosine polynomial through degree 20 with remainder \(|v|^{21}/21!\), evaluated at the finite decimals 1.968 and 3.936, gives respectively \(\cos(1.968)<-.386840\) and \(\cos(3.936)>-.700709\). These two rational comparisons imply the displayed bounds.

Fix any rigid comparison, let \(E\) be its maximum material error, \(d=Q_{zz}\), and \(s=\sqrt{1-d^2}\). The four original upper axial labels and the true stationary section give the first two inequalities below, by the [two vertical-range estimates](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md). For \(T\) we used the smaller guaranteed lower-section separation \(H+r_s+e\). Compare the new wing to the original opposite upper pair whose initial height is \(H+A\). At least one member of that pair makes the horizontal projection term in the vertical-error difference nonnegative; the wing's adverse term is at most \(Ws\). The translation cancels. Consequently
\[
 \begin{split}
 2E&\ge2A(1+d)+xs,\\
 2E&\ge T(1-d)+A(1+d)+Ls,\\
 2E&\ge (A+B)(1+d)-Ws .
 \end{split}
\]
Use the second line on \([-1,.7]\), the first on \([.7,.999981]\), and the third on \([.999981,1]\). The first two right sides are concave in \(d\) and the last is increasing on its stated interval. At the two nontrivial joins one has \(\sqrt{1-.7^2}>.7141\), \(.006164<\sqrt{1-.999981^2}<.006165\), \(A>.7495507,\ x>.64945,\ T=2.6522,\ L=1.5412\). Checking the endpoints gives \(2E>3.002\) in every range. Thus the material marks alone allow \(D_0\le 1.501/.3\). The upper pole's focal radius is \(1/2\), so the whole-curve tube and the construction of a common-metric bridge continue to determine how much of this budget is realizable.
