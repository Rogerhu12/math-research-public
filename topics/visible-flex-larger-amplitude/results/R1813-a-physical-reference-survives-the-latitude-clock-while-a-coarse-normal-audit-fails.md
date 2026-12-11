# R1813 A physical reference survives the latitude clock while a coarse normal audit fails

## The exact reference identity

The R1809 reconstruction changed the proposed zero surface. The next implementation uses the actual R1823 low world-slope shoulder at gamma=.65 and radial material length L=5.2. It retains both complete free annuli, the four-turn belt, and the two radius-6/5 saddle disks.

Let B_t(y,q) be that actual reference immersion, composed with a periodic angular lift that is strictly increasing in q and is the identity through its second jet at both ports. Let C_t(x;y,q) be the median-tangent and pose reconstruction. Define

\[
 F_t(x;y,q)=B_t(y,q)+C_t(x;y,q)-C_t(0;y,q).             \tag{1}
\]

At zero control, (1) is exactly B_t. This includes its derivatives wherever those derivatives are defined. The radial control basis vanishes through order two at each port, so the complete prescribed physical two-jets remain fixed. The subtraction in (1) is part of the position function used for all later derivative queries.

The finite angular lift is a periodic cubic spline for the inverse arclength map of a sampled reference curve. It need not be the exact arclength map of B_t. Its positivity is checked by the exact minima of the derivative quadratics on every spline interval. A positive lift leaves each complete physical latitude unchanged as a point set. At both ports a C2 radial gate makes the lift equal to the original material angle through order two.

This identity does not supply a common metric on the free annuli. It supplies an exact physical reference on which that problem can be posed.

## Native preflight 99

The independent workflow uses the same actual position function for its radial differences and its angular differences. Its initial test returned

| Quantity | Returned value |
|---|---:|
| Maximum position discrepancy | 9.237055564881302e-14 |
| Minimum angular-lift derivative | 0.0033551142950074553 |
| Maximum component discrepancy between the two tested normals | 1.0001672347875454 |

The normal comparator evaluated the original material chart with a fixed difference step 1.4e-5. The large discrepancy caused the preflight to stop. Neither of the reserved 45-iteration and 65-iteration optimization stages started.

An initial interpretation attributed the discrepancy to the angular clock. Native test 100 corrects that interpretation. At the largest reported discrepancy, the clock normal agrees with a resolved derivative of the same surface in world coordinates. The original material-coordinate comparator had crossed the narrow curvature transition.

The original source is retained unchanged for reproducibility. Its failed assertion is a record of an inadequate comparison step at this input.

## Native world-coordinate test 100

Write theta for world azimuth and p=tan(phi) for world height divided by horizontal radius. At each theta, the true two port jets determine p0,p1 and the six radial data. Put

\[
 u=\frac{p-p_0}{p_1-p_0},\qquad b(u)=u^3(10-15u+6u^2).
\]

The position used in this independent test is the original world-slope formula

\[
\begin{split}
 w={}&(1-b(u))\left[w_0+.65\tanh\frac{d_0u+d_{00}u^2/2}{.65}\right]\\
 &+b(u)\left[w_1+.65\tanh
       \frac{d_1(u-1)+d_{11}(u-1)^2/2}{.65}\right],\\
 \rho={}&\frac{e^w}{1+\epsilon_0(t)e^w},\qquad
 \epsilon_0(t)=\frac{\max(1-4t,0)^4}{4.981},\\
 P={}&\rho(\cos\phi\cos\theta,\cos\phi\sin\theta,\sin\phi).
\end{split}                                                   \tag{2}
\]

There is no latitude interpolation in (2). Each original material point is converted to its actual theta and phi before the derivative comparison.

Six points with the largest normal discrepancies were retained at each of five phases. The complete 30 records contain the actual position, both earlier normals, the true outer-port coordinate, and world first and second differences at steps 8e-5, 2e-5, 5e-6, and 1.25e-6.

### A resolved exterior-plateau point

At t=1 and material y=3.466666666666667, the clock query selects the original material angle 1.5688629466943989. Its world coordinates and position are

\[
 \theta=-.0019488410871462602,\quad
 \phi=.5969083978291335,
\]
\[
 P=(2.9940833849782296,-.0058350001060637115,
       2.0348061897425547).
\]

At the outer port, the normalized location in the curvature cutoff is 1.0622036363827636. The point is on its exterior plateau.

The material-coordinate comparator returned

\[
 N_{\rm coarse}=(.001485087537,.999997512107,.001664420278).
\]

The clock derivative returned

\[
 N_{\rm clock}=(-.242610343635,-.000169722683,.970123802592).
\]

The two finest world steps return

