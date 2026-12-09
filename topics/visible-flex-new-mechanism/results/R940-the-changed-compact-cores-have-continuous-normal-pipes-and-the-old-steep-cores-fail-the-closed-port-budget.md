# Changed compact cores have whole normal pipes; the steep references fail the closed flat-port budget

## The exact new cores

Keep the compact radius equation r_XX=2ar_X+(X²-7/5)r with a=sqrt(18/5), r(T)=1. At either T=11/10 or T=23/20 prescribe
\[
r_X(T)=\frac34\left(a-\sqrt{a^2-7/5+T^2}\right)
+\frac14\left(a-\sqrt{a^2-7/5}\right).
\]
This specifies an actual radius and its true derivatives on [-T,T]. For each prescribed left slope s, set
\[
\lambda=\frac{s}{e^{2aT}r_X(-T)},\qquad
w(r(X))=\lambda e^{-2aX}r_X,\quad
u_X=\lambda e^{-2aX}r_X^2,\quad u(-T)=0.
\]
The changed input s=1/4 has a rigorously embedded normal map of radius .27 on its entire rotational annulus, including all meridian and angular points. This is a normal-pipe certificate for this one reference piece, not a reach certificate for an arbitrary cap or a nonlinear family attached to it.

The former s=4 references strictly violate the necessary curvature budget for a complete Hu-type graph-annulus installation whose outer flat circle has radius at least 1. By [the actual closed flat-port bound](R940-a-flat-circular-port-forces-the-closed-diameter-to-exceed-its-diameter-by-two-reach-radii.md), such an installation satisfying reach>=D0/10 would have reach>=1/4. Each former reference has an exact point with curvature magnitude greater than 4. This excludes that reference installation and, by C² continuity, some neighborhood of it. It is not a prohibition on a different surface or every amplitude of a branch.

## A whole normal-ball reduction for a rotational graph

