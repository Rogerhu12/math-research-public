# Unconditional Kummer classes and ideal relations from the original line fields

Let $E/\mathbf Q$ be an actual non-CM exceptional curve at a sufficiently large $p$. Fix a prime $5\le r<p$ and let
$$
       M=\mathbf Q(\mathbf P(E[r])),\qquad G=\operatorname{Gal}(M/\mathbf Q),
       \qquad e=(p-1)/2,\quad C=\mathbf Q(\zeta_p)^+,
       \quad \Gamma=\operatorname{Gal}(C/\mathbf Q).
$$
Choose a primitive residue $a$ modulo $p$ and use $\log_a:\mathbf F_p^\times\to\mathbf Z/e$, trivial on the central sign. Put
$$
       S=48\sum_{t=1}^{(p-1)/2} t\log_a t\quad\text{in }\mathbf Z/e .
$$
For the integral augmentation $\Lambda$ of the $r+1$ lines use
$$
    z=\sum_A n_A P_A,\qquad \sum_A n_A=0,\qquad
    u(z)=\prod_A u_r(A)^{n_A}\in M^\times .
$$
Here $P_A$ are the points of the normalized fibre product of $X=X_{\rm ns}^+(p)$ and $X_0(r)$, and $u_r(A)=\Delta(E/A,\omega_A)/\Delta(E,\omega)$ uses $\phi_A^*\omega_A=\omega$. All valuations in the following statement are integer-normalized. At $w\mid p$ denote the ramification index and residue degree by $e_w,f_w$, respectively, and the residue norm to $\mathbf F_p$ by $N_w$.

**Theorem (proved).** There is a $G$-equivariant homomorphism
$$
                          T:\Lambda\longrightarrow M^\times/M^{\times e}
$$
with the following exact congruences modulo $e$:
$$
     v_w(T(z))=
     \begin{cases}
       -(6/f_w)e_w\log_a N_w\overline{u(z)} & w\mid p,\\
          S\,v_w(u(z))                       & w\mid r,\\
          0                                  & w\nmid rp .
     \end{cases}                                                       \tag{1}
$$
Here $f_w=1$ or $2$. There is no Merel condition, no full-image condition, and no restriction on the denominator of $j(E)$. The classes are obtained without applying an inverse isogeny. At $p$ this detects the original discriminant norm order with a loss of at most six, including its two- and three-parts.

In particular for every $z$ there is a relation in $\operatorname{Cl}(M)/e$:
$$
          S\sum_{w\mid r}v_w(u(z))[w]
               =\sum_{w\mid p}(6/f_w)e_w\log_a N_w\overline{u(z)}[w].
                                                                    \tag{2}
$$
For integral $j(E)$ the left side is zero, independently of $S$. In that case there are classes with the same $p$-valuations as (1) and with valuation zero modulo $e$ at **every** place off $p$. The proof below also counts the independent classes forced by these valuation vectors.

## 1. The quadratic norm orbit units

We recall the [division-function construction](R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines.md) to keep all prime factors in the exponent. Set $b=p+1$, $B=b^2-1=p(p+2)$. Normalize the division function $\psi_b$ by the divisor $[b]^*(0)-b^2(0)$ and leading coefficient $b$ in parameter degree $1-b^2$ at the origin, for a differential $\omega$. For any nonzero $p$-point use the modular unit
$$
                   G(P)=\Delta(E,\omega)^B\psi_b(P)^{-12}.
$$
The divisor condition is the usual elliptic divisor criterion, and scaling the differential cancels. This is a unit in the interior because $[b]P=P$.

Identify the Cartan space with $\mathbf F_{p^2}=\mathbf F_p[\sqrt d]$, $d$ nonsquare, and use the norm $N(x+y\sqrt d)=x^2-dy^2$. For a symplectic basis $\iota$ representing the normalizer marking, with Weil pairing $\zeta_p$, put
$$
               G_j=\prod_{N(v)=\pm j}G(\iota v),
                   \qquad j\in\mathbf F_p^\times/\{\pm1\}.
$$
The determinant-one normalizer preserves these orbits, of size $2(p+1)$ each. The functions on $X$ are defined over $C$: under the cyclotomic exponent $a$ one restores the symplectic basis by a Cartan element of norm $a^{-1}$, so conjugation sends $G_j$ to $G_{aj}$. The product of the $G_j$ is constant since it descends to a modular unit on $X(1)$.

