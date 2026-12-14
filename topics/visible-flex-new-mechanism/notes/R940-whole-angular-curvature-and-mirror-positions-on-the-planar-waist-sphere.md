# Whole angular curvature and mirror positions on the planar-waist sphere

**Numerical investigation.** The one-sign shoulder restriction is removed. Use Fourier coefficients for the normal differential $(a,m,n)$ on every polar distance from the pole through the planar waist. The material angle starts at the short mirror. The frame is positive angular and north, while our integration variable $u$ is arclength **southwards** from the upper pole. The metric is $du^2+P^2d\theta^2$. The residuals include
$$
 P''=-K P,\quad (Pa)'=P'n-m_\theta,\quad (P^2m)'=-P n_\theta,\quad an-m^2=K.
$$
They use a three-node integrated quadratic rule on each radial element, with the two subintervals separate, and impose $P=0$, $P'=1$ and the polar directional tensor at the upper end. At the bottom $P'=0$, $m=0$, $P\bar a=1$. Both mirror positions and angles are solved simultaneously, with agreement at the pole and at the waist. Additional samples check the inward mirror centers against radius $3.995$, and the normal differential against $.995$. These checks do not certify a tube.

For the initial rotational profile use $f_{xx}=B f$, $f(0)=1$, $f_x(0)=0$ in the coordinate on which height increases by $dx/f^2$ from the waist. Then $P=1/f$, $a=f/\sqrt{1+f_x^2}$ and $n=Ba^3$. For angular frequency $j$, take $Y''=j^2 B Y$, $Y(0)=1,Y'(0)=0$, with a decaying last block. The linear seed of $a,m,n$ is proportional to
$$
 -a(1+f_x^2)Y\cos(j\theta),\quad -f^2Y'\sin(j\theta)/j,\quad
 n(1+f_x^2)Y\cos(j\theta).
$$
The code varies all three entries and the common radial profile at finite amplitude. Even a small sampled residual has yet to be transferred to positions and an isometric family.

## Single second mode

Use [the script at dec19be7](https://github.com/Rogerhu12/math-research-public/blob/dec19be7347fce863e72e0c2058286f1b0c4d685/topics/visible-flex-new-mechanism/scripts/r940_planar_waist_to_pole_joint_curvature_and_position.py) with arguments from the workflow at that commit. The run was 49211259751, job 151391270745. The three seeds give $(k,t,\mathrm{scale},E,J,\mathrm{steps})$ respectively
$(1,.45,2.15,16,5,36)$, $(.8,.52,2,18,7,36)$, $(.95,.47,2.1,22,9,40)$.
Here $E$ counts radial elements and $J$ counts nonconstant harmonics. The third seed at axis gap target $1$ gave gap $1.000008$, sample peak $.888831$, fine-angle determinant error $.00050731$, SHA-256 of the state ca3c2db5583616454da38afbaae670a2d2066b94f11da8b92d74f64a746ced7b. At $3.01$ it gave gap $3.00241$ but peak $1.00955$, determinant error $.05846$, planar position error $.02962$ and eleven sampled changes of curvature sign. The state hash was 026d22271be2898ced26d467fdf56b20cd88b69151a6f210e1cb5a1a3c6e79a1. No initial mode reached the required accuracy.

## Two angular modes

The revised script starts with two negative blocks and a positive tail. It adjusts the second negative coefficient and positive impedance for simultaneous decay at frequencies $(2,6)$ or $(2,8)$. Mixed curvature may have either sign. It controls the ratio of the resonant coefficients near the waist up to target $1.30$ and releases it thereafter. The low part of the determinant receives more weight, keeping the full spectrum as a separate check.
