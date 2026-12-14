# R3964. Angular second differences of the pressure contribution

Take the signed transfer before the final inverse Cholesky test of R3740, retaining both pressure squares. Use [49269230906](https://github.com/Rogerhu12/math-research-public/actions/runs/49269230906) on 19,33,42 with the indicated split only on the cubic pieces. At all 892 strips use the same degree-six pressure, retained tangent and normalized spatial coordinate as R3768. Retain the **recorded** triple Chebyshev coefficients of the price transfer on each block, in time, radius and local angle of degrees $11,12,16$. Denote the resulting matrix polynomial by $V$. For 19 take a single time interval, using the affine pressure law.

In chart norm the transfer error is below $.000362$. Indeed R3740 gives uniform cost $.000116+2200\,\mathrm{tail}$ and nodal error $.000010$. The three Lobatto norms have product below 22. In R3740's cardinal formula at mesh fraction $s$ put $p=s(1-s)$. Use $\sin\pi s\le4p$ by the chord bound for sine on $[0,\pi/4]$ after halving the distance from the midpoint in radians, and $\cot t\le1/t-t/3$ on $(0,\pi/2]$ by differentiation after clearing $t\sin t$. Pair distances $k+s,k+1-s$. The resulting bound is
$$
 \pi^{-1}\left[\sum_{k=0}^{n-1}\frac{4p(2k+1)}{k(k+1)+p}-\pi^2p/3\right].
$$
It increases up to $p=1/4$, since the $k=1$ derivative alone is at least $24/(2.25)^2$. For $n=11,12,16$ it is below $2.53,2.59,2.77$ respectively. Reserve $.000025$ for the DCT itself and the affine change from $q_j=\pi a_j/(2a_{72})$ to $j\pi/144$, where $a_j$ are the stored angles. Use $V$ on that regular mesh, so no derivatives across the angular breaks enter.

Let $G_*$ be the measured unperturbed initial Gram at the center of a block, and use its metric norm on individual coefficients. Let $\eta$ be the coefficient norm sum of $G-G_*$, $s$ the smallest nodal eigenvalue of $G$, and $h_g$ the R3740 interpolation reserve. For $\|Wg_BW^t-I\|\le\delta$ use
$$
 C=(1+\delta)\min\left(\frac{\lambda_{\max}(G_*)}{s-h_g-10^{-7}},\frac1{1-\eta-10^{-6}}\right)
$$
omitting the second term when $\eta\ge.99$. Use this recorded expression with $1.0008$ relative enlargement on the second branch, to cover the initial error of at most $10^{-7}$ in chart norm ($\lambda_{\min}(G_*)>.02$). Indeed that error costs at most $5\cdot10^{-6}$ in the center frame. The denominator of the second branch is at least $.009$ when used. The first branch uses R3740's initial metric bounds directly. With $A_j$ the sum of the $G_*$-norms of all coefficients of $V$ at angular index $j$, the $W$-conjugated $V,V',V''$ are bounded respectively by
$$
 M_l=C \sum_j A_j b_l(j) (2/\Delta q)^l,\qquad b_0=1,\quad b_1=j^2,\quad b_2=j^2(j^2-1)/3 .
$$
Indeed these are endpoint derivative bounds for the Chebyshev basis. For $v_l\ge \|W^{(l)}W^{-1}\|$, $Z=WVW^t$ satisfies
$$
 \|Z''\|\le M_2+4v_1M_1+2(v_2+v_1^2)M_0.
$$
The report records this expression times $(\pi/1440)^2/8$ using $\delta=.01$. Scale by $(1+\delta)/1.01$ if needed. For $(v_1,v_2)=(12,128)$ this costs below $.01335,.00939,.01227$ in piece order, including the angular derivative multipliers.

If $W$ is a trigonometric series with matrix coefficients $W_j$ and grid half-step $h$, let $b_l=h\sum_j |j|^l\|W_j\|_F$. Subtract $b_1$ from the smallest grid singular value to get a positive lower bound $\ell$. For $v_l$ the grid bound $c_l$ in Frobenius norm can be increased by $(b_{l+1}+c_lb_1)/\ell$, directly by subtraction. All derivative tests are on the retained polynomials. No numerical differentiation of transfer residuals is required.

For a four-point angular bound retain $M_3,M_4$ by the same formula with
$b_3=j^2(j^2-1)(j^2-4)/15$ and
$b_4=b_3(j^2-9)/7$. For $v_0=1$ the fourth derivative costs at most
$$
 \sum_{i+j+k=4}\frac{24}{i!j!k!} v_i M_j v_k.
$$
Apply the same extension rule to $v_3,v_4$. The second group of four columns records this estimate times $(\pi/1440)^4/24$.

For $(v_1,v_2,v_3,v_4)=(12,128,2048,32768)$ the costs are below $.000445,.000291,.000341$ in the same order. Even with $(64,4096,131072,2097152)$ they are below $.00364,.00255,.00327$.

For arithmetic, the tail is below $1.744\cdot10^{-12}$. The rounded nodes of $V$ before the time transform have entries below $40000$ even by the raw derivative bounds of R3740. In the separable forward transforms each row has absolute sum below $2.01$ and length at most 17. The output masses can be bounded more tightly using the small price of the signed transfer: applying R3768 before $W$ gives matrix entries below $3$, using $|G_{ij}|<5$ on these shoulders by R3740 and the transfer at most $.44$. For the time transform before the initial subtraction use the raw $40000$ bound instead, costing below $4\cdot10^{-10}$ per coefficient, including the subtraction. In the next two transforms use this endpoint bound and the absolute row sums. Over $12\cdot13\cdot17$ coefficients the resulting uniform cost fits $.000012$. The normalized angular grid is within $10^{-15}$ of the regular one by the run. Rescaling on each sector changes the price by less than $.00001$: one pressure derivative varies by less than $10^{-7}$ there from a grid-end perturbation by $10^{-15}$ using $2100$ times $12/.0218$ for each Bernstein row, with R3740's time row bound. The tangent variation is below $10^{-12}$ by R3860. The sign and mass sums use only positive final operations, with Cholesky quotient rounding as in R3740. More precisely for any symmetric triple its frame transformation uses entry sums of order at most $2\|G_*^{-1}\|$ times the largest entry, since each row of the inverse Cholesky factor has Euclidean length at most $\sqrt{\|G_*^{-1}\|}$. Hence a relative enlargement $10^{-8}$ suffices on each reported final mass, covered by the displayed roundings.

SHA-256

    aced139b3b0940b0e067e59ce42d0720ea25534f98ea8c184930186421afbbf9
    ef55e4ba78dcf36f8d1ef845e6010000ff790c3ff2bf6312a648c7253dbe0757
    c8d55e94780a24c4a306500050d2c4c406a0f3c5a0a1b9b6fa44d4ce3e9c9998
