# An inverse for the actual nonlinear scalar work and a single sequence of attachments

**Proved on the belt, with a conditional closed conclusion.** On the [actual augmented annulus](./R940-an-actual-full-width-augmented-annulus-and-a-pressure-potential-at-fixed-waist-time.md), any sufficiently small $f\in H^{54}(I)$ is exactly the ordered nonlinear work of a convergent sequence of static $rr$ metric increments, with a locally Lipschitz choice of the controls. The entire choice can be made using only the annular equations and $f$. The answer includes the nonlinear change of all the second forms which enter this work.

Consequently, for an initial closed pressure family with sufficiently small potential variation of this regularity, the needed changes can be chosen **before** solving the new caps. It suffices to lift this one countable succession of paths to the closed pressure equations, with the final convergence and geometry below. No temporal Sobolev bound on the *nonlinear closed* response, and no closed solution operator on an open ball of metrics, are required in this version.

## The contraction

Fix one bounded linear extension from $H^{54}(I)$ to periodic $H^{54}$ as in the [translated waist result](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md). For $y$ in a small ball in $H^{54}(I)$ use the real Fourier coefficients $c_n(y)$ of this extension as the amplitudes of the [ordered work construction](./R940-nonlinear-work-on-the-real-belt-in-two-moving-characteristic-feet.md). With $N=1+n$,
$$
 \sum N^{108}|c_n(y)|^2\le C\|y\|_{H^{54}}^2,\qquad
 \sum_n \|H_n\|_{C^8}\le C'\|y\|_{H^{54}} .
$$
Define $W(y)$ by the sum of the integrals
$$
        \int_0^1 \langle \mathcal S_{t,n,u},H_n\rangle\,du,
$$
where on the whole actual annulus the induced metric at step $n$ is
$G_0+\sum_{j<n}H_j+uH_n+pQ$. The scalar pressure $p$ may vary within the small range independently. Its patch has no effect on these integrals. The locally realized cofactor density $\mathcal S_{t,n,u}$ on the support is independent also of every $H_j$ with $j<n$. The linear terms sum in $H^{54}$ to $y$, including the constant term. By (1) and (5) of the ordered work result the remainders sum absolutely there, since $54+44<108$. In detail, $B=W-\operatorname{id}$ satisfies
$$
 \begin{aligned}
 \|B(y)-B(z)\|_{H^{54}}
 &\le C\sum_{n\ge0} N^{98}
          (|c_n(y)|+|c_n(z)|)|c_n(y-z)|\\
 &\le C_1(\|y\|_{H^{54}}+\|z\|_{H^{54}})\|y-z\|_{H^{54}}.
 \end{aligned}
$$
Here integration over $I$ bounds the Sobolev norm by the $C^{54}$ norm of each remainder. The estimate applies to the actual ordered increments even in the infinite sequence by absolute convergence of the control series and the support independence at each finite step.

Choose $\rho>0$ small enough for all the annular constructions and $2 C_1\rho\le1/2$. If $\|f\|_{H^{54}}\le\rho/2$, iteration from zero of
$$
                        y\longmapsto f-B(y)
$$
stays in the closed $\rho$ ball and contracts there. Its limit is unique in the ball, and depends on $f$ with Lipschitz constant at most two. Thus $W(y)=f$ and the whole sequence and final perturbation are specified. The latter is one time-independent $C^8$ tensor.

## A closed continuation test with that one input

Suppose the initial pressure family is closed with fixed reference $g$, restricting to $G_0$ on the belt, and induced metric $g+p_0(t)Q$. Take its corrected potential $\mathcal P_0(t)$ from the actual annulus result, with
$$
    f(t)=\mathcal P_0(0)-\mathcal P_0(t),\qquad
                         \|f\|_{H^{54}}\le\rho/2 .
$$
Use exactly the sequence just constructed. Assume at every finite step there is a closed lift during $0\le u\le1$, starting at the previous end and inducing
$$
                    g+\sum_{j<n}H_j+uH_n+p_{n,u}(t)Q .
$$
Require agreement with the annular cofactor densities on the two supports, including the phase function $A(t,p)$ on the pressure patch. Use compatible normals. It suffices to have piecewise $C^1$ dependence on $u$ into $C^2$ separately at each $t$, with corresponding pressure regularity, and small pressures. Suppose the ends have a subsequence converging uniformly in time into spatial $C^2$ to a $C^1$ time path of immersions with the required tube, embedding and simultaneous displacements. Pressures then converge uniformly along the subsequence by the metric equation evaluated where $Q\ne0$, and the limiting pressure is $C^1$. Keep the closed geometry assumptions with the initial diameter of this final path.

At step $n$ the exact potential difference is the corresponding work integral. This follows by the [corrected first variation](./R940-an-actual-full-width-augmented-annulus-and-a-pressure-potential-at-fixed-waist-time.md#corrected-scalar-potential-with-the-waist-clock-held-fixed) applied on each differentiability interval, including at nonzero pressure. The potential at the limit is continuous under the asserted convergence by its integral formula. Telescoping gives exactly $\mathcal P_0(t)+f(t)=\mathcal P_0(0)$. The limiting metric has the form $g+\sum H_j+p_\infty(t)Q$, and the remaining pressure pairing is $A(t,p_\infty(t))$. Thus
$$
             0=-\int_0^{p_\infty(t)} A_t(t,v)\,dv .
$$
Since $A_t>1/2$, this forces $p_\infty=0$ identically. This supplies the exact metric equation on the closed path under the stated hypotheses.

The hypotheses on closed lifts carry the cap compatibility, including its possible effect on the prescribed waist. A small spectral error of a closed computation does not supply an initial solution with a single pressure residual or this $H^{54}$ estimate. These points and the global geometry after attachment remain to be realized.
