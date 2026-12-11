# R2013 A travelling curvature reversal crosses into a fixed negative-curvature metric at spatial regularity $C^2$

There is a local construction on the other side of R2009's regularity threshold. It works on the actual R1997 moving arm, at the **same material labels for the whole motion**. It adds strips of strictly negative curvature past the flat extrusion, even where its nonzero meridian curvature changes sign through a simple zero moving through the strip. The resulting closed embeddings retain the quantitative thickness and displacement tests. They still need the metric matched on the interiors outside this enlarged network.

## A fixed metric and its characteristic equations

First we construct a local model, for $|x|,|y|$ small, with lower half a Cartesian extrusion of a unit speed plane curve of signed normal curvature x. On the upper half put
$$
 g=A(y)^2dx^2+dy^2,\qquad t_y=A^{-2},\qquad
 Z(t)=1/A(y),\qquad Z''+t^2Z=0,
$$
with $t(0)=0,Z(0)=1,Z'(0)=0$. Below zero take $A=1$. Then $A_y=-Z'$, $A^3 A_{yy}=t^2$ above zero. In particular $K=-t^2/A^4$ there. Seek second form entries
$$
 (L,M,N)=(A l,m/A,n/A^3).
$$
The Gauss and Codazzi equations become
$$
 ln-m^2=-t^2,\qquad l_t=m_x+B n,\quad m_t=n_x,\qquad B=A_y/A.       \tag{1}
$$
Indeed the only nonzero Christoffel symbols are $\Gamma^x_{xy}=\Gamma^x_{yx}=B,\ \Gamma^y_{xx}=-A A_y$. Put $v=t^2/2$ and $b_0(v)=t B$. This is smooth with $b_0=O(v^2)$ and $b_0'=O(v)$, by the series for Z in powers of $t^4$.

Use characteristics a,b and solve
$$
 v_{ab}=b_0(v)x_a x_b,\qquad
 x_{ab}=-\frac{x_a v_b+x_b v_a}{4v}.                            \tag{2}
$$
With $J=x_a v_b-x_b v_a$, set
$$
 l=\frac{2v_a v_b}J,\quad m=-\frac{t(x_a v_b+x_b v_a)}J,\quad
 n=\frac{2t^2 x_a x_b}J .                                       \tag{3}
$$
These give the determinant in (1). The forms $l\,dx+m\,dt$ and $m\,dx+n\,dt$ are $t\,t_a\,da-t\,t_b\,db$ and $-t\,x_a\,da+t\,x_b\,db$. Taking their exterior derivatives gives exactly the last two equations of (1) by (2). Only first and mixed derivatives are needed.

## Two characteristic triangles

We solve first for $x>0$. The terms with subscript 0 below solve (2) with $b_0$ replaced by zero.

* Outside, use $0<b<a<R$, $D=a-b,\ r=a$. On the diagonal prescribe $v=0$, $v_a=1/2,\ v_b=-1/2$ and $x=\sqrt{2a}$ with $x_a=x_b=1/(2\sqrt{2a})$. The leading solution is
$$
 v_0=D/2,\qquad x_0=\int_0^1 \sqrt{2(ua+(1-u)b)}\,d\mu(u),
$$
where $\mu$ is the probability measure of density proportional to $[u(1-u)]^{-3/4}$. Integration by parts gives $x_{0,ab}=(x_{0,a}-x_{0,b})/(4D)$. The derivatives $x_{0,a},x_{0,b}$ are positive and comparable to $a^{-1/2},(ab)^{-1/4}$ respectively. For the second estimate split the integral at $u=b/a$ and at $1/2$, or rescale u by $b/a$ near zero.
* Inside, use $a,b>0$, $D=r=a+b<R$. On $b=0$ prescribe the **actual** outer traces $x(a,0),v(a,0)$. On $a=0$ prescribe $x=0,v=b/2$. For $z=(a-b)/D$ and $I(z)=\int_{-1}^z (1-p^2)^{-1/4}dp$, set
$$
 v_0=D/2,\qquad x_0=C\sqrt D\,I(z).
$$
Choose $C>0$ by matching the outer leading trace on $b=0$. Differentiation gives $x_{0,ab}=-(x_{0,a}+x_{0,b})/(4D)$. The two derivatives divided by $C/\sqrt D$ are $I/2+(1-z)I'$ and $I/2-(1+z)I'$. The latter is nonpositive since $I\le (4/3)(1+z)I'$.