Write $\tau$ for the generator of $\Gamma$ corresponding to $a$. Label the cusps of width $p$ by $j=N(v_0)\bmod\{\pm1\}$ where $\iota v_0$ is the angular point $\zeta_p$. Under $\tau$ the label goes to $j/a$, since the angular generator is raised to $a$ before restoring the symplectic basis. Thus the cusps are $\tau^i c_1$, $i\in\mathbf Z/e$, with $c_1$ labeled by one.

In Tate coordinates $z=\zeta_p^x Q^{y/p}$ with $0\le y<p$, the division function in the angular differential equals up to sign
$$
       z^{(b^2-b)/2}\frac{\vartheta(z^b)}{\vartheta(z)^{b^2}},\qquad
       \vartheta(z)=(1-z)\prod_{n\ge1}
                   \frac{(1-Q^n z)(1-Q^n/z)}{(1-Q^n)^2}.
$$
Indeed the identity $\vartheta(Qz)=-z^{-1}\vartheta(z)$ gives periodicity, and the divisor and leading term agree. Since $z^b=Q^y z$, the resulting $Q$-order of $G$ is $6B B_2(y/p)$ with $B_2(t)=t^2-t+1/6$. The leading coefficient is a unit away from $p$, including in the case $y=0$ where $1-\zeta_p^x$ is a unit. In the orbit product, $y$ is up to sign the coefficient of $\sqrt d$ in $\bar v_0 v$, by the alternating pairing. Hence the order of $G_1$ at label $j$ is
$$
         L_j=\sum_{x^2-dy^2=\pm j}
                     \big(6(p+2)(y^2-py)+pB\big),                  \tag{3}
$$
with the indicated representatives of $y$. Put $l_i=L_{a^{-i}}$, so $\sum l_i=0$.

We claim the exact first moment
$$
                            \sum_i i l_i=S\pmod e .                \tag{4}
$$
Indeed the left side is $-\sum_j(\log_a j)L_j$. The constant $pB$ in (3) contributes zero since $2(p+1)$ is even and the sum of all labels' logarithms is $e(e-1)/2$. At $y\ne0$,
$$
             \sum_x\log_a(x^2-dy^2)=2p\log_a y+\text{constant}
$$
by dividing $x$ by $y$. This constant contributes zero since $6\sum_{y=1}^{p-1}(y^2-py)=-p(p^2-1)$. Let $T_0=\sum_{y=1}^e\log_a y$, $T_1=\sum_{y=1}^e y\log_a y$, $T_2=\sum_{y=1}^{p-1}y^2\log_a y$. Pairing $y,p-y$ gives $\sum_{y=1}^{p-1}y\log_a y=pT_0$. Thus the first moment is $-12p(p+2)(T_2-p^2 T_0)$. Doubling the residues in $T_2$, using $2y$ or $2y-p$ as representative, gives
$$
    -3T_2=4pT_1-3p^2T_0+\frac{(p-1)p(2p-1)}6\log_a2\pmod e .
$$
Multiplying by $4p(p+2)$ kills the last term, since $(p+2)(2p-1)$ is divisible by three for $p>3$. The result is $16p^2(p+2)T_1=48T_1\bmod e$, with no division by two or three modulo $e$.

## 2. The cyclic descent

Let $\alpha,\beta$ be the degeneracies retaining the original source and the quotient by the marked line, respectively, and put
$$
             g_i(z)=\left(\frac{\alpha^*(\tau^i G_1)}
                                      {\beta^*(\tau^i G_1)}\right)(z)
                        \in MC^\times,\qquad 0\le i<e .
$$
Their product is one by §1. Let $d_0=[M\cap C:\mathbf Q]$. The generator of $\operatorname{Gal}(MC/M)$ acting on $C$ by $\tau^{d_0}$ shifts these indices by $d_0$. Choose by Hilbert 90 an element $Y\in MC^\times$ satisfying
$$
                      \frac{\tau^{d_0}Y}{Y}=\prod_{i=0}^{d_0-1}g_i(z).
$$
Here $\tau^{d_0}$ on $MC$ acts trivially on $M$. The right side has norm one, including in the trivial-extension case. Define
$$
        H(z)=\prod_{i=0}^{e-1}g_i(z)^i,\qquad
        T_0(z)=Y^e/H(z),\qquad T(z)=T_0(z)\,u(z)^S\pmod{M^{\times e}}.
                                                                    \tag{5}
