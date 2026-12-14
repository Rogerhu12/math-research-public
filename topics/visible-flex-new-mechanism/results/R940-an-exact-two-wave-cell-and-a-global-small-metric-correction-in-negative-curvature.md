# An exact two-wave cell and a global small metric correction in negative curvature

**Proved.** On the negative curvature region of an immersed surface one can produce a simultaneous correction in both asymptotic directions with arbitrarily small fixed curvature cost. The leading fast equation, including the quadratic product between the two waves, is solved **exactly**. This gives a superlinear improvement of the uniform Gram error in one step under the conditions below.

Let $X_t$ be a continuous family in spatial $C^4$ of immersions of a compact oriented surface, $0\le t\le1$, with induced metrics $G_t$. Use the normal $N$, second form $B=\langle N,d^2 X\rangle$, shape operator $S=-dN$ in the tangent frame, and norms in any fixed finite atlas. Put $K=K_{G_t}$. Let $h_t$ be continuous in spatial $C^2$, supported on a compact subset of the open spacetime region $K<0$. Assume $h$ vanishes outside the support of a cutoff $\chi$ as specified next, with
$$
           h_t=\chi_t^2\,\widehat h_t,\qquad
         \widehat h_t(T,T)>0\quad\text{when }T\ne0,\quad B(T,T)=0              \tag{1}
$$
on a neighborhood of the support of $\chi$. The cutoff is spatially $C^2$, continuous in that norm in time, and supported in a compact subset of that negative region. The tensor $\widehat h$ has the same regularity. Its mixed component in asymptotic directions is arbitrary.

There are constants $C_0,L_0\ge1$ depending on this input such that for $0<e<1$, $L\ge L_0$, $\sqrt e L\le1$, one can form a continuous family of spatially $C^2$ maps $Y_t$ with
$$
 \begin{aligned}
    \|Y_t-X_t\|_\infty&\le C_0 e L,&
    \|Y_t-X_t\|_{C^1}&\le C_0\sqrt e,&
    \|Y_t-X_t\|_{C^2}&\le C_0/L,\\
    \|G(Y_t)-G_t-e h_t\|_\infty&\le C_0 e^{3/2}L^2 .                           \tag{2}
 \end{aligned}
$$
The change is supported in $\operatorname{supp}\chi$. In particular take large fixed $L$ to give $O(e^{3/2})$ error at a prescribed small $C^2$ cost. Taking $L=e^{-\delta}$ for any $0<\delta<1/4$ gives $o(e)$ error with $o(1)$ cost in $C^2$. Only the surface and the fields are differentiated in space. There is no regularity assumption on time derivatives. A single coordinate chart covering the negative band, a periodic characteristic parameter, or absence of changes of characteristic labels is unnecessary.

For embedded images with strict uniform reach slack and strict simultaneous displacement margins the perturbed family retains these properties for large enough $L$ and small enough $e$. The construction also has a common-target form at the end of this note. It provides one improvement, with constants controlled by derivatives of the input tensors. It does not imply iteration at a fixed target from the sup norm alone.

## An exact cell with both waves

Freeze the coefficients and write two independent covectors $l_1,l_2$ with
$$
            B=k(l_1\otimes l_2+l_2\otimes l_1),\qquad k>0 .
$$
We use the covectors of unit length for $G_t$. They are defined up to simultaneous reversal and interchange. Arrays written in the $l_1,l_2$ coframe are **covariant** components, with tangent vectors for these components given by the dual basis. In particular the shape and desired increment matrices are
$$
        B_0=\begin{pmatrix}0&k\\ k&0\end{pmatrix},
         \qquad h=\begin{pmatrix}p&c\\c&q\end{pmatrix}.
$$
We have $p,q\ge0$ by (1).

Choose smooth bounded waves $A(b),D(a)$ each with mean zero, using finite sums of sines of real nonzero frequencies. The mean is the constant term of a trigonometric sum, allowing incommensurable frequencies. Suppose
$$
 \langle D^2\rangle=\beta=p/(4k^2),\qquad
 \langle A^2\rangle=\alpha=q/(4k^2),\qquad
            \max(\|A'\|_\infty,\|D'\|_\infty)\le1/2 .
$$
A subscript $-1$ or $-2$ denotes one or two successive primitives of a zero-mean trigonometric sum with the constant of integration chosen for zero mean each time. Set
$$
            x=a+A(b),\qquad y=b+D(a).
$$
This is a smooth diffeomorphism of the whole plane. The equations for $a,b$ at given $x,y$ are a contraction of factor at most $1/2$ in the maximum norm, and the Jacobian determinant is at least $3/4$. Define
$$
 \begin{aligned}
 \Phi&=-2k\big(D_{-1}(a)+A_{-1}(b)+A(b)D(a)\big)-c/(2k),\\
 W_1&=-2k^2\big((D^2-\beta)_{-1}(a)-\beta A(b)
          +2D(a)A_{-1}(b)+A(b)D(a)^2+2A_{-2}(b)\big),\\
 W_2&=-2k^2\big((A^2-\alpha)_{-1}(b)-\alpha D(a)
          +2A(b)D_{-1}(a)+D(a)A(b)^2+2D_{-2}(a)\big).
 \end{aligned}                                                               \tag{3}
