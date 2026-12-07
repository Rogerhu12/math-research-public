# R157 supplement — One fixed odd Miller function for all split study primes and ray depths

**Status: proved.** The same fixed rational function on the original $E_{137}$ gives the complete derived Robert power test at every allowed split study prime and every depth, up to an explicitly computed fixed unit exponent. This identifies the input function; it does not prove its designated weighted norms nontrivial.

Let $E=E_{137}$ over $K=\mathbf Q(i)$ with the same real Néron period $\Omega$, and choose the same generator $f$ of the conductor ideal $\mathfrak f=(1+i)^3(137)$ as in the original positive ray packet. Keep the sign in which a positive old mark occurs in the argument $Z+P$. We use the smoothing integer $d$ and notation of [R157](R157-the-marked-isogenies-in-the-original-robert-derivative.md). The following function and old marks are independent of the split study prime $p$ and of $h$.

## The old divisor

Let $Q=\Omega/f$, and let $\mathcal P=([b]Q)_{b\in\ker\epsilon}$, with $\epsilon(b)=\psi((b))/b$. In the original arithmetic CM convention the inverse character is
$$
 \epsilon(b)^{-1}=u_2(b)\left(\frac{Nb}{137}\right),                   \tag{1}
$$
where $u_2(b)\in\mu_4$ represents $b\bmod(1+i)^3$. For an odd split rational prime $p\nmid137$, one has $p\equiv1\bmod4$. Thus $u_2(p)=1$ and $Np=p^2$ is a nonzero square modulo $137$. In particular $p^{-k}\mathcal P=\mathcal P$ at every depth $k$, including split primes with $(p\mid137)=-1$.

Choose the order of the two primes $\rho,\bar\rho$ over $137$ to match the original CM embedding. Write $Q=J+C+D$ in the $(1+i)^3,\rho,\bar\rho$ primary coordinates. Each is primitive in its coordinate. In particular $2J=T_0=(0,0)$ is the unique nonzero $(1+i)$-torsion point. Write $\chi$ for the Legendre character of $\mathbf F_{137}^\times$. The norm in (1) reduces modulo $137$ to the product of the two split coordinates. The positive packet is exactly
$$
 P_{a,b}=\chi(a)\chi(b)J+[a]C+[b]D,\qquad a,b\in\mathbf F_{137}^\times. \tag{2}
$$
Indeed (1) prescribes the unique dyadic residue $u_2=\chi(a)\chi(b)$. The points are distinct and disjoint from their negatives as packets, since $-1\notin\ker\epsilon$. Their group sum on $E$ is zero. In each $137$-coordinate each nonzero residue occurs $136$ times and the residues sum to zero modulo $137$. In the dyadic coordinate each sign occurs $136^2/2=9248$ times. This proves principality of
$$
 D_{\rm old}=\sum_{P\in\mathcal P}([-P]-[P]).
$$
The divisor is defined over $K$ by CM reciprocity. It avoids the origin. There is a unique Miller function $g\in K(E)^\times$ of divisor $D_{\rm old}$ with $g(O)=1$. Indeed the function exists over $\bar K$ by Abel's criterion; the normalization descends it to $K$. Reflection gives $g(-Z)=g(Z)^{-1}$, with equality of the constants at $O$.

## The exact scalar on the derived class

Put $H(Z)=\prod_{P\in\mathcal P}{}_d\theta_E(Z+P)^{12}$. The scalar-free identity on $E$ is
$$
 \frac{H(Z)}{H(-Z)}=
 \left(\frac{g(Z)^{d^2}}{g([d]Z)}\right)^{12}.                         \tag{3}
$$
The divisor of the left side is $12(d^2D_{\rm old}-[d]^*D_{\rm old})$, since $d\equiv1\bmod\mathfrak f$ fixes each old mark. Both sides take value $1$ at the origin.

Here is an explicit definition of the two inputs to the multiplicative operator at ray level $k=h+1$. Write $L_p=K(E[p^k])$, let $A,B$ be the two primitive $p$-components in the marked-isogeny theorem, and let $F=K(E[\bar{\mathfrak p}^{\,h}])D_h\subset L_p$. For $f_0=H$ or $g$ set
$$
 V(f_0)=N_{L_p/F} f_0(A+B),\qquad
 W_h(f_0)=\prod_{a\in(\mathbf Z/m)^\times}\prod_{i=0}^{m-1}
 \big(\tau_a\gamma^i V(f_0)\big)^{-i[a^{-1}]},\qquad m=p^h.
