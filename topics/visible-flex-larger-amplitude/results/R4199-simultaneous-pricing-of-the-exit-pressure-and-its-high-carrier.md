# R4199. Simultaneous pricing of the exit pressure and its high carrier

Use the existing R3524 motion on 37. This includes the two endpoints on the central side of the joining arcs, without changing the initial metric. On the complete arc the true price in ppb is below $.367014$.

Use [49272255396](https://github.com/Rogerhu12/math-research-public/actions/runs/49272255396), taking the R4195 method with $L=116$ in time. Use the 27 columns of R3852 on 37. The change from the stored clock $t$ on $[1,2]$ to $u=t-1$ is exact by Sterbenz. In particular there is no rounding change of the pressure breaks. The pressure interpolation is affine between the original stored controls.

The correction now has degree 16 instead of 32, hence the R2618 approximating background has Gram degree at most 32. In R4195 replace $e(64,L)$ by $e(32,116)$ and $.444445$ by $.367014$, the R3719 shoulder bound here. Still use all 33 Lobatto samples in the derivative charges since this also recovers a lower degree polynomial. Every clock row and spatial degree bound used for R4195 applies with the same arithmetic allowances. The reciprocal time-approximation loss fits $.000051$ since $32/116<64/208$. The same pressure angular tests and all changes of frame and initial metric apply.

The 892 refined strips through $x=2.64$ end with the portion of original strip 780 from $2.6391536152527904$ to $2.64$, using stored binary64 partition data. The printed maximum in PRESSURE_ALL is below $.261566162$ on original strip 147, time block 4. The maxima of $p_t,p_q$ are below $.000251,.009836$, the arithmetic charge below $.007072$, $K<.018263$ and the filtered maximum below $.241270$. The ten slab counts including the reference and exterior rows are $28,15,13,12,12,12,12,13,15,28$. Use $.261567$ on all of this region allowing for the final scalar estimates.

Outside the pressure support, including the disk, use R3719 directly. The disk bound is $.348695$, below the stated shoulder bound. All pressure terms are identically zero there at every clock including reference. This updates the bound on one existing motion.

SHA-256 of the report

    d7d3479d7e7507a4537c991bfdd5d90dc718baba867cfe3dbb1097127006547a
