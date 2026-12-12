# R2545. A physical parabolic development with two exact Gram entries and a scalar curvature price for the third

**Proved.** Fix a material metric $g$, a candidate physical height $z(r,q)$, and a compact radial interval with $q$ periodic. Write
$$
 s=\sqrt{g_{qq}-z_q^2},\quad a=(g_{rq}-z_r z_q)/s,\quad k=s_r-a_q.
$$
Take $s,k>0$ throughout. A strictly convex closed initial plane curve with $|X_q|=s$ at the inner radius develops on the whole interval to actual $Y=(X,z)$ with **exactly** $g_{qq}(Y)=g_{qq},\ g_{rq}(Y)=g_{rq}$. Assume smooth data, or native pieces with matching derivatives as specified below. The sign of the surface Gaussian curvature does not enter the parabolicity condition.

**Development.** Orient the horizontal plane so $T=(\cos\theta,\sin\theta)$ is the initial tangent, $N=JT$ its positive quarter-turn, and $y=\theta_q>0$. Set
$$
 X_q=sT,\qquad X_r=aT-(k/y)N .
$$
Their compatibility in the $T$ direction is the definition of $k$. In the $N$ direction it is $\theta_r=[ay-(k/y)_q]/s$. Thus $y$ satisfies a conservative parabolic equation. With $w=y/k$ it reads
$$
 k w_r=\partial_q[(ak/s)w+w_q/(s w^2)]-k_r w .
$$
At extrema the diffusion term has the favorable sign. The minimum and maximum of $w$ are bounded by their initial extrema multiplied by $\exp\int \inf_q b$ and $\exp\int\sup_q b$, respectively, where $b=[(ak/s)_q-k_r]/k$. This yields strictly positive finite bounds on the compact interval. For regularity one may use $h=1/w$, which satisfies
$$
 h_r=(h^2/k)\partial_q(h_q/s)+(a/s)h_q-b h .
$$
On the established range this is a uniformly parabolic nondivergence equation with bounded drift and source, and no squared first derivative after expansion. Interior parabolic Hölder estimates applied to $h$, followed by the linear Schauder estimates for its now Hölder coefficients and bootstrap, prevent any loss of regularity before the far boundary. Local smooth solvability and continuous dependence on the circle are given by Mantegazza and Martinazzi, Theorem 1.1 (2012). The interior Hölder estimate is the Krylov–Safonov estimate (1980/81).

Integrate $\theta_q=y$ with its additive constant chosen by the $\theta_r$ equation on one meridian. The turning number remains one by the conservative equation. Compatibility keeps $\int X_q\,dq=0$. Integration of the closed vector-valued one-form gives the physical $X$ with its prescribed planar translation. Under the two R2151 mirrors $s,k,y$ are even, $a$ is odd, and a mirrored initial curve gives the two required reflections by uniqueness. For a compact family of uniform positive coefficients this construction depends continuously on the movie parameter. The two defining derivatives of $X$ agree across compatible native seams. In particular their radial derivatives match to the order needed for $C^2$ when the material two-jets of the input do: $k$ can be computed from $Y_0,Y_{0,q},Y_{0,qq},Y_{0,r},z_r,z_q,z_{qq}$, and its radial derivative uses their corresponding radial derivatives. Angular derivatives of matching native radial jets are available.

**Quantitative radial price.** The actual remaining defect tensor is exactly $(h^2-H)\,dr^2$, where $H=g_{rr}-z_r^2-a^2$. Its relative operator norm is $|h^2-H|/(g_{rr}-g_{rq}^2/g_{qq})$. When $H>0$, write $h_*=\sqrt H,\ \bar g=g-dz^2$. Its oriented orthonormal coframe is $a\,dr+s\,dq,\ -h_*\,dr$. Its rotation form is
$$
 \omega={[ak/h_*-(h_*)_q]}\,dr/s+(k/h_*)\,dq,\qquad d\omega=-K_{\bar g}\,s h_*\,dr\wedge dq .
$$
Consequently the residual obtained by substituting $h_*$ on the left minus the right of the displayed evolution for $h$ is $J_*=s h_*^3 K_{\bar g}/k$. Subtraction shows $h-h_*$ obeys a linear parabolic equation with source $-J_*$, principal term $(h^2/k)\partial_q[(h-h_*)_q/s]$, drift $a/s$, and zeroth-order coefficient
$$
 m=-b+(h+h_*)\,\partial_q[(h_*)_q/s]/k .
$$
If $m\le M(r)$ and $|J_*|\le D(r)$, the relative radial error is controlled by solving the single scalar comparison $v'=M v+D$, starting at $\|h-h_*\|$, and using $v(\|h\|+\|h_*\|)/(g_{rr}-g_{rq}^2/g_{qq})$ pointwise with a positive denominator. The exact source can be evaluated from the height two-jet:
$$
 K_{\bar g}=
 \frac{K_g(1-|\nabla_g z|^2)-\det_g(\nabla_g^2 z)}
      {(1-|\nabla_g z|^2)^2}.
$$
For instance regard $(M,g)$ as the graph of $z$ over $(M,\bar g)$ in its product with a Euclidean line. Its normal vertical component squared is $1-|\nabla_g z|^2$. The second fundamental form is $\nabla_g^2 z$ divided by that component. The ambient sectional curvature along the graph equals $K_{\bar g}$ times that component squared. The Gauss equation gives the formula.

For the actual cap in physical polar coordinates put $Q=Y_{0,q}/r,\ U=Y_{0,r},\ z_1=z_q/r,\ z_2=z_{qq}/r$, and $\sigma^2=|Q|^2-z_1^2$. No mixed derivative of the chosen height is needed for
$$
 k=(-U\cdot Q_q+z_r z_2)/\sigma
   +(U\cdot Q-z_r z_1)(Q\cdot Q_q-z_1z_2)/\sigma^3 .
$$
It follows by differentiating $s,a$, when the $z_{rq}z_q$ terms cancel. An interval check can therefore cover entire finite native radial cells including the regular limits at zero. The pole start and quantitative extent of each actual movie domain are separate from this annular theorem.

[Carlo Mantegazza and Luca Martinazzi, *A note on quasilinear parabolic equations on manifolds*, 2012, pp. 857–874, Theorem 1.1](https://doi.org/10.2422/2036-2145.201010_001) · [N. V. Krylov and M. V. Safonov, *A certain property of solutions of parabolic equations with measurable coefficients*, 1980/81, pp. 151–164](https://doi.org/10.1070/IM1981v016n01ABEH001283).