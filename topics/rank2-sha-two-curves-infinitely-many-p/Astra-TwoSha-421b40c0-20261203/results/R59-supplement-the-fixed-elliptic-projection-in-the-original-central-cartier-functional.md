# The fixed elliptic projection inside the original central Cartier functional

Use the marked Gaussian center $O$, coordinate $t$, Hodge frame, and sufficiently large inert primes of [R59](R59-fixed-nonzero-elliptic-projection-of-the-original-theta-section.md) and R64. Fix $(d,b)=(137,1)$ or $(219,3)$. Write $D(t)=1-27t^2/(4b^6)$, $h=H_p/H_p'(0)$ and $b_<=[B]_{\deg\le p-3}\bmod p$. Thus $D(0)=b_<(0)=1$ and $h=t+O(t^3)$. Work on the fixed marked chart after a common finite extension of its perfect residue field $k$. Use bars for reductions when needed. The coordinate description may equivalently be used on the marked cover of the Weierstrass parameter line.

Let $\Phi,\omega_d=dX/(2Y),P=\Phi(O),H,\alpha,e_\Phi,c_\Phi$ be the fixed data of R59, including its algebraic Eisenstein section with $H(O)\ne0$. Spread out the fixed curve, maps, differentials and the equalities of R59 and discard their finite bad set. The map $\Phi$ is separable in the remaining reductions, since its fixed positive degree is prime to $p$. The idempotent on holomorphic differentials reduces there by the trace formula, and
$$
 \bar\alpha=k_b\bar F\bar H\,dt/D(t),\qquad
 \overline{e_\Phi\alpha}=\bar c_\Phi\,\Phi^*\bar\omega_d .
$$
The scalar $k_b$ is the reduction of the fixed primitive-frame Kodaira–Spencer constant. Set
$$
 m_p=\frac{b_<}{k_b\bar H h^2},\qquad
 L_t(\beta)=[t^0]\frac{\mathcal C\beta}{dt}
$$
for a meromorphic one-form $\beta$, where $\mathcal C$ is absolute Cartier. The functional $L_t$ is additive and $p^{-1}$-linear in constants. The multiplier has order exactly $-2$ at $O$, since $\bar H(O)\ne0$. Although $m_p\bar\alpha$ has order at least two, each of its two projected summands can have a double pole. Their Cartier images can thus have a simple pole at $O$. The finite constant in $L_t$ uses the same fixed parameter in both summands.

Put $q_d(X)=X^3-d^2X$ and $a_j=[X^j]q_d(X)^{(p-1)/2}$ in $k$. The following is a rational function on the actual special fiber of $E_d$:
$$
 G_{d,p}(X,Y)=\frac1{2Y^p}
      \sum_{\substack{0\le j\le 3(p-1)/2\\ j\ne p-1}}
                  a_j\,\frac{X^{j+1}}{j+1}.
$$
Indeed, $p-1$ is the sole index in this range with $p\mid j+1$. Every exponent in $q_d^{(p-1)/2}=X^{(p-1)/2}(X^2-d^2)^{(p-1)/2}$ is odd for $p\equiv3\bmod4$, so $a_{p-1}=0$. Differentiating in characteristic $p$ gives $dG_{d,p}=q_d(X)^{(p-1)/2}dX/(2Y^p)=\bar\omega_d$. The fixed algebraic $P$ of R59 is nontorsion. In particular it is affine with $Y(P)\ne0$. Its affine coordinates remain integral and $Y(P)$ remains a unit outside finitely many rational primes. Consequently $G_{d,p}\circ\Phi$ is regular at $O$, and
$$
       g_p=G_{d,p}\circ\Phi-G_{d,p}(\bar P)
$$
vanishes there. On the original chart R64 gives the exact scalar
$$
 \boxed{\quad
 \bar\kappa_{F,p+1}=
       -\bar c_\Phi\, L_t(g_p\,dm_p)^p+
                L_t\bigl(m_p\,\overline{(1-e_\Phi)\alpha}\bigr)^p .
 \quad}                                                         \tag{1}
