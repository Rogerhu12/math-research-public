# R1830. Intermediate polar second forms of rank one and four complete whole-movie tests

A zero Gaussian curvature at a pole permits a nonzero rank-one second fundamental form. The earlier polar models had kept the whole second form zero. This result introduces an actual spatially $C^2$, strongly time-continuous polar construction with rank one at intermediate times, and records four complete whole-sphere optimization attempts using it.

## Positive polar amplitude

Use the actual two/eight-mode Jacobi input and affine map from R1759 and R1763. Write $r=H/G$, $z'=L/G^2$, and let $f>0$ be the second-mode Jacobi field. Its equations are
$$
 H''=D H,\qquad G''=(D-B)G,\qquad f''=(D-4B)f.
$$
All three functions have the positive initial value one and derivative zero. The positive $H,G$ on the actual input are those established for the endpoint construction. Put
$$
 u=G'/G,\qquad v=H'/H,\qquad p=f'/f,\qquad
 w=u-\tfrac34v-\tfrac14p .
$$
A direct subtraction of the Riccati equations gives
$$
 w'+(u+\tfrac34v+\tfrac14p)w=\tfrac3{16}(v-p)^2,\qquad w(0)=0.
$$
Since $v'(0)-p'(0)=4B(0)\ne0$, the integrating-factor formula makes $w(y)>0$ for every $y>0$. The actual vertical second-mode amplitude
$$
                  A(y)=\frac{e_2H(y)f(y)w(y)}{L}
$$
is consequently positive there. This settles the square-root branch used below, including the finite annular transition.

Subtract the pole height and put
$$
 h_0(y)=z(y)-z(\infty)=-L\int_y^\infty G(s)^{-2}\,ds<0.
$$
Let $\phi(t)=\psi-\pi t/2$, and choose a nonnegative smooth coefficient
$\kappa(t)=\kappa_{\max}\sin(\pi t)$ on $0\le t\le1$.
The spatial window is zero for $y\le.65$, one for $y\ge1.8$, and the usual quintic smoothstep between these levels. Write $\widehat\kappa$ for its product with $\kappa(t)$. Define
$$
 d=-\tfrac12\widehat\kappa r^2,\qquad
 C=\sqrt{A^2+2h_0d+d^2}.
$$
The radicand is at least $A^2$, since $h_0d\ge0$. Starting with the exact phase-rotated endpoint ansatz $X+Y_{\phi(t)}$, add to its vertical coordinate
$$
                   d+(C-A)\cos(2q+2\phi).
                                                        \tag{1}
$$
On the transition this has a positive smooth square-root branch. At the two ends of the window the values and first two meridian derivatives match. At $t=0,1$ the addition vanishes and the original two endpoint maps are recovered.

## A true horizontal correction at the pole

Let $\zeta$ be the physical horizontal tangent-plane coordinate. For the fixed affine parameter $\epsilon$ put
$$
 u_\phi=\left(\frac{\sin\phi}{1+\epsilon},\,\cos\phi\right),\quad
 s_\phi=|u_\phi|,\quad v_\phi=u_\phi/s_\phi,\quad
 \xi=\frac{r\sin(q+\phi)}{s_\phi},\quad
 k=2\widehat\kappa s_\phi^2.
$$
Add the horizontal displacement
$$
 v_\phi\,\xi\left(\frac{\sin(k\xi)}{k\xi}-1\right),          \tag{2}
$$
with its analytic value at $k\xi=0$. The implementation differentiates this physical position twice. Stable Taylor expansions evaluate the sinc factor and both derivatives near zero.

For sufficiently small $r$, write $\ell=|\log r|$. The endpoint asymptotics give
$A/r^2=O(\ell^{-1})$, with a positive leading coefficient, and
$h_0/r^2=O(\ell^{-2})$, with the differentiated estimates. If
$$
 \delta=\frac{C}{r^2}-\frac{\kappa}{2},
$$
then in the constant-window tail
$$
        \delta^2+\kappa\delta
       =\left(\frac A{r^2}\right)^2-\kappa\frac{h_0}{r^2}
       =O(\ell^{-2}).                                    \tag{3}
