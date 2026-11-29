# R934. Angularly varying two-circle energy tests on the same frozen material

**Proved.** Use the true isothermal coordinate $z\in[0,Z]$, true angle $\alpha$ and terminal registration angle $b_0$ in the R934 two-circle energy supplement. Write $A=\int_0^Z D(z)^2\,dz$. In the special case where $g$ is exactly the uniform angular mean of the seed's three Gram entries, every radially weighted test in that supplement has an automatic upper competitor at $\eta=0$. Indeed the integrals over each circle of all three seed entries equal those of the target in any radial coordinate change and common radial angle shift. Substituting the seed directly into the left energy gives its right-hand side $K$. The harmonic minimum is no greater. A target defined by eight particular samples is a separate radial metric. It need not be the true mean, and a rejection for that finite angular rule would not transfer to the mean material.

Fix $H>0$, an integer $k\ge1$, an angular shift $s$, phase $\phi$, and amplitudes $a,b$ with $k\max(|a|,|b|)<1$. On the test cylinder let $y=u/H$, $h(y)=(1-y)a+yb$, $f(v)=\sin(kv+\phi)$ and set
$$
 z=Zy,\qquad \alpha=v+sy+h(y)f(v).
$$
This is a degree-one increasing reparameterization of every circle and an orientation-preserving diffeomorphism of the whole annulus. The harmonic comparison is performed in these coordinates. The material, physical embedding, angular identification and the actual hard boundary shapes remain the prescribed ones.

The two spatial traces in the test coordinates are
$$
 U_a(v)=U(v+af(v)),\qquad V_b(v)=V(v+s-b_0+bf(v)).
$$
Apply the real Fourier formula for $H_N$ in the supplement directly to these two vector functions on the cylinder of height $H$. For any realization with physical form at most $(1+\eta)g$, a necessary upper bound is
$$
 H_N\le (1+\eta)\left[
 {Z\over H}A+
 {s^2+(b-a)^2/2\over HZ}A+
 {H\over Z}A+
 {Hk^2\over 2Z}\int_0^Z D(z)^2 h(z/Z)^2\,dz
 \right].
$$
To prove it, pull back the physical embedding to the test domain. Its squared Euclidean gradients in the $u,v$ coordinates are bounded in sum by $(1+\eta)D^2$ times the squared Frobenius norm of the two-coordinate differential. The three nonzero entries of that differential are $Z/H$, $(s+(b-a)f)/H$ and $1+h f'$. Their squared sum integrates as displayed since $f,f'$ have mean zero and mean squares $1/2,k^2/2$ respectively. The harmonic Dirichlet minimum and its nonnegative truncated lower bounds apply without boundary derivatives. Consequently any one strict lower-minus-upper violation excludes the given material with these fixed physical ports. All test functions act on the given boundary coordinates. Neither end is moved spatially in this argument.

For the zero-amplitude choice the first derivatives of this upper bound with respect to $a,b$ vanish. Let $W_N$ be the harmonic extension of the Fourier projections of both boundary traces at $a=b=0$. With the normalized angular measure, the two actual derivatives of the corresponding truncated lower energy are
$$
 -2\int W_{N,u}(0,v)\cdot U'(v) f(v)\,{dv\over2\pi},\qquad
 +2\int W_{N,u}(H,v)\cdot V'(v+s-b_0)f(v)\,{dv\over2\pi}.
$$
Differentiate the Dirichlet integral and integrate by parts using harmonicity; the derivative of the projected trace can be replaced in this pairing by the unprojected derivative because $W_{N,u}$ has only the retained frequencies. The nonzero Fourier modes of these two real boundary flux functions give independently selectable tests with positive first-order improvement over the radial test and only second-order growth of its upper bound. This is conditional on the measured flux being nonzero. The argument establishes neither a violation for a particular material nor a solution when the margin remains nonnegative.

For any such test the squared Dirichlet distance to the full harmonic comparison map is bounded by the right-hand side minus the full harmonic energy. In particular the same positive slack controls the part of any legitimate trial shape orthogonal to the harmonic extension with respect to that test's Dirichlet inner product. Pointwise Gram, reach and the remaining closed-surface requirements are still checked on the actual registered embedding.
