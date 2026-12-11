# R1857 One initial mirror geodesic rules out every positive final height of the aligned large saddles

## Scope

Keep the initial hard body of R1849. At the other endpoint use the same aligned R1853 terminal belt and disk shapes, with the upper disk centre at **any** height H greater than zero. The registration is unchanged. Both saddle disks have radius 6/5. The initial upper centre height is 4.35.

Assume the initial upper shoulder has just the positive-x geodesic of R1849, with its outward normal in the xz plane and its polar angle nondecreasing from the actual belt mouth to the actual disk rim. An initially reflection-symmetric strictly radial upper shoulder is one source of this arc. We do not require a symmetry of the lower free shoulder, star-shapedness of the rest of the body or a reflection at the terminal time.

No exact common material metric permits reach at least one tenth of the initial diameter at both times. This includes the terminal height 5.10 from R1853. The obstruction also covers arbitrary changes of the intermediate height schedule.

The proof has two independent estimates. A polynomial bounds the length of the *actual initial curve*. At the terminal time a different pair of hard points limits how far the disk can be lowered. The same marked geodesic would then be too long.

## The initial arc

Set \(r=D_0/10\). The fixed initial hard points and the cylindrical belt segment give \(.903<r\le1\), as in R1845. Use the actual initial endpoints P and Q of R1849. Write R for position radius, \(\phi\) for the continuous position angle and \(\delta\) for tangent angle minus position angle. The choice \(0\le\delta\le\pi\) follows from the arc orientation and nondecreasing angle. The radius is positive along this ordered arc.

R1849 bounds \(R\le5.72r\). Its proof uses an interior maximum of R, at which the unit tangent is perpendicular to the position vector and the outward normal is the positive radial direction. This remains true for the non-strict ordering. The proof requires only two fixed opposite hard interior balls. We need no positive uniform lower bound on R.

The endpoint enclosures used here are

\[
 2.99<|P|<3.001,\qquad4.595<|Q|<4.61,\qquad
 \Delta\phi<.965.
\]

Both endpoint cosines lie in \((-.42,-.40)\). Indeed at P the numerator of the cosine is \(-.7x_0+h z_0\), with \(2.8206<x_0<2.8214\), \(1.0158<z_0<1.0167\) and \(.71414<h<.71415\). At Q its numerator is \(-(5\sqrt{10}\,I+\sqrt6\,4.44)/16\) with \(1.187<I<1.2\). These are the actual belt and disk tangents.

## A polynomial bound over the full rectangle

Use dimensionless length \(\ell=s/r\), where s is arclength. Put \(z=R/r\), \(M=5.72\), \(y=z/M\) and \(k=r\kappa\) for the signed planar curvature. Reach gives \(|k|\le1\) along the geodesic. Introduce

\[
 t=\frac{\sin(\delta/2)}
          {\sin(\delta/2)+\cos(\delta/2)},\qquad
 D=t^2+(1-t)^2.
\]

Then \(0\le t\le1\) and

\[
 \cos\delta=(1-2t)/D,\qquad\sin\delta=2t(1-t)/D.
\]

The endpoint cosines put both endpoint values of t in \([.60,.62]\). With primes in \(\ell\) one has

\[
 z'=\cos\delta,\qquad
 \phi'=\sin\delta/z,\qquad
 t'=D(k-\phi')/2.
\]

Seek a constant \(A>0\) and a polynomial \(B(y,t)\) for which

\[
 1\le A\phi'+\frac{d}{d\ell}B(y,t).
\]

Multiplication by \(2MyD>0\) gives the equivalent condition

\[
 \begin{split}
 P_k={}&4At(1-t)+2y(1-2t)B_y\\
       &+[kMyD-2t(1-t)]D B_t-2MyD\ge0.
 \end{split}                                                    \tag{1}
\]

It suffices to check \(k=\pm1\), since (1) is affine in k. We certify the polynomial inequality over the **entire** unit square, even at \(y=0\). Only its restriction to positive radii is needed to derive the length bound.

Integrating gives

\[
 \frac Lr\le .965 A+
   B(y_Q,t_Q)-B(y_P,t_P).                                      \tag{2}
\]

In particular, possible long portions with arbitrarily small angular speed are included. No shortest-path assertion for this geodesic enters the estimate.

## Exact certificate

The following table gives upper bounds rounded outwards from the degree \((6,10)\) certificate. The last column is in physical length units.

