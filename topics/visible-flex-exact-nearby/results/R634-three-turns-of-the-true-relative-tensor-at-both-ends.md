# Three turns of the true relative tensor on both turning circles

Use the exact spatially closed two-turn body and the [verified angular intervals and frames on its two rims](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md). Keep its material time convention, with $s=-1$ south, $s=1$ north. In particular $P$ in this proof is in the original increasing time, before the outward polar frame conversion. At each actual root put
$$
 q_0=\sqrt{1-u^2},\qquad
 Z=P^2/Q-Q+q_0+2i sP .
$$
This is $2w$ times the relative traceless coefficient $(A-C)/2-(A_0-C_0)/2-iB$ in the **outward polar** frame of the respective cap. Indeed the mixed component in that frame is $-sP/w$, and the other diagonal component at the turn is fixed by rank one. On both true circles $Z$ never vanishes. Its winding in this polar frame is $+3$, or $+1$ in the regular Cartesian conformal frame at the pole. These conclusions hold on **every** sufficiently close cut in either positive collar, using the corresponding difference from the rotational solution there. Neither cut has to avoid an exceptional sequence of radii.

The same calculation gives a nonzero direction of the [spatial trace differential](R634-the-spatial-period-removes-one-real-row-at-each-receiver.md) in the full *phase* variable while holding the relative spectrum fixed. It is nonzero at the actual incoming tensor at each end. On the northern circle any nonnegative Gauss tensor whose relative modulus is at most the incoming one has $w C>.465$. This bound persists on sufficiently close northern positive cuts.

## Interval and winding tests

Use the same program, inputs, run, output digest and full physical allowances as the boundary proof, with angular resolution $16384$. Use $a=V(0)\times V(\pi/3)$, $a_U=a\cdot U$, $a_V=a\cdot V$, and put
$$
 G=-2a_U(1+q_0/(P^2/Q+Q))P+a_V\Re Z.
$$
The following are strict outward bounds rounded from the indicated root rows of that computation. The fourth and fifth numerical columns are upper bounds. The last column is a lower bound on the maximum of an absolute value.

|rim|clearance|max index step, inclusive|sum of signed steps, exact|$\lvert Z\rvert^2$|$1-q_0^2$|$\max \lvert G\rvert$|
|---|---:|---:|---:|---:|---:|---:|
|south|.22091|1|2|1.7170|.153|1.3667|
|north|.15871|1|2|.20608|.153|.6538|

Here $|u|<.391$ was used for the fifth bound. For clearance the code takes, at each cell on the half sector, one of the four real interval lower bounds
$$
 \Re Z,\quad \Im Z,\quad -\Re Z,\quad -\Im Z
$$
in that order, indexed cyclically from zero, choosing the maximum except for prescribed index 2 at the first cell and 0 at the last. The minimum of the chosen bounds is the clearance. This certifies the entire complex path in open half-planes centered on consecutive selected directions, including endpoints. On two neighboring cells the angle intervals of length $\pi$ can be lifted uniquely so as to overlap, since the indices stay put or jump by one signed step. A continuous argument starting at $\pi$ therefore ends at $2\pi$: at the final endpoint the imaginary part vanishes by reflection and the signed total is two quarter-turns. The angle variable used for these cells has positive physical derivative. Reflection followed by periodicity repeats this same argument increment six times, giving the result. Passing to a regular pole coordinate subtracts the winding of $e^{2i\theta}$. Continuity and the strict margin give the assertion on the adjacent collars.

For the northern bound the same output gives $\min(q_0^2-|Z|^2)>.64217$. Already $q_0>\sqrt{1-.391^2}$ and $|Z|<\sqrt{.20608}$ give $q_0-|Z|>.466$. On a positive cut set $k_+=w^2 K$. A receiving tensor with $|\widetilde Z|\le |Z|$ satisfies
$$
 \widetilde Q=q_0-k_+/q_0-\Re\widetilde Z+w\widetilde A
 \ \ge\ q_0-k_+/q_0-|Z|,
$$
where $\widetilde A$ is its meridian curvature. This proves the claim by continuity without any continuity requirement on the receiving tensors as the cut varies.

## Spatial closure within a fixed relative modulus

At the root rotate $Z$ infinitesimally by phase $\psi$. Differentiation gives
$$
 \dot P=s(\Re Z)\psi/2,\qquad
 \dot Q=sP\big(1+q_0/(P^2/Q+Q)\big)\psi .
$$
In particular $a_U\dot Q-a_V\dot P=-sG\psi/2$. This calculation stays in the same meridian convention for the trace and both entries. The unit spatial axis differs from $a$ by a nonzero constant factor. The table bounds $\max |G|$ by selecting one cell with a positive lower bound for $G$ or for $-G$; all the frames here carry their full angular transport error. By reflection $G$ is odd and sector periodic. Thus an odd smooth phase variation may be chosen with nonzero sector differential. On a nearby positive cut one adds $k_+(1/Q-1/q_0)$ to $\Re Z$ in the relative tensor formula. Its $Q$ derivative is still strictly negative, so the phase tangent continues continuously. A fixed test with nonzero derivative continues to work on all sufficiently close cuts.

Consequently near either incoming function one may use the scalar spatial period to solve for one real coordinate of phase even after the entire modulus is fixed. This follows by the ordinary implicit function theorem in smoothness classes of fixed finite order on the circle. The result does not impose this phase on the rest of a regular disk, and it supplies no global uniqueness among remote zeros of the spatial trace.