| World step | World normal |
|---|---|
| 5e-6 | (-.242610343639, -.000169722658, .970123802591) |
| 1.25e-6 | (-.242610343636, -.000169722709, .970123802592) |

The returned world position is identical to the queried position at the printed precision. The finest support is 1.247619309757463. Its two reported principal curvatures are approximately -.152736 and -.029264. The coarse world steps also cross the transition and give incompatible near-horizontal normals.

This is direct evidence that the large comparison error at this point came from the audit reference. A change of material coordinates did not change the zero physical surface.

### A point inside the transition

At t=.75, y=2.6, the actual world point is

\[
 P=(1.9762248465600947,-.39526426675394194,
       1.9880185779194173),
\]

with theta=-.19740494906376815 and phi=.7785672944754992. Its outer-port cutoff location is .3688314869498832.

At the finest tested world step 1.25e-6, the returned normal is

\[
 (-.170043194625,-.985384675300,.010116997879),
\]

the support is .07355654468348964, and the reported principal curvatures are approximately -.019437 and 366.496616. Coarser steps give strongly incompatible normal and area values, including a reversal. This four-step record has not established a certified limiting curvature at this point. The number 366.496616 is a diagnostic from the finest returned step.

The test nevertheless locates a real thin angular feature that must be resolved before a uniform curvature or reach claim. A normal computed from an underresolved stencil cannot be used in a certified normal-chord inequality.

### A regular point away from the cutoff

At t=0, y=4.911111111111111, the actual material angle .481739067520555 gives

\[
 P=(.6084899898395798,-1.1494048399692451,
       2.3791512849446805).
\]

The two world steps 2e-5 and 5e-6 return the larger principal curvature 34.925260454151484 and 34.92526115897702. Thus the unresolved angular cutoff is not the only numerical difficulty of this reference shape. This base surface has not passed the desired near-unit curvature bound.

## What is retained and what remains to be done

The position identity (1), the complete two-port registration, and the positive angular lift are retained. The failed coarse normal assertion must be replaced at its source by a resolved derivative of the same physical surface. The 30 returned records provide specific calibration points for that replacement.

The free shoulder still requires a geometric improvement before a common-metric fit can support a full result. The true port second jets carry the belt's epsilon=.0002 curvature cutoff into the shoulder. Extending that angular variation over a fixed transverse width can create a thin spatial feature. R1817 gives a separate normal-chord criterion for this mechanism.

A compatible correction can smooth the angular jet data on a scale increasing with distance from the port while retaining their exact boundary two-jets. The original full-metric optimization budget remains unexecuted and is available after a correctly audited physical reference has been installed.

No full common metric, uniform free-surface tube, or completed large-amplitude family is asserted here.

## Reproduction and preservation

The two new programs and all five imports are already preserved byte for byte in the immutable native-100 workflow. The source manifest notes/r1813-native-sources.json gives its revision, workflow blob, exact lengths and Git blob hashes. The small script scripts/r1813/restore_cpp_workflow_sources.py extracts the C++ raw literals and verifies every recovered byte sequence before writing it. This format differs from the shell-heredoc format of the R1839 restorer.

After making the recorded revision available in a local repository, all seven programs are recovered with

```sh
python scripts/r1813/restore_cpp_workflow_sources.py notes/r1813-native-sources.json recovered-r1813 --repository .
```

The two new source identities are reference_preserving_latitudes.py, 11986 bytes, blob 46ef38eaca237d968738df12452a2f143935bc10, and world_preflight.py, 4761 bytes, blob 9b6fe50f2786aee26e7c00f4bda22ebaf4bdd0b1. The original source bodies are retained in the tracked workflow and native artifacts without adding a second topic copy.

Native 99 used trigger 784aa549cbb94d8c7db7a818727b8d2f9c53a4b9, run 48728672811 and job 149792395039. Artifact 16493007504, named spatial-reference-preserving-caps-99, is 45986 bytes. Its ZIP SHA256 is ef96776019b865c6c1cab28e77126d90fb093c2cfccd362217a1ed837fb60f48. The native pull was 2026-12-11T06:29:23Z at 7b446ca5fa4efe7d72a670df4c975f952697260b.

Native 100 used trigger 01cc0b221eec5310746670e7e702e8d616baa139, run 48730551639 and job 149798545062. Artifact 16493923882, named spatial-world-angle-preflight-100, is 75277 bytes. Its ZIP SHA256 is e9ae64d2e995cdb61d78a79c8ea01fcc351fc7be80c78ee2eb8fcfce19e22bc6. The native pull was 2026-12-11T06:43:36Z at 9ca74775c658890a591b072ea2e6c6d9f0af66a8.

Both native pulls checked the root, topic and definition README differences and found the three recorded governing blobs unchanged. No previous optimization was rerun.
