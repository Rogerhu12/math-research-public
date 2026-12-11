# Recovering an entire family of radial variations from one physical profile

Use an inward collar with meridian distance $r$ increasing toward the pole, angular variable $\theta$, radius $w>0$ and outward slope $u=-w_r$. Write $C$ for the evolving circle, $V=C'/w$ for its unit tangent, $j=|V'|,\ E=V'/j,\ B=V\times E$, with angular primes. Work where $j>|u|$ on the full circle. The exact curve equation for the positive angular curvature branch is
$$
 \partial_r(C,w)=F_{u(r)}(C,w),\qquad
 F_c=(cE/j-\sqrt{1-c^2/j^2}\,B,\ -c).                                      \tag{1}
$$
Indeed $U=(-u E+\sqrt{j^2-u^2}\,B)/j$ is the outward unit conormal, and the speed constraint differentiates correctly since $V\cdot(-U)'=-u$. The control $u$ is a single **radial scalar**, shared by all angles.

Here is a way to use all iterated brackets even though the slope of the real profile is strictly increasing. It requires only $C^2$ regularity of the final immersion. Put $u\in C^1$, $u_r>0$ near the terminal circle $r=L$, with $u_r$ failing to be differentiable at a dense set in some interval $(L-\delta,L)$. Assume a regular solution analytic on a uniform angular strip there, with a strict margin $j>|u|$ up to $L$. Let $\mathcal D$ be a continuous real linear functional on smooth terminal circle variations of fixed speed that kills the endpoint response to every small smooth variation of $u$ of compact support in that interval and zero integral. The perturbations keep the full length, terminal radius and endpoint slope jets available for a $C^2$ join.

Then at the terminal circle $\mathcal D$ annihilates every field
$$
      \operatorname{ad}_{F_{c_1}}\cdots\operatorname{ad}_{F_{c_n}} X_g,\qquad
                 X_g=(g(j)B,0),\qquad n\ge0,                               \tag{2}
$$
for any smooth $g$ on the curvature range and all sufficiently small constant $c_i$, including zero. The bracket convention is $[F,X]=DX\,F-DF\,X$. These expressions are local finite angular differential operators on constant-speed circles. One can restrict everything to the marked dihedral symmetries. The auxiliary constant slopes in (2) are not required to occur inside the actual positive layer.

## Justification with analytic variations only in the evolution

Take a sufficiently short terminal interval. Between any two of its sections the linearized propagator $P_{s,t}$ of (1) on analytic tangent data exists and is continuous from a fixed interior strip to a smaller positive strip. To see this without treating (1) as a general second-order parabolic equation, give a varied curve at $s$ its forced frame $U,V,N$, $P=U'\cdot N,\ Q=\sqrt{j^2-u^2}$ and integrate the regular Gauss–Codazzi equations
$$
 Q_r=-(P_\theta+u S)/w,\qquad P_r=-(S_\theta-uP)/w,\qquad
 S=(w u_r+P^2)/Q .
$$
The analytic angular norm estimate from [two-way stability](R634-two-way-analytic-stability-from-either-physical-turn.md) on a short interval uses only bounded continuous $u_r$ and the positive margin on $Q$. Initial derivatives cost a fixed strip reduction, and propagation then costs at most a fixed constant times $|t-s|$. Meridian frame integration gives (1) and the linearized evolution by differentiation. An analytic tangent can also be integrated into analytic initial curves by normalizing the tangent and imposing speed, with closure automatic in the dihedral class. For the present applications only this invariant class is needed. In an unrestricted class the same linear equations hold on the covering interval with prescribed angular period to first order, via the frame and linearized angular constraints. In particular the variations used below require no arbitrary smooth Cauchy solution of an elliptic problem.

Extend $\mathcal D$ continuously to speed-changing pairs, for instance by subtracting the uniform dilation corresponding to their radius change. For any analytic local field $X$ write
$$
              J_X(s)=\mathcal D\big(P_{s,L}X(C(s),w(s))\big).
$$
Then
$$
            J_X'(s)=J_{[F_{u(s)},X]}(s),                                    \tag{3}