$$
The right side is nonnegative. Formula (3), and its differentiated versions, control the estimates uniformly as $\kappa$ tends to zero.

The leading height in (1) is
$-\kappa r^2\sin^2(q+\phi)=-\kappa s_\phi^2\xi^2$.
Thus the extended second form at the pole is
$$
                 -2\kappa s_\phi^2\,v_\phi\otimes v_\phi.
$$
It has rank one whenever $0<t<1$ and retains Gaussian curvature zero at the pole. At the endpoints it tends to the original zero second form.

The horizontal derivative in (2) is the derivative of $\sin(k\xi)/k$ in its distinguished direction. Its leading quadratic metric change cancels the square of the leading vertical slope. The remaining relative tail metric discrepancy is bounded by
$$
              O(r^2/\ell^2)+O(r^4)
$$
uniformly in time, by (3). This is a vanishing tail discrepancy, with a finite-radius remainder to solve. It is not an exact isometry assertion.

The spatial second derivatives have a uniform tail bound $C(\kappa+\ell^{-1})$. On a fixed positive-radius annulus the formula is smooth in time. Splitting the disk into such an annulus and a uniformly small tail proves continuity into the spatial $C^2$ topology, including at $t=0,1$. The leading horizontal differential remains invertible on a sufficiently small uniform polar disk. The same construction at the other pole uses the central extension of R1814. The higher eighth mode and its derivatives are of smaller polar order.

## The four actual whole-movie budgets

All four tests use the rotating-waist spatial model, angular orders through six, five cubic time coefficients and the same complete whole-sphere free Cartesian correction basis. The four values of $\kappa_{\max}$ are .03, .08, .20 and .45. These are new physical polar inputs. They are designed jointly with their candidate common metric.

The original reference-metric-weighted time-variance objective is used, together with the actual curvature, support, radius and half-chord penalties. The curvature weight is .06. Each proposed update is limited by the physical displacement and differential rule of R1826. Training uses 13 time levels, 48 angles and three meridian points per cell.

Every test has an allocation of 56 iterations and 16 merit trials per iteration. Words 0 and 1 use all 56 iterations. Word 2 accepts 46 iterations and then exhausts all 16 merit trials. Word 3 accepts 38 iterations and reaches the stated relative objective-improvement stopping tolerance. Their final objectives are respectively
.2803871148584533,
.730791018905504,
3.027021204690121 and
16558.656056888773.
The last two are unsuccessful solver returns. They are not truncated successes.

Before fitting, centered differences of the actual position check all six first and second spatial jet identities. The largest displayed discrepancy over the four words is $3.0891076363559478\,10^{-9}$. Endpoint position and two-jet differences are at most $7.494005416219807\,10^{-16}$ on that preflight grid. The mean-height integral is evaluated by 36-point Gauss–Legendre quadrature with the stated asymptotic remainder. These numerical checks do not replace a validated bound for that quadrature.

## Independent actual-initial-metric checks

The validation uses 49 cosine-spaced times, 160 angles, seven points per meridian cell and 44 tail levels. Each row compares the three actual Gram coefficients to the actual initial metric of that returned movie. All 49 rows, the operator errors, support, radius, half-chords and seam mismatches are retained. Thirteen time rows are shown for each word.

