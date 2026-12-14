# R3405. A material lower bound in the surviving center

On the R3369 movie, even restricted to $.635<t<.656$, the true R2698 peak is above $.94459$ ppb. This restriction is independent of the repairs to either adjoining interval.

Use the [second check of R3377](https://github.com/Rogerhu12/math-research-public/actions/runs/49219769704), shoulder cell zero, SHA-256

    e81474adff169b121e8536bd40d887ec275079063023010d7d857cd874d2f86b

The measured transformed Gram difference exceeds $.9616618$ ppb at flattened index
$$
 67820899=(637\cdot161+46)\,661+316 .
$$
Row zero in the time array is the reference. Row one corresponds to original phase index 360, giving index 996 for this measurement. The phase derivative lower bound 128 in R3361 applies on both sides of this node. With 1920 intervals and degree 160 the phase distances to zero and $\pi$ are at most $996\pi/12+10^{-6}$ and $924\pi/12+10^{-6}$ respectively. Thus $1.24<\theta<2.05$, inside the claimed time range by R3361's formula.

The $.013$ ppb grid reserve in R3179 applies here. Indeed the native, combined spectral, correction, clock sum and preconditioner bounds are $1.79,.008,.000693,8.933,4.67$. With $\epsilon=2^{-53}$ the native and spectral cost per entry is bounded by $(343(1.79)+18960(.008))\epsilon$. For the 44 corrections, including exports, use
$$
 [3(44+6+132)(.000693)+7(.251)10]\,8.933\epsilon+2\cdot10^{-15}<2.5\cdot10^{-14}.
$$
Thus R3179's raw and transformed tangent bounds $1.25\cdot10^{-13},1.8\cdot10^{-12}$ still apply, giving the stated reserve. The measured initial defect on this cell is below $.00429075$, so the true nodal defect is below $.004291$ by the same arithmetic. Taking an extremal measured direction and dividing by its actual transformed reference norm squared gives the lower bound
$$
 (.9616618-.013)/(1+.004291)>.94459 .
$$