Here and below comparability uses fixed positive constants independent of sufficiently small R. Write
$$
 S_i=r^{-1/2}w_i,\qquad
 (w_a,w_b)=
 \begin{cases}
 (1,(a/b)^{1/4})&\text{outside},\\
 ((r/a)^{1/4},(r/b)^{1/4})&\text{inside}.
 \end{cases}
$$
In each triangle $|x_{0,i}|\le C_1 S_i$, and $|J_0|$ is comparable to $S_a+S_b$ with negative sign outside, positive inside. Indeed the inner difference of derivatives is $2C I'/\sqrt D$.

## Solving the full equations

Here are details to handle the singular corner and both edges. Write $x=x_0+X,\ v=v_0+V$. There is a solution with
$$
 |X_i|\lesssim D^2 S_i,\qquad |V_i|\lesssim D^3 w_i/r,\qquad
 |V|\lesssim D^4/r.                                               \tag{4}
$$
For each correction use the supremum norm of its derivatives divided by the respective weights in (4), denoted by $p_X,p_V$. The values come by integration from the data. In particular the third estimate follows from the second and the traces. Outside integrate in a from $b$ using $(\xi-b)/\xi\le D/a$, inside integrate from $a=0$ using integrability of the quarter power. The same bounds hold for differences.

Use the following integral iteration. For each unknown insert the current values in its mixed derivative in (2), subtract the leading mixed derivative, then integrate the result F to give new derivatives. Outside these two integrals are
$$
 -\int_b^a F(a,\eta)\,d\eta,\qquad \int_b^a F(\xi,b)\,d\xi .
$$
Inside they are $\int_0^b F(a,\eta)d\eta,\int_0^a F(\xi,b)d\xi$ plus the two given tangential trace corrections. These formulas produce gradients by the corresponding double integral. The inner input from the outer trace satisfies (4), as is seen by taking $b=0$ for the outer a derivatives.

For clarity, the contraction estimates are as follows.

1. The v integrand is bounded by a constant times $D^2 S_a S_b$. Its integrals satisfy (4). For example the outer b integral uses $\int_b^a(\xi-b)^2 \xi^{-3/4}b^{-1/4}d\xi\lesssim D^3 a^{-3/4}b^{-1/4}$. The inner integrals use $\int_0^b(a+\eta)^{3/2}a^{-1/4}\eta^{-1/4}d\eta\lesssim r^2 w_a$ and its swap. On fixed norm balls the difference of integrands has the additional factor $O(R^2)(p_{\Delta X}+p_{\Delta V})$, by $D\le r$, (4) and $|b_0'|\lesssim D$.
2. With v held at $v_0$, the x iteration for X has norm less than $.5$. Outside the two derivative estimates reduce to integrating $(D/4)(S_a+S_b)$ with D and S at the integration point. Dividing by the output weights gives at most $(1/2+1/(.75\cdot1.75))/4$ and $(2/1.75)/4$, using $\eta\ge a(\eta-b)/D$ and $\xi\ge a(\xi-b)/D$. Inside the corresponding bound is $(1/1.75+1/.75)/4$ in either order, by integrating $(a+\eta)^{3/4}(a^{-1/4}+\eta^{-1/4})/4$ or the swap.
3. The remaining x integrand is bounded by a constant times $D^2 r^{-3/2} w_a w_b\,p_V$ on fixed balls, by expanding $v_i/v-v_{0,i}/v_0$ and using $|x_i|\lesssim S_i$. Its integrals divided by $D^2 S_i$ are bounded. Outside the a derivative uses $\int_b^a(a-\eta)^2(a/\eta)^{1/4}d\eta\lesssim D^3$ with prefactor $a^{-3/2}$. For the b derivative use $\int_b^a(\xi-b)^2\xi^{-5/4}d\xi\lesssim D^3a^{-5/4}$. Inside use $\int_0^b(a+\eta)a^{-1/4}\eta^{-1/4}d\eta\lesssim r^2 S_a$. Differences have a factor $O(p_{\Delta V})+O(R^2)p_{\Delta X}$ in place of $p_V$.

