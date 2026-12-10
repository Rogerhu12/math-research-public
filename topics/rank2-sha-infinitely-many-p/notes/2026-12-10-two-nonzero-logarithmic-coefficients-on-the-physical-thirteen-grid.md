# Two nonzero logarithmic coefficients on the physical thirteen-grid

Keep the conjugate pair $P,Q$, the field $L$, the one-sided unit $e$ and the full-grid unit $E$ of the [quartic calculation](2026-12-10-a-fixed-quartic-unit-on-the-two-original-thirteen-orbits-and-its-exact-norm-nineteen-comparison.md) and the [two-axis calculation](2026-12-10-the-exact-real-quadratic-unit-of-the-full-thirteen-grid-and-the-physical-two-axis-operator.md). Write $e_P$ for the ratio at the two $P$-axis orbits, using the orbit of $P$ for the numerator, and $e_Q=\overline{e_P}$ for the corresponding ratio at $Q$. The rational function $f=s_{225}/U$ and all the points in this note are fixed independently of a study prime. In particular
$$
 \prod_{x,y\ne0}f(xP+yQ)^{\epsilon(xy)}=E,\qquad
 \prod_{x,y\ne0}f(xP+yQ)^{\epsilon(y)}=e_Q^{-12}.                 \tag{1}
$$
The second identity follows by first taking the isogeny norm over the $x$-axis, then removing $x=0$. For a given $y$ this gives $c_\alpha f(\alpha yQ)/f(yQ)$. The constant cancels in the $\epsilon(y)$-product. On the $Q$-axis $\alpha\equiv2\bmod\bar\alpha$ is a nonsquare, so the product of the other two factors is $e_Q^{-12}$. Both numbers in (1) are global units of infinite order. In particular their logarithms are nonzero at every finite place.

## The complete weighted first derivative

Fix a sufficiently large good study prime $p$ and an embedding into $\mathbf C_p$. Write $f_{xy}=f(xP+yQ)$ and take a prime outside the fixed finite support of these 144 values. They are units in a finite unramified coefficient extension. Write $\langle f_{xy}\rangle$ for their principal parts. The analytic operator on the unit disk
$$
        S_p(s)=\sum_{x,y\ne0}\epsilon(xy)
                  \exp(s\log_p f_{xy})\,G_{xP+yQ}
$$
specializes at zero to the full original two-axis operator. Its integral Taylor expansion follows from $\log_p f_{xy}\in p\mathcal O$ and $v_p(j!)\le j/(p-1)$. Here $s$ varies the scalar of the marked function in (1). We keep it distinct from the variable of the principal norm-one action on the formal section.

Use $\zeta,k,v_0,v_t,v_{\rm all},v_\epsilon$ as in the two-axis calculation. The norm-one scalings coming from the global six rotations permute $(x,y)$ as $(ax,a^{-1}y)$ and preserve $f_{xy}$. It follows that $S_p'(0)v_0$ lies in the span of $v_{\rm all},v_\epsilon$. Its two coefficients are
$$
 \begin{aligned}
 A_p&=\frac1{12}\sum_{x,y\ne0}\epsilon(xy)
                  \zeta^{kxy/2}\log_p f_{xy},\\
 B_p&=\frac1{12}\sum_{x,y\ne0}\epsilon(y)
                  \zeta^{kxy/2}\log_p f_{xy}.                       \tag{2}
 \end{aligned}
$$
Indeed the coefficient at $v_x$ is the sum over $y$ with the first weight in (2). Taking its mean over $x$, or taking its mean after multiplying by $\epsilon(x)$, gives the two expressions.

For either weight let $l_d$ be the sum of its logarithms over $xy=d$. Each $l_d$ is the logarithm of an algebraic unit at the chosen place. The sum over $d$ is nonzero by (1). The twelve numbers $\zeta^{kd/2}$ for $d\ne0$ form a rational basis of $\mathbf Q(\zeta)$: the sole rational relation among $1,\zeta,\ldots,\zeta^{12}$ has nonzero constant coefficient. Choose a rational basis $h_i$ from the span of the twelve $l_d$. By the $p$-adic Baker–Brumer theorem, these independent logarithms of algebraic numbers remain linearly independent over $\overline{\mathbf Q}$ in the chosen embedding. Therefore $\sum_{d\ne0}\zeta^{kd/2}l_d=0$ would force every rational coefficient of every $l_d$ in the basis $h_i$ to vanish, by the preceding cyclotomic basis property. This contradicts the nonzero sum. Hence
$$
                     A_p\ne0,\qquad B_p\ne0.                        \tag{3}
