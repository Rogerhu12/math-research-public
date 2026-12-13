# R3522. The mixed B correction satisfies the geometric and regularity tests

On the R3199 rational $X_4$ on 36 use the array $C$ from [49168101495](https://github.com/Rogerhu12/math-research-public/actions/runs/49168101495), artifact 16698672404, constructed from part 2 of 49162990820. Take the exact binary64 multiplier $.98$ times `V[2,:,:,:141,:]` in that archive, interpreting binary64 numbers exactly. Use R3494's zero-extended cardinal cubics with 127 cells between the two stored radii and Chebyshev differences $k=0,\ldots,14$. The first two components have cosine and sine harmonics $2m$, $0\le m\le140$ and give the material velocity $V$. The third, with cosine harmonics, is a height $h$ along the cross-product normal, reversing its sign if necessary to use the outward convention. Extend by reflection and use zero on the disk. All fields are spatially $C^2$ and vanish at both endpoint clocks.

**Reduction to one linear inequality.** Let $K$ be twice the second fundamental form of $X_4$ and $E=(g_{X_4}-g_B)/\epsilon$ for $\epsilon=10^{-9}$. If
$$
 \|E-\mathcal L_Vg_B-hK\|_{g_B}<m,\qquad .46<m<.50
$$
on the whole shoulder and for all times of 36, the R3498 motion admits a replacement of global price below $\max(.479666,m)+.00012$ ppb. It keeps the endpoint displacements, has full reach $>.330694>.1D_0$ and is continuous in spatial $C^2$. This does not assert the linear inequality itself.

**Heights.** Use [49168983993](https://github.com/Rogerhu12/math-research-public/actions/runs/49168983993). On each cell take the four successive zero-padded radial controls $a,b,c,d$. The Bernstein controls are
$$
 (a+4b+c)/6,\quad (2b+c)/3,\quad(b+2c)/3,\quad(b+4c+d)/6 .
$$
Use first and second differences with factors $3/l,6/l^2$ for cell width $l$. Apply angular differentiation directly. Sample these controls with 1120 equal intervals per quadrant and 144 equal intervals per half-period of the time cosine. The product of secant factors for $280,16$ is below $1.036$ by R2558. Use the convex hull radially. Charge $.00005$ before the factor for each jet. The maximum sum of absolute coefficients per original control over angle and time is below $.727$, inverse width below 42. Even $10^5$ unit roundoffs on the absolute sums pays for the exports of the trigonometric factors and all contractions of lengths 141 and 15, including differences. The largest derivative multiplier is bounded by $\max(280^2,6\cdot42\cdot280,24\cdot42^2)$. At exact zeros use the R3494 floor.

The initial jet masses on 1362 strips obey R3494's $2.5,5.4,1000$ bounds by order, and initial minimum stretch exceeds $.22$. For each height control hull use the Euclidean gradient bound divided by $.22$ to get $b_0$, then use
$$
 (\sqrt{h_{rr}^2+2h_{rq}^2+h_{qq}^2}+5.4 b_0)/.22^2
$$
on absolute coordinate bounds for its intrinsic Hessian, by the tangential acceleration of the initial chart. Taking the maximum only after this calculation on each separate cell, the three maxima, for value, gradient and Hessian, are below $.273,70,30586$. Hence R3518 applies using this one fixed surface.

**Direct material map.** The first two hulls give $|V|<.047,|DV|<1.3$. Use $T=I+\epsilon V$ and compose by its inverse, so no derivative of the Lie term is required. On the normal graph use only R3518's extension and R3474's smooth transverse parametrization, allowing $.0001$ ppb for height approximation and the two normal graph charges. In fact $6.2(2\cdot10^{-7})+.000094+.000001<.000097$. Choose the smoothing and time partition with the remaining slack. The disk has old price below $.479666$ by R3494. The R3494 expansion of $T^*g_B$ with these bounds costs below $.000001$. Its denominator is at least $1-4\epsilon$ by the linear inequality, $|h|<.273$, $\|K\|<6.2$ and R3199.

Use R3498's exit and R3494's entrance, with supports sufficiently small. Before the entrance has ended the price is below $.391$ without either correction. Apply a common cutoff to the two fields, zero until the unmodified $X_4$ is reached and one before leaving the neighborhood of that small endpoint price. This works by convexity of the linear test. The last endpoint also has a neighborhood of price below $.391$ at $31/48$ by the $X$ bound from R2959 (also used in R3277), so one may cut off there too. Use zero near the ends in R3518's time selection. The old maps remain exact off 36, where the R3498 estimates apply.

**A witness.** Include $u=.6944120877366603$ in the finite time selection, with both cutoff factors one. Use binary64 $r=.04483303225806452$ plus $2^{-40}$ and $q=.8369527022999697$. In [49171095074](https://github.com/Rogerhu12/math-research-public/actions/runs/49171095074) evaluate
$
 \epsilon^{-1}\|g_{X_4}-\epsilon hK-T^*g_B\|_{T^*g_B}
$
by R3514's direct interval test. For $K$ take twice the three second derivatives against the normalized cross product. The value lies strictly between $.4709637882905947$ and $.4709637882905950$. In particular any realization with the indicated height and smoothing allowances at this point costs above $.47086$ ppb. The calculation is independent of the full grid test.

SHA-256 of the array file, height report and witness

    e11f6e31b6d139cae35696e471ead9781bad25faa7c51d7c19e3151642be0f7f
    820c9268906dcf6753f2d6db1dbbcd59373e6c6dcd1ff9cf9af3608c1eb77d57
    38e0d9570d5897993edda1b2fc824aba87415c59e9fde8fdee2bf4b63abf8653
