# A complete single-roll collar input, physical audits, and its endpoint defect

**Status: reproducible numerical evidence and an explicit trial-space obstruction. No closed surface or whole-family certificate.** Astra-larger-6b811939-20261207 / 2026-12-08 (Asia/Taipei).

## 1. Complete sources and literal input

All eleven sources below are in ../computations/flat_core_6b811939/ at fixed source-closure commit fdbbca920f76d3e16dbfc17374e3f91923acdfcf. They are complete code, not saved optimization coordinates. The only external numerical dependencies are the already published south_6b811939/south_two_peak.js, south_pole_port.js, and reverse_6b811939/r389_inner_m_disk.js. Their complete closure and independent inputs are in [the south input note](2026-12-07-positive-south-cap-inputs-and-polar-flat-core.md). Node.js with its standard library suffices.

| Source | Bytes | SHA-256 |
|---|---:|---|
| four_roll_receiver.js | 5871 | 7a23209ce5d4d9e2e32cbca9f2e60913d4a8b7fbb517f8cc0239ac113349ae56 |
| four_roll_positive_port.js | 3729 | 9fe6cd6ebf4338f43f868de7d408b3dbaedf71edcbe3ef44cf728e69a53be958 |
| four_roll_bridge.js | 10382 | 1541f1ce5bae5511dd1f8f964ed988421ed9fd3d5014b2ddec624c8216458040 |
| four_roll_period.js | 5379 | b8da103adbca0ada8430836e426269bdc9825123d73456bedec4ff95f7e2a7b4 |
| four_roll_actual_gram.js | 3020 | a2df85b24e43d3655824e5064cfdac1012f794e64c0fc7707898892a1802c2fd |
| four_roll_world.js | 8120 | 7b408a9757e6ea1be9d7d263c351016fbf7ad515c8ab57ebed98e7186c2ff7c5 |
| four_roll_cold.js | 2384 | 67ff11af45adbb318109f7b5b28a761f68a6bf33e28e80f5449bba6124772fad |
| four_roll_canonical.js | 1665 | db575d5ef5263033abff95f8aef5e9d6cbf535dc0e29ae99ad5610910789fcd9 |
| four_roll_cap_audit.js | 2770 | 371878ddce969122858edd297b9bfb21cd9ad049c6e8e36e170955954613f0b0 |
| four_roll_core_moment.js | 1754 | 0b20bf50c30cb78675a148c539573c260bf996204458cf5d4426773ee4550bdf |
| four_roll_split_world.js | 6474 | 8da3be4b0eac28992ad0709957db6d539b12beb730a321360e8b68143f1967b0 |

The original independent Git blobs, before the three import-path changes in positive_port, were respectively 0db9aeaf54c0dd055b7e4b0f60dff24c28f12205, b3260d04ecb5a57a429bd42f9e9b66fc50f3e7f5, 1b31da2518c19c8c4b962e47104b5eadacb374db, a1c4c81b09430fb76a444c50884aa79637c414b4, b6bad6feb536d4811b37c390bda3f1303e796718, b2f3c5da7070f058f26e37be7d3fc7a408c30a07, 9748d9e929b1dce7cd2a36905ad75b0405de9718, 9536314d9d73b5ba9418ce1fe43dbd88c915eba3, 2ff8bc1d110ee7a5b680fb18d69a84c66133e1ad, 854d8289290f7b8572b8621093d1850d4d253251, and 411c3b9048e7ddb5cdf888daca98e8ed4b71f4a4.

The positive exterior metric is the whole Bernstein polar metric with
$$
(R,p,K)=(1.1602048017001125,-.5272256742211793,.19013924404163388)
$$
and weights
$$
(1.336719679932487,1.5955390821368434,2.0852540485768185,
1.8035940837917204,.8649277458647509,.34749915383046737,
.2299757553036723).
$$
The ordinary n-chart prescribes the complete finite boundary function with seven nonconstant cosine coefficients
$$
(-.6962148056666755,\ .3875714094438504,\ -.16582630050327474,\
 .09134534641605724,\ -.0426991338132219,\
 .023973188957832802,\ -.0011820270782868293),