$$
This uses Brumer, *On the units of algebraic number fields*, Mathematika **14** (1967), 121–124. In particular (3) gives the nonzero evaluation $12c_+ B_p$ on the actual section: $v_{\rm all}(O)=0$ and $v_\epsilon(O)=12c_+\ne0$ follow by the two original orbit masses. The result applies to the complete operator, including its individual half-Weil phases.

## A norm-one version integral in the original variable

Now take an inert study prime $p$ of $K$ with $(p\mid13)=+1$, again outside the fixed exceptions. These two congruence conditions occur together on a positive-density set of rational primes. Both one-sided extensions $L$ and $\bar L$ split over the unique place of $K$ above $p$, since CM Frobenius over $K$ is $[-p]$ and $-p$ is square modulo thirteen. Embed their compositum in $K_p$ at the chosen place. Let $\varphi$ be the nontrivial automorphism of $K_p/\mathbf Q_p$ and put
$$
                 h=e_Q/\varphi(e_Q).
$$
In the global compositum $\varphi$ exchanges the two one-sided fields, and $\varphi(e_Q)=e_P^{\pm1}$. Indeed a lift of complex conjugation to that compositum differs from any such Frobenius by an element of the biquadratic group over $K$, which acts on each $e$ through its indicated quadratic character. No nonzero powers of $e_P,e_Q$ agree up to torsion: applying the automorphism which inverts only the first one and then dividing would make a power of the nontorsion $e_P$ torsion. Hence $h$ is a norm-one unit of infinite order, and takes just two possible global algebraic values with the indicated choices.

Let $g=(1+p\delta)/(1-p\delta)$, $T=\rho(g)-1$ and $b=\log_p h/\log_p g$. The principal part of $h$ belongs to the procyclic norm-one group generated by $g$, so $b\in\mathbf Z_p$ and $b\ne0$. On the tame-invariant formal sections, apply $\rho(\langle h\rangle^{\epsilon(y)})$ **after** the shift $G_{xP+yQ}$ for each term. Equivalently the marked section already shifted to the origin is multiplied, in its integral norm-one coordinate, by $(1+T)^{b\epsilon(y)}$. This gives a full integral group-ring expression. Its two scalar factors are
$$
 A(T)=\tfrac12\big((1+T)^b+(1+T)^{-b}\big),\qquad
 B(T)=\tfrac12\big((1+T)^b-(1+T)^{-b}\big).
$$
After multiplication by the original weight $\epsilon(xy)$ the first term uses the original full-grid operator and the second uses the weight $\epsilon(x)$. Its latter operator sends $v_0$ to $-v_\epsilon$, because the sum of $\zeta^{kxy/2}$ over $y\ne0$ is $-1$ for each fixed nonzero $x$. Set $d=\tau(\epsilon)\epsilon(k/2)$ for the original Gauss factor and undo the common pullback by $[\bar\alpha]$ on the formal disk. If $J_p(T)$ denotes the resulting coordinate relative to $eU$, its augmentation is zero and
$$
             J_p'(0)=d(\xi^{-1}-1)G_C'(0)-12c_+\,b.                \tag{4}
$$
Indeed $A(0)=1,A'(0)=0,B(0)=0,B'(0)=b$. The $v_{\rm all}$ coordinate is $[\xi^{-1}(1+T)^{b_{\alpha,p}}-1]G_C(T)$; only the constant term of the $v_\epsilon$ coordinate is used. This proves that the difference on the right of (4) from the original scaled derivative is nonzero for every prime on the indicated ray. In particular $J_p'(0)$ and the original $G_C'(0)$ cannot both vanish. The entire additional term in (4) comes from the quadratic orbit vector $v_\epsilon$ of nonzero mass. Projection onto the original unramified thirteen-character discards that vector. A usual Selmer comparison for a second fixed rank-at-least-two curve with derivative $J_p'(0)$ would suffice to use the alternative, but such a comparison does not follow from this operator identity.
