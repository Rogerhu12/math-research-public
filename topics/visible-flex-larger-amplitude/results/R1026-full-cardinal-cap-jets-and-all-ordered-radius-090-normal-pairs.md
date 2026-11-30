# R1026. Full finite-cap two-jets and all ordered radius-.90 normal pairs

For the uniform \(1/1536\) cardinal representation of both complete R1019 bridged cap disks, with coefficients sampled from their exact physical functions, every material point and phase satisfies \(\|\mathrm{II}\|<1.001\) in the physical orthonormal frame. Every ordered within-cap radius-.90 tangent ball excludes the whole cap interior, and every pair of centers on opposite signed radius-.90 levels has distance at least 1.80. The two different caps and the prescribed middle also obey their mutual surface-normal tests. These are bounds for the given oriented surface normals, including their limits at the rim. The two free shoulders remain outside the assertion. R945 gives \(30.10<D_0<33.20\), so .90 covers the .899 finite audit radius but does not settle the full \(.03D_0\) requirement. All estimates below use the final physical grid once; alternating mesh or ODE models would not prove these claims.

## A real extension of every needed material disk

Write \(z=Z-2\) and \(F(s,z)=Cp(s)+zCE(s)\) at material \(X=s+zC\eta(s)\), up to the fixed translations and reflections. Use the same samples, knots, and cardinal formula as in R1023 and R1024. Extend this **same** expression to the material Euclidean open disk of radius .61 around each original cap point \(p\); no convexity of the complete original material cap disk is required. There \(|z|<6.67\). If a foot's four-node support intersects the steep central clock, then \(|s|\le .5+2h\) and \(|X|<.5+2h+.201(6.67)<1.85\). The original cap point about which the extension was taken has \(|X_p|<2.46\). Its actual initial rim lies before arm coordinate 2.6: there \(X\ge2.6\cos(.020002)>2.59\), with favorable positive longitudinal inward offset. Thus \(|Z_p|<3.05+2.6\sin(.020002)-1.131\cos(.020002)<1.98\). Throughout this extension every support meeting the steep center has \(-4.7<z<.70\). The same argument applies to the roots bracketed by \(|s-X|\le.201|z|\) and gives a unique positive derivative there. Outside the central clock put \(m=8\,2^{-16}<.000123\); on it \(-.401\le\eta'\le0\). Hence \(d=1+z(C\eta)'>.719\) everywhere on the extension. When \(z<0\) and the steep clock participates, \(d>1-4.7m\).

Use \(K=.95,\ M=.401\) from R1024. The normalized derivative weights \(a/d\), \(a=1+z\eta'\), are at most 2.90 on this extension (positive \(z\) gives \((1+.70m)/.719<1.40\); negative \(z\) gives \((1+4.7M)/(1-4.7m)<2.90\)). Away from the center their ratio is less than 1.002. R1024's actual pair-integral estimates with 2.90 in place of 2.61 give \(\|J^{\mathsf T}J-I\|<4.0\,10^{-7}\) throughout each extension. In particular \(1-10^{-6}<s_{\min}(J)\le s_{\max}(J)<1+10^{-6}\).

## Bounding the *whole* second derivative on this extension

Write \(V=F_X,\ \bar\eta=C\eta,\ B=(CE)'-(C\eta)'V\). The exact formulas are
\[
 F_{XX}=[C''p+z C''(E-\eta V)]/d^2,\quad
 F_{XZ}= B/d-\bar\eta F_{XX},\quad
 F_{ZZ}=\bar\eta^2F_{XX}-2\bar\eta B/d.
\]
Here the standalone \(V\) in \(C''(E-\eta V)\) is the single vector already evaluated at the point. For all cells, \(|B|\le M(3hK)\), since it is the derivative-measure average of \(\eta'(T-V)\) on diameter \(3h\). Where all samples are in the central plane, the physical surface is a translated plane and the Hessian vanishes identically. Where the derivative support is confined to the other pieces we use \(|\eta'|\le m\). The second derivative of the cubic is the linear interpolation of the two second differences divided by \(h^2\). Applied to \(p\), each is a positive unit triangular averaging kernel on \(p''=T'\), so its norm is at most \(K\). Applied to \(E-\eta V\), each is the difference of adjacent first divided differences divided by \(h\). Its norm is at most \(2m(3hK)/h=6mK\). Consequently, on every such cell,
\[
       |F_{XX}|\le K(1+6.67(6m))/(1-6.67m)^2<.957 .
\]
There is no need to bound an \(\eta''\) across a short stop.

For completeness the two cells at either junction of the shortened central gap require a separate calculation. Each of \(-.5,.5\) is an actual lattice knot. Use local coordinate \(t\) increasing from the central flat portion into the adjoining real spherical lobe. Constant sign changes in the longitudinal parameter and frame preserve the following norms. Subtract the affine center position and write \(T_0\) for the unit tangent common to the two sides, with the appropriate orientation. Set \(A(t)=p(t)-p(0)-tT_0,\ H(t)=E(t)-E(0)-(\eta(t)-\eta(0))T_0\). Both are zero on the flat side. On \(0\le t\le2h\),
\[
 |A''(t)|\le K S(\min(t/e,1)),\quad
 H'(t)=\eta'(t)(T(t)-T_0),\quad e=.001,\quad
 S(v)=10v^3-15v^4+6v^5 .
\]
This is the actual eased rise at the inner end of either transported lobe, including the factor \(1-\nu/A_{\rm angle}\le1\) when present. In particular \(|H'|\le 2mhK\), \(|C'H|\le 2mhK,\ |C''H|\le4mK\).

Let \(Q(t)\) be the double primitive from zero of \(S(\min(t/e,1))\). Here \(e/h=1.536\); \(Q(h)/h^2\) lies between .063 and .067, \(Q(2h)/h^2=2-1.536+1.536^2/7<.802\), and \([Q(2h)-2Q(h)]/h^2<.676\). For the first value one may use \(v=h/e=125/192\) and \(Q(h)/h^2=v^3/2-v^4/2+v^5/7\). Similarly the actual *first* primitive on the negative flat-side central slope gives \(|\eta(-h)-\eta(0)|<.28Mh\) and \(|\eta(-2h)-\eta(0)|<(2-.768)Mh<1.24Mh\). These estimates use the quintic stop, not an infinite rate bound at the central rim.

* On \(0\le t\le h\) the four nodes are \(-h,0,h,2h\). The two adjacent positive triangular kernels give \(|C''A|<.68K\). Its first derivative has weights at most .75 on \([0,h]\) and .5 on \([h,2h]\); hence \(|C'A|<(.75(.067)+.5(.802))Kh<.452Kh\). The negative-side secant has weight at most .5. The other secants use \(|\eta'|\le m\). Thus \(|C'\eta|<.5(.28M)+m<.057,\ |C''\eta|\le(.28M+3m)/h<.113/h\). For negative \(z\), \(|V-T_0|\le(.452+2(4.7)m)Kh/(1-4.7m)<.454Kh\). Substitute in the identity \(d^2F_{XX}=C''A+z C''H-z(C''\eta)(V-T_0)\) to get \(|F_{XX}|<(.68+4.7(4m)+4.7(.113)(.454))K/(1-4.7m)^2<.926K\). For positive \(z\le.70\), \(d>1-.70(.057)>.960\), and the same formula gives \(<.80K\).
* On \(-h\le t\le0\) the only active node is \(h\). Therefore \(|C''A|<.067K,\ |C'A|<.034Kh,\ |C''\eta|<(1.24M+2(.28M)+3m)/h<.723/h\). For negative \(z\), \(|V-T_0|<.036Kh\) and the same expression is \(<.20K\). For \(0\le z\le.70\), \(d>.719,\ |V-T_0|<.048Kh\), giving \(<.19K\).
* Cells on the other sides of these two are already in the flat or small-\(\eta'\) cases. The two derivatives at common knots are the matching ones of this same cubic \(C^2\) surface.

For a unit material direction the full vector Hessian is bounded by
\[
 M_2=(1+.201^2)(.957)+(1+2(.201))(.401)(3hK)/.719<.998 .
\]
Indeed the coefficients of the leading vector \(F_{XX}\) make the rank-one form \((1,-\bar\eta)^{\mathsf T}(1,-\bar\eta)\); the symmetric form carrying \(B/d\) has operator norm at most \(1+2|\bar\eta|\). Polarization, or application of this bound to every real unit target vector, gives the same bilinear operator bound for two distinct input directions. We henceforth use the conservative \(M_2\le1\). The physical orthonormal-frame principal norm is at most \(.998/(1-4.0\,10^{-7})<1.001\), and \(|Dn(v)|\le1.000002|v|\) throughout the extension by the differentiated normal equations.

## Uniform comparison with the ideal signed-level graphs at the same material point

At a finite foot \(s\), subtract the affine function \(p(s)+(\xi-s)T(s)\) before applying the value weights. Subtract also \((\eta(\xi)-\eta(s))T(s)\) from \(E(\xi)-E(s)\), using \(E'=\eta'T\). This bounds the finite position difference from the ideal at its old foot, *after removing* the longitudinal shift \(\Delta X\,T(s)\), by \(K(1+|z|M)h^2/6\), where \(\Delta X=z[C\eta(s)-\eta(s)]\). On the actual material disk, the steep clock implies \(-3.96<z<-.04\); outside it the much smaller \(m\) suffices. Therefore \(|\Delta X|\le3.96M h/\sqrt3<.00060\). Move the ideal field to the actual same \(X,Z\). Its exact material \(X\) derivative is \(T\), and its variation along that line is at most \(K/.9992\). This costs a further \(K(\Delta X)^2/(2(.9992))\). The two primary positions differ by less than \(\epsilon_P=4\,10^{-7}\).

At the original foot \(s\) we have \(|V-T(s)|\le K\sqrt{2.61/3}\,h<.000579\) and \(|F_Z-D(s)|\le2Mh/\sqrt3+.201(.000579)<.000419\). The cross product difference is at most their sum plus their product. Normalization adds at most \(3.5\,10^{-7}\) by the actual metric area bound in R1024. Taking the ideal unit normal at the same shifted \(X\) costs another \((.95/.9992)(.00060)\), using \(|n'|<.95\) from its true spherical trace. We may take \(\epsilon_n=.00160\) for the unit-normal difference at the same material point. The ideal spatial points and their associated level graphs lie in the common open horizontal slab of R1019. No interpolant of unit normal values replaces the derivative-defined finite normals.

## All pairs with finite chord at least .08

Let \(d=P-Q,\ell=|d|\) and \(w=|n_P-n_Q|\) on the ideal cap; hats denote the finite cap. For either ordered tangent test, the ideal radius-one inequality gives \(\ell^2\ge2|d\cdot n_P|\). For the two opposite signed centers, for either order of the points R1019 likewise gives
\[
       \ell^2\pm2d\cdot(n_P+n_Q)-w^2\ge0 .
\]
At \(r=.90\) the ideal corresponding squared center clearance beyond \(4r^2\) is therefore at least \(.10\ell^2+.09 w^2\). This interpolation identity retains the normal-difference term needed for the finite perturbation.

The error in \(d\) is at most \(8\,10^{-7}\), and the errors in either the sum or the difference of normals are at most .00320. For the squared opposite-center test the total possible loss is bounded by
\[
 (2\ell+8\,10^{-7})8\,10^{-7}
       +1.80[2(8\,10^{-7})+.00320\,\ell]
       +.81[2(.00320)w+.00320^2] .
\]
Completing the square in \(.09w^2-.005184w\) costs less than .000075. The resulting lower bound is positive for all \(\ell\ge .08-8\,10^{-7}\) (at the lower endpoint the remaining margin exceeds .00008 and the bound is increasing). For the ordered tangent ball use only the comparison of a single normal: the slack \(.10\ell^2\) exceeds \((2\ell+8\,10^{-7})8\,10^{-7}+1.80[8\,10^{-7}+.00160\ell]\) on the same range. This proves both signs and all such pairs, irrespective of which modules contain the two materials.

## Short finite chords and the actual projected graph

Let \(|\widehat P-\widehat Q|<.08\). On the unoffset ideal cap use the two extended individual graphs and their exact central-plane overlap in the R1019 slab. Inverting horizontal projection on that global graph stretches lengths by at most \(1/\cos(1.25)<3.18\), since \(|n_y|\ge\cos(1.25)\). The graph has Euclidean material metric and the two inverse material coordinates agree in the flat overlap. A straight projected segment between the two ideal points stays in this slab, even when its material lift travels outside the original finite disk boundary. Its material length bounds the distance \(L\) between the original \((X,Z)\) labels. Thus \(L\le3.18(.08+8\,10^{-7})<.255\); we may use \(L<.257\). The actual finite material points have those same labels.

On any straight *material* segment of length \(l\) in one of our radius-.61 extensions, write \(\gamma\) for the finite image in its actual Cartesian metric. We know \(|\gamma'|^2\ge1-4.0\,10^{-7}\) and \(|\gamma''|\le1\). The two-copy variance identity for its integrated velocity gives
\[
 |\gamma(l)-\gamma(0)|^2 \ge (1-4.0\,10^{-7})l^2-l^4/12 .
\]
At either end, integration after subtracting its initial tangent gives \(|(\gamma(l)-\gamma(0))\cdot n(0)|\le l^2/2\). For \(0<l\le.857\), \(1-4.0\,10^{-7}-.857^2/12>.90\). Hence both of the radius-.90 tangent balls strictly exclude the other endpoint of any such segment. This already treats the short-chord tangent test.

For the opposite centers, take the material disk of radius .60 about \(\widehat P\) inside its actual extension. Project the surface in this disk to the fixed tangent plane of \(\widehat P\). If its initial linear map is \(J_0\), the derivative of the projected map differs everywhere from \(J_0\) in operator norm by at most .60. Since \(s_{\min}(J_0)>1-10^{-6}\), integration along straight segments gives injectivity and a nonsingular derivative. On any material radial unit direction \(v\), measuring along the initial unit projected direction \(J_0v/|J_0v|\), the boundary displacement is greater than .56. Indeed the scalar product of the actual velocity at radius \(t\) with \(J_0v\) is at least \(1-4.0\,10^{-7}-t^2/2\), using \(|J_tv-J_0v|\le t\) and the squared speed bound for both vectors. Integration to .60 and division by \(|J_0v|\le1+10^{-6}\) gives \(>.56\). The image of this disk consequently contains the round projected disk of radius .56 about its center: the projection is an injective local diffeomorphism and its boundary misses the closed .56 disk. Thus the finite surface is a genuine single graph over that entire projected disk.

For \(0\le b\le r\), the projected distance of \(\widehat Q-b\widehat n_Q\) from the center of this tangent plane is less than \((1.000001+.90(1.000002))L<.489\). This uses the normal derivative along the straight material segment and \(\widehat n_P\) perpendicular to that plane. By consistent normal orientation this moving point goes below the graph just after \(b=0\). It cannot return to it: every matching graph point belongs to the same radius-.60 material disk, so its material distance to \(\widehat Q\) is below \(.60+.257=.857\); the segment remains in the convex **extension**. The strict tangent-ball test just proved forbids a graph point \(\widehat Q-b\widehat n_Q\) with \(0<b\le r\). Meanwhile \(\widehat P+r\widehat n_P\) is above the graph. The projected segment joining those two centers stays within .489 of the chart center. It must cross the graph, by continuity of signed graph height. The crossing point is at distance at least \(r\) from each sphere center by the two material tangent-ball estimates from \(\widehat P\) and \(\widehat Q\) (equality at an identical material endpoint is harmless). Their center distance is therefore at least \(2r\). Reversing the signed normal orientation or interchanging \(P,Q\) gives the other order. This proof handles boundary points without a convex-material-cap assumption.

## Separate prescribed pieces and remaining scope

Each finite physical cap point differs in axial location from its corresponding ideal point by at most \(4\,10^{-7}\). The ideal signed excursion is \(<3.20\); the two opposite caps therefore have axial separation \(>2(.03+6.453-3.20)-8\,10^{-7}>4r\). Both mutual tangent and opposite-ball tests follow. For cap versus prescribed middle the axial separation is \(>6.453-3.20-4\,10^{-7}>3.25\), and the middle surface normal has zero axial component. Offsetting the cap center can reduce this separation by at most \(r\), so the opposite centers remain more than \(2r\) apart; tangent tests are immediate. This gives no estimate on contacts with arbitrary free shoulder points, which are part of the Run126 full computation.

All uniform mathematical assertions above concern the actual fixed representation applied to exact samples. The computed ODE and stored coefficients have authentic whole-array identities and evaluated six-jets, whereas an all-coefficient roundoff enclosure was not assumed. R1024 gives a sufficient small coefficient error for the first metric derivatives. A measured finite second form or a tolerance declaration alone does not transfer this whole-pair proof to arbitrary computed arrays.

Sources. R945 Git 9ac8a92d281f809d67d2c71c694a4fcf2c096716; the original ideal cap levels in R1019 Git aedd4d43695db80b5d57c6d0c889887af141be8c; R1023 Git 6f9a0239906327d02dc63ab8577bd120f6baa380; R1024 Git be9d85922d77ebb4e940aa55bbe3e31a8902c323. Run126 cap source Git 62133c010deee39f66e16c8f1ac42b8c19e188f9.
