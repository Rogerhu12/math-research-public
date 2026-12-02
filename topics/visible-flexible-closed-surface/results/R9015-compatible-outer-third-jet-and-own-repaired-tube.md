# R9015: A compatible physical outer third jet and a repaired closed field with its own normal tube

The outer cuff of the fourth corrected field is unchanged. Let $C(u)$ denote its physical planar curve, $d=|C'|$, $T=C'/d$, $n$ its outward horizontal unit normal, and $\kappa=C''\cdot n/d^2$. In this note subscript 3 means the third native $y$ derivative at $y=1$. The fixed target uses the *original* R9009 speed $d(y,u)$, $\rho(y)=\overline{d(y,u)}$, $U_u=d/\rho$ and $U(y,0)=0$. Overbar is normalized native angular integration. Its metric is $e(y)dy^2+\rho(y)^2dU^2$ in coordinates $(y,U)$. The three-dimensional positions on the reference and on the accepted target iterate have exactly equal cylindrical two-jets. In particular $d_y=d_{yy}=U_y=U_{yy}=0$ at the outer seam, and $X_y=-.65e_z$, $X_{yy}=0$ there.

Write $H_0=X_{0,yyy}$ for the original *physical* third derivative and $H_4=X_{4,yyy}$ for the fourth actual coefficient field; both are evaluated on the shell side at the rim. Compute
$$d_3=T\cdot\partial_u H_0,\qquad \rho_3=\overline{d_3},\qquad U_3(u)=\int_0^u\left(d_3(v)/\rho-d(v)\rho_3/\rho^2\right)dv.$$
The fixed-target required third derivative in the native physical parameterization is
$$H_*(u)=-\frac{\rho_3}{\rho\kappa(u)}n(u)+\rho U_3(u) T(u)+\overline{H_{0,z}\,d/\rho}\,e_z.$$
This expression includes both the tangential contribution induced by the original phase registration and the axial contribution of the fixed meridian speed.

To see this, let $s(y)=\int_1^y\sqrt e\,dy$ and use $(s,U)$. At $s=0$, $Y=C(U)$, $Y_s=-e_z$, and $Y_{ss}=0$ from the cylindrical two-jet and geodesic-distance coordinate. Expanding $Y=C-se_z+s^3Z(U)/6+o(s^3)$, the fixed $ss$ and $sU$ coefficients give $Z\cdot e_z=Z\cdot T=0$. The third derivative of the angular metric gives $Z=-\rho_{sss}/(\rho\kappa)n$. Transforming back to $y,u$ adds $C_U U_{yyy}=\rho T U_3$ and $-e_z(\sqrt e)_{yy}$. The reference definition $e=\overline{|X_{0,y}-X_{0,u}U_y/U_u|^2U_u}$ gives $-(\sqrt e)_{yy}=\overline{H_{0,z}d/\rho}$ at this seam. The radial coefficient follows from $\rho_y=\rho_{yy}=0$.

For any width $w>0$, $t=(1-y)/w$, set
$$ X_{4,w}=X_4+\frac{(y-1)^3}{6}(1-10t^3+15t^4-6t^5)(H_*-H_4),\quad 0\le t\le1,$$
and use $X_4$ elsewhere. Reflect the upper shell to obtain the lower shell. The circular-window inner cylinder and the outer waist are untouched. This is a positive-width physical correction of the fourth candidate under its original fixed target. It receives the entire third boundary jet exactly as defined by the integrals. The coefficient polynomial vanishes through order two at the inner edge of its support, joins the original surface $C^2$ there and preserves both cylindrical two-jets. In $(s,U)$ the corrected pullback metric agrees with all the fixed-metric identities used to determine this third jet. These local identities do not solve the metric on the closing shell.

The file `forced_outer_jet.py` evaluates this continuous construction with a 3072-angle spectral primitive and the actual endpoint third derivatives of the old and updated quintic splines. Its angle differentiation of the correction includes both the native-component derivative and the rotating-frame derivative. The global peak, positive-curvature sign events, and any tube of a new positive-width realization require their own evidence.


## One positive-width realization and its independent full tube