In particular first fix a large enough V bound for the leading integrand and trace, then a large enough X bound, and finally decrease R. The balls are preserved and the iteration contracts in $\max(p_X,C_2p_V)$ for a sufficiently large fixed $C_2$. These estimates apply in the space of continuous gradients in the open triangles with the stated boundary data and weighted norms. We may require continuity of the derivatives divided by $w_i$ up to the open coordinate edges, away from the common origin. It holds initially by the formulas, including the outer limit of $b^{1/4} x_{0,b}$ by rescaling. The integral iteration preserves it by dominated convergence using the displayed integrable powers. The fixed point has the continuous mixed derivatives (2) in the interiors.

## Inverting and joining

Because $w_aw_b\lesssim w_a+w_b$, the error in J is $O(R^2)(S_a+S_b)$. At fixed small v outside, $v_a$ is positive so we solve for a and x increases with b by $-J/v_a>0$. Inside, $av_a+bv_b$ is comparable to D and positive. Solve on each ray for D, then x increases with z by the sign of J. These give a full upper neighborhood of the x axis to the right of the origin, joined exactly along the prescribed trace. In (3)
$$
 |l|\lesssim\sqrt r,\qquad |m|\lesssim \sqrt D,\qquad |n|\lesssim D/\sqrt r .
$$
At fixed positive x on the diagonal the limit is $(x,0,0)$ by the prescribed derivatives.

At $b=0$ one must also match the transverse characteristic direction. On either side set $(U,V_*)=\lim_{b\to0} b^{1/4}(x_b,v_b)$. The trace in a is the same and (2) gives
$$
 (v^{1/4}U)'=-x_a V_* /(4v^{3/4}),\qquad
 V_*'=b_0(v)x_a U .
$$
The first unknown $v^{1/4}U$ has a nonzero limit at the origin from the leading formula and (4). The second tends to zero. These two functions are fixed up to a common scalar. Indeed the second derivative equation here bounds $|V_*(a)|$ by $C a^{9/4}$ times the running supremum of $|v^{1/4}U|$, since $v$ is comparable to a and $x_a=O(a^{-1/2})$. Substitution makes the first right side integrable with running supremum factor $O(a)$. This gives uniqueness for zero initial difference. Thus (3), homogeneous of degree zero in the two transverse derivatives together, has identical limits. Its denominator after multiplication by $b^{1/4}$ stays nonzero for $a>0$.

At $a=0$ on the inner side, $x_b=0,\ v_b=1/2$ and $a^{1/4}v_a$ tends to zero by the first equation of (2) integrated from $b=0$, since $x_b$ tends to zero at each positive b. The dominating bound follows from item 1. Also $a^{1/4}x_a$ has a positive limit for small b by (4). Thus (3) limits to $(0,-t,0)$. Reflect to negative x making l and n odd and m even, which preserves (1) and continuity. The estimates at the origin give continuity there as well. For $y<0$ set $(L,M,N)=(x,0,0)$.

The Codazzi equations hold in distributions. The pieces have continuous matching coefficients and the separating curves are rectifiable, including the outer trace near the origin by the derivative bounds. Equivalently one can apply the form calculation on interior rectangles and take limits to the edges. There is no point mass at the origin by boundedness and shrinking perimeter.

## Realization

For completeness, the fundamental theorem in this use needs just the continuous orthonormal frame connection with distributionally zero curvature furnished by (1). On smaller rectangles smooth its entries by convolution. Curvatures tend uniformly to zero there since the quadratic connection products commute with this limit. For smooth skew connections, transport a frame first along a bottom edge and then vertically. The error in its horizontal equation is the integral of the curvature action along each vertical, with orthogonal transport, by differentiating the vertical equation. Hence these errors tend uniformly to zero. Continuous dependence of transport gives a $C^1$ limiting parallel frame satisfying both equations. The position differential from the two tangent columns and orthonormal coframe is closed by the torsion equations, so integration gives a $C^2$ immersion. Its initial oriented curve and transverse vector agree with the requested plane extrusion by the frame equations. On a sufficiently small patch it is embedded. Translating x by a parameter in a smaller patch preserves g and sweeps the simple zero of the initial curvature. The family is continuous in spatial $C^2$.

## The regular outer problem

