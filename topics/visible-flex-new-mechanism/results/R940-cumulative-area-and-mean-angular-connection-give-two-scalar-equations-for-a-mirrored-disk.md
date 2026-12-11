# Two scalar equations after cumulative area and angular transport on an actual mirrored disk

**Proved.** In the class of increasing latitude-preserving registrations between mirrored disks of equal area, exact isometry with a given waist phase reduces to two scalar fields in explicit coordinates. There is no further unknown change of labels in the criterion. Even away from isometry one can have exact pointwise area, the exact full tensor on the waist and poles, and zero mean change of the angular connection. The remaining relative error has a sharp one-line test. This specifies a comparison class and does not impose that class on other solutions.

## The coordinates and their regularity

Consider two regular upper disks, measured by the actual Gram forms
$$
 E_i\,dv^2+2F_i\,dv\,d\phi+G_i\,d\phi^2,\qquad
 q_i=\sqrt{E_iG_i-F_i^2},\quad m_i(v)=\frac1{2\pi}\int_0^{2\pi} q_i(v,\phi)\,d\phi .
$$
Here $v$ runs from the waist at zero to the pole at one. Suppose the total upper areas agree. Use on each the coordinates
$$
 p_i(v)=\int_0^v m_i(w)\,dw,\qquad u_i(v,\phi)=\frac1{m_i(v)}\int_0^\phi q_i(v,\theta)\,d\theta .
$$
They are increasing radial and angular coordinates on the regular open annulus. Area has expression $dp_i\,du_i$.

Suppose the boundary speeds are $|Y_{i,\phi}|=C$ and $Y_{i,v}=L_i e_z$ with positive constants and the mirrored seam is regular. In the following smoothness statement assume the coefficients on either side are smooth up to the seam from their own sides, with even area density to first order ($q_{i,v}=0$) and $F_i=0$ there. At a pole put $x=1-v$. Suppose the horizontal position starts with $\ell_i x(\cos\phi,\sin\phi)+O(x^3)$ up to a fixed orthogonal change in the horizontal plane, and height with a constant plus a quadratic form in $(x\cos\phi,x\sin\phi)$ and an $O(x^3)$ remainder. The remainders admit smooth expansions in $x,\phi$ on the polar collar as for the clamped disk construction. In the interior take sufficient regularity for the formulas below to be $C^2$, for instance $C^4$ maps.

A registration matching the area and preserving the latitude foliation and orientations must have
$$
 p_1(\rho(v))=p_0(v),\qquad
 u_1(\rho(v),\theta)=u_0(v,\phi)+c(v).
$$
Indeed the radial formula follows by comparing the areas between the waist and each circle, and the angular derivative must be one in area coordinates. Conversely these formulas give the exact area equality. At the waist $\rho'=L_0/L_1$, $\rho''=0$, $u_i=\phi$ in the corresponding angle and $u_{i,v}=0$. A phase with $c'(0)=0$ therefore preserves the entire waist form and the mirrored registration is $C^2$ there. At the pole one has $q_i=\ell_i^2 x+O(x^3)$, $u_i=\phi+O(x^2)$ and
$$
 1-\rho(v)=\ell_0 x/\ell_1+O(x^3).
$$
A phase that is smooth in $x$ up to the pole with $c(v)=c(1)+O(x^2)$ gives a $C^2$ map in Cartesian polar coordinates. Its leading term is a scaled rotation, and the rest of the coordinate change has spatial derivatives of orders $0,1,2$ bounded by constants times $x^3,x^2,x$ respectively. The full polar tensor is preserved. Compact smooth dependence of the coefficients on a time parameter through these bounds gives continuity in $C^2$.

## Angular transport without inverting a moving angular clock

At a fixed $v$ put $u=u_i(v,\phi)$ and define
$$
 h_i=G_i/u_{i,\phi}^2,\qquad
 w_i=u_{i,\phi} F_i/G_i-u_{i,v},\qquad
 \bar w_i(v)=\frac1{2\pi}\int_0^{2\pi} w_i(v,u)\,du .
$$
Here $h_i,w_i$ on the right of a comparison are evaluated as functions of $(v,u)$. Completing the square in the actual form gives
$$
 \frac{m_i^2}{h_i}\,dv^2+h_i(du+w_i\,dv)^2 .
$$
On pulling the second metric back by the displayed registration, $m_1\rho'=m_0$, $h_1$ is taken at $(\rho,u+c)$, and $w_1$ is replaced by $c'+\rho' w_1(\rho,u+c)$. Equality of the two metrics forces
$$
 c'=\bar w_0-\rho'\bar w_1(\rho).
$$
Each mean uses the original angle with weight $u_{i,\phi}$, so this is one direct integral with prescribed $c(0)$. The target shift does not occur on the right. The seam and polar hypotheses give $w_i=0$ at the waist and $w_i=O(x)$ at the pole, using $F_i=O(x^3)$ there. This phase has the required regularity. It is the unique lifted phase for which the connection difference has zero angular mean.

In this predetermined registration the exact test is
$$
 h_1(\rho,u+c)=h_0(v,u),\qquad
 \rho'(w_1-\bar w_1)(\rho,u+c)=(w_0-\bar w_0)(v,u).
$$
These equations are also sufficient by the completed square. They are an immediate way to test a moving disk with a common initial form. The same argument applies to a continuous family if $c(0)$ is prescribed continuously. Neither field may be omitted.

## Finite-tolerance form

For any area-preserving phase, write
$$
 H=\frac{h_1(\rho,u+c)}{h_0},\qquad
 b=\frac{h_1(\rho,u+c)}{m_0}
 (c'+\rho' w_1(\rho,u+c)-w_0).
$$
In an orthonormal frame of the initial metric with the latitude direction first, the pulled matrix has entries $H,b,(1+b^2)/H$. The determinant is one. Thus the exact relative Gram error is at most $\epsilon\ge0$ if and only if
$$
 (1+\epsilon)^{-1}\le H\le 1+\epsilon,\qquad
 b^2\le (1+\epsilon-H)\big(H-(1+\epsilon)^{-1}\big).
$$
Indeed the larger eigenvalue dominates the relative error since the smaller is its reciprocal. Comparing the trace with $1+\epsilon+(1+\epsilon)^{-1}$ gives the displayed conditions. For a proposed phase value each direction on the circle yields a closed interval of allowable slopes by this formula. Their intersection is exact. A finite tolerance does not require the zero-mean choice. The latter is a direct constructive gauge for the limit problem.

The two variables can also be read in the original material coordinates using the actual pullback entries $\widehat E,\widehat F,\widehat G$. They become $H=\widehat G/G_0$ and $b=(\widehat F-H F_0)/q_0$. This avoids numerical differentiation of any inverse during the final eigenvalue comparison.