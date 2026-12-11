# R1738. All orders of the physical longitude at the spatial waist require independent time functions

This applies to **every** common-metric continuation of the six waist inputs of [R1734](R1734-a-space-geodesic-changing-torsion-and-six-proper-half-turn-closures.md), with the stated one-sided spatial derivatives. There is no condition on the other boundary or on the Gaussian curvature away from the waist. The result concerns the actual horizontal direction of the angular tangent, after posing by the prescribed waist and frame. It is independent of a choice of common transverse material coordinate.

For each of the six inputs there is an interval $0<u<u_0$ of waist labels with the following property. Take any finite collection of distinct pairs $(u,j)$, $j$ a positive integer. In Fermi coordinates $s,q$ based at this waist let $p$ be the longitude correction, meaning
$$
        \arg(F_q^1+i F_q^2)=\pi/2+q+p .
$$
The temporal functions $\partial_s^j p(0,u,t)$ in this collection are **linearly independent even modulo entire functions of time**. One can restrict the time observations to any open subinterval. Equivalently, a constant linear combination agreeing there with an entire function has all coefficients zero. One can add any fixed finite-dimensional space of temporal functions to the representation, at the cost of at most its dimension in this independence estimate. We only need smooth one-sided spatial jets to the orders used, for instance $C^{J+5}$ up to the waist for a test through $j=J$, with the prescribed spatial data. The spatial dependence may be nonanalytic. No temporal regularity is required of the continuation except what is forced by its data.

In particular, freeing the moving two-jets while using finitely many separated functions of time and longitude on the remaining spline layers, as in R1734, still cannot give the exact motion. Clamping any fixed finite number of additional true layers does not rectify this obstruction. This concerns exact representation at a fixed cutoff. There is no claimed positive error floor under simultaneous refinement.

## Complex singularities at distinct labels

Use the notation of R1734 for the curve. In all six cases
$$
 a=A-(A+d)t,\qquad b=B+(P_1-B)t,\qquad
 \psi=u-a\sin2u,\qquad \delta=b(\cos 2u-\cos 6u/9).
$$
Here $P_1$ denotes the column headed $P$. Put
$$
 k=\psi_u,\quad U=k\cos\delta,\quad V=\delta_u=-(8/3)b\sin^3 2u,\quad
 W=U^2+V^2,\quad n=\sqrt W,\qquad
 \tau=\frac{U V_u-V U_u}{W}+k\sin\delta .
$$
This is the ordinary physical Frenet data on the real interval. Continue these formulas as functions of $t$ at any fixed label. At $u=0$ the value $t_*=(A-1/2)/(A+d)$ is a simple root of $U$, and $V=0$. In each row $b(t_*)\ne0$ and $\cos\delta(0,t_*)\ne0$ by direct substitution. For all small positive $u$ the two nearby roots of $W$ are simple conjugates. Indeed $U\pm iV$ each has a simple root near $t_*$ by the analytic implicit function theorem, and $V$ is nonzero there. The real parts of the roots have expansion
$$
 t_*-\frac{u^2}{A+d}+O(u^3)
$$
by solving $k=0$ and noting $V=O(u^3)$. These analytic real parts are strictly decreasing for sufficiently small positive $u$. Shrink the interval so these are the only roots in a common neighborhood and $\cos\delta$ never vanishes there.

At either root $V=\pm iU\ne0$, $k\ne0$, and $U_u=4u\cos\delta+O(u^2)$, $V_u=O(u^2)$. Thus $W_u\ne0$ and $U V_u-V U_u\ne0$. Here subscript $u$ always holds $t$ fixed. In the local coordinate $W$ the singularity of $\alpha=\tau/n$ has a nonzero term of order $W^{-3/2}$.

## The leading term survives every common metric

Use the Fermi metric $ds^2+H^2dq^2$, with $H=1,H_s=0$ at the waist since $T'=nN$. Use frame $E=F_s$, $T=F_q/H$, $N$ the specified Frenet normal at zero and its continuation. As usual $l,m,n$ are the shape entries in that order. At zero $m=-\tau$, $n=\sqrt W$. The equations determining successive jets are
$$
 n_s=(m_q+H_s(l-n))/H,\quad m_s=(l_q-2H_s m)/H,\quad
 l=(K+m^2)/n,\qquad K=-H_{ss}/H,
$$
$$
 E_s=lN,\qquad T_s=mN,\qquad N_s=-lE-mT .
$$
The time dependence of each finite jet is therefore fixed by the input elementary functions, the chosen square root and finitely many spatial derivatives of the **common** metric. In particular analytic continuation of the jets in time is legitimate without analytic continuation of the actual immersion.

