# An actual Kummer class at thirteen when the Merel number is nonzero

Keep the notation of [the rational-cusp](R2119-rational-cuspidal-torsion-on-the-thirteen-new-quotient.md) and [discriminant-pairing](R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm.md) arguments. In particular $X=X_{\rm ns}^+(p)$, $Y$ adds a $13$-line, $J=\operatorname{Jac}(Y)$, $\pi:J\to A$ is the thirteen-new quotient, and $\alpha,\beta:Y\to X$ are the two degeneracies. We use that [the old embedding is injective](R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer.md), so that $A^\vee=\ker(\alpha_*,\beta_*)\subset J$. Write $C=\mathbf Q(\zeta_p)^+$, $\Gamma=\operatorname{Gal}(C/\mathbf Q)$, $e=(p-1)/2$ and $U=13^{12}\Delta(13\tau)/\Delta(\tau)$ on $Y$. Fix $\ell\ge5$ dividing $e$, set $m=\ell^{v_\ell(e)}$, $h=e/m$, and choose a primitive residue $a\bmod p$. Let $\tau\in\Gamma$ be given by $a$ and use the discrete logarithm $\log_a$ to $\mathbf Z/m$ for elements of $\mathbf F_p^\times$.

Assume
$$
            \mathcal M=\sum_{t=1}^{(p-1)/2}t\log_a t
                               \in(\mathbf Z/m)^\times .           \tag{1}
$$
This is the condition that the Merel number $\prod_{t=1}^{(p-1)/2}t^t$ is not an $\ell$-th power modulo $p$.

**Theorem (proved).** Under (1) the rational point $Q$ of order $m$ in (2) of the discriminant-pairing argument has a rational cuspidal lift $Q^\vee\in A^\vee(\mathbf Q)[m]\subset J(\mathbf Q)[m]$. Its ordinary Kummer evaluation $t(z)$ on the image of a degree-zero divisor $z$ of $Y$ computes the $\ell$-primary norm character on $J$ itself, with no integral polarization denominator.

For an actual exceptional pair write $M=\mathbf Q(\mathbf P(E[13]))$ and take any integral augmentation $z=\sum_A n_A P_A$, $\sum_A n_A=0$, on the fourteen original lines. Put $u=U(z)=\prod_A u_{13}(A)^{n_A}\in M^\times$. Then $t(z)\in M^\times/M^{\times m}$ satisfies the following **integer-normalized** valuation formulas, all modulo $m$:
$$
 \begin{array}{ll}
 v_w(t(z))=0 & (w\nmid13p),\\
 v_w(t(z))=h^{-1}v_w(u) & (w\mid13),\\
 v_w(t(z))=e_w\kappa\,j_w(u) & (w\mid p).
 \end{array}                                                       \tag{2}
$$
Here $e_w$ is the ramification index over $p$, and $j_w$ is defined by
$$
          (\bar u)_{\ell}=a^{((p-1)/m) j_w(u)} .
$$
The left side is the $\ell$-primary projection in the multiplicative residue group. The constant $\kappa\in(\mathbf Z/m)^\times$ is independent of the place, line and elliptic curve. Its value with the conventions below is $-(p+1)/(8\mathcal M)$. In particular the additive order of $v_w(t(z))$ equals the $\ell$-primary order of the actual norm character at $w\mid p$. Thus a norm value detected at $p$ need not give an unramified Kummer class there. In this range it gives a **ramified** class with the full detected order.

## 1. Modular units from division functions

Put $b=p+1$ and $B=b^2-1=p(p+2)$. For an elliptic differential $\omega$ let $\psi_b(P)$ be the division function with divisor $[b]^*(0)-b^2(0)$ and leading term $b t^{1-b^2}$ in a local parameter with differential $\omega$ at the identity. It exists by the elliptic divisor criterion and is uniquely normalized. For nonzero $P\in E[p]$ form the scalar
$$
                    G(P)=\Delta(E,\omega)^B\psi_b(P)^{-12}.