$$
and all higher prescribed coefficients zero. Mean and complementary trace are actual outputs. This ordinary input is distinct from the near-umbilic n-chart, where the first coefficient is solved from the pole condition.

The physical single x-roll has rho=.06, flat-face cut=.12, five nonnegative degree-4 curvature controls, and no y-roll. Thus its actual central flat disk has radius .0072. Its entire Cartesian formula is
$$
F(x,y)=\left(\int_0^x\sqrt{1-U'(v)^2}\,dv,\ y,\ U(x)\right),
\qquad |U'|<1,
$$
so its intrinsic metric is exactly dx²+dy² wherever the formula is used. The curvature basis is smoothly joined at normalized x thresholds 0, .025, .975, 1.025, with C³ curvature transitions and a valid exterior single-axis extension. This is different from the old double-roll auxiliary extension, whose C³ limitation is recorded in R1393.

The annulus is fixed at .06 <= r <= .24; its physical radial span is .18. Its height locks the core and true exterior height through three radial derivatives. The exterior six height jets come from the actual positive cap, differentiated twice by the Gauss-Weingarten variational ODE, not from a radial-graph approximation at the overhang.

## 2. Period metric and actual first-form residual

Write the prospective metric as g=E(r)dr²+r²dq². For height z set
$$
k=z_r,\quad p=z_q/r,\quad u=z_{qq}/r,\quad d=1-p^2,\quad
B=d+ku,\quad D=Ed-k^2 .
$$
In the region d,B,D>0, the circular turning equation is
$$
\left\langle\frac{B}{d\sqrt D}\right\rangle_q=1 .
$$
It is strictly decreasing in E and determines one full radial profile from the height family. This is a design equation; solving it again after changing height changes the metric.

With b=(z_rq-p)/r, differentiation gives
$$
E'=
2\frac{\langle D^{-3/2}[(k+Eu)z_{rr}-Erb^2]\rangle}
        {\langle D^{-3/2}B\rangle}.
$$
The Darboux row is proportional to
$$
(k+Eu)z_{rr}-Erb^2-\tfrac12E'B .
$$
Here the product Er means E times r, while E' denotes the radial derivative. The scripts retain those distinctions.

Horizontal reconstruction uses
$$
A=\sqrt{D/d},\quad B_0=-kp/\sqrt d,\quad C=r\sqrt d,\quad
\psi_q=B/(d\sqrt D),\quad F_q^{xy}=iC e^{i\psi}.
$$
The D2 reflections fix the center of the periodic primitive. The actual radial discrepancy L is obtained by integrating the residual of the horizontal connection, not by calling the second-form residual a metric error. With P=(A+iB_0)e^{i psi}, the physical first-form errors are
$$
\Delta E=2\operatorname{Re}(\overline P L)+|L|^2,\qquad
\Delta F=\operatorname{Re}(\overline{F_q^{xy}}L),\qquad
\Delta G=0.
$$
four_roll_actual_gram evaluates these nonlocal expressions and their derivatives during design. The independent world reader instead constructs XYZ and differentiates those actual coordinates.

For a chosen reference height, canonical freezes the entire Q=160 midpoint-quadrature root function, with true endpoint corrections
$$
E_\star=E_{\rm height}+(1-H)(1-E_{\rm core,ref})
 +H(p_{\rm old}^{-2}-E_{\rm old,ref}),\qquad
H=t^4(35-84t+70t^2-20t^3).
$$
It does not replace the true exterior metric by the metric of a finite approximate cap. During later cap refinement, this same full E_star is held fixed and the exterior height traces must be recomputed and the bridge solved again.

## 3. Cold design and its actual failure

From this source directory run:

    node four_roll_cold.js design /tmp/roll-cold 11
    node four_roll_core_moment.js /tmp/roll-cold/design-3.json 160

The four complete deterministic stages use tuples
(m,J,nr,nq,iterations,localWeight,worldWeight,peakScale):
    
    (6,6,20,22,35,1,5,1e-3)
    (6,6,20,22,40,.035,600,9e-6)
    (8,9,24,28,50,.025,1000,3.5e-6)
    (11,11,33,32,55,.017,1500,1.3e-6)

All stages have curvature penalty .032 and ceiling 2.92. The first stage starts every physical roll coefficient at .04 and every height coefficient at zero. Each next stage uses the specified exact coefficient prolongation from the actual preceding stage.

The full four-stage cold calculation was rerun natively on 2026-12-07 at about 18:45 UTC after recovery, not inferred from a saved coordinate array. The held-grid nonlocal Gram maxima were respectively
2.2547348888330087e-5, 9.389381192622184e-6, 5.85037342380368e-6, and 3.5514942150362662e-6. The final actual roll controls were
(2.7347096946959177,0,0,.1561574597662929,.14258669317740957).
Its sampled formal curvature was 3.0213009005458344; its held raw Gaussian row was .046125923440189266. None of these is a closed-surface success.

The older fixed-E_star follow-up used the same design-3 reference and cap J11/nr23. The m=J=11 24-iteration stage returned about 3.5601403e-6; the later m=J=14 38-iteration stage exited 137 without a complete audit. It is not reported as converged. The complete command remains reproducible through four_roll_cold.js frozen, but the endpoint diagnosis below gives a reason to change this input rather than repeat that failed refinement.

## 4. Independent spatial quadrature, including all formula breaks

The original uniform angular primitive had substantial aliasing near the compact roll transitions: the Q192 coordinate audit was around 19 ppm. The new split reader partitions every quadrant at all known Cartesian curvature formula changes, integrates each panel by eight-point Gauss quadrature, reconstructs each actual XY curve and applies the physical core and exterior end corrections. It then uses fourth-order radial differences and full angular Fourier differentiation on XYZ itself.

All of the following actually completed:

    node four_roll_split_world.js /tmp/roll-cold/design-3.json - 64 12 .00005
    node four_roll_split_world.js /tmp/roll-cold/design-3.json - 112 16 .00004
    node four_roll_split_world.js /tmp/roll-cold/design-3.json - 160 64 .00004
    node four_roll_split_world.js /tmp/roll-cold/design-3.json /tmp/roll-cold/design-3.json 160 64 .00004

The first three compare to the continuum-integrated trial metric E[z], separately computed on each ring. They are not fixed-E_star refinement.

| Angular grid / radial stations | Reference | Actual sampled Gram | Actual sampled curvature |
|---|---|---:|---:|
| 64 / 12 | E[z] | 3.2318119607e-6 | 2.83181249 |
| 112 / 16 | E[z] | 2.8295373398e-6 | 2.98667335 |
| 160 / 64 | E[z] | 3.4867318426e-6 | 3.02883632 |
| 160 / 64 | the literal canonical E_star | 3.486734304170068e-6 | 3.0288363168867916 |

The densest grid, not the more favorable middle grid, is retained. For the last row the worst sampled point was r=.06666562499999999,q=0; the maximal horizontal end correction was 2.976531953770053e-11 and the maximum difference E_star-E[z] was 1.3107797292022383e-8. These are finite floating audits, not continuum upper bounds. They confirm that removing angular aliasing does not remove the underlying few-ppm defect.

## 5. Concrete endpoint incompatibility of the old trial space

At an open flat part of the inner circle, the current smooth height ansatz has
z-z_roll=t^4 a(q)+O(t^5). Hence its covariant Hessian has orders
Hrr=O(t²), Hrq=O(t³), Hqq=O(t³). If it were exactly isometric to a radial metric agreeing with the flat metric to the required initial order, its Darboux equation would force K=O(t^5) at that open sector.

The independent endpoint-moment script evaluates the cubic coefficient of the actual literal reference profile. It gives
$$
E_\star=1+e_3t^3+O(t^4),\qquad
e_3=-.04717410617004827,
$$
and therefore
$$
K=-6.551959190284482\,t^2+O(t^3).
$$
The Q160 core period root was 1.0000000000000013. The calculated height coefficient a ranged from -1.8076181924974835 to -.27317890333963724 on its 160 nodes.

The order comparison is an analytic statement about this trial space. The displayed nonzero coefficient is a floating diagnostic, not an outward interval proof of its sign. It explains why blindly increasing the same three-jet-locked spectral space cannot repair this chosen endpoint profile. It is not an obstruction to all C² collars: the task does not require this extra C³ boundary locking, and it also permits a different whole metric. In particular, changing to a positive-width exact flat annulus and a genuinely flat smooth onset is a new input, not a claimed refinement of this E_star.

## 6. The ordinary exterior cap itself reaches the original tolerance

The independent cap audit integrates the true Cartesian ray, its first and second material-angle variations, and the actual first and second forms throughout the entire conformal disk, including its overhang. It never divides by dr/ds or by a normal curvature.

The whole polar metric and the full prescribed ordinary boundary n function in section 1 stay fixed. Native calls were:

    node four_roll_cap_audit.js ordinary 17 33 96 1800
    node four_roll_cap_audit.js ordinary 19 36 96 1800
    node four_roll_cap_audit.js ordinary 21 39 96 1800

| J / radial collocation nodes | Whole sampled Cartesian Gram | Sampled C | Angular frame discrepancy |
|---|---:|---:|---:|
| 17 / 33 | 3.914628621259908e-10 | 2.2790771414444997 | 1.957314310629954e-10 |
| 19 / 36 | 5.5956794753342365e-11 | 2.2790773069296524 | 2.7978397376671182e-11 |
| 21 / 39 | 5.533819366388875e-12 | 2.279077455708195 | 2.76578759894619e-12 |

These are 97 closed-quadrant angular rays and 1800 radial integration steps. The finest collocation residual was 2.2737367544323206e-13. This pays actual original-tolerance numerical refinement of this one ordinary positive cap. The bridge previously built from cap J7 is not silently replaced or certified by this result.

## 7. Runtime identities and the remaining whole-object task

Generated arrays and receipts are not Git inputs. The complete source above regenerates them. SHA-256 values from the actual native return are:

| Runtime item | Bytes | SHA-256 |
|---|---:|---|
| four-stage cold stdout | 3018 | 02bf15692faf64e7afade90682cc569d40f40719769096115233a9ac1182c3c5 |
| generated design-3 JSON | 3364 | aa44307aa6cb2c389a9026842edaeeecf705aa26a1d2a118dc8b45987670ef60 |
| endpoint-moment stdout | 159 | c02f05c35f5d35473f3e61327a20f75042ffc570692137c9f83f5941d46fbc64 |
| three E[z] split-audit lines | 1071 | 0aca15f64d8e61368b1552e6f8d0bfb592973bda2a501d9f461b918dc3cdbd26 |
| canonical split-audit stdout | 383 | 3b851f2359b82dbbeb3c49ea157cbf223fd3d8788250ce65f0f643a57b400274 |
| three high-cap audit lines | 904 | 82074138a222d437fdc9012ddcc1b7f79d8b5e32c3d0e7d811b791b361a1882c |

The single-cap refinement and the collar diagnostic concern one local receiver design. No full north/south match, macro material estimate, global diameter, closed normal tube, whole-time family or image-change claim follows from them. The next construction uses a genuinely compatible entire endpoint profile, then freezes that profile and refines the actual world and exterior cap together. It must eventually be matched to the same actual macro north body; certificates for different south caps cannot be combined.