$$
with the value of $u(s)$ held constant **in the bracket**. Indeed use composition of the linearized real-parameter propagators over the first short increment. Subtracting the transported initial vector from the vector at its new base point gives $DX\,F-DF\,X$ times the increment plus a little-oh remainder, on a narrower strip. This follows directly by integrating (1) and its linearization there. For a finite number of brackets all the input fields and their derivatives are bounded on any fixed strictly interior strip where the algebraic denominators are regular. Angular differentiation of any fixed finite order preserves analyticity on this same open strip. The terminal interval may therefore be chosen independently of that finite order using two nested interior strips for inputs and a common shorter propagation strip. In particular for fixed $X$ the function $J_X$ is $C^2$ by (3) and $u\in C^1$. Fields depending analytically on a constant $c$ have the same property jointly with all their $c$ derivatives. This is local in $c$ with $|c|<\min j$ on the real section; for (3) use a compact slope range containing zero and all actual terminal slopes, strictly inside that interval on the whole short collar.

By variation of constants the control response paired with $\mathcal D$ is
$$
 \int J_{\partial_c F_c}(s)\big|_{c=u(s)}\,\delta u(s)\,ds .
$$
For example, integrating the transported source gives a solution of the linearization of (1) by differentiating the upper endpoint. Uniqueness follows by forming the induced frame, $P,Q$ and their regular linearized first-order system with the prescribed $\delta u,\delta u_r$. The expression in the integral is therefore constant by the zero-integral test.

## Separation of the frozen slope

If $H(s,c)$ is $C^2$ jointly, analytic in $c$ with the same regularity for all its $c$ derivatives, and $H(s,u(s))$ is constant, then $H_c(s,u(s))=0$ everywhere. Otherwise $u$ is $C^2$ on some open subinterval by the implicit function theorem, contrary to the chosen dense set. Apply this repeatedly to derivatives in $c$. Analyticity gives constancy in $c$ throughout the common connected slope interval at each $s$.

Apply this first with $H=J_{\partial_c F_c}$. Then $J_{F_c}(s)$ is affine in $c$. Expanding (1) at zero shows that
$$
                    J_{X_{j^{-2l}}}(s)=0,\qquad l=1,2,\dots .
$$
For each such fixed field $X$, (3) and the same separation applied to $H(s,c)=J_{[F_c,X]}(s)$ give $J_{[F_c,X]}=0$ for every frozen $c$. Iteration proves (2) for those powers, at all sections and in particular at $L$.

At $L$ the propagator is the identity. For every fixed bracket order the pairing is continuous in a finite number of derivatives of $g$ on a compact positive interval. Polynomials in $j^{-2}$ without constant term approximate smooth functions there with any prescribed finite number of derivatives by division by $j^{-2}$ and polynomial approximation with derivatives. This proves (2) for smooth $g$. In passing to this last approximation we used only a terminal distribution of finite order. No propagation of nonanalytic test vectors through a positive shoulder was invoked.

## Real profiles

For instance start at a genuine turn and use the scaled inward meridian $y=r/\epsilon\in[0,1]$ and
$$
 w_y=-\epsilon u,\qquad u_y=A\beta(y)+\epsilon\chi(y)(1-u^2)/w,\qquad
 u(0)=u_0,\quad u(1)=m .
$$
Take $\chi$ smooth, zero initially and one near the terminal point. Take $\beta$ proportional to
$$
 y(1-y)\left(1+\sum_{n\ge1}2^{-n}|y-y_n|\right),
$$
where the distinct $y_n$ are dense in $(0,1)$ and the multiplier normalizes the integral to one. This continuous Lipschitz function has a nonzero derivative jump at each $y_n$ by dominated convergence of one-sided difference quotients. It vanishes at both endpoints and is positive inside. The scalar shooting parameter $A$ tends to $m-u_0>0$ by the implicit function theorem. Thus $u_y$ has the required dense nondifferentiability, while $K=u_y/(\epsilon w)$ is continuous, strictly positive in the interior, zero at the turn and exactly $(1-m^2)/w(1)$ at the terminal edge.

The [rapid continuation estimate](R634-crossing-the-meridian-maximum-outside-the-actual-northern-turn.md) needs no derivative of this curvature. With $h=\sqrt\epsilon,\ \widehat P=hP,\ S_*=(w u_y+\widehat P^2)/Q$, the equations are $Q_y=-h\widehat P_\theta/w-uS_*/w$ and $\widehat P_y=-h(S_*)_\theta/w+h^2u\widehat P/w$. Their limit $\widehat P=0,\ Q^2=j_0^2-u^2$ stays regular at both actual slope choices. The same analytic estimate gives a common angular strip and convergence of the circles in every fixed angular norm. The frame equations have continuous coefficients and the second forms match the original at the turn, giving a $C^2$ immersion. A matching round disk would attach in $C^2$ by agreement of the full frame, its angular derivative and the Gauss equation at $Q>0$. This construction furnishes actual profiles for the differential statement. It does not assert that the terminal circles match the disks, or that layers made arbitrarily thin have the required reach.