$$
Scaling the differential by $c$ scales the two factors by $c^{-12B}$ and $c^{12B}$. Since $bP=P$, this is nonzero and gives a modular unit on the marked curve.

Here are the cusp orders. Use the multiplicative Tate parameter $Q$ and the coordinate $z=\zeta_p^x Q^{y/p}$ with $0\le y<p$. Up to a sign the division function in the angular differential is
$$
   z^{(b^2-b)/2}\frac{\vartheta(z^b)}{\vartheta(z)^{b^2}},\qquad
       \vartheta(z)=(1-z)\prod_{j\ge1}
                  \frac{(1-Q^j z)(1-Q^j/z)}{(1-Q^j)^2}.
$$
Indeed $\vartheta(Qz)=-z^{-1}\vartheta(z)$ gives periodicity, the divisor is the prescribed one, and the leading term at one gives the normalization up to sign. Since $z^b=Q^y z$, its $Q$-order is
$$
       (b^2-b)y/(2p)-y(y-1)/2-y^2/p
                  =\tfrac B2\big(y/p-(y/p)^2\big).
$$
Thus the $Q$-order of $G(P)$ is $6B B_2(y/p)$ with $B_2(t)=t^2-t+1/6$.

Identify the nonsplit Cartan space with $\mathbf F_{p^2}=\mathbf F_p[\sqrt d]$, $d$ nonsquare, with norm $N(x+y\sqrt d)=x^2-dy^2$. Choose a symplectic basis $\iota$ representing the given normalizer marking with pairing $\zeta_p$ in the ordered coordinate basis. The products
$$
         G_i=\prod_{N(v)=\pm i}G(\iota v),\qquad
                        i\in\mathbf F_p^\times/\{\pm1\},
$$
are independent of the compatible basis because the determinant-one normalizer preserves the norm up to sign. Each orbit has $2(p+1)$ vectors. These functions are defined over $C$: changing the primitive Weil root acts on the family by permutation through the multiplier modulo sign, and complex conjugation of that root preserves the individual product.

The cusps are labeled by $j=N(u)\bmod\{\pm1\}$ with $\iota u$ the angular point $\zeta_p$. Indeed the cusp data are the nonzero primitive angular vectors modulo the determinant-one normalizer, transitive on each such norm class. Under $\tau$ the cusp labeled $j$ goes to $j/a$: after conjugation the angular generator is raised to $a$, and restoring the symplectic basis by a Cartan change of determinant $a^{-1}$ multiplies the norm of its new preimage by $a^{-1}$. In detail the new preimage is $t^{-1}a^{-1}u$ with $N(t)=a^{-1}$. In the cusp expansion the exponent $y$ for $\iota v$ is, up to a harmless sign, the alternating determinant of $u,v$, namely the coefficient of $\sqrt d$ in $\bar u v$. Thus the divisor of $G_1$ has coefficient at this cusp
$$
                 L_j=6pB\sum_{x^2-dy^2=\pm j} B_2(y/p).            \tag{3}
$$
We used the common width $p$.

## 2. An integral augmentation computation

Work over $R=\mathbf Z_{(\ell)}$. In $R[\Gamma]$ put
$$
     P'=h^{-1}\sum_{g\in\Gamma'}g,\qquad N_\Gamma=\sum_{g\in\Gamma}g ,
