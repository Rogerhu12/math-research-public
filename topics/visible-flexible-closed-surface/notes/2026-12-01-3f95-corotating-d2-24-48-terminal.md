# Eight finite co-rotating position updates for the original R395 metric

Run [46584822968](https://github.com/Rogerhu12/math-research-public/actions/runs/46584822968), job 142428022416, used the finite D2 exterior archive `cfb067e51f012989b750f6aef87a5c5b786278b9c7b6068c85f895ab2954f1f0`, complete position `a41fcfeda4eb0d5a3fa726bbaac01d4e04350061afe747aeebe4c5abd9edce74`, and the original R395 angular-mean metric, archive `1a0293a603262c2fdcca32ea27e8b4df425f59f2e5a541760c9839709241707f`. Every Cartesian correction used the moving frame $Q(3h/2)$ and longitude $u-3h/2$ on all six charts. The feasibility objective includes Gram, curvature, coorientation, normal-pair, material-displacement and size terms.

| Periodic spans | Angular modes | Time degree | Accepted updates | Largest of three search-grid Gram peaks | Largest sampled absolute principal curvature | Opposite-chord material lower witness |
|---:|---:|---:|---:|---:|---:|---:|
|24|13|3|6|0.058018130700047285|2.7176673984355677|0.19083627876475062|
|48|17|4|2|0.05390258796252647|2.7434412410512303|0.19040886375316246|

The 24-span field `0a843d45688bd9ee2acb3aa347914758e908146214c3413c19d042463696172a` has archive `23a36cbd7de76e9679806e08ff517c79f4b2785bb099ff1b135149f2805183de`. Each of its six updates and its starting field received an independent grid observation. The last observation gave Gram 0.057362576849180384 and curvature 2.7313924308986643. The periodic quintic two-scale transfer to 48 spans bounded the entire rounding displacement by $1.890\,10^{-17}$.

The last 48-span field `e44dcba628c898e9cb28bcd442ec099d4a5c90109fdd956f72a404e5aa875b8b`, archive `93c2a0db16b649f5ad289b5d3e983e37659d563c8112bc852e33c49b8ed50879`, was accepted at 09:51:50 UTC. Its material witness was below the search floor 0.19185, and its curvature, coorientation and moving-normal terms still exceeded their search targets. The next solve retained all 25,200 unknowns and the full normal matrix at 3,909,708 observation points. The $0.001$ regularization produced 27 unsuccessful nonlinear trials. The $0.02$ retry assembled the same complete operator in 1,247.78 seconds and reported nine more trials before the job time limit at 11:26:56 UTC. The 48-span family has the three finite search-grid measurements in the table. Its independent final observer, the 96-span stage and continuous Gram and reach certificates remain open.

SHA-256 of the decoded terminal job log: `e8752eb7a602ca8d911329180d3b6a9086e48d93593865c47b0a019450149b82`.