$$
The notation $T_0(z)$ here denotes a class, distinct from the temporary sum in §1. Shifting the indices of $H$ by one multiplies it by $g_0^e$ since $\prod g_i=1$. Thus $T_0(z)$ lies in $M^\times$ and is independent of the choice of $Y$ modulo $e$-th powers. The classes are multiplicative in $z$. For $\gamma\in G$ extend it to $MC$ acting on $C$ by $\tau^j$, $0\le j<e$. The images of the $g_i(z)$ are $g_{i+j}(\gamma z)$. Accordingly one may choose for $\gamma z$ the Hilbert 90 solution
$$
                         \gamma Y/\prod_{i=0}^{j-1}g_i(\gamma z).
$$
The same shift formula for $H$ proves equivariance. This argument works without linear disjointness.

## 3. The finite valuations away from $p$

All the $G_j$ are units at places away from $p$ of potentially good reduction. In a good model a nonzero $p$-point stays nonzero with $[b]P=P$. For the normalization of the division function, its ratio to $[b]^*t/t^{b^2}$ near the identity is a unit up to a vertical scalar by the equality of the generic divisors. The leading coefficients agree, so the normalized ratio has value one at the identity, forcing vertical order zero. This also works when the residue characteristic divides $b$. It proves the unit assertion for $\psi_b$ and $G$. The same applies on the isogenous curve. At all such places $T_0(z)$ therefore has valuation zero modulo $e$ by (5), since $MC/M$ is unramified away from $p$. Also $u(z)$ is a unit at potentially good places away from $r$, by the differential comparison for a prime-to-residue-characteristic isogeny.

Every true pole is at $q\ge2p-1$, and $-v_q(j(E))$ is a multiple of $p$, by the original Tate restriction (a nonzero unipotent in inertia is impossible, and projective Frobenius at the pole has eigenvalue ratio $q$ so $q\equiv\pm1\bmod p$). In particular $E$ has potentially good reduction at $r$. At a true pole $w\mid q$ use integer-normalized valuations on $M$ and extend unramifiedly to $MC$. Set
$$
              d_E=-v_w(j(E))/p,\qquad d_A=-v_w(j(E/A))/p .
$$
These are integers since on a Tate curve the slope changes by a factor $r$ or $1/r$ and $p\ne r$. The discriminant comparison gives
$$
                    v_w(u(z))=p\sum_A n_A(d_A-d_E).
$$
Indeed the differential change at these Tate isogenies is a unit. By (3) the valuation of $(\tau^i G_1)$ on either elliptic source is its corresponding $d$ times $l_{j-i}$ for the local cusp index $j$ of that source. Here $j$ can vary with the source, the marking and the place. The first moment $\sum_i i l_{j-i}$ is always $-S\bmod e$, by (4) and the zero sum. Consequently
$$
             v_w(H(z))\equiv S\sum_A n_A(d_A-d_E)
                          \equiv S v_w(u(z))\pmod e ,
$$
as $p\equiv1\bmod e$. Formula (5) cancels these valuations and proves (1) away from $p$. When $j(E)$ is integral, $u(z)$ has support only at $r$ and the alternate choice $T_0(z)$ has support modulo $e$ only at $p$.

## 4. The tame valuation at $p$

At a place $w\mid p$ there is potentially good supersingular reduction. On the projective lines the inertia group factors through the automorphisms of the good special fibre modulo the central sign, so $e_w$ divides two or three. The residue degree $f_w$ is at most two. Indeed on a model over $\mathbf F_p$ a Frobenius lift acts by Frobenius followed by an automorphism. At the extra-automorphism supersingular invariants Frobenius acts on these automorphisms by inversion, and otherwise the automorphisms are central. In either case the projective square is trivial. In particular $u=u(z)$ is a unit here.

After a common good extension take a Néron differential on $E$ and its compatible differentials on $E/A$. All nonzero $p$-points lie in the formal group. The formal parameters of such a point and its transport under the $r$-isogeny have ratio one modulo the maximal ideal, since the linear term in these compatible parameters is one. As $b=p+1$ is a unit, $\psi_b$ is its leading term times a principal unit. The quotient of the target and source values of $G$ at a transported point therefore equals $u_r(A)^B$ times a principal unit.