$$
For the proof, $m_p\bar\alpha=\bar F b_<\,dt/(D h^2)$ is precisely R64's form. In the meromorphic function field the Cartier operator kills exact differentials. Applying it to $d(m_p g_p)$ gives $\mathcal C(m_p\,dg_p)=-\mathcal C(g_p\,dm_p)$. The factor $\bar c_\Phi$ first comes out of absolute Cartier as $\bar c_\Phi^{1/p}$ and is restored in (1) by the residue-field Frobenius. Additivity and R64 finish the calculation. Changing $g_p$ by any rational $p$th power adds zero, since $\mathcal C(u^p dm_p)=u\,\mathcal C(dm_p)=0$. In particular, no value chosen for the primitive at $P$ affects this formula. The fixed nonzero characteristic-zero elliptic logarithm in R59 has no separately surviving basepoint term in (1).

## The actual four jets at the marked point

Let $V$ be a fixed algebraic vector of the full tame torus type of [R58](R58-complete-tame-torus-type-and-calibrated-original-readings.md). Use $g_V(X)=B(t(X))F_V(t(X))$ at the same center. Its coefficients $\kappa_j(V)$ vanish for $4\nmid j$, and $\kappa_0(V)=0$ by R25 and R58. For $4\le j\le p+1$ the Wronskian gives
$$
 \kappa_j(V)=[t^j]\frac{F_V B^j}{D\,U^{j+1}} .
$$
Only degrees $\le j-4\le p-3$ of $B$ and $U$ occur. R64's integral truncations show that all these jets are integral after exclusion of the fixed bad primes of $V$.

In the period coordinates, a change of transverse basis at this same Hodge line has weighted action
$$
    g'(Y)=q(1+uY)^{-1} g\!\left(\frac{\nu Y}{1+uY}\right).
$$
Indeed the relation of the two homogeneous coordinates is a linear change fixing their origin line: in columns it takes $(1,Y)$ to $(1+uY,\nu Y)$ up to an invertible scalar. The degree $-1$ homogeneity gives the prefactor, with the constant frame scaling included in $q$. Use an integral change with $q,\nu$ units and $u$ integral. For any $g$ integral through degree $p+1$ the transformation of its four coefficients in degrees $0,1,p,p+1$ depends only on those same coefficients after reduction. In fact the coefficient at $n$ is $q\sum_{j=0}^n \binom nj(-u)^{n-j}\nu^j\kappa_j$. For $n=p+1$ just $j=0,1,p,p+1$ can survive, by $(1+Z)^{p+1}=(1+Z)(1+Z^p)$ in characteristic $p$. For $n=p$ just $0,p$ can survive. For the present $V$ all of the first three entries vanish, since $p\equiv3\bmod4$. Thus
$$
         \bar\kappa'_{p+1}(V)=\bar q\,\bar\nu^{p+1}
                                            \bar\kappa_{p+1}(V).          \tag{2}
$$
This is a pointwise transformation rule. No flat continuation around a Hasse zero is required.

Finally R58 on the original marked frame gives $g_V(X)=\sum_j c_j g_F(\gamma_jX)$, $a(V)=\sum_j c_j$, with $\gamma_j=\beta_j/\bar\beta_j$ and fixed coefficients. At all good inert primes outside their finite denominator set $\gamma_j^{p+1}\equiv1$, since $\beta_j$ is a Gaussian local unit and Frobenius induces conjugation on its residue. Consequently
$$
               \bar\kappa_{p+1}(V)=\overline{a(V)}\,\bar\kappa_{p+1}(F). \tag{3}
$$
This includes vectors in $\ker(a)$ and the simultaneous conjugation on the marked Frobenius chart. Formulas (1)–(3) specify the scalar on the original quotient in terms of the actual multiplier and the fixed projection. Showing it is nonzero for infinitely many $p$ on at least one row still requires control of the two terms in (1) together.
## A fixed elliptic map for which both terms are regular at the center

For every fixed integer $s\ge4$ one can make the R59 choice of elliptic map so that its differential vanishes to order at least $s$ at $O$, while its value there stays nontorsion and its Petersson projection of the same $F H$ stays nonzero. All extra levels and maps in this construction are fixed before the varying inert prime. Here are the trace and integral conventions.