$$
The old norm is already included in $H$ and in $g$; the remaining norm here is precisely over the two $p$-coordinate factors fixing $F$. Thus $W_h(H)=W_h$ of the original Robert theorem. The isogeny and full norm formulae there apply with $g$ as well: for any of the odd-degree quotient maps $\phi$, the norm of $g$ has divisor $\phi_*D_{\rm old}$ and value $1$ at $O$ because the nonzero elements of $\ker\phi$ occur in opposite pairs. Hence it is the unique normalized Miller function for the carried old packet.

For an integer $v$ prime to $p$, scalar multiplication $Z\mapsto[v]Z$ on the argument is the ray action with both $p$-coordinates $v$. This element acts as $\tau_v$ on $F$ and fixes $D_h$ since its principal ratio is $1$. The fixed functions $H,g$ have coefficients in $K$. Therefore
$$
 [W_h(f_0\circ[v])]=\tau_v[W_h(f_0)]=[W_h(f_0)]^v
       \quad\text{in }F^\times/F^{\times m}.
$$
For the last equality substitute $a'=va$ in the product. Its old exponent is $-i[(v^{-1}a')^{-1}]\equiv-iv(a')^{-1}\pmod m$. Applying this calculation first with $v=-1$ and then with $v=d$ in (3) gives
$$
 [W_h]^2=[W_h(g)]^{12(d^2-d)},\qquad
 \boxed{\ [W_h]=[W_h(g)]^{6d(d-1)}\ }.                               \tag{4}
$$
The exponent is a unit for all $p\nmid6d(d-1)$. No division by the order of an old ray or by a $p$-power occurs. The equivalence of the original primary-finiteness test with the power test on these designated weighted values follows from [R155](R155-the-one-axis-power-test-for-the-original-robert-derivative.md). The exponents in (4) are units modulo every $p^h$ in question, and restriction from the one-axis field to $F$ is injective there. The first- and second-neighbor formulae in the preceding theorem keep the same ray weights and the transported normalized $g$.

## The degree-two function behind the old packet

On $E:y^2=x^3-137^2x$, write $w=y/x$. It has simple poles at $O,T_0$ and is invariant under $Z\mapsto T_0-Z$. Indeed addition by $T_0$ sends $(x,y)$ to $(-137^2/x,\,137^2y/x^2)$. Thus $w$ is the degree-two quotient coordinate for this involution. Both $J,-J$ are fixed by the involution and give distinct ramification values $w(J),-w(J)$. They are finite and nonzero, since these points have order four. More explicitly $x(J)^2=-137^2$ by the duplication formula for $2J=T_0$, so $w(J)^2=2x(J)=\pm274i$. Put
$$
 h_J(Z)=\frac{w(Z)+w(J)}{w(Z)-w(J)} .
$$
Its divisor is $2([-J]-[J])$ and $h_J(O)=1$. On the original curve one has the exact equality
$$
 g(Z)^2=\prod_{a,b\in\mathbf F_{137}^\times}
 h_J(Z+[a]C+[b]D)^{\chi(a)\chi(b)}.                                   \tag{5}
$$
For each old pair with positive character product the zeros on the right occur at $-J-[a]C-[b]D$, and for a negative product they occur at $J-[a]C-[b]D$. These are exactly the zeros $-P_{a,b}$ with multiplicity two. Reindexing by $(-a,-b)$ identifies the corresponding poles with $P_{a,b}$. The constants agree at $O$ by pairing $(a,b)$ with $(-a,-b)$ and using $h_J(-Z)=1/h_J(Z)$. This proves (5) over the marked field with descent of the product to $K$.

There is also a univariate formula over $K$. The involution $T_0-Z$ sends $P_{a,b}$ to $P_{-a,-b}$ and preserves the negative packet as well. All these orbits have size two. The monic polynomial
$$
 A(W)=\prod_{\{P,T_0-P\}\subset\mathcal P}\big(W-w(P)\big)\in K[W]
$$
has degree $9248$, with one factor per orbit. The positive and negative packets have disjoint images, since the quotient has exactly the indicated two-point fibers. The zeros, poles and value at $O$ now give
$$
 g(Z)=\frac{A(-w(Z))}{A(w(Z))}.                                        \tag{6}
$$
The degree is even. Equations (3) and (5) refer to the complete original odd Robert source and both old split characters. They give no nonpower conclusion for a growing set of study primes by themselves.

### Sources

- [The complete original dyadic and $137$ ray-character computation](R104-the-actual-half-period-action-on-the-original-robert-source.md), especially (1)–(3).
- [The marked isogenies in the original derivative](R157-the-marked-isogenies-in-the-original-robert-derivative.md), especially the full old norm and the discrete logarithm at every depth.