$$
For single periodic input waves of period $L$ these fields are $L$-periodic in each fast variable. Omitting the arguments $a,b$, direct differentiation gives
$$
 \begin{aligned}
       d\Phi&=-2k(D\,dx+A\,dy),\\
       dW_1&=-2k^2\big((D^2-\beta)\,dx+2(A_{-1}+AD)\,dy\big),\\
       dW_2&=-2k^2\big((A^2-\alpha)\,dy+2(D_{-1}+AD)\,dx\big).
 \end{aligned}
$$
Indeed in the second equality one groups the terms in $da+dA$ and $db+dD$. This proves the full matrix identity, with differentiation in $x,y$,
$$
       2\operatorname{sym} dW-2\Phi B_0+d\Phi\otimes d\Phi
                         =\begin{pmatrix}p&c\\c&q\end{pmatrix}.              \tag{4}
$$
The off-diagonal row uses the $AD$ term in $\Phi$ as well as the mixed derivatives of $W$. In particular (4) is valid pointwise and does not depend on averaging the product of the fast modes.

## Choosing waves on the entire support

Use finitely many compactly supported chart cutoffs $w_j$, smooth in space and continuous in time, with $\sum w_j^2=1$ on a neighborhood of the support in (1). On each chart take two functions $\psi_{j,1},\psi_{j,2}$ whose differentials in space are nonvanishing and annihilate respectively the two asymptotic line families in some local order. Such charts exist by taking short flow boxes for each of the two nonvanishing line fields and restricting to their intersection. The line fields are spatially $C^2$ because the second form has that regularity and the two roots are distinct. The flow box construction by integration from a transverse segment gives spatially $C^2$ functions with continuous dependence in that norm on the time parameter, by the first and second variational equations for the flows.

We describe first the construction **when the phase differentials have two continuous derivatives**. The regularity adjustment for the general case follows below. At any point choose the ordered coframe $l_i$ locally. Relabel the two functions of each contributing chart to correspond to this order, so
$$
                 d\psi_{j,i}=d_{j,i} l_i,\qquad d_{j,i}\ne0 .
$$
Choose positive constants $m_j$ so that all the absolute values of $m_j d_{j,i}$ for different charts lie in disjoint compact intervals in $(0,\infty)$. This only uses the finite upper and strictly positive lower bounds for the two phase gradients over the support of each chart cutoff. Select the intervals in increasing order. Now for $i=1,2$ form the wave in a real dummy argument $z$
$$
 Z_i(z)=\frac{\chi \sqrt{\widehat h_{ii}}}{\sqrt 2\,k}
  \sum_j w_j\,\operatorname{sign}(d_{j,i})\,
    \sin\left(\frac{m_j\psi_{j,i}}{\sqrt e L}
                   +\frac{m_j d_{j,i}}{L}z\right).                           \tag{5}
$$
Use $D=Z_1,\ A=Z_2$. Disjoint frequencies give exactly the required means of squares. All frequencies of the two waves, or of the nonconstant terms of the squared waves, lie in absolute value between $c_1/L$ and $C_1/L$ with fixed positive constants. This is enough for all primitives in (3). No higher-order nonresonance assumption occurs. Choosing $L_0$ sufficiently large gives the derivative test for the inverse cell.

At each physical site evaluate (3) at $x=y=0$ with this site's waves. Use the scalar $\Phi$ and the covector $W_1l_1+W_2l_2$. They are independent of the coframe choices. Interchange simply permutes the two variables in (3). Simultaneous reversal sends $Z_i(z)$ to $-Z_i(-z)$ and hence $(a,b)$ to $(-a,-b)$ at evaluation. The first primitives of the original waves have unchanged values there, and their second primitives and the first primitives of the centered squares change sign. Thus $\Phi$ is unchanged and the two components of $W$ change sign together, as required. A chart cutoff that vanishes in a neighborhood contributes no term, including in the centered squares. These facts also justify the construction across all chart overlaps. Outside the support both fields vanish and the construction extends with the stated regularity.

## Derivative estimates and the phase regularity

Only the rapid phases $m_j\psi_{j,i}/(\sqrt e L)$ are differentiated at the fast scale. For a spatial tangent $T$ their increments are exactly those for translating the argument of every $Z_i$ by $l_i(T)/\sqrt e$, with the slow coefficients fixed. Translating the two waves by $\sigma_1,\sigma_2$ translates the output in (3) by $(\sigma_1,\sigma_2)$ in $(x,y)$. In fact adding $\sigma_1,\sigma_2$ to the new $a,b$ gives the old solution at $x+\sigma_1,y+\sigma_2$. Taking zero-mean primitives commutes with translation. This proves the fast chain rule used below.