| r interval | upper bound on \(L-1.51r\) |
|---|---:|
| [.903,.925] | 5.930254 |
| [.925,.95] | 6.043368 |
| [.95,.975] | 6.185185 |
| [.975,.99] | 6.268045 |
| [.99,1] | 6.332118 |

Here are the exact data for independent verification. Take \(A=370633007/40000000\). In the tensor Bernstein basis of degree 6 in y and 10 in t, the rows below give the coefficients of B multiplied by \(10^9\), indexed first by y and then by t, both starting at zero.

```
0 0 1426624441 -14788706414 47116398644 -42784774212 42222005260 3624109768 12750512637 14933362947 16175544458
953335000 953335000 705211247 25143939551 -47336511638 55641423146 -6877527313 -6950145067 42157782238 8452489665 9301144259
1906670000 1906670000 1307124322 -21306539842 47305443274 -45696060685 11262629354 14922258855 -32358178228 5151504055 4677718020
2860005000 2860005000 4225085629 21015495612 -24832226809 40877547236 7595312402 3508139794 35611175079 9060851858 8946998795
3813340000 3813340000 3096009589 -4139808539 18198146327 -10479957932 1035816511 7763594718 -10091193877 3457404051 3856447215
4766675000 4766675000 4973440785 5583138197 758290355 4275284254 5843590520 2120229919 10458603183 5871694987 5471228120
5720010000 5720010000 5686088250 5302964365 6426433877 904471472 7038837327 4027513601 2262063650 2839639285 3130665962
```

For each sign in (1), use bidegree \((7,13)\) and restrict to the uniform \(4\times6\) subdivision of the square. On every cell every coefficient is nonnegative. The least coefficient over the cells is exactly zero for each sign. Since Bernstein basis functions are nonnegative and sum to one, this proves (1).

For each radius interval \([a,b]\) of the table bound B below on

\[
 [2.99/(bM),3.001/(aM)]\times[.60,.62]
\]

by the smallest restricted coefficient and above on

\[
 [4.595/(bM),4.61/(aM)]\times[.60,.62]
\]

by the largest one. Denote the resulting bounds by p and q. Each last-column entry is an outward bound on

\[
 \max_{v\in\{a,b\}}v(.965 A+q-p-1.51).
\]

The largest exact value is

\[
 \frac{16111327719438035597902450396412022799988031364034128813}
      {2544382142192419519721702400000000000000000000000000000}.
\]

For clarity, restriction to \([u,v]\) in degree n uses a matrix whose row i consists of the coefficients in w of

\[
 (1-u+uw)^{n-i}(1-v+vw)^i.
\]

Apply this independently in each coordinate. Derivatives use degree times forward differences. For multiplication, one-dimensional basis factors of indices i and j in degrees m and n contribute
\(\binom mi\binom nj/\binom{m+n}{i+j}\)
to index \(i+j\). These rules and rational arithmetic suffice for the entire verification.

## A second hard pair constrains H

Use the negative y half of the terminal high plate and the negative y rim of the upper disk. Their marked positions, in (y,z), are

\[
 C=(-2.23,M_f),\qquad E=(-I,H-.09)
\]

with \(.9999<M_f<1.0001\) and \(1.187<I<1.2\). The outward normals there are
\((0,1)\) and \((-\sqrt6/16,5\sqrt{10}/16)\), respectively. The signs are set by the hard pieces and the original continuous outward orientation.

First \(H>1.8\). Otherwise positivity of H gives

\[
 |C-E|<\sqrt{1.043^2+1.091^2}<1.51<2r.
\]

In the initial body this same pair has height difference greater than 3.7. The initial disk height there is 4.19 and the initial plate height is \(2.08h-z_0<.48\).

To see the intrinsic contradiction directly, project the terminal straight chord continuously to the closed surface by nearest points. This is possible since the chord stays at distance less than r. The projected path stays within the chord length of C by the triangle inequality and the competitor E. If intrinsic distance from C reached \(\pi r\) anywhere on it, a minimizing geodesic of that length, with ambient curvature at most \(1/r\), would have chord at least \(2r\). Indeed its projection onto its midpoint tangent integrates to at least
\(\int_{-\pi r/2}^{\pi r/2}\cos(s/r)\,ds=2r\).
This is impossible. Hence terminal intrinsic distance is below \(\pi r\le\pi\), whereas the initial intrinsic distance is above 3.7.

