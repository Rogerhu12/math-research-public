# R4187. Switching the two material parametrizations at both ends of 36

Use R4131's fixed reference and its two endpoint fields. Write $Y$ for the corresponding R3524 carrier at either endpoint. On the initial sphere and all pieces choose the same sufficiently small radius before fixing the list. With the R3840 average of the **difference** denoted by a bar, set
$$
 U=Y+\overline{hN-dY[V]},\qquad
 Z=Y+\overline{hN},\qquad
 W=Z\circ (I+V)^{-1}.
$$
These are the R4131 and R3948 conventions at these data. They have identical initial maps for the prescribed $H$ and zero initial $V$. At the two noninitial joins insert the straight segment $(1-t)U+tW$ in the needed direction by subdividing the existing time interval. This permits the moving R4131 wave to be matched to exterior motions of the R3948 type when those have the indicated end fields. It adds **less than $.0000002$ ppb** above the larger true price of the two matched maps at each join.

### Geometry of the segments

The old R4047 fields vanish at both ends. Use R4131 with
$$
 (v,a,b)=(3.883\cdot10^{-11},7.447\cdot10^{-10},5.159\cdot10^{-8}),
 \qquad
 (p,q,r)=(3.875\cdot10^{-10},1.414\cdot10^{-7},.00006919)
$$
for the two triples through order two of $V,h$. Use reflection and continuation by zero. Take the radius small enough to average within the uncut shoulder wherever nonzero and use R4043. Write $J=(I+V)^{-1}$, a diffeomorphism by $a<1$ and the support collars. Then for $m=(1-a)^{-1}$,
$$
 |J-I|\le v,\qquad |dJ-I|\le ma,\qquad |D^2J|\le m^3 b.
$$
For $P=Z-Y$, the position, derivative and second derivative bounds are
$$
 p,\quad q+10p,\quad r+20q+47000p<.0000903
$$
using $|D^2N|<47000$ as in R4055. These hold for the averages by the weak derivative bounds. The three bounds for $\overline{dY[V]}$ are
$$
 3v,\quad 8v+3a,\quad 10^4v+16a+3b.
$$
For $Y\circ J-Y$ they are
$$
 3v,\quad 8v+3ma,\quad 10^4v+8(2ma+m^2a^2)+3m^3 b.
$$
Composition of $P$ with $J$ multiplies the derivative bound by $m$ and gives second derivative bound $.0000903m^2+(q+10p)m^3b$. Thus the straight segment differs from $Y$ through the three orders by less than
$$
 5.1\cdot10^{-10},\qquad 1.5\cdot10^{-7},\qquad .000092 .
$$
The unit normal changes by less than $7\cdot10^{-7}$ using stretch $.219$. At the endpoints R4051 gives signed surplus $.0122 I$ on $Y$ since its fields vanish. The second-form change costs at most $.000092+8(7\cdot10^{-7})$ and the metric term loses at most $3.0238(6+1.5\cdot10^{-7})1.5\cdot10^{-7}$. Hence surplus remains above $.012 I$. Off this shoulder nothing changes. Use the R4131 tube and amplitude checks. The joins are continuous into spatial $C^2$ since the endpoint maps agree exactly with the conventions on their respective sides.

### Price

The same $P$ occurs on both sides, so the derivative difference has bound
$$
 |dU-dW|\le (8v+3a)+(8v+3ma)+.0000903v+(q+10p)ma<5.2\cdot10^{-9}.
$$
Here the third term uses the segment from a label to $J$ of that label. The Gram is the convex interpolation of the endpoint Grams minus $t(1-t)(dU-dW)^t(dU-dW)$. The R4131 initial stretch exceeds $.21$, so the last term costs at most $10^9(5.2\cdot10^{-9}/.21)^2/4<.0000002$ ppb. This argument only supplies the joining segments. Prices and endpoint agreements of the exterior arcs must be established on the same fixed reference.