### Word 0

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.4654693734136903 |
| 0.017037086855465844 | 0.03998379205079133 | 0.0032181714074770254 | 0.0029621489276731366 | 3.2357720337860982 |
| 0.06698729810778065 | 0.10678818374502216 | 0.009854428127220469 | 0.009567064704254474 | 3.1730376409652328 |
| 0.1464466094067262 | 0.12130284533762198 | 0.014629428734197607 | 0.01516181334558486 | 3.4964733472498075 |
| 0.24999999999999994 | 0.08931266043959915 | 0.01471654973484672 | 0.0172503799883627 | 3.850232469027577 |
| 0.37059047744873963 | 0.07621727108899755 | 0.016278324747392235 | 0.01785225772317246 | 3.396500179249415 |
| 0.49999999999999994 | 0.09529055756217605 | 0.013469610591004124 | 0.014719175653946235 | 3.353204283826294 |
| 0.6294095225512604 | 0.09628369003569182 | 0.010513292116516249 | 0.010282659783137795 | 3.2741894953443866 |
| 0.7499999999999999 | 0.07047773063668042 | 0.008235102209254158 | 0.011544140040855239 | 3.676015710703834 |
| 0.8535533905932737 | 0.05106585256479185 | 0.011318815311821493 | 0.01771411044638058 | 3.7776579085951827 |
| 0.9330127018922194 | 0.07273013546245244 | 0.016209944634051995 | 0.0215153654889195 | 3.2302927803902417 |
| 0.9829629131445341 | 0.10580083325191546 | 0.020824997040685668 | 0.0215764598138456 | 3.2328116049714173 |
| 1.0 | 0.11713811462368141 | 0.02275075755417528 | 0.020875551617422543 | 3.268196340510361 |

### Word 1

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.549467346318581 |
| 0.017037086855465844 | 0.03602028520328835 | 0.0035576657398488035 | 0.0046844447262482415 | 3.6881382157449147 |
| 0.06698729810778065 | 0.10673635489326455 | 0.0135475636638795 | 0.012869494314679365 | 3.3800534196015986 |
| 0.1464466094067262 | 0.15801115100700486 | 0.028935017129525627 | 0.017870081965517426 | 5.361048794029672 |
| 0.24999999999999994 | 0.16306554194804757 | 0.043096614526458354 | 0.016244761301882373 | 5.905174323994391 |
| 0.37059047744873963 | 0.24795958453268896 | 0.04600741635303672 | 0.017292691336102246 | 4.823554465538523 |
| 0.49999999999999994 | 0.3449962272530336 | 0.03251449542095819 | 0.01743916606340332 | 4.450368531033162 |
| 0.6294095225512604 | 0.5151365012308057 | 0.019848175756429633 | 0.02107166686223279 | 4.732870353486838 |
| 0.7499999999999999 | 0.3498670618031524 | 0.0182114439411715 | 0.01737687068762145 | 5.644870896159378 |
| 0.8535533905932737 | 0.131591409685153 | 0.024420068795759312 | 0.016270418336794323 | 5.15144809088746 |
| 0.9330127018922194 | 0.19389380810704293 | 0.029370429436796405 | 0.017566270233458248 | 3.8649379197313074 |
| 0.9829629131445341 | 0.23106392679757226 | 0.03050258377106118 | 0.019867497046954508 | 4.05681580640966 |
| 1.0 | 0.22759336004909653 | 0.030251857904070242 | 0.023701976113165775 | 3.549794093429507 |

### Word 2

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 4.0799426674086945 |
| 0.017037086855465844 | 0.08458980742616139 | 0.008642062793927674 | 0.009974787934729348 | 4.01634518027425 |
| 0.06698729810778065 | 0.19649730121060266 | 0.018913224288985748 | 0.026981120529618947 | 5.774899039354118 |
| 0.1464466094067262 | 0.3461952232929774 | 0.026964758598792965 | 0.03509941165779742 | 9.18552164859985 |
| 0.24999999999999994 | 0.5023776545122438 | 0.03779266092873291 | 0.0525630092028261 | 12.89070802196101 |
| 0.37059047744873963 | 0.6395601741706539 | 0.05163004839707974 | 0.05602312680587033 | 19.710713479822523 |
| 0.49999999999999994 | 0.7032824121929697 | 0.04178296128182426 | 0.04194594911032032 | 23.883998908786666 |
| 0.6294095225512604 | 0.619041126550805 | 0.035808579572262716 | 0.043608972958941866 | 20.995368260734693 |
| 0.7499999999999999 | 0.460404376109902 | 0.03164069173999514 | 0.035997048978771824 | 13.47358006824596 |
| 0.8535533905932737 | 0.2998886615788768 | 0.030423019624924993 | 0.03163341058349994 | 9.562687599965113 |
| 0.9330127018922194 | 0.19988043648995849 | 0.03837828039153246 | 0.02710620560952553 | 6.217190938458316 |
| 0.9829629131445341 | 0.08338852493716163 | 0.03949791183402006 | 0.03931290298604856 | 4.020483194422001 |
| 1.0 | 0.07701275934646185 | 0.04083153527816979 | 0.047158232014597 | 4.021480635604497 |

