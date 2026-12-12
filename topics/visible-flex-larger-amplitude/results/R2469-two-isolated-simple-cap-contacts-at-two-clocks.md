# R2469. Two strictly isolated simple characteristic contacts on an R2151 cap at two clocks

In ordinary polar material coordinates let $n=F_r\times F_q$, $L=n\cdot F_{rr}$, $M=n\cdot F_{rq}$, $N=n\cdot F_{qq}$, $D=LN-M^2$, and $H=(-M,L)\cdot dD$. Below each indicated center is enclosed by a coordinate box with half-width less than $1.491\,10^{-8}$, including the rounding of the reported centers. At both clocks each box lies strictly inside a single analytic Hermite cell. The 320-bit Krawczyk contraction gives exactly one zero of $(D,H)$ in each box.

| Clock | Center $r,q$ | $\det \partial(D,H)/\partial(r,q)$ | $\partial_r K$ |
|---:|---|---|---|
| 0 | 1.052107955698, .791864309513 | [−1231.563,−1231.495] | [.801208,.801238] |
| 0 | .503928859992, .777213327265 | [2.96950,2.96972]$\,10^{-5}$ | [−.074005,−.074003] |
| 5/256 | 1.052126756713, .791676890421 | [−1233.270,−1233.203] | [.801215,.801245] |
| 5/256 | .503922834128, .777904985303 | [2.97312,2.97334]$\,10^{-5}$ | [−.073779,−.073776] |

All four $L$ intervals exclude zero. Thus $D=0$ is locally $r=\gamma(q)$, and the null line has slope $-M/L$. At contact, the derivative in $q$ of $-M/L-\gamma'$ equals $\det \partial(D,H)/(L D_r^2)$. It is nonzero in every row. The material symmetry gives the corresponding two local contacts on each of the eight reflected cap-island copies. The table establishes existence and local uniqueness. It does not count any additional contacts elsewhere or identify the moving branches between the clocks.

Public run 48935002153, jobs 150506085136 and 150506085422, workflow commit 991b14089d4cf4dae71b1ab0ceea77b92b261602. The two result files have SHA-256 5a5e76fd87999a024a61d6c3b4be5ac59edc34a416b811ece56a3134a4d572a0 and 542cb8bb9f328b6d7c73de3e9afe035472286e9d4c4134623af9323d99cba547. The candidate search only seeds the interval contractions.