For the $C^4$ hypothesis, a phase $\psi$ need have only two derivatives, so the coefficient $|d\psi|_{G_t}$ in the dummy frequency of (5) may be only $C^1$. Smooth **this positive coefficient alone** in each phase chart at scale $\lambda=\sqrt e L$, keeping its sign convention and the original phase itself. For $\lambda$ sufficiently small the smoothed absolute coefficient differs from the old one by $O(\lambda)$, has uniformly bounded first derivatives and second derivatives $O(1/\lambda)$. Use a cutoff supported a little beyond the chart weights for this mollification. This operation is independent of the signs or permutation of the chosen coframe, and can be applied with the local original order. The frequency separations and the means persist. With the smoothed coefficients (4) holds exactly. The discrepancy in differentiating a rapid phase compared with translating the waves is $O(1)$ since its prefactor is $1/\lambda$ times a difference $O(\lambda)$. For $\lambda$ in a fixed interval away from zero replace the smoothing scale by its minimum with a sufficiently small constant. The same estimates hold with constants enlarged.

Here are explicit orders for the chain rule. At evaluation, $a,b$ are bounded independently of $L,e$, since they are values of the negative waves at each other. At fixed rapid phases the values of $\Phi,W$ and their first derivatives in slow parameters have bounds $O(L),O(L^2)$ respectively, and their second derivatives in the slow space coordinates have bounds $O(L/\lambda),O(L^2/\lambda)$. These follow term by term from (3), the bounds on inverse frequencies and the inverse of the cell Jacobian. Each derivative in a phase variable alone costs a bounded factor for these same estimates, since it acts on coefficients of sines and cosines before inversion. The actual second spatial derivatives are therefore bounded by $O(L/\lambda^2)$ and $O(L^2/\lambda^2)$. The $1/\lambda$ multiplying second derivatives of the actual rapid phase functions is sufficient here.

Define the normal and tangential displacements by
$$
             f=e\Phi,\qquad \xi^\flat=e^{3/2}(W_1l_1+W_2l_2),
             \qquad Y=X+fN+dX\,\xi .
$$
The musical isomorphism and the covariant derivative are taken for $G_t$ with the time index suppressed. The first derivative rule and its $O(1)$ phase discrepancy give
$$
  \begin{aligned}
    df&=\sqrt e\,\sum_i\Phi_i l_i+O(eL),\\
    \nabla\xi^\flat&=e\sum_{i,j}(\partial_j W_i)\,l_j\otimes l_i
                                      +O(e^{3/2}L^2).
  \end{aligned}                                                             \tag{6}
$$
Here $\Phi_i,\partial_j W_i$ are derivatives in the frozen cell variables $x,y$. They are $O(1)$ and $O(L)$ by the formulas following (3). Also $\|\nabla^2 f\|_\infty=O(1/L)$ and $\|\nabla^2 \xi\|_\infty=O(\sqrt e)$ by the second derivative bounds. These estimates give the first three claims of (2).

## The actual metric and a common target

The tangential and normal parts of $dY$ are $I+\nabla\xi-fS$ and $df+B(\xi,\cdot)$. Hence
$$
 \begin{aligned}
 G(Y)-G_t={}&2\operatorname{sym}\nabla\xi^\flat-2f B+
          (\nabla\xi-fS)^\top G_t(\nabla\xi-fS)\\
   &+(df+B(\xi,\cdot))\otimes(df+B(\xi,\cdot)).
 \end{aligned}
$$
The tangential square is $O(e^2L^2)$, and the normal row is $\sqrt e\sum\Phi_i l_i+O(eL)$. Substitution of (6) and then (4) proves the last bound in (2). The support and time continuity follow directly from the formulas. To see preservation of strict reach margins, if this failed under a uniformly vanishing $C^2$ perturbation, take a convergent time subsequence. For distinct limiting sites the two-sided rolling inequalities pass with the original larger radius. For coalescing sites Taylor expansion gives the larger radius from the uniform second form bound. Local injectivity and global embedding persist by the same compactness and the uniform first derivative lower bound. Strict displacement margins persist by their triangle inequalities for the sup norm.

In particular suppose the current family satisfies $G_t=g+e R_t$ with errors supported where $\chi=1$, with $\chi$ now independent of time and supported in a common strictly negative region. Choose a single $P=C g$ with $C$ large enough that $P-R_t$ is positive definite throughout that support, assuming $g$ and $R_t$ are spatially $C^2$. Take $\widehat h_t=P-R_t$ in (1). Then
$$
                       G(Y_t)=g+e\chi^2 P+O(e^{3/2}L^2)
$$
on the **whole closed surface**, against a single corrected target. If a preassigned increment from $G_t$ to a fixed target already has form $e h_t$ in (1), that target itself works. Uniform orders in a sequence require uniform chart and coefficient bounds as used above, in particular bounds on the normalized residuals. The first case changes the target once. Neither this case nor the fixed-target case controls derivatives of the next normalized residual. No passage to an infinite iteration or application to errors in positive curvature is inferred.
