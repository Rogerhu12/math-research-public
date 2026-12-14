# R4140. Physical pressure chords with a common endpoint graph

Use either frozen pressure chord of R3532, at 36 or 38, with endpoints $Y_0,Y_1$. Denote the pressure initial metric by $G$. Add the same material graph data $h,V$ of R3948 at both ends, using each endpoint's own oriented normal $N_i$. Use R3840 difference smoothing before applying $(I+V)^{-1}$ at both ends. The following gives actual **straight segments** between these maps, before the additional R4187 bridge if required.

Suppose throughout the supports
$$
 3.0238\,e(6+e)+|D^2h|+(8/.21)|dh|<.0001085,\qquad e=|dh|+10|h|.
$$
Then the local curvature test holds throughout the chords. For actual endpoint prices $A,B$ in ppb on R3948's common smoothed initial metric, the price at fraction $p$ is bounded by
$$
 (1-p)A+pB+4p(1-p)Q,\qquad
 Q=.00656,\ .01194
$$
respectively, under the R3948 field bounds. Take one sufficiently small spatial radius throughout.

Indeed R3700 and R3580 give $\|d(Y_1-Y_0)\|_G<5.051\cdot10^{-6},6.835\cdot10^{-6}$ respectively, with chart error below $.000021$ since the initial differential is bounded by three. Hence the endpoint normals and every unperturbed chord normal $N$ are within $.000101$ of each other by the singular value estimate with minimum $.21$ (projection onto the other tangent plane and the positive orientation). For the price use
$$
 d(h(N_1-N_0))=(N_1-N_0)dh+h(dN_1-dN_0).
$$
Each $dN_i$ has norm below $3.024$ in $G$ by the curvature bound and R3848. This increment therefore costs less than $6.11\cdot10^{-8}$ in $G$. By R3948 the common inverse changes the differential estimate by a factor at most $(1-.000018)^{-1/2}$ including the change of initial metric, before smoothing. The indicated $Q$ exceeds $10^9/4$ times the square of the resulting bound. The chord identity and uniform first-jet convergence prove the price claim.

For curvature work before the common inverse and smoothing. Write $Y=(1-p)Y_0+pY_1$, $M=(1-p)N_0+pN_1$, $P=Y+hM$ with normal $n$. The unperturbed reserve exceeds $.0001099$ on both chords, with its full-support source detailed below. The metric charge is at most $3.0238\,e(6+e)$. For the normal projection observe that
$$
 |N\cdot d(hM)|\le |dh|+.000101(10)|h|,\qquad
 |n-N|\le 1.000001\frac{|dh|+.00101|h|}{.21-e}.
$$
The second inequality follows by projecting $N$ onto the tangent plane of $P$, using $e\le1.1\cdot10^{-6}$ and the sine to chord conversion. Thus $8|n-N|<(8/.21)|dh|+10^{-9}$ and $|n-N_i|<.000106$. By R3840 with $L=10000$, projection of $hD^2M$ costs at most
$$
 10^{-8}(100+.000106(10160)/.21)<.00000106
$$
almost everywhere. The two mixed terms cost at most $2\cdot10^{-6}(10)(.000106)$ by tangency. The remaining term costs $|D^2h|$. This proves strict signs, hence the smoothing claim by R3840 and linearity. The position and regular derivative charges are at most $10^{-8},1.1\cdot10^{-6}$ before the common inverse, so R3868's global support test persists. Outside the supports the original tests apply. This criterion concerns exactly matching slow fields, without identifying their inverse material realization with any fast endpoint formula.

**Full-support source and correction to R3868.** The central endpoint reserves may be bounded below by $.00113,.00011051$ using R3844's [complete 1146-strip report](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855415), job 151483482916. Its already deducted nonnegative height cost can be discarded when reading a lower bound on the unmodified carrier. The larger $.000114$ number from R3524 covers only the 781 pressure strips and is not used as an all-support bound. The exterior reserves exceed $.00302,.00089$ by FIELD_COSTS on 35 and 38 in [49252921257](https://github.com/Rogerhu12/math-research-public/actions/runs/49252921257), job 151527259862, each over 1146 strips. Deducting the R3532 chord cost below $.0000006$ leaves more than $.0001099$ throughout both chords.

Accordingly R3868's quoted central pair should be $.00113,.00011051$ with R3844 as its full-support source. Its final conclusions are unchanged: after the old chord charge and the stated H charge below $.000082$, the reserve still exceeds $.0000279>.00000336$. The endpoint differential bounds above come from R3700's [ENDPOINT_SPREAD report](https://github.com/Rogerhu12/math-research-public/actions/runs/49225180994), job 151435745151, followed by R3580's metric transfer; their quarter-variance bounds in pressure units are $.006377,.011677$ as in R4116.