More precisely the conjugate $G_j$ on the target uses, after correcting the transported basis by a Cartan element of norm $r^{-1}$, the transported orbit with source index $j/r$. The ratio of the two source orbit products is independent of $A$ and cancels in the augmentation. Consequently every $g_i(z)$ is a unit, with
$$
                        \overline{g_i(z)}=\bar u^{-2(p+1)B}.         \tag{6}
$$
In particular $H(z)$ is a unit as well.

Take $g$ in absolute inertia at $p$ acting on $\zeta_p$ by $a$. Then $g^{e_w}$ lies in inertia of $M_w$, so $d_0\mid e_w$. Iterating the Hilbert 90 equation and using (6) gives
$$
                  \overline{g^{e_w}Y/Y}=\bar u^{-2(p+1)B e_w}.
$$
On the other hand put $v=v_w(T_0(z))$ as an integer for the chosen representative. In absolute normalization $Y$ has valuation $v/(e e_w)$ by (5). Thus its ratio to $p^{v/(e e_w)}$ is a unit on an algebraic extension. The residue of the preceding inertia quotient is $a^{2v}$, since $g^{e_w}$ acts on the chosen $ee_w$-th root of $p$ by the $e$-th-root tame character of $g$. This follows directly by comparing a $(p-1)$-st root of $p$ with $\zeta_p-1$, whose ratio is a unit. We obtain
$$
                         a^{2v}=\bar u^{-2(p+1)B e_w}.
$$
For $f_w=2$ the $(p+1)$-st power is the residue norm. For $f_w=1$, $p+1\equiv2\bmod e$. Comparing logarithms modulo $e$ and using $B\equiv3\bmod e$ gives the first row of (1), as $u^S$ is a unit. Local reciprocity on the real $p$-cyclotomic extension identifies the original norm character with $\pm e_w\log_a N_w\bar u$ modulo $e$, so its exponent drops by at most six. Formula (2) is now the divisor of (5) reduced modulo $e$ in the class group.

## 5. How many independent classes occur

Write $b_0$ for the exponent of the image of the $p$-valuation map in (1). Thus the joint exponent of the local discriminant characters on $\Lambda$ divides $6b_0$. The valuation vector is prescribed by the original reduction, up to the choice of $a$. In particular one does not have to choose the Hilbert 90 solutions to maximize a rank.

If $G=\mathrm{PGL}_2(\mathbf F_r)$, the image of this valuation map contains a copy of
$$
                            (\mathbf Z/b_0)^{r-1}.                  \tag{7}
$$
If $(b_0,r+1)=1$ it is the full free module of rank $r$ over $\mathbf Z/b_0$. For the proof divide the valuation coordinates by $e/b_0$ to view them in $\mathbf Z/b_0$. For every prime $s\mid b_0$ the resulting map is nonzero modulo $s$. Its kernel on $\Lambda\otimes\mathbf F_s$ consists at most of constants, as follows.

For $s\ne r$ a submodule of the augmentation containing a nonconstant vector contains one whose restriction to the finite affine line is nonconstant, by changing the point at infinity. Over an algebraic closure, projection by the translation group produces a nonzero nontrivial additive frequency, extended by zero at infinity. The dilations give every such frequency, so the submodule contains all differences on the finite line, hence all differences by permutation. For $s=r$, a nonzero submodule contains a nonzero vector fixed by translations. The augmentation condition makes such a vector constant on the finite line and zero at infinity. All its conjugates span the augmentation, since subtracting two of them gives a difference. This proves the claim in every characteristic.

The subspace spanned by $e_i-e_0$, $i=1,\dots,r-1$, in affine coordinates has zero intersection with constants, so the restriction is injective modulo each $s$. It remains injective modulo every power in $b_0$ by successive division. This proves (7), and the same argument on the entire augmentation applies when $s\nmid r+1$ for each $s$. In particular the corresponding Kummer classes in $M^\times/M^{\times e}$ surject onto (7) by valuation. Their representatives are multiplicatively independent in $M^\times$ if $b_0>1$, since their integer valuation matrix after division by $e/b_0$ has full column rank modulo every prime of $b_0$. This statement also holds for $T_0$ when $j(E)$ is integral.

