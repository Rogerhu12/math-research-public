# The southern round cut and a scalar spatial matching test at both receivers

On the original northern and southern closed-angle rims there are now positive radial extensions with respective round-normal cuts of northern or southern unit-axis height $h=.52,.30$. Both cuts are strictly convex in the material surface. On each enclosed metric disk the whole normal domain is attained smoothly by the [round disk continuation](R634-a-round-normal-cut-and-a-whole-receiver-beyond-the-northern-turn.md). One scalar boundary height, modulo an additive constant, tests full spatial matching on each of these two genuine interfaces.

## The actual southern layer

Use the outward southern frame and unit pole $p$ in the notation of the northern construction. At every angular cell set $A=pU,\ v=pV,\ z=pN,\ R^2=1-v^2,\ j=\sqrt{u_0^2+Q^2}$ and
$$
 e=(-u_0 A+Qz)/j,\qquad b=(QA+u_0z)/j .
$$
These are the heights of $E=V_\theta/j$ and $B=V\times E$. At the first ascending crossing of height $h$, the two components along $p$ are $pN=h,\ pU=\sqrt{R^2-h^2}$. Inverting the rotation gives the stopping slope
$$
 u_h=\frac{j}{R^2}\left(hb-e\sqrt{R^2-h^2}\right).
$$
Here $e<h<b$ makes the solution occur strictly between $u=0$ and $u=j$. The old height and $u_h-u_0$ separately verify that this point lies beyond the original rim, on the correct radial evolution.

The [southern reader](../notes/r508_physical_material_integral/r634_southern_round_normal.py) reuses the $16384$ balanced-angle partition, the old true physical frame radii, the exact unit-axis normalization, and all radial cells meeting the original root box. The true hull intersections use $A\ge.9633,\ |v|,|z|\le .269,\ .04466\le u_0\le.046,\ .64516\le Q\le 1/.4209052+10^{-10}$ from the [normal loops](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md), the [whole-band frames](R634-every-material-parallel-is-a-longitude-graph-of-the-normal.md) and the [equal-angle density](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md). The height and Frenet projections use the same frame and angular cell. At $h=30/100$ the actual outward bounds, further rounded here, are
$$
 \sup z<.233208,\quad \sup e<.229322,\quad \inf b>.760816,\qquad
 .101134<u_h<.447418,\quad
 \inf(u_h-u_0)>.056463,\quad \inf(j-u_h)>.193662,\quad
 \inf pU_h>.950884 .
$$
The two original input archives and their member hashes are specified by the [workflow](../../../.github/workflows/exact-nearby-e68-r634-southern-round-normal.yml). Run 48665907939 used the source at dcbb629889a3a8deb8a7cb363bdfe5446809fe00 and its standard output including the recorded scalar bounds has SHA-256 32428516bb20d1db4e96addd2c5e9dbaa577e4daf9dc11c97e8978535375c190.

All gaps persist on a strictly positive cut sufficiently close to the true southern turn. This side even allows the common final slope $u=.46<.64516$ for the rapid layer before selecting the exact material level curve. On the preceding limiting angle interval $pU>0$ through the crossing by the rotation formula. The certified finite smooth radial layer inherits a transverse round-normal cut by the same compactness and analytic estimates as on the north. Its source curvature is positive since $u_h>.101134$ and its first two conformal-time graph derivatives tend to zero. The round normal circle is traversed once and the full enclosed disk has curvature mass $2\pi(1-.30)$. This proves the applicability of the full-disk continuation on the southern side.

## An exact scalar reading of the remaining spatial row

On each chosen material boundary use positively oriented arclength $s$, unit tangent $e_s$, and inward unit conormal $Je_s$. Write $\kappa_D>0$ for its inward geodesic curvature. Mark one mirror plane, measure spherical longitude $\phi$ from it, and make the same discrete mirror and pole choice for the body and the receiver. Put $r=\sqrt{1-h^2}$. The normal $n$ is on the latitude $pn=h$; write $f$ for its unit tangent in increasing longitude and $Jf=n\times f$. Then $p\cdot f=0,\ p\cdot Jf=r$. With $L$ the spatial tangent isometry and positive shape $S$, define the angle by $f=-L(\cos\gamma\,e_s+\sin\gamma\,Je_s)$. The Weingarten formula and reflection give $\gamma(0)=0$. Parallelism now yields, on a half sector,
$$
 \gamma=h\phi-\int_0^s\kappa_D\,ds,\qquad
 (p\cdot X)'=r\sin\gamma,\qquad
 \partial_{\nu_{\rm out}}(p\cdot X)=r\cos\gamma .
$$
Indeed $\nabla_s f=h\phi'Jf$, while differentiating its material expression gives $(\gamma'+\kappa_D)Jf$. The two positive integrals in the first equality have the same sector total $h\pi/3$. Thus $|\gamma|\le h\pi/3$ for both surfaces. Extend the sector identities by the simultaneous reflection and rotation choices.

For the receiver minus body differences $d=p\cdot(X_c-X_b)$, $\delta=\phi_c-\phi_b$, one has
$$
 rh\cos(h\pi/3)\,|\delta|\ \le |d'|\ \le rh\,|\delta|,
 \qquad {\rm sign}\,d'={\rm sign}\,\delta
$$
in increasing arclength and longitude. The lower and upper coefficients may be taken as $.27217,.28619$ on the south, and $.37992,.44417$ on the north. In particular a constant height difference on the whole circle gives identical longitude at every material point. The latitude, its tangent and the twist then agree, so $Le_s=-\cos\gamma f+\sin\gamma Jf$ gives the same full spatial tangent. Integrate to match position by a translation; the threefold normalization makes that translation axial when the spatial axes coincide. The tangential normal derivative gives both $S e_s$ entries, with $S_{ss}=r\phi'\cos\gamma>0$. The remaining entry is $(K+S_{s,Js}^2)/S_{ss}$. The first and second spatial jets hence agree in common material coordinates by the Gauss formula. Conversely a full matched seam after that translation has $d'=0$. This proves the stated equivalence.

The interior receiver height $F=p\cdot X_c$ is the unique, up to constants, strictly convex solution in the positive branch of
$$
 \det\nolimits_g\nabla^2 F=K(1-|\nabla F|_g^2),\qquad
 |\nabla F|_g^2=1-h^2\quad\hbox{on }\partial D,\qquad
 \partial_{\nu_{\rm out}} F>0\quad\hbox{on }\partial D .
$$
Existence here follows from the complete receiving disk: $\nabla^2F=(p\cdot N)II$ with $p\cdot N\ge h$. For uniqueness between two smooth strictly convex solutions with $|\nabla F|<1$, take differences of the log determinant and of the logarithm of the right side along the straight segment of the two functions. The resulting scalar equation is uniformly elliptic on the compact disk and has zero zeroth-order coefficient. The boundary row is $\nabla(F_1+F_2)\cdot\nabla(F_1-F_2)=0$ with strictly positive outward coefficient. The strong maximum principle and the boundary point lemma give a constant difference. This identifies the single spatial measurement with the boundary trace of a scalar problem on the entire disk. Its actual equality to the incoming height and the reach of the altered finite layers remain to be established.
