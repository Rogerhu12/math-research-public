# A complete turning shoulder with a uniform fixed-metric and curvature bound

Take the positive oblique cut of the translation disk at $x=3.27-Pf(y)$. Here $P=\tanh(.99\cdot3.2)$, $M=\sqrt{1-P^2}$, $f'=q$, $b_\lambda'=\sqrt{1-\lambda^{-2}q^2}$, and $q$ is the registered clipped hyperbolic tangent. The material arclength is $dw=p_0\,dy$, $p_0=\sqrt{1-P^2q^2}$. In the original superellipse the cut runs between the two roots of $((3.27-Pf)/3.30)^{128}+y^{128}=1$, within the two flat end pieces. The formulas below extend to the full interval $[-1,1]$. This distinction keeps the extra planar endpoints out of the disk intersection calculation.

Put $m=\sqrt{\lambda^{-2}-P^2}$, $L=(\sqrt{1-\lambda^2P^2},0,\lambda P)$, $n_0=(-\lambda P,0,\sqrt{1-\lambda^2P^2})$. For the true cut curve $B=B_0+b_\lambda e_y+m f n_0$, write $T=B_w$ and $N=L\times T$. Then $T_w=kN,N_w=-kT$, where $k=m q_y/(b'_\lambda p_0^3)$. The everywhere regular multiplier
$$
a={M\over m}\sqrt{(1-\lambda^{-2}q^2)/(1-q^2)}
$$
satisfies $ak=k_1$, including both sign changes and both flat wings. Subscript 1 denotes the phase $\lambda=1$.

For either sign, take $\theta(0)=0$, $\theta'=\pm.84 u^2(3-2u)$, $u=\min(s/.12,1)$. Define $F(0)=0,F'=\sin\theta$ and
$$
c=\sqrt{1-a^2F'^2},\qquad G(s,w)=\int_0^s c(\sigma,w)\,d\sigma,\qquad
Y=B+G L+a F N .
$$
The longitudinal domain is $0\le s\le1.12$, with endpoint turn $\pm.8904$ at phase 1. At $s=0$, the value and all first and second material derivatives agree with the original surface in its orthogonal cylindrical coordinates. Both signs define actual spatial positions over all $\lambda\in[.02,1]$.

Let $V=cL+aF'N,n_s=-aF'L+cN,r=1-k_1F$. In the orthonormal frame $(V,T,n_s)$, $Y_s=V$ and $Y_w=pV+rT+z n_s$, with
$$
 p=cG_w+aa_w F'F,\qquad z=-aF'G_w+c a_wF.
$$
Thus the single reference is the actual phase-1 metric $ds^2+r^2dw^2$ within each sign family. Write $I=\int_0^s F'^2/c$. Then $G_w=-aa_w I$ and $p=aa_w(FF'-cI)$. Monotonicity of $\lvert F'\rvert$ gives $0\le FF'-cI\le FF'$. The critical small quantity is
$$
 aa_w={M^2(1-\lambda^{-2})\over\lambda^{-2}-P^2}
        {q q_w\over(1-q^2)^2}.
$$
It has absolute value below $10^{-7}$ uniformly, even where the ratio of the two curvatures is undefined. With $r>0$, the reference-whitened spectral error is at most $\lvert p\rvert/r+(p^2+z^2)/r^2<4.4\,10^{-8}$.

For the spatial bound the normal is $n=(r n_s-zT)/\sqrt{r^2+z^2}$, up to overall sign. With $\alpha_s=aF''/c,\alpha_w=a_wF'/c$,
$$
 Y_{ss}=\alpha_s n_s,\quad Y_{sw}=\alpha_w n_s-aF'kT,\quad
 Y_{ww}=G_{ww} L+(a_{ww}F+kr)N+(r_w-ka_wF)T .
$$
In $G_{ww}=-(aa_w)'I-(aa_w)^2\int F'^4/c^3$ the prime means a $w$ derivative. Fraction bounds for the full material range, the complete time interval and both choices of sign are given in the evaluator. They bound all the displayed expressions before projection, and give $\max_i|\kappa_i|<.842$. This component estimate uses no assumption on an unmeasured mixed derivative or a third derivative of the normal.

The two phase variables $G,aF$ are constrained by the choice of a transverse foot. Increasing the integration order gives the displayed fixed reference error bound, without forcing the residual to converge to zero. In fact, for a general map $B+U_1L+U_2N$ write the unit longitudinal derivative of $U=(U_1,U_2)$ as $e(\alpha)$. Orthogonality forces $U_w=bJe$; equality of mixed derivatives in the $e$ direction yields $b\alpha_s=0$. A turning strip therefore has $U_w=0$ there. Matching its remaining metric component to $(1-k_1F)^2$, on the positive-radius branch, would require $k_1/k_\lambda$ to be constant across each active subarc with $F\ne0$. That ratio varies with $q^2$. A further isometric refinement must enlarge the ansatz to include its transverse tangential motion or solve the unrestricted two-dimensional system.

For a closed transverse curve completed by a straight segment followed by a prescribed soft turn, the original active arc and the return arc can separately have excellent metric control. If their longitudinal displacements on the two ends of a straight segment differ by $(\Delta G,\Delta(aF))$ in its perpendicular plane and its reference material length is $D$, the squared endpoint chord is $D^2+\Delta G^2+\Delta(aF)^2$. Every filling retaining these positions has longitudinally transverse metric upper error at least $(\Delta G^2+\Delta(aF)^2)/D^2$. Thus the original bound on the hard curved side does not extend across that interface by smoothing a multiplier. Its physical connections to a closed surface and its all-pair normal tube require additional arguments.

The executable rational scalar calculation and sampled Cartesian two-jets are in [the Fermi shoulder evaluator](../scripts/r940_turn_the_entire_oblique_side_of_the_translation_disk_in_fermi_coordinates_and_check_its_true_metric_and_curvatures.py).
