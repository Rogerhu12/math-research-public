# Smooth spherical caps with exact simultaneous linear matching at a conical end

**Proved, at linear order as stated.** Let $m_0\ge1$ and take any finite subset $\mathcal A\subset\{m\ge2:m\equiv m_0\pmod{4m_0}\}$. There is an exact smooth embedded rotational disk, round on a neighborhood of its regular pole, with a negative-curvature belt and a genuinely conical terminal collar. For each $m\in\mathcal A$, the pole-regular nonzero $m$-mode of the *linearized* second form has identically zero mixed entry $h_{r\theta}^{(1)}$ on the full terminal collar and nonzero tangential entry. The choice of smooth metric is simultaneous for the whole selected finite set. A single limiting profile achieves the entire residue class, but jumps in Gaussian curvature. No nonlinear closure is asserted.

## The scalar control and genuine metric

Let $g=dr^2+b^2d\theta^2$ be the metric of a rotational immersion with $p=b_r$ and axial speed $a=\sqrt{1-p^2}>0$ on the belt. Choose the normal so its orthonormal entries are $L_0=-p_r/a,\ M_0=0,\ N_0=a/b$. Introduce $d\tau/dr=a/b^2$ and the signed scalar $P=-b^3p_r/a^4$. Conversely a bounded measurable control, smooth if desired, gives
$$
 b_\tau=pb^2/a,\quad p_\tau=-P a^3/b,\quad
 r_\tau=b^2/a,\quad z_\tau=b^2 .
$$
Where $b>0,|p|<1$, these equations give a true rotational immersion $(b\cos\theta,b\sin\theta,z)$. Its Gaussian curvature is $K=P a^4/b^4$. The cap starts as a unit hemisphere, whose equator is $\tau=0,\ b=1,\ p=0$. On the sphere $\tau=\log\tan(r/2)$ and $P=1$.

For an arbitrary shape with the same metric write $N=h_{22}$, $M=h_{12}$ in the orthonormal frame. At linear order about the rotational immersion, $\delta L=-L_0\delta N/N_0$. Codazzi gives $(b^2\delta M)_r=b(\delta L)_\theta,\ (b\delta N)_r=(\delta M)_\theta+p\delta L$. Thus for Fourier frequency $m>0$
$$
 V=ab\,\delta N_m,\quad Z=i b^2\,\delta M_m,\qquad
 V_\tau=mZ,\quad Z_\tau=mP(\tau)V.
$$
The regular pole solution on the spherical cap has $Z=V$ and can be normalized to $V(0)=Z(0)=1$. Indeed the solutions are multiples of $e^{\pm m\tau}$; the negative exponent is singular at the pole, and the positive branch for $m\ge2$ is the smooth mode of a trace-free Codazzi tensor, also obtained from $\nabla^2u+ug$ with $u=\tan(r/2)^m(m+\cos r)e^{im\theta}$.

## Simultaneous exact payment after smoothing

Set $T=\pi/(4m_0)$. First take $P=-1$ on $(0,T)$. Then $V_m(s)=\cos(ms)+\sin(ms)$, $Z_m(s)=\cos(ms)-\sin(ms)$. For every frequency in the residue class $Z_m(T)=0$; take $P=0$ after $T$ so this remains true. Geometry is explicit on the open negative belt:
$$
 b=\sec\tau,\quad a=(1+\sin^2\tau)^{-1/2},\quad
 p=\sin\tau(1+\sin^2\tau)^{-1/2}.
$$
The step profile is an auxiliary $C^1$ surface. In particular it cannot give the required smooth theorem by itself.

Choose a compact interior subinterval of $(0,T)$ and a nonnegative smooth cutoff $\chi$ positive on an arc in it. Vary $P$ on this interval. At the step profile the derivative of the endpoint for a real variation $q$ is
$$
 D Z_m(T)[q]=m\int_0^T\cos(m(T-s))(\cos(ms)+\sin(ms))q(s)\,ds
 =m\cos(mT)\int_0^T(1+\sin(2ms))q(s)\,ds .
$$
The functions $v_m=1+\sin(2ms)$, $m\in\mathcal A$, are independent on every interval by uniqueness of trigonometric polynomials. The directions $\chi v_j$ give, up to invertible row scalings, their positive-definite Gram matrix.

Use smooth profiles equal to $+1$ near zero, $-1$ outside narrow endpoint transitions, and $0$ on an open neighborhood of $T$ and beyond. They converge in $L^1(0,T)$ to the step. The finite family of transfer ODEs depends continuously and Fréchet differentiably on the $L^1$ control by its Volterra integral equation. The implicit function theorem with the $L^1$ baseline as a parameter therefore supplies small exact compensations $\sum_{j\in\mathcal A}c_j\chi v_j$ which restore every $Z_m(T)=0$. Each resulting control is smooth, strictly negative on the designated interior belt for sufficiently small smoothing widths, and genuinely flat at the end. The geometric ODE stays in $b>0, |p|<1$ by continuous dependence on $L^1$ near the explicit reference on the compact interval. The $z$ coordinate is increasing, hence the rotational meridian is embedded and the attached pole remains regular. Finally the modal transfer matrix has determinant one, so $V_m(T)\ne0$ when $Z_m(T)=0$. On the flat collar $P=0$ both $Z_m=0$ and $V_m=\mathrm{constant}$ persist.

This constructs a regular-pole cap with exact first-order conical traces at finitely many selected frequencies, even though curvature changes sign smoothly and then vanishes. Smooth simultaneous cancellation on an infinite set, finite-amplitude modal interactions and a spatial joint to the experimental body require additional arguments.
