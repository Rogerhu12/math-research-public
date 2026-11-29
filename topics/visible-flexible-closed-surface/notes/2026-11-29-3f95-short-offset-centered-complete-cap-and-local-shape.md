# Whole original cap under offset-centered scaling and a local shape-operator replay

Session Astra-visible-flex-3f95e8ce-20261129. This is the actual R21 uncorrected reference cap, using R349, R354 and R357. The nonzero R342 field requires its own endpoint and transfer. All retained subsets are cut in the original physical arclength.

## Whole-cap offset bound

Use the donor-independent reference placement $Y_0=\lambda_0 X+h_0 e_z$, where $\lambda_0$ and $h_0$ are the exact binary64 values of .985 and −.225 used by R354. The extended R357 whole-cap reference obeys $W(Y_0)\cdot n>.39365$. Its height lower bound for cuts starting at $1.25$ is

$$z_0>1.518-\lambda_0\,(1.000000013)\,(2.022-1.25).$$

Here the displayed decimals in established inequalities denote rationals. The new physical placements have the same outer normal. On the upper half, write the R347 vertical component as $\phi(z-.79)$, where $a=.01$ and

$$\phi(r)=\begin{cases}0&r\le -a,\\(r+a)^2/(4a)&|r|<a,\\r&r\ge a.\end{cases}$$

The function is 1-Lipschitz and convex. Also $\phi(r)-r\phi'(r)\ge0$ on all three pieces. Thus $t\mapsto \phi(tr)/t$ is decreasing for $t>0$. For $0<q\le1$ this and the convex combination with the origin give

$$0\le\phi(qr)-q\phi(r)\le(1-q)\phi(0)=.0025(1-q).$$

For $q>1$ apply this to $1/q$ and multiply by $q$. For the new placement $Y=\lambda X+h e_z$, put $q=\lambda/\lambda_0$ and $c=h-qh_0-.79(1-q)$. The horizontal components of $W$ scale precisely by $q$. The preceding inequality and vertical 1-Lipschitzness show

$$W(Y)\cdot n\ge .39365q-|c|-.0025|1-q|,\qquad
Y_z\ge qz_0+.79(1-q)+c.$$

Both the intermediate and target heights are positive on the rectangles in the checker, so the upper-half formula applies. The first expression is concave in $(q,h)$, and the second is affine. Their minima are attained at rectangle vertices. The original $X_z$ is strictly positive by the reference height bound. Thus $|Y_{xy}|$ and positive $Y_z$ increase with $\lambda$, and $Y_z$ increases with $h$. R354's size tests are increasing in these quantities. With common upper corner $(1.015,-.175)$ the original whole-cap norm and mixed cap/arm size upper bounds continue to hold. The minimum of the new height gates exceeds $.233+2r$, paying the remote arm comparison. Curvature scales by $1/\lambda$. The relative Gram bound is unchanged upon scaling the target by $\lambda^2$. A further material rotation or ambient rotation about the same vertical axis preserves these conclusions.

The checker `scripts/3f95_short_r349_scaled_placements.py` takes the actual R357 and R354 receipts, and optionally the local curvature receipt below. It checks the old size corner and input identity, computes all four corners as Python rational numbers, and applies a $10^{-10}$ absolute margin to the support and height, with outward final decimal displays. With the original global curvature alone it can extend the $.113$ rectangle's lower height to $-.45$ at $\lambda\ge.958$. Lower-scale rectangles depend on the actually obtained improved all-piece shape-operator bound.

## Genuine finite-tail cells

The complete R21 curvature receipt uses 29,023 packets and includes the R6 collar and all 18,552 nonuniform finite-tail spans. Its compressed rows SHA-256 is `cb88576c24f831803b5fc2cf99bbb3dfa9a5be57e6337821c5d3bf7dc43fbaab`. Only 86 rows exceed 7 in the original bound. Their 27 physical spans lie between 17104 and 17168. All 86 lack a direct shape-operator entry. The worst old row 26658 on span 17125 uses background 6, perturbation Hessian 2.4625590078311785 and relative metric allowance $7.49904402343936\cdot10^{-9}$. Original whole-prefix curvature is below 5.547266 and the rectified capping pieces have curvature at most $10/3$.

`scripts/3f95_short_r349_local_tail_curvature.py` selects every original row exceeding a specified threshold and retains the original certified bound elsewhere. It verifies the original manifest, packet, 29,023-row certificate, streaming reader and all three interval backends. It downloads the same 24 compressed raw inputs and checks each manifest SHA. Its radial children use the original exact primitive and physical radii. It computes $n$ from outward enclosures of $X_r\times X_u$, intersecting its norm lower bound with $r\sqrt{1+w^2}(1-\epsilon)$. In the orthonormal background frame the second-form entries are

$$l=\langle X_{rr},n\rangle/(1+w^2),\quad m=\langle X_{ru},n\rangle/(r\sqrt{1+w^2}),\quad p=\langle X_{uu},n\rangle/r^2.$$

The smaller of the two outward bounds

$$\max(|l|+|m|,|p|+|m|),\qquad
\tfrac12\big(|l+p|+\sqrt{(l-p)^2+4m^2}\big)$$

