# R1897 A second distance obstruction at the belt mouth survives arbitrary changes of the central flat schedule

## Result

Keep the endpoint profiles, belt, half-length and material strip coordinates of R1885. Allow arbitrary continuous changes to the intervening last flat length m in the long profile, solving again for both profiles by (2) through (4) there. Use the same turn order on the long side and either allowed initial turn direction on the short side. Require genuine continuous joining solutions and the same exchange of the two profiles through \(k=0\).

Every such motion, with sufficiently small spatial regularization and endpoint corrections, still precludes a thick closed common-metric filling. In fact a pair between a meridian and the belt forces a length ratio above 1.01. The obstruction uses a phase of straight departure on the short side, and does not require a small common flat at the middle phase. It is independent of the adjacent polar comparison in R1893.

## A straight departure is necessary in this profile class

Use the upper mouth \(X=d,\ Y=w\), where \(d=4.68,\ w=1.004/.70\). Label P on its meridian at length 1.80 from this mouth and Q on the belt at
\[
 X=d-1.24=3.44,\qquad Y=w .
\]
This is a fixed pair for all phases.

While \(-.70\le k\le0\) the selected arm is short. In the limiting profiles, at \(k=-.70\) its angle T on the connecting straight is below .513, less than the initial tangent angle \(a=\arccos(-|k|)\). At zero it coincides with the long profile, whose first turn is positive or absent. Thus \(T=a\) at some phase on this interval. The first turn vanishes. By (3) and (4) of R1885 the straight length there is
\[
 b=\frac{6.10-\pi+a-Y_0}{1-|k|}>2.9,\qquad Y_0=O-2h<1.56 .
\]
Here \(a\ge\pi/2\). Moreover the short panel half-width at this mouth is \(p=d/2-S/c+|k|w>1.55\). Indeed \(S/c\) is convex in \(|k|\) as a product of nonnegative increasing convex factors, so use the endpoint values. The marked points are therefore at perpendicular offsets 1.80 and 1.24 from the mouth in a single plane. Their chord is
\[
 \sqrt{1.80^2+1.24^2}>2.185 .
\]
In particular this conclusion about the limiting chord uses the full intervening straight and the belt, with no assumption about a polar image or the free faces.

## The opposite phase on the same labels

At \(k=.70\) take the mouth as origin and use orthonormal coordinates along \(-F_X,F_Y,n\) there, with n outward. The arm is long. Write \(\lambda=T_l-(\pi-a)\) for the first positive turn and \(s_0=1.80-\lambda\) for the remaining length to P. The position is
\[
 P=(0,\ \sin\lambda+s_0\cos\lambda,\
                  \cos\lambda-1-s_0\sin\lambda).
\]
The endpoint bounds of R1885, with
\(\cos T_l=(.02-A)/b_l\),
give
\[
 1.659<\lambda<1.661,\quad
 .995<\sin\lambda<.997,\quad -.091<\cos\lambda<-.088 .
\]
In particular P is on the straight between the long bends.

Q is in the neighboring true turn. Put \(s=.70c\),
\(B=d/2-S/c-.70w,\ l=1.24-B,\ \gamma=cl\).
Up to an error in norm below .0001 its coordinates are
\[
 Q=(B+s^2 l+c\sin\gamma,\ s(\sin\gamma-\gamma),\
                           \cos\gamma-1).
\]
To check this, run from the mouth in decreasing X. The first B is straight. At the end of the turn with \(u=S\) the profile tangent and ruling of R1777 are \(c F_X-s F_Y\) and \(s F_X+c F_Y\). At a further distance v in decreasing X the profile tangent is rotated towards the mouth outward normal by
\(\phi(S)-\phi(S-cv)\), differing from \(cv\) by at most .0001 since this entire portion is on the positive half of the profile. The derivative of position in that direction is minus c times the moving profile tangent minus s times the ruling. Integration gives the displayed formula with error at most \(.0001cl\).

