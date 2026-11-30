# Exact common phase shift on a marked rolled collar

This concerns the original fixed R395 metric, the 108-mode shoulder of R419/R421 and a restricted physical class near the upper marked collar. The assumptions are as follows.

* On \(1.008<r\leq r_0=1.02\) all phases have the form \(X_h(r,u)=R_h W(r,u-h)+b(r,u)e_z\), up to a constant height and a fixed vertical reflection of the unmarked immersion. Here \(W\) is one common \(C^2\) immersion, \(R_h\) is rotation about the vertical axis, \(0\leq h\leq\pi/3\), and \(b\) is precisely the static original marked graph height.
* The entire outer seam has the position and oriented first derivatives of the rolled Cauchy data \((\gamma,e,T)\), in these coordinates and up to that same height and vertical reflection. Tangential derivatives of the first derivatives consequently agree there. Their actual definitions are in R419 and in the noncharacteristic rolled collar note.
* The pullback metric is required to agree exactly, at every phase, with the original marked metric. On this annulus the latter is the Euclidean polar metric plus \(db\otimes db\).

These assumptions are incompatible. They apply to a fixed parent plus additions that share precisely its full common rotation law, static marks and locked shoulder seam. An independent phase response of the mark neighborhood, or a moving seam datum, changes the hypotheses. The argument supplies no numerical lower bound for finite Gram errors.

## Removing the phase from the flat part

Fix a co-rotating material angle \(w\). The physical angles \(u=w+h\) traverse an arc of length \(\pi/3\). Each of the three upper material marks occupies an angular interval of half-width at most \(\arcsin(.003/1.008)<.0031\). There is therefore a phase with \(db=0\) at that point. Exact isometry at that phase gives \(W^*I=dr^2+r^2dw^2\), for all \((r,w)\) in the annulus. At phase zero, subtract this identity and the graph's \(db\otimes db\) from the full metric identity. The remaining tensor is
\[
dW_z\otimes db+db\otimes dW_z=0 .
\]
At any point with \(db\ne0\), taking a pair of vectors on which \(db\) is nonzero and zero, then twice the first vector, yields \(dW_z=0\).

## Propagation along the specified ruling

In Cartesian material coordinates \((x,y)\) for the unmarked plane the Christoffel symbols vanish. In a neighborhood with \(II_{yy}\ne0\), the Gauss map \(N\) has rank one by the flat Gauss equation. Choose a scalar projection \(\sigma\) of \(N\) with \(\sigma_y\ne0\). Its level curves have tangents in the kernel of \(dN\). The Cartesian derivatives \(W_x,W_y\) are constant along each of these curves because their derivatives have vanishing tangential and normal components there. In the local coordinates \((x,\sigma)\) this gives \(W_x=P(\sigma)\), \(W_y=Q(\sigma)\). The mixed partials give \(P'(\sigma)\sigma_y=Q'(\sigma)\sigma_x\). Since \(II_{yy}\ne0\), \(Q'\ne0\), and the slope of every such level curve equals \(-P'\cdot Q'/|Q'|^2\). Its material trajectory is a straight segment and the position along it is affine. This uses only the continuous second derivatives of the immersion and the \(C^1\) constant-rank theorem.

On the entire seam \(II_{\theta\theta}\) in the unit material frame has magnitude \(\lambda/r_0>0\). Together with \(II_{r\theta}\), determined by differentiating the assigned seam gradient along the circle, this fixes the kernel direction. The lines through the seam and their constant spatial gradients thus coincide locally with those given by
\[
q(u,v)=r_0e_r(u)+v(e_r(u)-\beta(u)e_\theta(u)),\qquad
Y(u,v)=\gamma(u)+v(e(u)-\beta(u)T(u)).
\]
The continuous germ of every proposed \(W\) is uniquely determined there. Propagation to \(r=1.0115\) uses the original collar estimates \(J=r_0+v(1-\beta'+\beta^2)>.22021\) for \(|v|\leq.027\) and \(|\beta'|<12.3\). Along the central line \(u=0\) we have \(\beta=0\), so \(q=(r_0+v,0)\) and the explicit solution has \(|II_{yy}|=\lambda/J>0\). To see the continuation explicitly, take a small compact interval of starting angles about zero and a tube of lines up to the stated radius on which the explicit \(J\) and \(|II_{yy}|\) stay positive. If agreement stops along the central line, the gradient and the continuous second fundamental form there are those of the explicit solution by taking the limit of agreed open neighborhoods. The rank-one straight-line argument in a neighborhood of that point extends these same lines and their gradients from a backward transverse segment where agreement holds. Equivalently, along each of the nearby lines the explicit gradient derivative in the transverse direction is fixed by the seam data divided by its nonzero line-coordinate Jacobian. This propagates up to any compact sub-tube on which the latter stays nonzero, by local uniqueness and continuity. In particular agreement holds on the central line through \(r=1.0115\).

At \(u=0\) one has \(\xi=0,\ w=\sqrt{1+9\alpha^2}\), \(\alpha=1/64\). The sphere frame gives the vertical component
\[
e_z=\frac{\lambda-3\alpha}{kw}\ne0,\qquad .03119<\lambda<.03130,\quad 3\alpha=.046875 .
\]
Thus the radial derivative of \(W_z\) at \((1.0115,0)\) is nonzero under either vertical reflection. For the first upper mark the normalized squared distance at this point is \(q=1/4\) and \(b=10^{-7}q^{13/12}(1-q)^6\). Its radial derivative is nonzero since \((13/12)(1-q)-6q=-11/16\). This contradicts the exact marked identity.

The fixed target, the positive reach and the measured finite descent of R421 and its successors are unaffected. The necessary change exposed here is a response outside this specified simultaneous shift and seam constraint.
