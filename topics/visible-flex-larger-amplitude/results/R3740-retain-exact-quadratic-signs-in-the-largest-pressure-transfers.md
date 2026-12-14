# R3740. Direct phase signs for the three largest cubic transfers

On R3640 arcs 20,38,61 the full costs in ppb are below $1.09689,.82441,1.16218$. Use [49231159805](https://github.com/Rogerhu12/math-research-public/actions/runs/49231159805) in that order. Keep R3684, R3696 and R3664 for cells where the whole time piece and strip were already bounded in transfer by $.40,.54,.54$ respectively. The stored reports index the same radial strips, verified again by endpoint comparison. There are $177,371,249$ strips with work remaining.

Use R3664 on those pieces, but keep both exact quadratic terms $10^{-9}(D^tD-D_0^tD_0)$ in $V$, and use $.0011$ in place of $.007$. The same tensor degrees suffice. At every spatial sample conjugate all time coefficients by the inverse Cholesky of $G$. For $G=(g,f,h)$ and each $V_i=(a,b,c)$ in symmetric triple notation write $m=gh-f^2$ and use
$$
 W_i=(a/g,(gb-fa)/(g\sqrt m),(f^2a-2fgb+g^2c)/(gm)).
$$
Besides the sum of $\|W_i\|$ we may use
$$
 \max_{0\le j\le48}\|\sum_i W_i\cos(ij\pi/48)\|+
 \sum_i\|W_i\|(i\pi/48)^2/8
$$
by piecewise linear interpolation of each scalar projection. Norms use absolute half trace plus hypotenuse of half difference and off diagonal. Use the better bound per fitted cell.

For the smaller reserve compare first with the retained polynomials formed from the converted coefficients, including the rounded pressure position controls. Their departure from the intended fields is a **uniform** cost before sampling. R3664 gives below $.000116$ plus $2200\,\mathrm{tail}$, including the change in the quadratic terms below $10^{-9}\cdot2101\cdot10^{-5}$. Keep its $G$ allowances.

For interpolation in each cosine variable at degree $n$, the norm is at most $2+2H_{n-1}/\pi$, where $H$ is a harmonic number. Indeed extend the samples evenly and sum the trigonometric cardinal kernels $\sin(nu)\cot(u/2)/(2n)$ at phase displacements $u$ from the $2n$ nodes. Their expression follows by summing the cosine series with final mode half weighted. The two adjacent terms cost at most one each, the next two at most $1/\pi$ each, then $1/(2\pi)$ and so on by $|\cot(u/2)|\le 2/|u|$ on $[-\pi,\pi]$. Thus degrees $11,12,16$ amplify sample errors by less than 65 together.

Allow $10^{-9}$ per tangent matrix as in R3600 for evaluation of the fixed series, and $4\cdot10^{-8}$ per raw pressure field at the nodes. Indeed R3580's normalized argument error below $3\cdot10^{-13}$ gives Bernstein row-sum error below $5\cdot10^{-12}$ including both axes. The raw derivative controls are below 2100 per entry by subtraction of the affine field. Include 300 roundings per contraction and use $\sqrt6$ for matrix norms. The pressure time weights have absolute sum below 4.51 and entry errors below $10^{-12}$ as in R3664. The tangent time basis entries err by less than $10^{-12}$, so allow also $620\cdot10^{-12}$ there. Consequently each mixed sample costs below $.000010$ including the quadratic, pressure weights, initial value and final products, by
$$
 2(2100\cdot1.62\cdot10^{-9}+1.57(5.51\cdot4\cdot10^{-8}+9\cdot2100\cdot10^{-12}))+10^{-6}.
$$
Cosine additions use rounded Arb phases. In Cholesky, $g>.02,\ m>.0004$ and entries below 5 give absolute evaluation mass for the last component at most $20\cdot3/m$ by $f^2\le gh$. Even 50 roundings there and relative determinant error below $2\cdot10^{-14}/m$ in final division cost below $10^{-7}$ per entry, since the exact quotients are bounded by the recorded radii up to this error. Thus $10^{-4}$ covers arithmetic of the signs, transport to all phases and R3600's transform and alias allowances. The sum fits $.0011$.

The resulting transfer bounds are $.403884,.552401,.669174$, with tails below $1.062\cdot10^{-8}$. Add $.693,.272,.493$ respectively and apply R3580, using R3732 for 38. Consequently the same $E(1)$ of R3732 is below **1.16218**. Indeed all other cubic transfers in R3696 (including the four other rows of its third part, individually below $.41257$) cost below $.45530$ apart from 33 and 42, whose full prices are below $1.086$. Keep R3732 on the affine arcs, 36, 37 and the two joins. R3732's strict descent thus applies for every $0\le s\le .298$ and $s<t\le1$, since $2.00787(1-s)-.82441s>1.16218$.

SHA-256

    60115e269a4a7ad227268f065ecc24f54ee961461fdeda8f3bd8a083406b230e
    49d51c7190e6bc0985b57e9b8a243f32bb8b2aeca87494ea3322939df196bede
    c2ff773a32a8e3ee4369f38c76951f0a6fb7ab4e755e0921c7d85c36f7c540b9