For explicit bounds use
\[
 .0646<B<.0647,\quad .8192<c<.8193,\quad s<.574,\quad s^2<.329,
 \quad .962<\gamma<.964 .
\]
Thus \(.820<\sin\gamma<.822\), \(.569<\cos\gamma<.573\). Before the .0001 error the absolute coordinate differences are below \(1.125,1.068,.806\), respectively. For example the first is bounded by
\(.0647+.329(1.1754)+.8193(.822)\), and the second by
\(.997-.139(.088)+.574(.964-.820)\).
Consequently
\[
 |P-Q|<\sqrt{1.125^2+1.068^2+.806^2}+.0001<1.749.
\]

## The actual scale and consequence

At the initial time the short terminal flat has length above 1.4828 and \(H>3.8162\). Use two labels at radius 1.48 on the upper flat and its lower J image. Their chord is at least
\[
 \sqrt{2(1.48)^2+4(4.816)^2}>9.85 .
\]
This yields a lower bound on the diameter of any initial filling, with a strict margin. Choose the R1885 regularizations sufficiently small to preserve this lower bound and the two other strict inequalities, taking the straight-phase chord above 2.185 and the \(k=.70\) chord below 1.751. This uses uniform convergence at the specified arclengths. An exact straight after smoothing is unnecessary.

On the completed final surface apply the intrinsic estimate of R1893 with \(r=.985\). The final intrinsic distance between P and Q must be below
\[
 1.97\arcsin(1.751/1.97)<1.97(1.097)<2.162.
\]
The same path at the straight phase has length above 2.185, and \(2.185/2.162>1.01\). All decimal trigonometric comparisons here can use alternating expansions through degrees 15 and 16 with next-term bounds.

The proof also tests families outside the prescribed schedules whenever the three strict physical bounds hold. To avoid this obstruction by changing the departure, a change of sign of curvature may need to preserve nonzero bends elsewhere on the same first 1.80 of the arm.

## Search record

The motivating calculation used the ideal circular belt turns without the .0001 enlargement and the piecewise profiles. It tested 56 schedules
\[
 m=.02+(m_c-.02)(1-(k/.70)^2)^p
\]
on 29 inclinations, 245 arclength samples, \(m_c=.02\) with \(p=1\), and \(m_c=.24,.36,\ldots,1.44\) with \(p=.5,1,2,4,8\). For the four leading transverse comparisons it also sampled opposite and upper-lower branches and a \(118\times49\) belt rectangle. The ranking used the chord-based upper intrinsic bound with trial radius .994, and projected endpoint losses from the acute angles of the chord to the tangent planes. Specifically if the intrinsic upper bound in units of the radius is u, the two angles are \(a,b\), and \(f(v)=v-\sin v\), the dimensionless loss estimate was
\(f(a)+f(b)-2f((a+b-u)_+/2)\).
It integrates the larger of the two end angle lower bounds and zero, subtracting the overlapping part. Only separations above .12 whose minimum was below twice the trial radius were scored.

For example \(m_c=.36,\ p=1\) removed the sampled violations between adjacent axes. Among 58,814 scored belt pairs it still gave 1,253 negative slacks below \(-10^{-8}\), including P and Q above. The measured minimum chord of this pair was 1.7425286, the sampled maximum 2.1857670. These values motivate the labels. The proof uses the true smooth turn and works independently of the sampled schedule and trial radius.

Run 48767851268, job 149924052879, artifact 16512219479. The 8,837-byte ZIP has SHA256 3d8efe0be3dde1bcb2a0ea4aec51ff333bad9d924b46731a6b1d068cd512ecad. The cross_audit.json SHA256 is f50226437e2d0aa09f0bd607b11371d848e5d457bd22abac0d6cd6a363e1c7da. The source is recoverable with scripts/r1839/restore_workflow_sources.py and notes/r1897-cross.json.
