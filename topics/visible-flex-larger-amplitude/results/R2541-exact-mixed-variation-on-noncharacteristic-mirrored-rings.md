# R2541. Exact inversion of the mixed metric variation on every noncharacteristic mirrored material circle

**Proved.** Let $Y(s,q)$ be an immersed material annulus with two vertical mirrors that act by reflection of $q$ and ambient reflection. Write $T=Y_q/|Y_q|$, $k=|T_q|>0,\ N=T_q/k,\ B=T\times N$, and
$$
 d=Y_s\cdot B,\qquad C=Y_{sq}\cdot B .
$$
Assume $d\ne0$ at every angle on the annulus under consideration. For a variation $V=b(s,q)B$ the two linearized entries satisfy
$$
 \delta g_{qq}=0,\qquad
 \delta g_{sq}=(db)_q-2Cb .
$$
The first identity follows from $T\cdot B=T\cdot B_q=0$. For the second, differentiate $Y_q\cdot V=0,\ Y_s\cdot V=db$ and use the product rule. In particular no radial derivative of $b$ occurs in the mixed equation.

**Exact periodic right inverse.** Let $R(s,q)$ be any smooth target mixed variation with the physical odd reflection parity. For any assigned $\beta(s)$, put
$$
 \Phi(q)=\int_0^q 2C/d,\qquad W(q)=e^{\Phi(q)},\qquad
 b(q)=\frac{W(q)}{d(q)}
 \left[d(0)\beta+\int_0^q R/W\right].
$$
All expressions are at the same $s$. This is the unique solution with $b(s,0)=\beta(s)$. Under either vertical mirror $T$ acquires a minus sign in addition to the ambient reflection. $N$ and $B$ transform by the ambient reflection alone. Thus $d$ is even, and $C$ and $R$ are odd, about both fixed axes. A primitive of either odd, full-period integrand is even about both axes and periodic. Both integrals above have this property, $W>0$ is even, and the computed $b$ has the required two mirrors without a solvability condition. If the annulus crosses a horizontal mirror at $s=0$, then $B$ acquires an additional minus sign under that mirror; $d,C$ are even in signed $s$, while $R$ is odd. Choosing $\beta$ odd gives the correct physical upper/lower extension. Smooth dependence on time and on $s$ follows from the integral. The formula covers every such material ring wherever $d$ is bounded from zero, regardless of the sign of Gaussian curvature.

For example with $L=\pi/2$, $d_*=\inf|d|>0$, and $\omega=\sup\Phi-\inf\Phi$ on the quadrant,
$$
 \|b\|\le e^\omega(|d(0)\beta|+L\|R\|)/d_*,
 \quad \|b_q\|\le[\|R\|+(2\|C\|+\|d_q\|)\|b\|]/d_* .
$$
The first bound uses $\Phi(0)=0$. On the original R2151 shoulder, $d=(Y_s\times Y_q)\cdot Y_{qq}/|Y_q\times Y_{qq}|$. Thus R2505 gives the hypothesis through $x=2.14$ in every angle and time. Both a real latitude and its mirror copies are covered.

**Actual position and radial response.** A finite update $Z=Y+\lambda bB$ satisfies, identically,
$$
 \begin{aligned}
 g_{qq}(Z)&=g_{qq}(Y)+\lambda^2|V_q|^2,\\
 g_{sq}(Z)&=g_{sq}(Y)+\lambda R+\lambda^2 V_s\cdot V_q,\\
 g_{ss}(Z)&=g_{ss}(Y)+2\lambda[d\,b_s+(Y_s\cdot B_s)b]+\lambda^2|V_s|^2 .
 \end{aligned}
$$
Hence canceling the current signed mixed error incurs an exactly quadratic angular and mixed price. There remains one arbitrary function of radius in the explicit homogeneous solution. More generally use first an arbitrary speed-preserving variation $V_f=fT+(f_q/k)N$, as in R2525, and apply the formula with $R-\delta g_{sq}(V_f)$. All first-order speed-preserving solutions of both prescribed equations are obtained in this way, with one arbitrary two-variable $f$ and one radial $\beta$. The remaining radial equation is therefore a scalar equation in those data. Finite multi-step constructions must recompute $T,N,B,d,C$ at the new physical positions and check the quadratic remainders. At rings with a zero of $d$, the displayed ordinary inverse does not apply.