For a jet of order $j$ in $s$ use the following upper exponents, so exponent $a_0$ means $O(W^{-a_0})$ on the square-root cover.
$$
\begin{array}{c|ccccc}
 &n&m&l&E,N&T\ (j\ge1)\\ \hline
 \text{upper exponent}&5j/2-1/2&5j/2+1&5j/2+5/2&5j/2+1/2&5j/2-1
\end{array}
$$
At order zero $T$ is regular. The coefficient at the upper exponent in each entry, possibly zero, agrees with that from $H\equiv1,K\equiv0$ with exactly the same curve and initial frame.

Here are details of the induction. Coefficients are finite sums of powers of $W^{1/2}$ times functions smooth in the label and analytic in time near the chosen root. A label derivative raises the exponent by at most one. This bookkeeping also applies to a strict saving in the exponent, by factoring a vanishing leading coefficient along the smooth root graph in the time variable. At order zero the frame bounds are immediate from the formulas for $N,E$. In $l$ the term $K/n$ costs only $1/2$, whereas $m^2/n$ uses $5/2$. At any subsequent order the reciprocal jets of $n$ have bounds $5j/2+1/2$ by differentiating the inverse. All terms using $K$ have strict saving. In $n_s,m_s$ the leading orders come from $m_q,l_q$ respectively. Every occurrence of $H_s$ uses at least one derivative on it because $H_s(0)=0$, while a positive-order derivative on $1/H$ also lowers the bound. Thus the two scalar recursions and then the algebraic formula give exactly the displayed comparison with the flat jets. In the frame equations the products $lN,lE,mN$ give the indicated bounds. In $N_s$ the product $mT$ is strictly lower even when the zero-order tangent is used. This proves the comparison by induction, including label derivatives as needed.

For the longitude one may take the difference of the logarithms of $T^1+iT^2$ and $T^1-iT^2$ divided by $2i$, with the fixed angle removed. Both logarithm arguments at zero are regular and nonvanishing at the chosen root. In its $j$th derivative the linear term in the $j$th tangent derivative has exponent at most $5j/2-1$. Terms with two or more positive-order factors have strict saving. Hence the flat comparison holds also for $\partial_s^j p$ at exponent $5j/2-1$.

## Exact evaluation by the developable comparison

For the flat comparison the true solution is given in R1734, with
$$
             q=u+s\alpha(u),\qquad p=\psi(u)-q .
$$
Local inversion gives the exact formula
$$
        \partial_s^j p(0,q,t)=
          (-1)^j\partial_q^{j-1}\{k(q,t)\alpha(q,t)^j\} .
$$
For instance apply the change of variables in the integral of $\psi(u(s,q))$ against a compactly supported test function, first differentiating once in $s$ at fixed $q$ so the denominator $1+s\alpha'$ cancels the Jacobian. Differentiate $j-1$ further times and integrate by parts. At the root each of these $j-1$ derivatives can hit the singular power, giving exponent $3j/2+j-1=5j/2-1$. Its coefficient is nonzero since $k$, $W_u$ and the leading coefficient of $\alpha$ are nonzero and none of the factors $3j/2,\ldots,3j/2+j-2$ vanishes. This proves that the upper exponent is attained in the true longitude jet for **every** common metric.

The result persists under a common smooth change $s=s(x,y),q=q(x,y)$ with $s(0,y)=0$ and $q(0,y)$ a regular relabelling. Use the actual longitude of $F_y$ in place of $F_q$. For $Hq_y T$ the leading positive-order tangent derivative is multiplied by the nonzero factor $q_y s_x^j$ at zero, since replacing a transverse derivative by a label derivative costs at most one in place of $5/2$. A pure label derivative of $T(0,q)$ is regular. The extra term $s_y E$ has at least one derivative on $s_y$ and so has exponent at most $5(j-1)/2+1/2=5j/2-2$. After taking the longitude the leading term is multiplied by $s_x^j$. The contribution from changing the angular origin is immaterial for positive orders.

Finally, any finite alleged relation continues from real times along a path avoiding the isolated exceptional points to a punctured neighborhood of the root for any one represented label. All other labels are regular there. The largest order for that label with a nonzero coefficient has a strictly larger exponent than every smaller order and a nonzero leading term, a contradiction. This proves the independence.

In the R1734 scheme the clamped yaw at zero has the first two true derivatives, while the third transverse derivative is a fixed linear combination of the value, the first two derivatives and a polynomial in time from the free control rows. Already one label in the above interval excludes this equation. More generally the argument requires new nonseparated data at every successive order, even for a side agreeing with the flat comparison to no prescribed positive width.
