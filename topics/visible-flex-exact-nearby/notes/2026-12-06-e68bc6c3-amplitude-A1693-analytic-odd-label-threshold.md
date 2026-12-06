# A quantitative odd-label step at the selected threefold rotation

This note gives an effective test for the particular target $\alpha=(-1114+3\sqrt3)/1693$. The missing input is a uniform complex residual for the characteristic map of the selected physical scalar. The observed real-grid residual does not supply it. The conclusion concerns a translated pair of characteristic maps. The global nonlinear immersion equation and an exact vanishing of its physical counterterm are separate matters.

## Data and quantitative conclusion

Use angles of period $2\pi$ by multiplying the physical angles by three. Write $s=\pi\alpha$. Let $f$ be the actual increasing degree-one lift of the positive characteristic of a chosen real scalar on its principal negative band. The negative characteristic is $x\mapsto-f(-x)$. Choose a real normalized translation $b$ and an odd, increasing degree-one output label $H$. Define the degree-one odd input coordinate $t$ and the even defect $E$ by
$$
 t=\tfrac12[H(f(x)+b)-H(f(-x)+b)],\qquad
 E(t)=\tfrac12[H(f(x)+b)+H(f(-x)+b)]-s.
$$
The second function is expressed in the **new input coordinate**. Let $A=H'\circ H^{-1}$. Assume $A$ has sup norm distance from one at most $.17$ on $|\operatorname{Im}t|<r+r/16$, with $0<r\le.001$. Assume $E$ extends holomorphically to $|\operatorname{Im}t|<r$ with
$$
 \epsilon_0=\|E\|_r\le \frac{(r/16)^2}{1600}.
$$
There are an exact real translation $b_*$ and an odd increasing corrected output label $H_*$. Its paired input label then satisfies
$$
 H_*(f(x)+b_*)=H_{\rm in,*}(x)+s,\qquad
 H_*(-f(-x)-b_*)=H_{\rm in,*}(x)-s.
$$
The translation obeys $|b_*-b|<1.47\epsilon_0$ for nonzero defect; equality $b_*=b$ is allowed at zero. The correcting coordinate change is analytic on a nonempty strip. Thus, for $r=.0005$ it is enough to prove a sup bound $6.10\cdot10^{-13}$ on the normalized defect. The physical translation error is one third of the normalized bound.

For the finite 96-mode label from the selected refit, the [real data](2026-12-06-e68bc6c3-R487-scalar-microphase-receipt.json) give $\sum_{j=1}^{96}j|h_j|<.138$ in normalized coordinates, with a margin much larger than the binary64 summation error. On $|\operatorname{Im}z|<.002$ this gives $|H'-1|<.138e^{.192}<.168$. An analytic lift with $|H'-1|<.168$ there is univalent and its image contains the strip of width $.002(1-.168)$: integrate $\operatorname{Re} H'$ along vertical lines to separate the boundary images, use the degree-one lift and its injectivity on the convex strip. This supplies the required initial $A$ bound. It does not certify the assumed initial $E(t)$.

## A one-loss cohomological inverse in the strip sup norm

The [sharp arithmetic bound](2026-12-06-e68bc6c3-amplitude-A1693-constant-proof.md) gives $m\|m\alpha\|>\gamma=.09615$. Among the numbers $\|m\alpha\|$, $1\le m\le N$, the first is at least $\gamma/N$, and any two are separated by at least $\gamma/(2N)$: their difference is, up to sign and an integer, $(m\pm n)\alpha$ with $0<|m\pm n|\le2N$. Hence
$$
 \sum_{m=1}^N \frac1{\sin^2(\pi m\alpha)}
 \le \frac{\pi^2 N^2}{6\gamma^2}.
$$
For $q=e^{-2\delta}$ Abel summation bounds the exponentially weighted sum by $\pi^2q(1+q)/(6\gamma^2(1-q)^2)\le\pi^2/(12\gamma^2\delta^2)$. If $g=\sum_{m\ge1}g_m\cos(mt)$ has zero mean, Parseval on either displaced line gives $\sum |g_m|^2e^{2rm}\le4\|g\|_r^2$. Thus the odd solution of
$$
 [h(s+t)+h(s-t)]/2=-g(t)
