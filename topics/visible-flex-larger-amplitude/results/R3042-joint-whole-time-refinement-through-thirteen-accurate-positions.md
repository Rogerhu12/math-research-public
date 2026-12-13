# R3042. Keep thirteen accurate positions through two simultaneous whole-peak decreases

On R2698's single changed material sphere there is a sequence with **all thirteen** R2846 positions fixed, including the two endpoints of R2994's short arc. The true maximum relative Gram errors over the entire sphere, directions and $[0,1]$, in ppb, satisfy
$$
 \begin{aligned}
 E'(Z_1)&>18410>11847>E'(Z_2)>7522>2244>E'(Z_4)\\
 &>1279>616.85>E'(Z_{\rm middle})>224.94>168.85>E'(Z_{\rm fine}).
 \end{aligned}
$$
The last two steps jointly increase radial and angular resolution and refine the clock in the two peak regions. All motions are continuous into spatial $C^2$, embedded, with the diameter and both displacements of R2798. The short arc can simultaneously be refined from $Q_2$ to $Q_4$ in the last step.

**One common change of trajectories.** Start from $Y_1,Y_2,Y_4$ of R2874, followed by $F_2,F_3$ of R3038. Apply the R2970 changes and R3030 projection to every member. The supports of all changes are disjoint from $J$ of R3038. In particular $.622+10^{-4}<5/8$. Thus in the last two members the pre-projection paths off $J$ agree exactly with the R2970 rational choice. Within $J$ use the R3038 mixture unchanged before projection. This proves the asserted embedding and continuity, with projection fixed to $\psi_0$ throughout $J$. On the short arc take $Q_4$ throughout the sequence, or $Q_2$ before the final step, and use the identity projection there. The arc joins at precisely the same marked maps by R2994, with error below $26.2$ ppb even for $Q_2$. Every prescribed knot has the identity projection.

For a base upper bound $B\ge16.2$ in ppb, before projection R3026 bounds the error relative to $g_s$ in ppb by
$$
 \frac{B}{1-1/6000000-10^{-14}}.
$$
This follows by the same quadratic identity, since $.12+14.65<16.2$ and the endpoint changes are the same. Outside their supports there is no denominator loss. The R3030 change of material points multiplies the two comparison factors by factors between $1-a$ and $1+a$, $a=96.84\cdot10^{-9}$. Use $B=11750,2147,520,72$ by R2874 and R3038. These bounds and the separate short-arc bound imply all four upper estimates.

For a lower witness $m$ in ppb off the supports and off the short arc, take the inverse image of its label and the inverse differential of its direction under $\psi_0$. The squared speed ratio is multiplied by a number in $[1-a,1+a]$. Thus either sign gives a lower bound $m(1-a)-10^9a$. Use successively $18507.813,7619.779,1376.57,321.785$ at $.375,.350296875,.6366757916666667,.6424354166666666$ from R2874, R2822, R2746 and R2750. These witnesses are retained, giving the strict chain. The argument works also with the ten-position selection of R3022. In that case R3022 and R3030 cover thickness outside $J$ in the final two members. Inside $J$ projection preserves the exact images, so their remaining tube problem is precisely that of R3038. This proves joint progress on one marked input, still short of the global tolerance.