### Word 3

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 10.3777538477378 |
| 0.017037086855465844 | 0.8268077260909533 | 0.10577374591700982 | 0.06708742108901859 | 10.89226666470837 |
| 0.06698729810778065 | 2.7786168398968223 | 0.2949775709242979 | 0.21596739650933006 | 17.05754840738338 |
| 0.1464466094067262 | 4.7276692142039325 | 0.5261368047915489 | 0.34823308999342073 | 86.85140990619462 |
| 0.24999999999999994 | 4.979173215250416 | 0.6800703585722295 | 0.47084040854414666 | 8548158.234781189 |
| 0.37059047744873963 | 3.1116822939157553 | 0.6973042654830282 | 0.6783208615510247 | 13994.008353973386 |
| 0.49999999999999994 | 1.3246390129653263 | 0.9101768030571823 | 0.7909068125152079 | 5892.6078564413765 |
| 0.6294095225512604 | 2.069382475514519 | 1.0018812544382378 | 0.8088098055338179 | 14573.28537845135 |
| 0.7499999999999999 | 2.300508133766635 | 0.7716131679634027 | 0.6955307554366624 | 48441.92336794889 |
| 0.8535533905932737 | 1.3342669641124503 | 0.6917665847667718 | 0.5202182377870347 | 87.89278458814367 |
| 0.9330127018922194 | 0.7935056332207194 | 0.5658579528172507 | 0.3864069386066658 | 17.22822748745463 |
| 0.9829629131445341 | 1.3272747502327238 | 0.40512891317393696 | 0.35809583911106524 | 11.051933010110298 |
| 1.0 | 2.1350157572098802 | 0.48064512001811577 | 0.36921978460129873 | 10.683124927943364 |

For word 0 at half-time the relative operator error is .09859055925853534, the support minimum .4811543250940299 and the radius 1.5907208766716778. Its final-time relative operator error is .12068641252330019. At its initial time the support reading is negative and the curvature already exceeds 3.08. The candidate therefore fails the stated whole-family requirements despite its improvement in the sampled metric objective.

The stronger polar coefficients are also unsuccessful. In particular, the half-time curvature readings in words 2 and 3 are 23.883998908786666 and 5892.6078564413765. No tube certificate is asserted for these families. The new rigorous result is the available rank-one polar geometry and its strong $C^2$ time behavior. The complete numerical budgets leave the full common metric and quantitative reach unresolved.

## Retained source and states

The native run is [48715948750](https://github.com/Rogerhu12/math-research-public/actions/runs/48715948750). The exact source SHA256 is 16247c71a99ed36c87290b6a7778132aa6b8e49069945bb21a56ba70722ffc4a. The source is [r1830-rank-one-polar-film.py](../scripts/r1830-rank-one-polar-film.py).

The four native artifacts are named larger-rank-one-moving-poles-WORD-48715948750. Each contains source.py and the untracked complete state rank-one-polar-film.npz.

| Word | State bytes | State SHA256 |
|---|---|---|
| 0 | 53512 | b06f7348d8d1f5b33975686ebc8bd39122e5748a1976bba2b4729877d8c0dbf2 |
| 1 | 53576 | d9cece39fa39c548d39b55337198e896a4e44cfaf15ab884b08b344fad0377df |
| 2 | 53179 | ffabe5b8a2fc4071df7a945d0a0a3995c052f3a21a24865e55d8e2b8ce451c39 |
| 3 | 52962 | f67604f678409ae4ad819efd02b6e9c1ec63a8756fb6ebd7853d5e8c0845e4ee |