is divided by $1-\epsilon$, using the existing relative metric proof on this same row. Independently, the old Hessian estimate is used with the locally certified background principal curvatures $|w_r|/(1+w^2)^{3/2}$ and $|w|/(r\sqrt{1+w^2})$. The child result is the least of the two new bounds and the old one. The new whole result takes the maximum across all children, all selected rows and the original complementary rows. This construction does not infer bounds from sampled curvatures. Public run 46293421461, job 141441917714, executed the consumer at threshold 6.75 using two radial children and 256 closed angle cells per threefold period. The executed consumer SHA-256 was `e334ed1e081a27811ab5bd350d5253a0d4ed6739449f6bbb9798eb60f52a1c8d`. It replaced 121 rows. Their new maximum was 5.886530587548836 at the old peak row 26658, on original span 17125. The normalized second-form bound supplies this value. Its independent background bound was 4.539057714324935 and the corresponding local perturbative bound was 7.00161677466155. The largest original complementary bound was 6.740821332730155, so the complete finite tail including R6 has curvature at most this value. The established original prefix and rectified cap bounds lie below it, giving this same complete original R21 bound.

The same execution certified the entire placement rectangle $[.8,1.015]\times[-.228,-.175]$ (binary64 endpoints). The actual whole-cap support exceeds .125611675025 and height exceeds .570034509636. Its curvature is below 8.426026665914, norm is at most 1.7780581693322552 and mixed bound is at most 3.58771610374078. These same bounds pay cap radius .115. The separate native continuation did not start in that run, since the requested physical height approximately −.23925 was below this rectangle's lower end. The distinct rectangle starting at scale .82 and height −.25 contains that physical point. No bridge successor was claimed from the unstarted solve.

## Higher placements using the retained norm and mixed bound

Let $Y_T=1.015 X-.175e_z$ be the actual R354 upper size corner. Its whole-cap norm $N_T$ is at most 1.7780581693322552, and its mixed bound $M_T$ is at most 3.58771610374078. For an upper placement $(l,h)$ with $l\le1.015$, put $v=l/1.015$ and $e=h-v(-.175)$. Then $Y=vY_T+e e_z$. The mixed quantity $m(P)=\operatorname{hypot}(2.194+|P_{xy}|,.233+|P_z|)$ is 1-Lipschitz in $P$. Its contraction satisfies $m(vP)\le v m(P)+(1-v)\operatorname{hypot}(2.194,.233)$. Accordingly the upper corner of the new rectangle satisfies

$$N\le vN_T+|e|,\qquad M\le vM_T+(1-v)2.207+|e|.$$

As above, the positivity of original and placed heights permits transferring this upper corner to every point of the new rectangle. This inequality and the four lower-corner formulas can use the small public scalar curvature receipt with SHA-256 `b891a86c33941da08e7f218dde21c69a82685788e478ea607dfd0483d4a4c4a6`. The generic checker is `scripts/3f95_short_r349_height_box.py`.

For $\lambda\in[.8,.9]$, $h\in[-.228,.10]$, integer-rational evaluation gives $W>.122053299391$, $z>.570034509636$, $K<8.426026665914$, $N<1.831775716651$ and $M<3.686452702826$. These pay radius .115. The rectangle $[.776,.9]\times[-.19,.10]$ also pays .115 with $K<8.686625428777$, $W>.122053299391$ and $z>.584093474344$. The rectangle $[.765,.9]\times[-.18,.10]$ pays .113 with $K<8.811531153897$ and $z>.583120499835$. Both have the same upper size corner as the first rectangle.

A separate single rectangle can contain the real four-parameter warm placement and scale .8 simultaneously. On $[.8,1.015]\times[-.24,-.075]$ the bounds are $W>.113611675025$, $z>.558034509636$, $K<8.426026665914$, $N<1.878058169334$ and $M<3.687716103742$, paying radius .113. Raising the lower scale to .802 gives $W>.116476954213$, $K<8.405014130588$ and pays .115. All displayed parameter endpoints represent their actual binary64 values, and the output bounds are rounded outwards.

The underlying strong displacement witnesses are the R351 moving donor's. These are complete retained-cap bounds, and a new joining field still requires its own control of the metric, curvature, support and size on the entire joining region.

## Actual native receiver at seven cuts

Public run 46289138235, job 141428484421, produced all 141 exact endpoint channels from the same 24 source pieces. The resulting compact NPZ was 21,457 bytes, SHA-256 `122ee45a5f8e71ccf34b9c323264414b67c52393baeae8458a11305389d55023`. The actual common correction starts at physical arclength 1.87216447886765 in the evaluator. The outer prefix ends at 2.021775895105453. At cuts 1.84 and 1.87 the nine reference entries had zero change. At 1.89, 1.92, 1.95, 1.98 and 2.005 the corrected receiver was used. All seven seed observers finished. The best screened Gram values, in that order including the two early cuts, were .0060918189, .032098092, .054521351, .095137386, .093411584, .112284453 and .123167748. None of these transplanted seeds passed the curvature gate. The final summary file was not written in that run because its source-hash call passed a string to the Path interface. Commit `a1403cbc6c04be7425d0feade4ba20dda51e5082` corrects the receipt call. The seven emitted rows are observations of those seeds, not an impossibility result for physical native receiver cuts.
