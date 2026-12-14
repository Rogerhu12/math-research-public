# R4000. Descent on the signed material fields

Use R3924's true motion with $U$ the already smoothed difference $hN$, and write
$$
 Y_s=(Y+sU)\circ T_s^{-1},\qquad T_s=I+sV,\qquad 0\le s\le1.
$$
Here $Y$ denotes R3732 at its final pressure and any subset of the six fields may be used, with zero start and end on each moving piece. On 36 one may instead take $V=0$ and $U$ equal to the negative of the R3732 scaled patch. R3620 gives $|dU|<7\cdot10^{-10}$ and the R3524 curvature reserve persists by R3868 throughout its linear removal. R3924 permits one radius throughout. Denote the true ppb price by $E(s)$. Given $E(1)<C\le1$, we have
$$
 E(t)<E(s)\quad(0\le s<t\le1,\quad E(s)>C+.00212(1-s)^2).
$$
In particular this holds whenever
$$
 (.43526-.00212)(1-s)>C(1+s)+.00001 .
$$
For instance $C=.4305$ would suffice through $s=.003$, and $C=.431$ through $s=.002$. Attenuation by itself adds no resolution.

More generally let $D$ bound the unchanged part, including the frozen joins. Let $C_i\le1$ bound each changed piece at its new end. For piece 36 use $r_i=2\cdot10^{-8}$ on removing the patch alone, and otherwise put $r_i=.00212$. If some changed piece $j$ has initial witness $W$, then all larger steps lower the true maximum whenever
$$
 W(1-s)-C_js-r_js(1-s)-.00001
 >\max\{D,\max_i(C_i+r_i(1-s)^2)\}.
$$
This form also applies to a further substitution on a previously untouched piece while preserving completed changes elsewhere.

Indeed by orthogonality, $|d(hN)|^2\le(2.92\cdot10^{-7})^2+(3.62\cdot10^{-8})^2$ before smoothing, uniformly, so allow $|dU|^2<8.67\cdot10^{-14}$. In any fixed material chart argument and chart unit direction put $n_s=g_{Y+sU}$ and $d_s=T_s^*G$, evaluated on that direction. Here $G$ is the pressure initial metric. Set $e_s=10^9(n_s-d_s)/d_s$ and note $E(s)=\sup|e_s|$ by bijectivity. Off support the ratio is constant. On support $|d_s/d_0-1|<.0000045$ by R3924. For $t=(1-p)s+p$ denote interpolation from $s,1$ by brackets and put $L=p(1-p)(1-s)^2$. R3892 gives
$$
 |d_t-[d]_t|\le L\big(9a^2+96ab(1+a)+30064b^2(1+a)^2\big)<6\cdot10^{-15} L
$$
when $L>0$. Use $a=9.8\cdot10^{-9}$ and $b=3.95\cdot10^{-10}$. This is the interpolation estimate from half the second derivative bound for $(I+sDV)^t G(\cdot+sV)(I+sDV)$, valid for Lipschitz first derivatives. For $n$ the corresponding difference is $-L|dU|^2$ in that direction. Thus
$$
 |d_te_t-[de]_t|\le .00211\,d_0 L
$$
by $d_0\ge.21^2$. The same estimates between zero and one imply $E(s)<2$ by R3848. Subtract $d_t E(s)$ from the upper bound for $d_t|e_t|$. The term $p d_1(C-E(s))$ dominates the interpolation errors, including $E(s)|d_t-[d]_t|$, by a uniform gap under the stated condition. At R3956's witness the reverse triangle inequality between zero and one gives
$$
 E(s)>.43526(1-s)-Cs-.00211s(1-s)-.00001.
$$
This proves the first criterion. Apply the same calculation separately on each changed piece and use $D$ on the rest. The reverse triangle inequality at a witness in $j$ only needs $C_j$. On patch removal $d_s=d_0$ and $10^9(7\cdot10^{-10})^2/.21^2<2\cdot10^{-8}$ suffices. These give the stated refinement.