$$
with $h_m=-g_m/\sin(\pi m\alpha)$ satisfies
$$
 \|h\|_{r-\delta}\le \frac{\pi}{\sqrt3\gamma\delta}\|g\|_r<18.87\|g\|_r/\delta .
$$

## Nonlinear correction using the two positive-foot evaluations

At an iteration set $y_\pm=\pm t+s+E(t)$ and $a(t)=[A(y_+)+A(y_-)]/2$. Suppose $\|A-1\|_{r+\delta}\le.25$. Choose $d=-\langle E\rangle/\langle a\rangle$. Its reality and $|d|\le4\epsilon/3$ follow on the real circle. Apply the preceding inverse to $g=E+da$. With $\epsilon=\|E\|_r$, this gives
$$
 \|h\|_{r-\delta}<50.4\epsilon/\delta,\qquad
 \|h'\|_{r-2\delta}<50.4\epsilon/\delta^2.
$$
Indeed the even right-hand side has norm at most $8\epsilon/3$.

Write $\Phi_d(y)=H(H^{-1}(y)+d)$, the real-time flow for $A$ starting at $y$. Compose $H$ on the left by $\mathrm{Id}+h$ and increase the translation by $d$. The exact new values are $\Psi(y_\pm)$ with $\Psi=(\mathrm{Id}+h)\circ\Phi_d$. On the input strip $r-3\delta$, the flow moves by at most $1.25|d|$ and $|\Phi_d(y)-y-dA(y)|\le .15625 d^2/\delta$. The latter follows by integrating the product $A'A$, bounding $|A'|\le.25/\delta$ by Cauchy. All intermediate values stay in the required strips if $\epsilon/\delta^2\le1/1600$. Replacing $h(\Psi_0(y_\pm))$, where $\Psi_0=\Phi_d$, by $h(\pm t+s)$ costs at most $(\epsilon+1.25|d|)50.4\epsilon/\delta^2$. The retained average cancels by the cohomological equation. Its new error, before changing the input variable, is therefore at most $140\epsilon^2/\delta^2$.

The new input label $t_1=[\Psi(y_+)-\Psi(y_-)]/2$ differs from $t$ by at most $50.4\epsilon/\delta+1.25|d|<.034\delta$ on $r-3\delta$. Cauchy bounds its derivative departure from one by $.034$ on $r-4\delta$. Its inverse exists on $r-5\delta$ by contraction in balls of radius $.1\delta$. Thus the same new error bound holds when expressed in $t_1$. The updated Eulerian coefficient is
$$
 A_1=[(1+h')A]\circ (\mathrm{Id}+h)^{-1}.
$$
On $r-4\delta$ its sup deviation from one increases by at most $1.25\cdot50.4\epsilon/\delta^2$. All maps keep the real symmetry; the input is odd and the mean discrepancy even.

## Infinite iteration

Use $\delta_j=r_0/(16\,2^j)$ and $r_{j+1}=r_j-6\delta_j$. Then $r_\infty=r_0/4$. For $B_j=\epsilon_j/\delta_j^2$ the recurrence is $B_{j+1}\le560B_j^2$. Thus $B_0\le1/1600$ gives $\sum B_j\le(1/1600)/(1-.35)$ and the total increase of the deviation of $A$ is less than $.061$. Starting below $.17$ retains the $.25$ hypothesis. Also $\epsilon_{j+1}/\epsilon_j\le140/1600$, so $\sum |d_j|\le (4/3)\epsilon_0/(1-140/1600)<1.47\epsilon_0$.

The changes of the labels and their real derivatives are summable. The derivative of the total correcting coordinate change remains positive since it is the product of factors $1+h_j'$ with summable deviations and all deviations below one. Each $h_j$ is real on the real line and analytic on a strip wider than $r_\infty$. On the strip $r_\infty/3$ repeated compositions stay in that wider strip: their imaginary heights increase by at most $\prod(1+50.4B_j)<1.05$, by vertical integration of each derivative. The changes converge uniformly there. The uniform error recurrence now gives the exact displayed equations on the real circle.

This criterion measures only a single actual analytic residual, in its specified coordinate. For the 7232-node finite field, verifying that residual across a strip and then passing the result to a true closed nonlinear solution still require independent estimates.