$$
where $\Gamma'$ is the subgroup of order $h$. Identify the cusp module with $R[\Gamma]$ using the cusp $c_1$ of norm one. On the summand $P'R[\Gamma]\simeq R[\Gamma/\Gamma']$ write $I$ for the augmentation ideal. It is generated by $\tau-1$, and the derivative
$$
                  \partial\left(\sum_i n_i\tau^i\right)=\sum_i i n_i\pmod m
$$
induces $I/I^2\simeq\mathbf Z/m$. This follows by expanding $\tau^m=1$ modulo $(\tau-1)^2$.

Let $L$ denote (3) in the group ring. Its augmentation is zero. We claim
$$
                       \partial(P'L)=16pB\mathcal M\pmod m.         \tag{4}
$$
The derivative is $-\sum_j(\log_a j)L_j$ by the cusp action. At $y\ne0$ one has $\sum_x\log_a(x^2-dy^2)=2p\log_a y+\text{constant}$ by dividing $x$ by $y$. The constant contributes zero because $\sum_{y=1}^{p-1}B_2(y/p)=(1-p)/(6p)$. The $y=0$ contribution vanishes since $\log_a(-1)=0$. Also $\sum_{y=1}^{p-1}\log_a y=\sum_{y=1}^{p-1} y\log_a y=0$ by pairing $y$ with $p-y$. It remains to compute $S=\sum_{y=1}^{p-1}y^2\log_a y$. Doubling each residue, with representatives $2y$ or $2y-p$, gives
$$
                        S=4S+4p\mathcal M\pmod m .
$$
Indeed $\sum_{y=1}^{p-1}y^2=0\bmod m$ and the upper-half sums of $\log_a y$ and $y\log_a y$ are zero and $-\mathcal M$ respectively. Substitution gives (4).

Under (1), $P'L$ generates $I$ over the projected group ring. In fact writing $P'L=(\tau-1)W$, the augmentation of $W$ is a unit modulo $\ell$ by (4), so $W$ is a unit: modulo $\ell$ the augmentation ideal of this cyclic $\ell$-group is nilpotent, and one may lift invertibility by the determinant criterion over $R$. The same argument makes $1-13\sigma$ invertible in this summand, where $\sigma$ is the shift in §1 of the rational-cusp proof.

## 3. A rational lift and its principal divisors

Write $d=x_1-y_1$ for a divisor, with $x_i,y_i$ as in the rational-cusp proof. For augmentation elements $H$ the degeneracy identities as divisors read
$$
       (1-13\sigma)H d=(\alpha^*-\beta^*)H c_1 .
$$
Define in the projected summand
$$
       H_0=\frac{mP'-N_\Gamma/h}{1-13\sigma},\qquad
       H_1=\frac{(\tau-1)P'}{1-13\sigma}.
$$
Both belong to $I$. Choose group-ring elements $W_i$ with $W_iP'L=H_i$. Their augmentations are determined modulo $m$ by the derivative. In particular
$$
          \operatorname{aug}(W_1)=(-12\cdot16pB\mathcal M)^{-1}
                                   \pmod m.                         \tag{5}
$$
Take a positive integer $k\equiv1\bmod m$ divisible by $h$ and clearing the prime-to-$\ell$ denominators of $P'$ and of the chosen expressions. There exist products $V_i$ of the conjugates of $G_1$ with integral exponents $k W_iP'$ in the group ring, satisfying $\operatorname{div}(V_i)=k H_i c_1$. In particular the sum of the exponents in $V_1$ is $k\operatorname{aug}(W_1)$.

On $Y$ use the divisor and functions
$$
   D=12p k P'd,\qquad
   f=U^{k/h}(\alpha^*V_0/\beta^*V_0)^{12p},\qquad
   b_\tau=(\alpha^*V_1/\beta^*V_1)^{12p}.
$$
Then
$$
         \operatorname{div} f=mD,\qquad
         \operatorname{div} b_\tau=\tau D-D .                       \tag{6}
$$
These identities follow directly from $\operatorname{div} U=12pN_\Gamma d$. Thus $[D]$ is rational, killed by $m$, and projects to $Q$ of the pairing proof. Both pushforwards of $D$ are principal because they are linear combinations of the averaged degree-zero cusps killed by the modular units in §2, after enlarging $k$ if needed. Indeed the two pushforwards of $d$ are opposite differences of cusps, so their projections lie in $I c_1$. All required denominators are units at $\ell$, and the Chinese remainder theorem permits simultaneous clearing with $k\equiv1\pmod m$. Thus $[D]=Q^\vee$ lies in $A^\vee$, with exact order $m$ by its projection. Averaging the $\ell$-primary cyclic cocycle (3) of the pairing proof **in $J$** now identifies it with $\chi_m Q^\vee$. To justify the primary decomposition already in $J$, one may first multiply the cocycle by $k P'$ at the level of coefficients, which preserves its $\ell$-primary class by the averaging identity there and $k\equiv1\bmod m$. Its generator value is now exactly $[D]$. Equivalently this is the cyclic cocycle modulo coboundaries obtained by multiplying the sum over $\Gamma'$ by $k/h$.

For a degree-zero divisor $z$ away from the cusps the Kummer class $t(z)$ may be defined directly. For $g$ in the absolute Galois group use $b_g$ given by products of the translates of $b_\tau$ for the power of $\tau$ inducing $g|_C$. Its divisor is $gD-D$. With $\theta^m=f(z)$ the cocycle is
$$
                        g\longmapsto
                  \frac{g\theta}{\theta b_g(z)}\in\mu_m .          \tag{7}
$$
Indeed both the relation $g f/f=b_g^m$ and the cocycle relation for the $b_g$ hold up to constants, which disappear on evaluating at $z$. For the Kummer interpretation, lift $[D]$ in the multiplicative extension representing the point $[z]$ by the divisor $D$. Its $m$-th power is $f(z)$ by the pushout rule. Dividing by $\theta$ gives a torsion lift. Its Galois change is the inverse of (7), as required by the pairing convention of §2 of the pairing proof. This identifies (7) with the ordinary Weil evaluation at $Q^\vee$ on $\pi[z]$. It follows that at every local field of definition $F$
$$
                 (\Theta_F(z))_\ell
                         =\operatorname{inv}_F(\chi_m\smile t(z)).
                                                                    \tag{8}
$$
In particular this time (8) holds on the actual line differences themselves.

## 4. Valuations away from the level prime

Over $MC$ the class (7) is represented by $f(z)$. Away from $p$ this extension of $M$ is unramified, so valuations modulo $m$ can be calculated there. At $w\nmid13p$ the curve $Y$ has good reduction and on the regular smooth model the divisor of $f$ is $m$ times the horizontal closure of $D$, up to a multiple of the single geometric special fibre. The latter term contributes zero on $z$ by degree zero, proving the first row of (2). In this argument the source elliptic curve may itself have a pole.

At $13$ the actual $E$ has potentially good reduction, since all true poles are at least $2p-1$. Its quotients by $13$-lines have potentially good reduction too. All $G_i$ are units there. In a good model $\Delta$ is a unit and a nonzero $p$-point remains nonzero with $[b]P=P$. To see the integral normalization even in residue characteristics dividing $b$, the quotient of $\psi_b$ by $[b]^*t/t^{b^2}$ near the identity is a unit up to a vertical scalar by the equality of the generic divisors. Both functions have the same leading term. The normalized quotient has value one at the identity, forcing the vertical order to be zero. Thus the integral divisor is exactly $[b]^*(0)-b^2(0)$, and evaluation at $P$ is a unit. The exponent $k/h$ in (6) is $h^{-1}$ modulo $m$, proving the second row of (2).

## 5. Descent at the supersingular place

At a place $w\mid p$ the actual curve has potentially good supersingular reduction. The local projective $13$-line extension $M_w/\mathbf Q_p$ has ramification index $e_w$ dividing $2$ or $3$ and residue degree at most two. Indeed inertia acts through the automorphisms of the reduced curve modulo the central sign. At $j=0,1728$ in the supersingular case a Frobenius lift acts as $u\pi$ with $u$ an automorphism and $\pi$ a Frobenius acting by inversion on the automorphisms, so its projective square is trivial. For other invariants the only automorphisms are the central signs. In particular both local indices are prime to $\ell$ and the residue field has $m$ as the exact $\ell$-part of its unit group order.

After a good extension choose a Néron differential on $E$ and the compatible differentials on $E/A$ via the $13$-isogenies. All nonzero $p$-points lie in the formal group, and the formal parameters on source and target have ratio one modulo the maximal ideal under transport of a point, since the isogeny has linear coefficient one in these parameters. As $b=p+1$ is a unit, the division function is its leading term times a principal unit there. Thus for each transported point the ratio of target to source values of $G$ equals $u_{13}(A)^B$ times a principal unit.

When passing to the quotient by a $13$-line one must also correct the transported frame back to a symplectic frame by a Cartan element of norm $13^{-1}$. This changes the norm orbit in $G_i$ to the orbit with label $i/13$ on the original source, independently of $A$. Accordingly, on the augmentation $z$ the source factors cancel and
$$
            (\alpha^*G_i/\beta^*G_i)(z)
                      \equiv u^{-2(p+1)B}\pmod{\mathfrak m_w} .
$$
This congruence is for units after evaluation on $z$, and can be read over the common good extension. Every translate obeys the same formula. In particular $f(z)$ and $b_g(z)$ are units. For any $g$ inducing $\tau^j$ one obtains
$$
                 \overline{b_g(z)}
                       =\bar u^{-j\kappa_0},\qquad
   \kappa_0=12p\cdot 2(p+1)B\cdot k\operatorname{aug}(W_1)
                        \equiv-\frac{p+1}{8\mathcal M}\pmod m,       \tag{9}
$$
using (5).

Take $g_0$ in absolute inertia at $p$ acting on $\mu_p$ by $a$. Then $g=g_0^{e_w}$ belongs to inertia of $M_w$ and induces $\tau^{e_w}$ on $C$. The $m$-th root $\theta$ in (7) is a unit, so $g\theta/\theta$ reduces to one. Projecting (9) to the $\ell$-primary residue subgroup proves that (7) at $g$ reduces to $(\bar u)_\ell^{e_w\kappa}$. On the other hand the ordinary Kummer character of a local class of valuation $v$ at this $g$ reduces to $a^{(p-1)v/m}$. To check the latter formula, write $\varpi$ for a uniformizer of $M_w$. Since $\varpi^{e_w}/p$ is a unit, inertia acts trivially on its $m$-th roots. Also the tame character of a $(p-1)$-st root of $p$ agrees with that of $\zeta_p-1$, as the ratio is a unit. Thus the formula holds for $\varpi$ after raising both sides to $e_w$, which is invertible modulo $m$. This proves the third row of (2). Finally, local reciprocity for the cyclotomic extension evaluates a unit by its residue norm to $\mathbf F_p$, repeated with the ramification multiplicity. Its $\ell$-primary order is unchanged since both local indices are prime to $\ell$. This proves the order assertion.

## 6. A restriction on the actual ideal classes

In particular the following class must vanish in $\operatorname{Cl}(M)/m$ for every such augmentation:
$$
          h^{-1}\sum_{w\mid13} v_w(u)[w]+
                 \kappa\sum_{w\mid p} e_w j_w(u)[w] =0 .            \tag{10}
$$
It follows by taking the divisor of any representative of $t(z)$. The second term is prescribed by the angular residues of the original discriminant unit. For $\ell\nmid|\mathrm{PGL}_2(\mathbf F_{13})|$, if one norm value has full order $m$ in its primary part then the valuation map at $p$ alone embeds the full permutation augmentation modulo $m$. Indeed it is equivariant and nonzero modulo $\ell$ by (2). The augmentation modulo $\ell$ is absolutely irreducible by semisimplicity and double transitivity. Injectivity modulo $\ell$ gives injectivity over $\mathbf Z/m$ by successive division. The relation (10) gives no assertion that this contribution to the class group has nonzero image.