For completeness let $G$ be a nonsplit normalizer with rotations of order $r+1$, in the setting of [the high-order detection theorem](R2119-exponential-detection-after-deleting-all-low-rotation-orders.md). Restrict to the saturated lattice of rational characters of rotation orders $t\ge r^{1-\epsilon}$, for fixed $\epsilon>0$. When the discriminant norm exponent detected there exceeds $6|G|$, the map $T$ admits representatives after a common $|G|$-th power having rational multiplicative rank at least
$$
                   \min_{t\mid r+1,\ t\ge r^{1-\epsilon}}\varphi(t).
$$
Indeed choose a multiplicative lift $L$ on an integral lattice basis and then use the equivariant lift $z\mapsto\prod_{g\in G}g L(g^{-1}z)$. It represents $T(z)^{|G|}$, and the $p$-valuations do not all vanish by the exponent hypothesis. Passing to rational valuation vectors gives a nonzero rational image, and every irreducible constituent under the rotation group has dimension at least the stated minimum. This last rational-rank assertion does not assert a comparable rank of independent cyclic factors modulo $e$.

In particular at $r=13$ [the actual growing norm](R2119-squared-logarithmic-norm-order-at-the-single-original-level-thirteen.md) gives at least twelve independent representatives with the stated valuation quotient for all sufficiently large $p$. At the moving levels of the [simultaneous detection](R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md) and high-order detection theorems one obtains $r^{1-o(1)}$ rational rank by taking $\epsilon$ arbitrarily small. The relation (2) alone does not assert independent classes **in the class group** or exclude their simultaneous vanishing there.

## 6. Exact local Kummer classes and a ray relation

There is in fact no undetermined unit at $p$ in the class $T_0(z)$ of (5). For $w\mid p$ set
$$
                k_w=-(6/f_w)\log_a N_w\bar u\bmod e .
$$
Then
$$
                    T_0(z)=p^{k_w}\quad\text{in }M_w^\times/M_w^{\times e}.
                                                                    \tag{8}
$$
This holds even at ramified places, without taking an extra power. We give a proof also supplying the valuation calculation in §4.

Let $\varpi$ lie in the local real cyclotomic field with $\varpi^e=(-1)^{e+1}p$. Indeed $2-\zeta_p-\zeta_p^{-1}$ has $e$-th power equal to $(-1)^{e+1}p$ times a principal unit, by the product formula for $p=\prod_{i=1}^{p-1}(1-\zeta_p^i)$ and Wilson's identity. The principal unit has an $e$-th root there, giving the required uniformizer. Consequently $\overline{\tau^j\varpi/\varpi}=a^{2j}$. By (6) the common residue of the $g_i(z)$ is exactly $a^{2k_w}$, using the same norm calculation as in §4. It follows that
$$
                   \overline{H(z)}=(-1)^{(e-1)k_w}.
$$
For every element $\gamma$ of the absolute local Galois group of $M_w$ restricting to $\tau^j$ on $C$, the index $j$ is a multiple of $d_0$ and (5) gives
$$
           \overline{\gamma Y/Y}=a^{2jk_w}
                =\overline{\gamma(\varpi^{k_w})/\varpi^{k_w}} .
$$
Choose the unique principal unit $\xi$ with $\xi^e=(-1)^{(e+1)k_w}/H(z)$. Then $x=Y\xi/\varpi^{k_w}$ satisfies $x^e=T_0(z)/p^{k_w}$ and $\gamma x/x$ reduces to one for every $\gamma$. But $\gamma x/x\in\mu_e$ and $p\nmid e$, hence $x\in M_w$. This proves (8), including its sign.

For an idèle formulation put $\mathfrak p=\prod_{w\mid p}w$ and use the ordinary ray class group of $M$ modulo $\mathfrak p$. Write $[p_w]$ for the ray class of the idèle with component $p$ at $w$ and one elsewhere. At primes off $p$ use the idèle class of a uniformizer for the ideal notation, fixing the same convention throughout. Then
$$
        \sum_{w\mid p} k_w[p_w]
                   - S\sum_{w\text{ over true poles}}v_w(u)[w]=0
                         \quad\text{in }\operatorname{Cl}_{\mathfrak p}(M)/e.
                                                                    \tag{9}
$$
Indeed the principal idèle of a representative of $T_0(z)$ has these classes by (8) at $p$ and by §3 everywhere else. Its archimedean components are immaterial in the ordinary ray group. For integral $j(E)$ the second sum is empty, so one gets relations on the actual $p$-local idèles alone, stronger than the ordinary ideal relation (2).