Let $X_0$ be the marked-window reference before adding its two local markers, $X_4=X_0+B$ the fourth accepted fixed-target XYZ field, and $n(u)$ the horizontal outward unit normal of their common outer waist. The fourth coefficient SHA is `253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630`; its NPZ SHA is `26c9b262204ddb95433c2d4b1f0e3051b066de84dbc5cf361ee602673067369c`. Write $P(u)=n(u)n(u)^T$. Let $S(t)=(1-t)^3(1+3t+6t^2)$ for $0\le t\le1$, extended as one to the left and zero to the right. Define
$$M(y)=1-S((y-.88)/.086),\qquad f(y)=\tfrac16(y-1)^3 S((1-y)/.015).$$
With $H_0=X_{0,yyy}(1,u)$, $H_4=X_{4,yyy}(1,u)$ and the required whole third derivative $H_*$ from the fixed-target cuff formula, the corrected upper physical field is
$$Y=X_0+B-M(y)P(u)B+f(y)\big[H_*-H_4+P(u)(H_4-H_0)\big].$$
Use its lower reflection, the identical two cylinders and the same two ambient regularity marks as in the original marked-window family. The additions preserve every cuff two-jet. The identity $Y_{yyy}(1,u)=H_*$ holds as an exact equation for the defined integral field. Both the global target metric and its arclength material coordinate are those of the original $X_0$; the geometry $Y$ is a new tested candidate.

The independent directed outer-waist calculation on 2048 angular cells, including the analytic meridian's radius, yields
$$.49982<\rho<.50547,\qquad 9.99780<\rho_{yyy}<10.34489,\qquad\kappa(u)<-1.07872.$$
Consequently on an entire one-sided annulus sufficiently close to the outer rim, the actual Gaussian curvature of $Y$ and the fixed target's $K_g$ are both positive. In detail, using the full three-jet formula in the native chart gives uniformly in longitude
$$K_Y= -\frac{\rho_{yyy}}{e(1)\rho}(y-1)+O((y-1)^2),\qquad
K_g= -\frac{\rho_{yyy}}{e(1)\rho}(y-1)+O((y-1)^2).$$
The smooth expressions on the shell side and the strictly positive lower coefficient make those one-sided signs uniform. This local statement does not certify the full positive-curvature domain.

**Full physical geometry.** Starting from the exact same 256 fine and 24 coarse spline tables, `released_shoulder_tube.py` encloses all six real jets of this new sum. It evaluates the three angular jets of $n$ and the full vector $H_*-H_4+P(H_4-H_0)$ with interval differentiation and directed integral/primitive bounds, multiplies them by the explicit cutoff jets, and recomputes the unsigned area, shape matrix and both signed end-leaf embeddings. The angular sector is the entire $2\pi/3$. At 4096 meridian and 384 angular cells both sectional pair tests report zero failures. On the two ends the longitude-Jacobian numerators exceed $.08316,.00127$, the first fundamental-minor bounds exceed $.15156,.02940$, and the determinants exceed $.01924,.00231$. The possible upper turning cells have $n_z>.99618$. The unmarked whole-surface diameter upper bound displays $1.258792711$; the two ambient marks increase it by at most $2\,10^{-9}$. Their same ambient reach transfer gives a uniform marked lower radius $252998482002277/2001144500000000>.12642689$. The unchanged outer equilateral triples and marked inner chord provide $\delta_{\rm mat}>.06910$ and $\delta_E>0$.

**Fixed-target audit.** Both shapes evaluated at the same 501 shifted meridian samples and 192 shifted angular samples per $2\pi/3$ sector, with the original 768-angle target integrals and the corrected meridian position evaluation, gave the same observed full Gram maximum $.003249417464883132$ at $y=.8710918164$, outside the changed support. Among 226 sampled positive-$K_g$ latitudes the fourth candidate had negative actual $K$ and mixed radial normal curvature on 18. The new shape removes the 16 outer-tail failures, reducing the count to two at $y=.77927545,.78127146$. The tail maximum $|K-K_g|$ for $y>.96$ drops from $1.6523974$ to $.3192115$. This field is a verified-thickness partial branch repair. The fixed-target tolerance remains outstanding, as does correction of the other positive-curvature region.

