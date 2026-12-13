# R3078. A necessary stretch contrast for every successful material transport

**Proved for the R2698 metric.** Keep $X,g=X^*e$, $A_{13},g_{13}$ and $Y_R$ as in R3071, with $X$ the original B initial map. Put $v_-$ equal to the direction of the first row of R3071 at its stated label. All decimals for the new label and vectors below also specify binary64 inputs.

**A second label on $A_{13}$ has the opposite sign.** On the same shoulder, at $(.4898755555555555,1.1617106434151754)$ with tangent $(-1,-.024440606955894343)$, the excess of $X$ over $g_{13}$ is within $10^{-8}$ ppb of $106.15032291$. This follows from [run 49049415068](https://github.com/Rogerhu12/math-research-public/commit/216153962c3bbae417607e14404edab747307ffc) as in R3071, part 0, report SHA-256 `78b9b7d87542a3f38fe25842dc8acb666355412a28e12432867864d5f72c4530`. Thus at every time the excess of $Y_R$ exceeds $89.950$ ppb. In particular one common dilation, even chosen separately at each time, cannot repair the original labels. For positive ratios $a<b$ the minimum over squared scales $c\ge0$ of $\max(|ca-1|,|cb-1|)$ equals $(b-a)/(b+a)$. Using $a<1-129.454\cdot10^{-9}$ and $b>1+89.950\cdot10^{-9}$ gives a price exceeding **109.702 ppb at every time**. At $1/4096$ use the same part's tangent $(-1,-.024441949154784683)$, which gives excess $>106.149$ ppb. Together with the $145.659$ deficit this gives $>125.904$ ppb even after optimal dilation at that clock.

**Constraint including a free change of scale.** Let $v_+$ denote the second label's direction measured at time zero. For a material diffeomorphism $\phi$ put
$$
 B_\phi(v)=g_{\phi(p)}(d\phi_pv,d\phi_pv)/g_p(v,v).
$$
Suppose that at any real clock, a similarity applied to $Y_R(t)\circ\phi$ meets $.01$ ppb on $g_{13}$. Necessarily
$$
 \frac{B_\phi(v_-)}{B_\phi(v_+)}>1+219.38\cdot10^{-9}.
$$
Indeed write $\epsilon=10^{-11}$ and $h=16.2\cdot10^{-9}$. In the ratio between the two directions the similarity cancels. Using R2874 at the two **new** labels gives the lower bound
$$
 \frac{1-\epsilon}{1+\epsilon}
 \frac{1-h}{1+h}
 \frac{1+106.150\cdot10^{-9}}{1-145.654\cdot10^{-9}}.
$$
This exceeds the stated number by cross multiplication. This is a condition on the intrinsic differential of the label map alone. It is independent of the locations to which the two labels move. It does not apply to an unrestricted change of the image.
