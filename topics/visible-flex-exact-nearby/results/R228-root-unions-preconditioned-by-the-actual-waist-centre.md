# R228. The two true root unions fit the inverse of the signed 128-dimensional waist centre

**Proved for the actual partial differential response.** Use the single selected member, the R200 mixed 192-mode trial on the original 128 physical inputs, and the R225 corrections on all 33 positive and 32 negative root panels. Include the terminal discrepancy of that same R200 trial and the selected homogeneous height return of R179. On the first 128 signed raw primitive output rows, denote the sum of these actual linear correction operators, with their physical signs, by $E$. For the R200 rational waist centre $W$,
$$
 \|EW^{-1}\|<.586091.
$$
The finite operator $W+E$ and its $32$-dimensional lower right block are invertible. Its low $96$-dimensional Schur complement has least singular value $>.0000299515$. This covers only the stated source supports and returns.

## Inputs and individual charges

In the original physical units the inputs are $x=v_{1:96}(r_*)$ and $y=(v_j(r_*)-(4j)^{1/3}u_j(r_*))_{97:128}$, with prescribed stable input zero for every higher $j$. The trial retains free high outgoing data, its independent root mean, both genuine Robin components at the outer end, and all its original 192 nonmean pairs. The first 128 signed waist outputs are $-u_j(0)/(4j)$ in the R200 convention. Orthogonal projection of the entire raw waist primitive onto them costs at most one. Define $P_x,P_y$ to be the orthogonal coordinate projections in **input** space. For the fixed-height part, restrict the genuine bilateral volume residual to precisely the R225 root unions and read the response under the same homogeneous prescribed ports. Linearity permits this restriction before propagation. Actual propagation, including its free mean, is the one used in R210 and R225. R200 also pays the affine correction to its two true terminal rows at fixed height. R179 pays the difference between the exact homogeneous selected-height and fixed-height solution on the original columns, separately, once. No height return of an individual partial error is added.

The R225 root charges in the two input groups are $.000017656783040$ and $.000005880403154$. The R200 terminal costs in the same units are $1.131960\,10^{-16}$ and $1.146100\,10^{-35}$. R179 gives selected-height unscaled primitive return $<2^{-31223140}2^{-28}$ per unit of its complete $(c,s)$ input. On the second group $s_j=y_j/\sqrt{1+(4j)^{1/3}p_{4j}(r_*)}$, so $\|s\|\le\|y\|$. Thus the following two rounded bounds cover all three contributions:
$$
 \|E P_x^*\|<g=.000017656783041,\qquad
 \|E P_y^*\|<h=.000005880403155.                         \tag{1}
$$
Here and below the inherited source upper bounds apply even if separate subresponses have opposite signs. On the two characteristic means R179 retains its joint bound. These independent output rows have not been appended to $W$ or assigned zero values.

## A bound for the first input component of the actual finite inverse

Write $W=\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)$, $S=A-BD^{-1}C$. By R200 put $w=.000016724476$, $s_0=.00013580074699$, $b=1.588038$, $d=.000018044897$. These are strict lower bounds for $\sigma_{\min}(W),\sigma_{\min}(S),\sigma_{\min}(D)$ in the order $w,s_0,d$, and $\|BD^{-1}\|<b$. Direct elimination gives
$$
 P_x W^{-1}=S^{-1}(I,-BD^{-1}),\qquad
 \|P_x W^{-1}\|\le \sqrt{1+b^2}/s_0 .
$$
Consequently the vector $(X,Y)=wW^{-1}f$ for $\|f\|=1$ has $\|X\|^2+\|Y\|^2\le1$ and $\|X\|<k=.23112$, since $w^2(1+b^2)<k^2s_0^2$. For $0\le u\le k$, the function $g u+h\sqrt{1-u^2}$ is increasing, as $g^2(1-k^2)>h^2 k^2$. Hence by (1)
$$
 \|EW^{-1}\|
 \le \frac{gk+h\sqrt{1-k^2}}w
 <\frac{g(.23112)+h(.97293)}w
 <\eta=.586091 .                                        \tag{2}
$$
All decimal comparisons are rational after $1-k^2<(.97293)^2$ is checked by squaring. Neither orthogonality of the two output errors nor a small norm on a complementary output row is used.

By the Neumann series $W_E=W+E=(I+EW^{-1})W$ is invertible, and $\sigma_{\min}(W_E)>w(1-\eta)>.00000692241$. Its lower right block $D_E$ satisfies $\sigma_{\min}(D_E)>d-h>.00001216449$. If $S_E$ is its exact low Schur complement, then $S_E^{-1}=P_x W_E^{-1}P_{\mathrm{low,out}}^*$. Thus
$$
 \|S_E^{-1}\|<k/[w(1-\eta)],\qquad
 \sigma_{\min}(S_E)>w(1-\eta)/k>.0000299515.
$$
The same low Schur is obtained on converting the finite stable input $y$ to $s$ by its genuine positive diagonal. Multiplying every raw output by the true scalar waist factor $b_{\rm waist}$ multiplies the finite Schur by that factor. No angular density composition has been commuted with an orthogonal projection.

## Remaining response

A further complete same-unit effective perturbation with ordinary operator upper $e$ may be added to (2) at cost $e/w$. For example $e\le.0000069224$ still yields invertibility of the full finite square and its lower right block, as $e<w(1-\eta)$ and $e<d-h$. This is an available budget. Remaining radial cells of the R200 trial have not been charged. In particular the old R191 distal contribution is anchored at a different trial. The raw rows 129–192 and every higher output, the complete true high incoming inverse and its two ordered crosses, all means, phase, independent boundary ports, metric variation, world matching, and nonlinear family are separate. A bound on an unscaled 128-row projection supplies no estimate in the stronger norm of a high matching inverse.

Sources: [R200](../results/R200-complete-192-mode-mixed-trial-and-physical-Schur-centre.md), [R210](../results/R210-first-bilateral-true-root-residuals-of-the-mixed-192-trial.md), [R225](../results/R225-actual-common-parameter-first-positive-source-and-root-unions.md), [R179](../results/R179-actual-selected-height-of-the-entire-homogeneous-mixed-root-space.md).