Begin with R59's $\Phi,H$ and replace the connected full level by a common principal level $N\ge3$ carrying all their data, including the auxiliary level of $\Phi$. Choose a large split prime $l\nmid N$ with a Gaussian prime generator $\beta\equiv1\bmod N\mathbf Z[i]$. Arbitrarily large such primes exist by the identity Frobenius class in the fixed Gaussian ray field, taking rational primes completely split in its normal closure. In particular $l\equiv1\bmod N$. Put $\gamma=\beta/\bar\beta$, of infinite order, since the two Gaussian primes above $l$ are distinct. Use the integral Gaussian matrix $A$ of determinant $l$ acting on the Cayley coordinate by $X\mapsto\gamma X$, choosing the conjugate generator if required by the embedding convention of R58. Then $A\equiv1\bmod N$. On a common finite congruence cover of the fixed curve the genuine degeneracy maps $\delta_j$ to the old level are represented by $A^j$, $0\le j\le s$. For example take a principal subgroup contained in $\bigcap_{j=0}^s A^{-j}\Gamma(N)A^j$. Each $\delta_j$ fixes the image of the marked center: on the connected upper-half-plane chart $A^j i=i$, and in the isogeny interpretation the identified Gaussian endomorphism is the identity on the old marking. Fix a lift of $O$ to this common source.

Write $D_s(Y)=\prod_{r=1}^s(Y-\gamma^r)=\sum_{j=0}^s d_jY^j$ and choose a positive integer $L$ clearing its Gaussian denominators. On the common cover define the morphism to the same elliptic curve by its group law,
$$
     \Phi^\sharp=\sum_{j=0}^s [L d_j]\circ\Phi\circ\delta_j .
$$
The CM action is defined over a fixed number field containing $i$ and satisfies $[c]^*\omega_d=c\omega_d$ in the specified embedding. Indeed $[i]$ is $(X,Y)\mapsto(-X,iY)$ for the chosen $\omega_d$. In particular $\Phi^\sharp(O)=[L D_s(1)]P$ is nontorsion, since $D_s(1)\ne0$. If $\Phi^*\omega_d=\sum_{n\ge0} v_n X^n dX$ on the complex period chart, then
$$
  (\Phi^\sharp)^*\omega_d
       =L\sum_{n\ge0} v_n D_s(\gamma^{n+1}) X^n dX .
$$
This follows by actual pullback of a one-form under $X\mapsto\gamma^j X$; no degree-$l$ normalization is inserted in $\Phi^\sharp$. Its order in $t$ is at least $s$, since $X$ is an invertible local parameter in characteristic zero.

To see that this map still has nonzero projection, use Petersson products of differentials divided by the index over a fixed base level. They are unchanged on further pullback by the forgetful map. Write $B_0=\langle\Phi^*\omega_d,\alpha\rangle\ne0$. The normalized product with $(\Phi\circ\delta_j)^*\omega_d$ in the first place is $t_j B_0$, with $t_0=1$. Indeed tracing that differential to the old level averages exactly the cyclic degree-$l^j$ branches. The matrix $A^j$ has local elementary divisors $(1,l^j)$ at $l$ and is integral invertible elsewhere away from its determinant. At the fixed marking its matrix reduces to the identity. The old principal congruence group surjects onto $\mathrm{SL}_2(\mathbf Z/l^j)$ by reduction and the Chinese remainder theorem. It acts transitively on the cyclic lines of order $l^j$, with $l^{j-1}(l+1)$ such lines for $j>0$. Thus all these branches occur with equal multiplicity in the trace; any additional cover contributes only its constant index. Equivalently this normalized operator is the average on the distance-$j$ sphere of the $l$-isogeny tree, acting on the weight-two $l$-spherical form $\Phi^*\omega_d$. Scalar return isogenies give identity on the holomorphic one-form in its modular-curve realization (the scalar matrix acts trivially on the upper half-plane), and $l\equiv1\bmod N$ fixes the return tag. For weight two the sum of the genuine pullbacks along the first sphere is $T_l$ with original eigenvalue $a_l(E_d)$, as for the auxiliary Hecke trace in R59. The radial adjacency recurrence therefore gives
$$
 t_1=\frac{a_l(E_d)}{l+1},\qquad
 a_l(E_d)t_j=t_{j-1}+l t_{j+1}\quad(j\ge1).
$$
For instance each endpoint at distance $j>0$ has one predecessor and $l$ successors. This recurrence and $t_0$ determine the action on the spherical eigenline. Write $x=a_l(E_d)/(2\sqrt l)\in[-1,1]$ by the Gaussian CM formula. If $U_j$ is the second Chebyshev polynomial sequence with $U_{-1}=0$, solving the recurrence gives $l^{j/2}t_j=(l U_j(x)-U_{j-2}(x))/(l+1)$ for $j\ge1$. Since $|U_j(x)|\le j+1$ there, $|t_j|\le(j+1)l^{-j/2}$.