We also need a uniform version away from a zero. For a smooth prescribed positive curvature $k(x)\ge c$ on an interval, take the inverse f of a primitive of k. Use its diagonal data $x=f(a),\ x_a=x_b=f'(a)/2$ and replace the square root in the outer leading integral by f. Keep $D=a-b$, and use weights $S_i=w_i=r=1$ in the estimates, on sufficiently narrow triangles with $D$ small. The v derivative corrections are $O(D^3)$, x derivative corrections $O(D^2)$ by exactly the integrals above, now with bounded leading derivatives. The linear x norm is at most $1/4$. This gives the solution with $l(x,0)=k(x)$ and continuous dependence on the data on smaller intervals. Only diagonal data between b and a are used at a given point. Negative k is handled by changing the sign of the whole second form. In particular on intervals away from zero the singular construction agrees with the regular outer one for small heights by the very same integral iteration and uniqueness. On the negative side use the reflected coordinate and the opposite sign. The frame matching is fixed by the extrusion below.

## The whole R1997 motion

Make the R2009 choice of reversal, using a smooth even kernel with strictly positive **constant** density on a small interval about zero. Take a short fixed material interval near the middle of the sweep, strictly inside the final turns. For the short arm at small q the reversal station is $s_*=6.14-l_0-q$, with terminal straight $l_0$. In the flat central portion of the kernel the signed meridian curvature is exactly $\pm\Lambda(s-s_*)$ for a constant $\Lambda>0$. For the other phases we need uniform separation from other zero crossings.

Indeed the long terminal turning length $\psi-\beta$ has a strictly positive minimum by R1997 and compactness. At small q the short positive turn has length bounded below as $r-j$ tends to $\pi/2-\beta(0)>0$. For $q\ge2\delta_0$ the short final reverse has length at least $2\delta_0$. Choose $\delta_0$, the terminal straight and the smoothing scale successively small, as in R2009. Near the station at $q=3\delta_0/2$ the only zero in any phase is therefore the one swept through the short side. These strict margins survive the small radius change on the long turn used for the image witness. Fix the short reversal there at unit radius.

Translate, reverse the sign of the second form if needed and scale the **entire local model** by $h=\Lambda^{-1/2}$ in both material lengths and space. The prescribed physical curvature becomes $\pm(s-s_*)/h^2$. The physical first form is
$$
 A(y/h)^2\,ds^2+dy^2
$$
on the new upper strip, identical for all stations. Here y now denotes physical transverse distance from a line inside the exact Cartesian extrusion of R1997, and the model's transverse length variable was $y/h$. Align the lower extrusion with the actual material arm by a rigid motion. Choose the fixed s interval and a slightly larger one so short that whenever the station comes close, the whole enlarged interval lies in the linear part of the profile and in the scaled model. For example, choose a proximity distance less than one quarter of both available half-widths, then an interval radius less than one fourth of that distance. Outside half that proximity range the prescribed curvature on the enlarged interval is bounded away from zero, so use the regular problem in the **same scaled coordinates**. The two choices agree on their overlap for sufficiently small common positive y width by the outer uniqueness just proved. Reversing the longitudinal coordinate in the regular construction only swaps and negates the characteristic labels up to constant shifts and reflects the position coordinate in (2). Thus it gives the same aligned solution. This supplies one continuous family for the complete clock, including the exchange of long and short sides.

Finally take the width much smaller than the reserved Cartesian strip. In the enlarged interval replace the original extrusion by the new patch on a smaller closed interval and through half the new width. Blend back with ordinary smooth cutoffs in s and scaled y before reaching the other boundaries. The difference from the extrusion has zero spatial jets through order two on $y=0$ at every phase. By uniform continuity of the second derivatives the change, its first derivatives and its second derivatives have sizes $o(\eta^2),o(\eta),o(1)$ for width $\eta$, so the cutoff change tends to zero in strong spatial $C^2$. Keep the original meridian itself and a positive strip about it unchanged. The replacements can be made at disjoint sites by reflection and the lower rotation.

Use the strict margins in R1997, taking the preceding smoothing with reach greater than $.999$ by the same approximation to unit thickness there. Small $C^2$ changes retain that bound by the local Taylor and separated-pair tests, uniformly on the compact clock. They retain the initial diameter bound and leave the belt labels and varying-radius patch unchanged. Thus the full closed moving family has the same tests and a single common metric on the retained network **and** these new open active strips. The cutoff transitions beyond the active strips and the remaining free regions have no common-metric claim.