**Reproduction.** Use the fourth field's usual original R9009 `WindowField`, evaluated with the analytic meridian integral, to construct `ReleasedField(original, numpy.load(archive), 'n:.88/.966/.015')` from `released_field_provider.py`. Its `jets(y,u)` returns actual physical $x,X_y,X_u,X_{yy},X_{yu},X_{uu}$ in the native rotating frame, ready for separate use with `FixedReference(original)`. A later free correction can keep four zero controls at either end if it needs to retain the new third jets. The directed rerun accepts the original fourth archive and its SHA in the same format as the preceding tube consumer, followed by the literal model, with `--meridian 4096 --angular 384 --block 8`. A default fresh run recreates all interval inputs. The numerical curvature and metric observations are separate from the directed geometry proof.


## Completeness and scope of the geometric proof

The family is the same exact material phase action and two ambient regularity marks as R9009, applied to the new explicitly defined shell. Reflection and the two unchanged cylinders close it with all spatial second traces equal. The positive-width correction is C² across its internal support boundary, and depends continuously on the phase in spatial C². Each unmarked time slice is the same image with a material permutation and a rigid rotation. Thus a full unmarked normal tube at one phase applies to all these images. The two marks are then covered uniformly by the same derivative bounds of their ambient maps.

The interval proof repeats the endpoint-leaf test of R9008 for the new actual six-jet sum. Positivity of both first minor and determinant gives positive I±r II, hence local normal-map regularity throughout the thickness interval. The positive angular Jacobian makes every endpoint leaf a single-valued angular cylinder. The complete radial-section separation test includes its same-half, opposite-half, inner-cylinder and outer-cylinder pairs. With the outward turning tests and cylindrical joining data this proves both endpoint leaves embedded and disjoint. The normal degree argument from R9008 then proves the entire normal interval injective; no radius from an older coefficient field is transferred. The only subsequent transfer is the explicitly bounded ambient deformation introducing the two identical marks, whose global derivative estimates were proved in R9009.

All finite spline controls are interpreted as exact binary rational parameters. The new cutoff endpoints .88,.966,.015 in the mathematical definition are the indicated rationals. Boundary H* is defined by the displayed actual integrals, not by a truncated Fourier series. The tube consumer directly bounds those integrals and their full angular derivatives. The 3072-point primitive in the numerical provider is an evaluator of the same definition; it is not used to infer an exact third-jet identity from floating-point agreement. For any numerical replay, activate meridian_piecewise_evaluator before constructing the field: OuterJet deliberately calls the base Field.jets at the outer cuff, so wrapping only WindowField.jets does not replace that base evaluation.

The outer one-sided positive-K annulus follows from the uniform strict rho3 coefficient and smoothness, without an asserted numerical width. In particular the 501-row count of two remaining failures is only a sampling statement. Added points within 1e−7 of the five target parabolic radii .06041659577,.19662580091,.50006154983,.78312466065,.96802310697 reveal additional thin wrong-sign regions. These do not invalidate the new full geometric tube; they require further actual branch changes at fixed g before convergence can be claimed.

Execute in this session's resonant-torus source directory, with parent the original four-step archive:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python released_shoulder_tube.py "$parent" 253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630 'n:.88/.966/.015' --meridian 4096 --angular 384 --block 8
```

All exact preparation is recreated unless an explicitly verified scratch checkpoint is supplied. The complete 4096×384 run had zero undecided endpoint pairs. The scalar bounds above are outward displayed weakenings of the checked inequalities. No generated arrays or endpoint boxes are committed.

Frozen new sources (dependencies on R9008, R9009 and R9011 remain in the same directory):

- `released_field_provider.py`: `c87175183cb23d74481e0d23cdd606fa3df082f25391e05ec2f5a76e1485d3e2`.
- `forced_outer_jet.py`: `8b1167cf6fddc11488d253e426f0bbfa32ae5142f15f312022a646ec6fd1f6ba`.
- `outer_jet_bounds.py`: `e90116a21a837f50c0e64a51764c2059cac98321647d925d888bc15645a96ec4`.
- `released_shoulder_tube.py`: `2aaf88fe86a483a66d2fb05ef71210770ae256f0b278add3805d28383ee27dc3`.
- `released_tube_factors.py`: `74be179c19516fe72e0aa79e7b1d1f279af1ecc6b17db647f5c6d17ea2c10d72`.
- `forced_outer_release.py`: `c8a34c50d02b6d26f4a11ddc2ff99085cf0a37535435f51e9af098a9755fc387`.