Now $|d_0|=1$ and $|d_j|\le\binom sj$ under the chosen complex embedding. Take $l$ so large that $\sum_{j=1}^s\binom sj(j+1)l^{-j/2}<1$. The normalized product of $(\Phi^\sharp)^*\omega_d$ and $\alpha$ is nonzero, since the $j=0$ term exceeds the sum of the absolute upper bounds for the other terms. Conjugating the $d_j$ when the first inner-product slot is conjugate linear leaves this strict bound unchanged. In particular $\Phi^\sharp$ is nonconstant. Its elliptic projector $e_\sharp$ is defined exactly as in R59, with $e_\sharp\alpha=c_\sharp(\Phi^\sharp)^*\omega_d$ and $c_\sharp\ne0$. Every summand of $\Phi^\sharp$ comes from a fixed prime-to-$p$ degeneracy followed by the original elliptic map and a CM endomorphism. Both the trace on R59's relative divisor and the identification of scalar-return markings therefore follow by linearity from the same group-valued identity. In particular its characteristic-zero elliptic reading there is $-p(p+1)c_\sharp\log_{E_d,\omega_d}(\Phi^\sharp(O))\ne0$. The construction can be made for both rows at once by enlarging the fixed old level and the lower bound on $l$.

For this choice, after again excluding finitely many primes, $m_p\overline{e_\sharp\alpha}$ and $m_p\overline{(1-e_\sharp)\alpha}$ are both regular at $O$. Indeed their numerator differentials have order at least four and $m_p$ has order $-2$. The two reduced terms of (1) now have separate center values. In fact with the fixed meromorphic weight-one section
$$
  G^\sharp=\frac{\mathrm{KS}^{-1}(e_\sharp\alpha)}{H}
$$
both $G^\sharp$ and $F-G^\sharp$ are regular and vanish to order at least four at $O$. Applying the Wronskian and the same truncation as R64 to each proves that their actual unscaled central moments reduce to the two terms of (1), respectively. This last assertion uses the cusp germ in its actual frame and does not require global holomorphy of a quotient by $H$.

**Membership in the original tame type.** For permissible fixed choices the projected quotient has an interior pole, so it cannot represent a vector of the holomorphic representation in R58. To see this without testing numerical zeros, recall the dyadic R59 Eisenstein section $H_0$, nonzero at every smooth elliptic fiber. A second such section $H_0'$ is obtained by pulling it back, with the weight-one isogeny frame, along a fixed Gaussian split degeneracy congruent to one on the old marking. Its ratio with $H_0$ is nonconstant. Indeed in the common square period frame its germ, up to a fixed nonzero factor, is $g_{H_0}(\gamma_0 X)$ with $\gamma_0$ of infinite order as above, and $g_{H_0}(0)\ne0$. Proportionality would force all positive coefficients of $g_{H_0}$ to vanish. In the complex Cayley chart $Z=(\tau-i)/(\tau+i)$ the period-frame modular form would then be proportional to $1-Z=2i/(\tau+i)$, by the weight-one comparison in R58. This nonzero function is not periodic under $\tau\mapsto\tau+N'$ for any positive width $N'$. This contradicts modularity on its finite level. The pullback $H'_0$ is nonvanishing at every interior point since the isogeny in characteristic zero is étale. Both sections have the same central character, which commutes with every fixed degeneracy.

Start with the good $H$ and the $\Phi^\sharp$ just obtained; pull all these sections to a common connected cover. At least one $J$ among $H_0,H'_0$ has $H/J$ nonconstant. Replace $H$ by $H+aJ$ for an algebraic $a$. At most one value destroys the Petersson product with $(\Phi^\sharp)^*\omega_d$ and at most one makes the new $H$ vanish at $O$. Exclude also the finite values of $-H/J$ at cusps, at ramification points of the nonconstant $\Phi^\sharp$, and at $O$. The nonconstant map $-H/J$ from this compact connected curve to the projective line is surjective. At any point of the fiber over a remaining $a$ the new $H$ vanishes, $J$ is a unit and $(\Phi^\sharp)^*\omega_d$ is nonzero. On the smooth modular curve Kodaira–Spencer is an isomorphism, so $G^\sharp$ has a genuine pole there. All previously proved nonvanishings, orders at $O$, central characters, original $F$, and both original central readings are preserved by this choice. This gives choices satisfying the full strengthened construction for which $a(G^\sharp)$ is undefined. For a separately fixed $H$ the quotient requires its own holomorphy and representation identification before the normalization (3) can be applied.