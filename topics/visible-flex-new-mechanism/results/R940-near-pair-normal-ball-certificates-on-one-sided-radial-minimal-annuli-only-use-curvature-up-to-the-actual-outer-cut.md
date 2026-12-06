# Near-pair normal-ball certificates on one-sided radial minimal annuli only need curvature up to the actual outer cut

This note records a localization of the existing normal-ball comparison lemma. It permits use of a complete explicit comparison immersion to obtain short curves without charging the curvature of remote portions that no shortest connecting geodesic can visit. The conclusion concerns pairs in the selected patch; it does not control distances to other pieces of a proposed closed surface.

## Geodesics remain between the waist and the larger endpoint

Let
\[
 g=ds^2+R(s)^2du^2,\qquad u\in\mathbb R/(2\pi\mathbb Z),
\]
be a complete smooth metric on a cylinder, with \(R>0\), \(R_s<0\) for \(s<0\), \(R_s=0\) at \(s=0\), and \(R_s>0\) for \(s>0\). Take two points with \(s_1,s_2\ge0\). Completeness supplies a length-minimizing geodesic. In any angular lift its equation is
\[
 s''=R(s)R_s(s)(u')^2 .                                      \tag{1}
\]
An interior maximum of \(s\) above \(\max(s_1,s_2)\) would have \(R_s>0\), \(s'=0\), and \(u'\ne0\) for a regular geodesic, hence \(s''>0\), a contradiction. An interior minimum below zero similarly has \(s''<0\), also a contradiction. Thus every minimizing geodesic satisfies
\[
 \boxed{\,0\le s\le\max(s_1,s_2)\,}.                          \tag{2}
\]
The geodesic may leave a patch whose inner boundary is \(s>0\), but it cannot go past the waist or outside its largest endpoint radius. Reflecting the coordinate gives the identical statement for endpoints on the negative half: \(\min(s_1,s_2)\le s\le0\). Thus the localization also applies to a patch traversed outward along the other real branch.

Suppose the complete cylinder has a smooth immersion in Euclidean three-space, possibly with self-intersections away from the patch. If its two principal curvatures have magnitude at most \(B\) only on
\[
 0\le s\le s_{\rm cut},
\]
then every minimizing geodesic connecting patch points in \(0\le s\le s_{\rm cut}\) has spatial acceleration at most \(B\). A larger curvature on the unused remainder of the complete immersion is irrelevant to this assertion. The comparison curve has the actual initial tangent plane and normal at its first endpoint, so it may be used for the ordered normal-ball test even if that comparison curve passes through a portion omitted from a future assembly.

## Applying the already proved near-pair test

For normal-ball radius \(r>0\), the existing
[geodesic comparison lemma](R939-the-circulation-of-a-prescribed-isometric-position-form-measures-its-uniform-distance-from-one-physical-primitive-on-both-hard-caps.md)
has threshold
\[
 L_*(B,r)=\frac{2\pi-2\arcsin(Br)}B,\qquad Br\le1.
\]
For any pair whose connecting geodesic has length below this threshold, its endpoint lies outside both open radius-\(r\) normal balls based at the first endpoint.

Only (2) and the curvature on the confined region are needed to invoke that lemma here. One does not have to establish a bound on the entire complete immersion. A separate far-pair chord estimate can cover the remaining pairs. Positive short chords and nonzero far chords also give injectivity of the selected patch. These are tests on the patch itself, not a proof of its clearance from an adjoining cap or transition.

For a patch with \(R\le R_{\max}\), the path linear in \((s,u)\), using the shorter angular difference, has length at most
\[
 \sqrt{(s_2-s_1)^2+R_{\max}^2|\Delta u|^2}.
\]
It stays between the endpoints. This gives an explicit upper bound for the minimizing geodesic even though that geodesic is allowed to approach the waist.

## The actual radial minimal family

For the explicit data \(g_W(z)=z^m\) and \(\omega=c z^{-k-1}dz\), let \(0<k<2m\). With \(t=\rho^{2m}\), the actual circumferential radius is
\[
 R=\frac c2\rho^{-k}(1+t),\qquad
 p=R_s=\frac{-k+(2m-k)t}{1+t}.
\]
The entire parameter cylinder is complete: its radial length diverges both as \(\rho\downarrow0\) and as \(\rho\uparrow\infty\). Its unique waist is \(p=0\), and \(p\) increases strictly from \(-k\) to \(2m-k\). Set
\[
 D(p)=(p+k)(2m-k-p).
\]
The exact identities are
\[
 \frac{dp}{ds}=\frac{D(p)}R,\qquad
 \frac{d\log R}{dp}=\frac p{D(p)},\qquad
 \kappa_\pm=\pm\frac{\sqrt{D(p)}}R,\qquad
 \frac{d\log|\kappa_\pm|^2}{dp}
 =\frac{2(m-k)-4p}{D(p)} .                                  \tag{3}
\]
Consequently, if \(m>k\) and \(0\le p\le p_{\rm cut}<(m-k)/2\), the confined curvature maximum is precisely the outer-cut value
\[
 B=\frac{\sqrt{D(p_{\rm cut})}}{R(p_{\rm cut})}.              \tag{4}
\]
Charging the maximum at the much more distant \(p=(m-k)/2\) is unnecessary for pairs in this one-sided patch.

For example, the already proposed \(m=4,k=1\), \(p\le1\) patch has increasing curvature all the way to its outer cut. A distinct possible input \(m=5,k=1\), \(p_{\rm cut}=3/10\), has
\[
 B\le\frac{\sqrt{1131/100}}{86/25}<1
 \quad\hbox{whenever }R(p_{\rm cut})\ge86/25 .
\]
The last inequality is the rational comparison \(1131/100<(86/25)^2\). This is a curvature price and a new possible patch, not a claim that it has already been inserted into a closed surface.


## A fully specified distinct patch with a whole open unit normal strip

There is a concrete new member for which the localized estimate closes every pair analytically. Set \(m=5,k=1\), fix the waist radius
\[
 R(0)=86/25,
\]
and take the closed patch \(1/100\le p\le3/10\), with the entire angular circle. Equivalently, the waist is at \(\rho_0=9^{-1/10}\), and choose
\[
 c=\frac95\,\frac{86}{25}\,9^{-1/10}.
\]
The relation \(R(0)=c\rho_0^{-1}(1+1/9)/2\) checks this scale exactly.

Here \(D=(p+1)(9-p)\ge9\) on \(0\le p\le3/10\), so
\[
 R(p)\le\frac{86}{25}\exp(p^2/18)
 \le\frac{86}{25}e^{1/200}
 <\frac{86}{25}\frac{200}{199}<\frac72 .
\]
On the entire region which its connecting geodesics can visit,
\[
 |\kappa_\pm|^2\le\frac{1131/100}{(86/25)^2}
 <(49/50)^2.
\]
Thus use \(B=49/50\) and normal-ball radius one. The radial arc-length span of the larger waist-to-cut region is at most
\[
 \int_0^{3/10}\frac{R}{D}\,dp<7/60 .
\]

For the shorter angular difference \(|\Delta u|\le1\), the connecting path above has length less than
\[
 \sqrt{(7/60)^2+(7/2)^2}.
\]
This is less than \(25/7\), which in turn is less than \(L_*(49/50,1)\). Indeed \(\arccos(49/50)>1/5\), since \(\cos(1/5)>1-(1/5)^2/2=49/50\), and the elementary bound \(\pi>31/10\) gives
\[
 L_*(49/50,1)
 =\frac{\pi+2\arccos(49/50)}{49/50}>\frac{25}{7}.
\]
The existing near-pair lemma therefore treats this entire continuous set.

For \(1\le|\Delta u|\le\pi\), write the actual horizontal position as
\[
 X_h=-A(\rho)e^{iu}-B_9(\rho)e^{9iu},\qquad
 A=\frac{c}{2\rho},\quad B_9=\frac{c\rho^9}{18}.
\]
Throughout the patch,
\[
 A=\frac{R(9-p)}{10}\ge\frac{3741}{1250},\qquad
 \frac{B_9}{A}=\frac{p+1}{9(9-p)}\le\frac{13}{783}.
\]
For any two positive amplitudes \(A_1,A_2\),
\[
 |A_1e^{iu_1}-A_2e^{iu_2}|
 \ge(A_1+A_2)|\sin(\Delta u/2)|.
\]
Subtract the two ninth-harmonic terms. The actual spatial chord is at least its horizontal projection, and hence is greater than
\[
 \frac{2\cdot3741}{1250}
 \left(\frac{23}{48}-\frac{13}{783}\right)>\frac{11}{4}>2 .
\]
Here \(\sin(1/2)>23/48\) is its first nontrivial alternating Taylor lower bound. Both opposite unit normal balls are therefore clear for every far pair as well.

Near pairs have positive chords by the same geodesic comparison, and far pairs have chords greater than \(11/4\); the patch is embedded. Its whole open normal strip is one-to-one. To check the latter directly, suppose
\[
 X(q)-X(p)=hN(p)-kN(q),\qquad |h|,|k|<1 .
\]
The two ordered normal-ball inequalities give
\[
 |N(p)\cdot(X(q)-X(p))|,\ |N(q)\cdot(X(q)-X(p))|
 \le |X(q)-X(p)|^2/2 .
\]
Taking the dot product with the displayed difference implies
\[
 |X(q)-X(p)|^2
 \le (|h|+|k|)|X(q)-X(p)|^2/2,
\]
so the chord is zero; injectivity of \(X\) then gives \(p=q\) and \(h=k\).
The strict curvature bound also gives a nonsingular normal-strip differential.

This proves a real smooth embedded annulus with a complete open unit normal strip, not merely a finite grid certificate. No numerical geometry evaluation is needed for this example. Because the annulus has boundary, the statement is deliberately about this normal strip and its ordered normal balls; the reach and clearance of a future complete closed surface still require its other pieces.


## A longer real patch on the opposite branch

The same localization proves a second concrete input, now traversed outward along the negative branch. Set \(m=6,k=1\), waist radius
\[
 R_0=167/50,\qquad
 c=\frac{11}{6}\frac{167}{50}\,11^{-1/12},
\]
and use the entire angular circle and \(q=-p\in[1/100,4/5]\). On the larger waist-to-cut interval \(0\le q\le4/5\),
\[
 D=(1-q)(11+q)\ge59/25,\qquad
 \left(\frac{R(q)}{R_0}\right)^{12}
 =\frac1{1-q}\left(\frac{11}{11+q}\right)^{11}.
\]
The actual radius increases with \(q\). At the final cut the exact rational comparison
\[
 5(55/59)^{11}<(180/167)^{12}
\]
therefore proves \(R<18/5\) on the whole interval. Its actual curvature decreases away from the waist, so
\[
 |\kappa_\pm|\le\sqrt{11}/R_0<199/200.
\]

A connecting minimizing geodesic stays between the waist and the more negative endpoint. The radial arc span is bounded by
\[
 \int_0^{4/5}R/D\,dq < 72/59.
\]
For the shorter angular difference at most \(4/5\), its length is less than
\[
 \sqrt{(72/59)^2+(72/25)^2}<660/199<L_*(199/200,1).
\]
The last inequality follows from \(\pi>31/10\) and
\(\arccos(199/200)>1/10\), as in the preceding example.

For farther pairs, the first horizontal amplitude is at least
\[
 A=\frac{R(11+q)}{12}\ge1837/600 ,
\]
and the eleventh-harmonic amplitude has ratio at most \(1/121\) to it. The same exact difference estimate, with
\(\sin(2/5)>146/375\), bounds the actual chord below by
\[
 2\frac{1837}{600}\left(\frac{146}{375}-\frac1{121}\right)
 >23/10>2.
\]
Thus every ordered opposite unit normal ball is clear on this entire real patch, and the same injectivity argument gives its complete open unit normal strip. The four rational comparisons in this paragraph were actually checked with exact integers at 2026-12-06 03:21:36 UTC; no geometry grid was evaluated.

At the last cut the height amplitude is
\[
 C/R=\sqrt{59/25}/30,
\]
rather than the larger value at the waist. This supplies a different explicit starting patch for the full construction. Its interactions with a static outer shell and a rotating cap, all true end registrations, the initial diameter and its connecting pieces have not been inferred from this within-patch certificate.

## The nonplanar-mouth price remains

For \(k=1\) the explicit latitude has horizontal modes 1 and \(2m-1\), and vertical mode \(m-1\). Its vertical amplitude is
\[
 C=\frac{c}{m-1}\rho^{m-1},\qquad
 \frac C R=\frac{\sqrt{(p+1)(2m-1-p)}}{m(m-1)}.              \tag{5}
\]
Reducing this amplitude by changing \(m\) changes the real input and the normal-ball constants; it is not a material relabeling. It can lower the necessary length of a later transition to a planar opening, but never supplies that transition by itself. The topological
[essential-interface obstruction](R940-every-simple-essential-boundary-of-a-nonaxisymmetric-radial-minimal-annulus-meets-asymptotic-directions.md)
still applies: this family has at least \(2|m-k|\) asymptotic tangencies on every simple essential boundary. The whole initial diameter, fixed-metric matching, actual finite end pose and clearance from all other pieces remain separate requirements.


## A genuinely tilted one-wave return with radius-1.1 normal strip

**Proved, new input.** Set \(m=2,k=1,R_0=2\) and retain the whole angular annulus
\[
             .01\le q=-R_s\le .20,\qquad u\in\mathbb R/2\pi\mathbb Z .
\]
It has the explicit single-valued minimal immersion
\[
 \rho^4=\frac{1-q}{3+q},\quad c=3^{3/4},\qquad
 X_h=-\frac c2\left(\rho^{-1}e^{iu}+\frac{\rho^3e^{3iu}}3\right),
 \quad X_z=c\rho\cos u ,
\]
with unit normal
\[
 N_h=\frac{2\rho^2}{1+\rho^4}e^{2iu},\qquad
 N_z=\frac{\rho^4-1}{1+\rho^4}.
\]
Every two ordered surface points satisfy both signed normal-ball inequalities of radius \(11/10\). The open normal map
\((p,t)\mapsto X(p)+tN(p)\), \(|t|<11/10\), is one-to-one and regular on the entire retained annulus. This statement does not assert that any prescribed hard pieces can be joined to it or that a closed completion exists.

The complete comparison metric has
\[
 \frac{R(q)^4}{2^4}
     =\frac1{1-q}\left(\frac3{3+q}\right)^3,\qquad
 D(q)=(1-q)(3+q),\quad
 \kappa_\pm=\pm\frac{\sqrt{D(q)}}{R(q)} .
\]
On \(0\le q\le1/5\), \(R\) increases, \(D\) decreases, and
\[
 R<101/50=2.02,\qquad
 |\kappa_\pm|\le\sqrt3/2<87/100,\qquad
 \Delta s\le\frac{(101/50)(1/5)}{64/25}=\frac{101}{640}.
\]
The radius bound follows by taking fourth powers:
\(R(1/5)^4/2^4=16875/16384<(101/100)^4\).
The confined-geodesic argument proved above allows this entire waist-to-cut comparison region and uses no more remote curvature.

For the shorter angular difference \(\alpha\le21/10\), the straight path in the comparison rectangle gives
\[
 d_g(p,q)^2\le(101/640)^2+(2121/500)^2<(17/4)^2.
\]
Put \(B=87/100\) and \(r=11/10\). Since
\[
 Br=.957<1-(.29)^2/2=.95795\le\cos(.29),
\]
we have
\[
 L_*(B,r)
 =\frac{\pi+2\arccos(Br)}B
 >\frac{3.14+.58}{.87}
 =\frac{124}{29}>\frac{17}{4}.
\]
The near-pair normal-ball lemma therefore proves both ordered signs for every such pair, including distinct radially separated points at the same angle.

For \(\alpha\ge21/10\), write \(A=c/(2\rho)\) and \(B_3=c\rho^3/6\). On the retained branch \(A\ge3/2\) and \(B_3/A\le1/9\). For unequal radial points the first harmonic obeys
\[
 |A_1e^{iu_1}-A_2e^{iu_2}|\ge(A_1+A_2)\sin(\alpha/2),
\]
whereas the third-harmonic difference is at most \(B_{3,1}+B_{3,2}\).
Consequently the actual spatial chord satisfies
\[
 |X(p)-X(q)|
 \ge3\{\sin(21/20)-1/9\}
 >3\{21/20-(21/20)^3/6-1/9\}
 =\frac{107417}{48000}>\frac{11}{5}=2r .
\]
This proves both radius-\(r\) ball inequalities for every remaining pair. The strict curvature bound gives normal-map regularity. If two normal fibers met at distances \(|s|,|t|<r\), writing their nonzero point difference as \(d=sN_p-tN_q\) and applying the two ball inequalities would give
\[
 |d|^2\le\frac{|s|+|t|}{2r}|d|^2<|d|^2 .
\]
Thus distinct fibers cannot meet; the near/far inequalities also exclude a coincident pair of distinct surface points.

At the comparison waist the actual material circle is
\[
 X(u)=\left(-\frac32\cos u-\frac16\cos3u,\
            -\frac32\sin u-\frac16\sin3u,\
             \sqrt3\cos u\right).
\]
Its first harmonic lies in the plane spanned by
\((-3/2,0,\sqrt3)\) and \((0,-3/2,0)\), which makes an angle
\(\arctan(2/\sqrt3)\) with the horizontal plane. The third harmonic remains part of the actual nonplanar curve. This supplies a smaller true patch with a large first-harmonic inclination, distinct from the previous nearly horizontal five-wave input. It has two asymptotic zeros on each material circle; no condition on the missing bridges has been discarded.

The six rational comparisons in this argument were executed at 2026-12-06 04:51:04 UTC. The new physical placement search must still test the global interior/exterior ball orientations and the full closed diameter. The earlier [interior-ball exclusion](R940-interior-rolling-balls-exclude-the-distant-lower-support-point-from-every-thick-closed-completion.md) is not bypassed by a large normal strip on this smaller open piece.
