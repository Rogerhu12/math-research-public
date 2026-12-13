# R3454. Isolate the two remaining peaks on the refined B motion

Keep the last motion of R3450 with the R3019 replacement. In ppb the actual error on closed piece $61$ satisfies
$$
 .412<E_{61}<.493.
$$
The global error lies in $(.52842466,.693)$ and is attained on piece $20$ or $36$. All other pieces together cost below $.508$. In particular further improvement of just the terminal piece cannot lower that global maximum.

For shoulder 61 use [the four consecutive ranges](https://github.com/Rogerhu12/math-research-public/actions/runs/49141461531) of $309,309,309,307$ cells. In R3438 change the two spatial counts to $116,624$ and the time count to $9\max(8,d_{13})$. The time factor is below $1.065$. All four filtered readings of R3227 are below $.425252$ with extended initial defect below $.018653$. On the first range the unfiltered peak exceeds $.424773$ with raw initial defect below $.008970$. For shoulder 20 reuse R3446.

Use R3459 on both shoulders with
$$
 (a,b_*,b,c,L,n,m)=(1.90,.081,.008,.00066,5,10,4.67).
$$
The .081 is the single spectral row allowance of R3111. The shorter angular contraction in R3459 has at most 83 nonzero correcting modes per component by parity. Each control has at most seven layers. Thus $D<563$ and the arithmetic costs below $.0035$. Retain $.006$ at the nodes including truncation. For 61 the two cubic errors of R3227 and their product sum to less than $.035$. Thus the two shoulder prices are bounded by
$$
 1.065\left(\frac{(.425252+1.563(.006))/.965+.002}{1-.018653}+.000201\right)+.000201<.493,
$$
$$
 1.155\left(\frac{(.532287+1.563(.006))/.926+.002}{1-.018648}+.000201\right)+.000201<.693 .
$$
On the first range of 61 the actual nodal price exceeds $(.424773-.006-.002)/1.008971>.412$. No time extension is needed for this lower bound. R3438 and R3446 cover the disks and remaining exterior. R3019 and R2959 give $.54684,.341900$ on 36 and 37. Keep the early witness of R3438. OCTIC_REPORT SHA-256 in order

    5e656e88f7fd86a8ed2448b22a0e14f12c93743aa784508275d48be37a64237d
    f72b3d9eac5959dd7630c498bf6e44fd66aef8f115d996c253dbfa9d1dd4824a
    ad31908a8d7bf81ffbe73f4df244f44126b933818af36142ba5f8fdcc650d3b3
    ffd21ae94c6ce29a93f417efa3191caeba0373784e4af907098852e295c9666a
