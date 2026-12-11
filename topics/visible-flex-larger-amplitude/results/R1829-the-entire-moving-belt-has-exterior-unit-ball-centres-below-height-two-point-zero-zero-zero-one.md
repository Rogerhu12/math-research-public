# R1829 The entire moving belt has exterior unit-ball centres below height 2.0001

## Statement

For every phase of the exact R1777 four-turn belt and every original material point with |Y| at most 1.04, let N be its outward unit normal and V=F+N its exterior unit tangent-ball centre. Then

\[
 |V_z|\le2-.01h+.0001\le2.0001,                         \tag{1}
\]

where h is the nonnegative cosine in the true moving-belt formula.

The estimate applies directly to the actual ball centres throughout the full belt. The proof includes each smooth transition and uses no angular discretization.

## The exact parameters

By sector symmetry it is enough to use

\[
 k=|\sin\gamma|\in[0,1],\quad
 h=\sqrt{1-k^2},\quad
 c=(1+k^2)^{-1/2},\quad s=kc,
\]
\[
 B=\arccos(h/\sqrt2),\quad
 \epsilon=.0002,\quad
 S=B+\epsilon/2,\quad
 M=\sin B+m_0,\qquad 0\le m_0\le.0001.
\]

These are the original parameters and smoothing constants, retaining the complete smooth cutoff.

On a true turn, the odd angular function phi(u) satisfies |phi| at most B and 0 at most phi' at most 1. Let m'(u)=cos(phi(u)), with m odd and m(S)=M. The true position and outward normal have vertical components

\[
 F_z=hY+s h u-\sqrt2\,s\,m(u),
 \qquad
 N_z=-\sqrt2\,s\sin\phi(u).
\]

For s nonnegative, the u derivative of their sum is

\[
 s\,[h-\sqrt2\cos\phi(u)(1+\phi'(u))]\le0,
\]

because cos(phi) is at least cos B=h/sqrt(2). Thus the maximum vertical exterior-centre coordinate on the turn occurs at its negative endpoint. For negative s the corresponding endpoint is the positive one.

The exact flat-panel formula has the same endpoint value. This proves, throughout each sector and for all |Y| at most 1.04,

\[
 V_z\le1.04h+s(\sqrt2M-hS)+k.                           \tag{2}
\]

The opposite sectors and transverse reflection give the same bound for -V_z.

Since sqrt(2) s sin B=k and sqrt(2) s is at most one, (2) gives

\[
 |V_z|
 \le1.04h+2k-s hB+m_0.                                 \tag{3}
\]

Dropping the nonpositive term -s h epsilon/2 is the only loss involving S.

## A uniform elementary estimate

Define

\[
 G(k)=sB+\frac{2h}{1+k}.
\]

Using h squared equal to (1-k)(1+k), the first three terms on the right side of (3) become

\[
 1.04h+2k-s hB=2-h[G(k)-1.04].                         \tag{4}
\]

We show G(k)>1.05 over the whole interval.

For 0 at most k at most .7, the exact inequalities

\[
 c>.819,\qquad B\ge\pi/4>.785,\qquad
 \frac{2h}{1+k}\ge2(1-k)
\]

give

\[
 G(k)>2-(2-.819\cdot.785)k
 \ge1.0500405>1.05.
\]

The last inequality for h follows from h at least h squared.

For .7 at most k at most 1, view B as a function of h. Since

\[
 B-\pi/4=\int_h^1\frac{dx}{\sqrt{2-x^2}}
 \ge\frac{1-h}{\sqrt2},
\]

and s at least k/sqrt(2), we obtain

\[
\begin{split}
 G(k)
 &\ge \left(\frac12+\frac{\pi}{4\sqrt2}\right)k
       +h\left(\frac{2}{1+k}-\frac{k}{2}\right)\\
 &\ge1.055k+\frac12\sqrt{1-k^2}.
\end{split}
\]

The last expression is concave on [.7,1]. Its minimum is attained at an endpoint. At 1 it equals 1.055. At .7 it exceeds 1.0955. Therefore G(k) is at least 1.055 on this second interval.

Substituting the uniform lower bound 1.05 in (4), and then using m0 at most .0001 in (3), proves (1).

## Use in an elevated hard-input construction

The bound is uniform in the original phase and material variables. It can be combined with the existing horizontal bounds for the exterior belt centres and the exact interior-centre bounds of the saddle disks.

For example, for an upper disk interior centre U and a belt exterior centre V, a proposed point-star-shaped solid requires

\[
 |V-\lambda U|\ge1+\lambda,\qquad0\le\lambda\le1.
\]

This is the correct necessary ball inequality for the convex hull of the origin and the prescribed unit interior ball. Formula (1) supplies a sharper vertical term when the disk is elevated.

The ball-kernel obstruction in R1825 concerns the stronger right side two that follows from an entire unit ball in the star kernel. The present estimate leaves the weaker point-star construction available. The resulting free surface still needs its complete normal tube and common metric.

The elevated weak-star completion and its chosen height schedule are developed separately in R1879. This record supplies the actual belt-centre estimate used there.

## Provenance

All physical formulas are those of the original four-turn input and its canonical producer scripts/r1789/four_turn_rim.py, blob a45486b7b97a713bbf9804388d394f834f1d6793. The smoothing bounds are the same fixed epsilon and m0 bounds already retained in R1777 and R1805.

No numerical search or repeated native budget is used in this result. The two ranges in the proof are bounded by explicit rational inequalities and elementary trigonometric identities.