First consider any C² plane graph (r,u(r)) on an interval, with w=u' finite. Put nu=w/sqrt(1+w²). Its signed curvature is exactly nu'. If abs(nu')<=1/rho, both radius-rho disks tangent in its two unit normal directions avoid the entire graph.

Here is a direct comparison proof which does not require the curvature to keep one sign. At a graph point (r0,u0), the upper normal-circle center is (r0-rho nu0,u0+rho sqrt(1-nu0²)). Its lower semicircle, wherever defined, has tangent parameter
\[
\nu_{\rm circle}(r)=\nu_0+(r-r_0)/\rho.
\]
For r>=r0 the Lipschitz bound gives nu(r)<=nu_circle(r). For r<=r0 it gives the reverse inequality. The function nu/sqrt(1-nu²) is increasing. Integrating the corresponding derivative comparisons, in the appropriate direction, places the graph below this entire lower semicircle. Points beyond the circle's horizontal projection are already outside its disk. The lower normal-circle center gives the same argument with nu_circle=nu0-(r-r0)/rho and its upper semicircle, placing the graph above that disk. This proves the two signed rolling-disk inequalities globally on the interval.

Now revolve the graph. For a fixed ordered pair of radii the normal-chord quotient is the absolute value of an affine function of the relative angular cosine divided by a positive affine function of that cosine. Its maximum is attained at cosine +1 or -1, as in the preceding compact-input result. At +1 the plane-graph comparison applies. At -1 the chord length is at least 2r_min, so the quotient is at most rho/r_min. Thus
\[
\rho\sup|\kappa_m|<1,\qquad \rho<r_{\min}
\]
give all ordered two-foot normal-ball inequalities and the focal inequalities on the entire annulus. The parallel curvature is also bounded by 1/r_min.

These inequalities imply injectivity of its normal map for abs(t)<rho. If p+sN(p)=q+tN(q) with p!=q and abs(s),abs(t)<rho, the two normal-chord bounds give
\[
|p-q|^2\le
\frac{|s|+|t|}{2\rho}|p-q|^2<|p-q|^2,
\]
a contradiction. The strict principal-curvature bounds give the required local nonsingularity. Boundary points of the annulus are included in the pair inequalities; this statement uses the normal direction, not the extra boundary normal cone of an isolated patch.

## Actual directed enclosures

Run 48296659910 encloses the exact ODE, height, arclength and every curvature cell using 384-bit Arb and order-24 Taylor remainders. For s=1/4 it obtained:

| Quantity | T=11/10 | T=23/20 |
| --- | ---: | ---: |
| Left radius, enclosed | [0.5401952813487536, 0.5401952813487538] | [0.5381191973158999, 0.5381191973159001] |
| Whole meridian curvature upper bound | 2.7244582138955598 | 2.6246261000633244 |
| Whole parallel curvature upper bound | 0.4493096848018468 | 0.4510207194834948 |
| Height, upper bound | 0.018775818036164304 | 0.019299817188890837 |
| Meridian length, enclosed | [0.46097900160046973, 0.46097900160046984] | [0.46311486076702824, 0.46311486076702835] |
| Length minus radial width, enclosed | [0.001174282949223539, 0.0011742829492235394] | [0.0012340580829283236, 0.001234058082928324] |
| Whole piece diameter, box upper bound | 2.0000881308939684 | 2.0000931185681146 |
| .27 times the whole meridian curvature bound | 0.7356037177518011 | 0.7086490470170976 |
| Opposite-angle normal-chord bound | 0.4998318143643921 | 0.5017589991636204 |

These are whole-piece bounds, not extrema of a finite sample. The diameter bound is sqrt(4r(T)²+height²), which is sufficient here. The substantial normal-pipe reserve concerns this reference piece only. The very small length excess shows why one must still price the actual added meridian geometry and the finite-amplitude displacement requirements.

For the former s=4 inputs, the same exact model has strict point bounds
\[
|\kappa_m(-33033/81920)|>4.873720640342031
 \quad(T=11/10),
\]
\[
|\kappa_m(-68149/163840)|>4.861666187830880
 \quad(T=23/20).
\]
Multiplying by the necessary radius 1/4 yields respectively values greater than 1.2184301600855076 and 1.215416546957720. No sampling inference is needed for these exclusions. They do not invalidate the ODEs or the retained mode-line data of the earlier connector experiment.

## How the continuous numerical proof closes its errors

The radius Taylor recurrence is the exact recurrence already used for the whole-line port. Here its initial jets at +T are exact algebraic numbers. There are 2048 backward cells to determine the left normalization and 16384 forward cells for the piece. The source then integrates both lambda P V² and V sqrt(1+(lambda P V)²), where V=r_X, from the same jets.

The whole-cell radius tube is obtained by a sharper positive two-by-two comparison. With H=abs(h) and c bounding abs(X²-7/5) on the entire cell, set
\[
B=\begin{pmatrix}0&1\\c&2a\end{pmatrix},\qquad
m=(|r|_{\max},|V|_{\max}).
\]
The componentwise changes of the actual vector (r,V), in either direction of integration, are bounded by (exp(BH)-I)m. The source evaluates this matrix exponential explicitly using b=sqrt(a²+c), exp(aH), cosh(bH) and sinh(bH)/b. All tube intervals are positive. Evaluating the exact Taylor recurrence and the height and arclength formulas on that whole tube gives their Lagrange remainders.

On the same tube it evaluates the actual principal curvatures
\[
|\kappa_m|=
\frac{\lambda e^{-2aX}(7/5-X^2)r/V}
{(1+(\lambda e^{-2aX}V)^2)^{3/2}},\qquad
\kappa_p=\frac{\lambda e^{-2aX}V}
{r\sqrt{1+(\lambda e^{-2aX}V)^2}}.
\]
The point exclusions use the enclosed transported jets at their exact rational X values. Every outward decimal above is produced only after all full-precision ball operations and remainder additions.

## Actual run and retained connector data

- Native run [48296659910](https://github.com/Rogerhu12/math-research-public/actions/runs/48296659910), job 148277763530; trigger 3db9804feb62c9b9f8f12e39f7a688dc01618b1f.
- Source scripts/r940_enclose_compact_core_normal_pipes_and_the_stronger_closed_flat_port_budget.py, blob 1585e91a4129fa973cd5ff0ed7c432d94d180e88.
- Config computations/20261209-directed-compact-core-pipes-and-closed-port-budget.json, blob 915c88ec4000441798d9c7514056c15d618d1870; SHA256 c0b52a6010532e3347e5826b5f045bb421b26dd3e0bb9d76f5937d336d0ec96c.
- Radius recurrence dependency pinned to 42b85f565c64e155f9d46b7ac3b148d921a746fd.
- Artifact 16279509894, 2066 bytes, SHA256 8992f9940e2f0e721abaef0546ee889dd8a56495ebee01c92d7f7bfb97b51186.
- Output SHA256 c775ef33c748a0cdb801bb725af9139fa651f277fca2dd6d58f52947a28f231b; actual scientific runtime 15.900379376 seconds.

The earlier *new connector* run 48293364808/J148266313558 retains eight real fields, artifact 16279752004, SHA256 7a1cdb9dc5d5597756ab41a1b8b71d62ab5282d891a86d24e5f3c18281f5c33a. Only the two T=23/20 right connectors reached the stated 2e-6 normalized-line tolerance; neither is an exact flat end. Their field NPZ SHA256 is dad2c74d460c5087dc958e9032696e4162ebf35c2e9a0cf992720fde05135b91 and summary SHA256 is 0db7e1f82fe17cd51d6295bc9c2eba0100f7a150326d4b4029af6a8c3f783c1c. The four left cases did not match both powers and gained substantial height. The changed low-slope construction continues from the actual compact radius and mode data, with a full closed-port budget and an explicitly priced additional length excess.