Now consider the exterior radius-r ball at C and the interior radius-r ball at E. Their centres have horizontal separation less than
\(2.23-1.187+.154=1.197\).
Their signed vertical difference, interior minus exterior, is

\[
 H-.09-M_f-(1+5\sqrt{10}/16)r.
\]

The centres must be at least \(2r\) apart. The negative branch would give
\(H<1.0901+1.989-\sqrt{1.806^2-1.197^2}<1.8\).
The only remaining branch satisfies

\[
 H>1.0899+1.988r+\sqrt{4r^2-1.197^2}.                         \tag{3}
\]

In particular \(H>4.23\) throughout and \(H>4.45\) for \(r\ge.95\). Thus the terminal disk cannot be lowered independently of the initial diameter.

## The terminal length contradiction

The exact common metric carries the initial geodesic to a geodesic by invariance of the first variation. Its terminal endpoints in (x,z) are

\[
 P_f=(4.31,-M_f),\qquad Q_f=(I_f,H+.16),\qquad
 1.177<I_f<1.178.
\]

Let d be the chord length. The tangents are \(+e_x\) and the leftward downward direction with tilt \(\eta\) satisfying \(\sin\eta=\sqrt{2/27}\). Their angles \(\beta_0,\beta_1\) to the directed chord sum to \(\pi+\eta>3.41\). By (3),

\[
 d>\sqrt{3.132^2+(H+1.1599)^2}
  >\begin{cases}
     6.22 & .903<r<.95,\\
     6.42 & .95\le r\le1.
    \end{cases}
\]

In particular the two intervals of lengths \(r\beta_0\) and \(r\beta_1\) are disjoint. The terminal tangent turns on the unit sphere with speed at most \(1/r\). Projecting on the directed chord and integrating from both endpoints as in R1845 gives

\[
 L\ge d+r(\beta_0+\beta_1-\sin\beta_0-\sin\beta_1).
\]

If \(d\le6.5\), then \(\sin\beta_0<\sqrt{1-(3.132/6.5)^2}<.88\). Consequently \(L-1.51r>d\). For \(r<.95\) this exceeds 6.22 against the upper bound 6.043368. For \(r\ge.95\) it exceeds 6.42 against the upper bound 6.332118.

If \(d>6.5\), the cruder sine sum at most two gives \(L-1.51r>d-.10r>6.4\), again contradicting the upper bound. This proves the claim for every positive H.

## Native record

The two searches used degrees \((4,6)\) and \((6,10)\), with respectively 47 and 89 variables and 2,280 and 6,156 linear inequalities. Both returned candidate polynomials. Rounding to denominator \(10^9\) and exact rechecking of all restricted coefficients gave the respective bounds 6.963467 and 6.332118 on \(L-1.51r\). The first already suffices for height 5.10. The second yields the all-height statement above. The native comparison threshold was 6.999 for the new 5.10 configuration. The extension to arbitrary heights uses (3) and the five recorded exact interval bounds. The search optimum itself is unnecessary for the proof.

The immutable trigger is 424d07330568a5258e7342bb85b50c76c602dc66, run 48748828025, job 149859164491. The pull read main d70822c1189928ce35d9ea0448a84e63685c1249 at 2026-12-11T08:52:54Z with all three governing README blobs unchanged. Artifact 16502810499, spatial-mirror-calibration-108, has 8,871 bytes and ZIP SHA256 86d22276d0d4ff4f2c8a3cf52427a3e32d95a89cb7a62930182159e3b5da0240. The original mirror_calibrations.json SHA256 is 40f5fca892d4b790dc912528a0db9cf8cbc0f6534c03a4a0f3d4b9d5fc958e0b, confirmed by reading the same artifact in native job 149863223164. The standard-output SHA256 is c3defe3170301c6b7598fc1a3915cd49fef297cd8b93b4b6354fb0c5c4e6afe5.

The 5,886-byte source mirror_calibration.py has Git blob 7ca8607afd3e148899a8c805767785c78f5977b7 and is recoverable using notes/r1857-native-sources.json and scripts/r1813/restore_cpp_workflow_sources.py. To verify the displayed certificate alone, call certify with the second word, the flattened integer rows and the final integer 9265825175 appended. No optimizer is needed for that verification.

The argument leaves open an initial shoulder without this geodesic, a polar reversal, a different disk registration, or different hard sizes. No claim of a general obstruction to the underlying amplitude problem is made.
