# A long residual orbit for the complete Hall trace on the original elliptic curve over the minus-seven ring class field

**已证明。** 对正比例的辅助素数 $q$，在 $K=\mathbf Q(\sqrt{-7})$ 的导子 $q$ 环类域的真 $p$ 次子域中，原曲线 $E_{137}$ 上带全部 $136$ 个属标及全部素于 $p$ 标的两取向迹非挠。这里 $p\mid q+1$ 且 $p>q^{0.67}$。在完整的整 Mordell–Weil 格模 $p$ 中，该点的真实共轭生成维数至少 $(p+1)/2$。结论尚允许该迹属于增广理想的平方。

## The point and the two different fields

Set $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{-7})$, $N=32\cdot137^2$, and $E=E_{137}$. Use the rational pointed morphism $\Phi:X_0(N)\to E$ and its physical marked CM points $Q_f$ from [the fixed twisting morphism](R1082-the-complete-136-term-genus-sum-is-an-integral-point-on-the-fixed-twist-at-level-32-times-137-squared.md). The differential is the same fixed nonzero rational multiple of the normalized weight-two differential of $E$ at every conductor. The level structure includes the ordered horizontal $137^2$-path and the $32$-ideal. For $q$ inert in both $I,K$, the $q+1$ downward neighbors of $Q_1$ are precisely the points $Q_q^a$ for $a\in C=\operatorname{Pic}(\mathcal O_q)$, cyclic of order $q+1$. Indeed $K$ has class number one and units $\{\pm1\}$. The fixed twisting identity before any division is
$$
 \iota\Phi(Q_q^a)=\epsilon_1\chi_{137}(q)
 \sum_{v\in\operatorname{Pic}(\mathcal O_{137})}
 \gamma(v)\phi(x_{137q}^{va}).
$$
Here $\iota$ is the fixed real twisting isomorphism and the class of $a$ lifts fixing the entire conductor-$137$ field. Thus the point studied here is on the original curve, using the $K$-circle. There is no passage from nonvanishing of a newform with Gaussian conductor $q$.

Take the primes furnished by [the fixed-progression large prime divisor argument](R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md). For all large $x$ there are $\gg x/\log x$ primes $q\le x$ inert in both fields with $p\mid q+1$, $p>x^{67/100}$. Put $h=(q+1)/p$, and let $H\subset C$ be its subgroup of order $h$. Write $L=H_q^H$ for the subfield of the ring class field, $G=C/H=\langle\sigma\rangle$, and
$$
 P=\sum_{a\in H}\Phi(Q_q^a)\in E(L),\qquad S=2(1-c)P .
$$
In particular $v_p(q+1)=1$ throughout this family. We allow the deletion of $o(x/\log x)$ primes. Write $N_G=\sum_{g\in G}g$, and use $M=\ker(N_G:E(L)/E(L)_{\rm tors}\to E(L)/E(L)_{\rm tors})$. Then $P,S$ belong to $M$, $S$ has infinite order, and
$$
 S\notin(\sigma-1)^{(p-1)/2}(M\otimes\mathbf Z_p).
 \tag{1}
$$

## A fixed algebraic coordinate and its coefficient heights

After reduction at $q$, the quotient by any of the $q+1$ lines is the Frobenius quotient of the same supersingular elliptic curve, with its transported tame flag. Write $x_*$ for the marked maximal CM lift obtained by Frobenius conjugating $Q_1$ over the unramified local base. There are only the fixed possibilities $Q_1,\bar Q_1$, as $Q_1$ is defined over $K$. The lift really has the designated tame flag. The CM curve and its Frobenius conjugate reduce to the source and its Frobenius quotient, with the same identity on every prime-to-$q$ level transported by relative Frobenius. Outside a fixed finite list, the $j$-invariant of these curves differs modulo $q$ from both elliptic branch values. The local coordinate on the coarse pointed curve is then $j-j_*$.

Treat each possible center separately. If $\tau$ represents the marked center in the upper half-plane, use the local coordinate $w$ proportional to $(z-\tau)/(z-\bar\tau)$, normalized by $dw/dj=1$ at the center. With the invariant differential fixed above define
$$
 F(w)=\int_{x_*}^{z(w)}\Phi^*\omega_E=\sum_{n\ge1}c_n w^n.
 \tag{2}
$$
There is one number field $F_0$, independent of $n,q,p$, containing all $c_n$, and $h_{\rm Weil}(c_n)\ll n\log(2n)$. Outside finitely many rational primes the Taylor expansions in both directions between $w$ and $j-j_*$, and (2), are integral through degree $n$ at every prime of characteristic greater than $n$.

Here are details for these assertions, despite the complex normalization originally used to describe $w$. A fixed prime-to-$N$ nonscalar CM self-isogeny, with eigenratio $d\ne1$, defines an algebraic local branch $j\mapsto U(j)$ fixing this marked point. One may use a primitive nonscalar element of the order, allowing a finite extra level to describe its kernel; the isogeny correspondence is étale on this characteristic-zero ordinary local coordinate in the analytic sense that its derivative is nonzero. The identity $w(U(j))=d\,w(j)$ with $w'=1$ gives $w''=-U''/(d^2-d)$ at $j_*$. The Schwarzian of $w$ as a function of $j$ equals the usual rational Schwarzian of the inverse uniformization $z(j)$, since the two differ by a Möbius map. One may use
$$
 \{z,j\}=\frac{j^2-1968j+2654208}{2j^2(j-1728)^2}.
$$
Thus the inverse $j(w)$ and its first two derivatives satisfy a rational first-order system with algebraic initial values and regular denominators at $0$. Adjoin étale local coordinates for the fixed finite level cover at $x_*$ and for the coefficient of $\Phi^*\omega_E$ relative to $dj$. Shrinking an algebraic neighborhood, all needed rational functions and their derivatives, including denominator inverses, lie in a finitely generated algebra stable under this vector field: the implicit equations for the finite étale cover allow division by its fixed Jacobian. The integration in (2) adds a variable whose derivative is this differential evaluated on the vector field. The same construction gives $w(j)$, or one can invert the integral truncated series with leading coefficient one. In polynomial generators the derivation sends each generator to a fixed polynomial. $n$ applications to a fixed generator have degree $O(n)$, coefficient $\ell^1$ norm at each archimedean embedding $\le C^n n!$, and fixed finite denominators of at most exponential size, including evaluation at the initial point. Dividing by $n!$ proves the claimed height and the degree-by-degree integrality. This argument needs no convergence of the whole series on a supersingular disk.

## Nonvanishing along an ordinary weight branch at the fixed prime 11

For either center,
$$
 c_n\ne0 \quad\text{for all sufficiently large positive } n\equiv0\pmod {10}.
 \tag{3}
$$
First at least one such coefficient is nonzero. Otherwise the sum of the ten elliptic maps $\Phi(g_\zeta z)$, where $w(g_\zeta z)=\zeta w(z)$ and $\zeta^{10}=1$, would be constant near the center, by (2) and the complex Lie logarithm of the sum. The rotations $g_\zeta$ are real Möbius automorphisms of the upper half-plane. Two arguments are rationally Hecke-related exactly when their ratio is in $\mathrm{PGL}_2^+(\mathbf Q)$, and a rational rotation fixing $\tau$ is multiplication by an element of $K^\times$ up to rational scalar. Its multiplier on $w$ is $\alpha/\bar\alpha$ or its inverse. Among the ten roots the only rationally related groups are the five opposite pairs, since the only roots of unity in $K$ are $\pm1$ and $\sqrt{-7}$ gives multiplier $-1$. Pila's modular Ax–Lindemann theorem applied to one argument from each pair gives five algebraically independent $j$-functions. Each opposite pair lies on a curve with its two actual level-$N$ maps; replacing $j$ by marked points adds only finite maps. Consequently the closure of the ten-point analytic image projects densely onto the product of the five pair curves (each pair has dimension one, and the closure has dimension five). A constant sum would make the sum from each pair constant on its own curve.

On a pair curve the second arrow is the determinant-seven correspondence given by multiplication by $\sqrt{-7}$ on the CM lattice. It preserves the fixed $\Gamma_0(N)$ structure away from seven. This element is integral and invertible at good primes other than seven, preserves the actual cyclic $N$ subgroup since that subgroup is an order-ideal flag, and is primitive of determinant seven at seven. Accordingly its two maps are the two genuine arrows of the spherical degree-seven Hecke correspondence at this level, after taking a common cover if necessary. The two pullbacks of the weight-two differential have zero Petersson cross product: push one back along the other and use $a_7(E)=0$, as seven is inert in $I$. Both squared norms are positive, so their sum is nonzero. This proves the asserted first nonzero coefficient. [Pila, modular Ax–Lindemann](https://people.maths.ox.ac.uk/pila/ModularALW.pdf).

Next fix the auxiliary prime $r=11$. It splits in $K$, so each of our centers is an ordinary, canonically lifted CM point there. It is inert in $I$, whence $a_r(E)=0$. On the ordinary Igusa cover choose a CM trivialization and the normalized Serre–Tate parameter $t$. The $r$-depletion of the fixed form is $f^{[r]}=f+rV^2 f$, with $V$ the $q$-expansion operator replacing its argument by its $r$th power. The bounded measure represented by its $t$-expansion is supported on $\mathbf Z_r^\times$: its sum over the $r$th-root translates of $t$ vanishes because $U_r f^{[r]}=0$. Its $(n-1)$st moment gives $(t\,d/dt)^{n-1}f^{[r]}$ at the canonical lift, i.e. the Katz derivative there (a choice of scaled CM coordinate introduces only a fixed unit to the $(n-1)$st power). On $n=10s$ the moment is analytic on the closed disk $s\in\mathbf Z_{11}$: integrate $u^{-1}\exp(s\log(u^{10}))$ against the bounded measure. The exponential coefficients tend to zero uniformly since $u^{10}\in1+11\mathbf Z_{11}$. This requires ordinarity only of the CM source.

At this CM point, $V^2$ is pullback from the quotient by the canonical $r^2$ subgroup. The quotient has the same marked center, since the corresponding ideal is principal and the horizontal level subgroup is an order ideal. Its Igusa trivialization differs by a unit of $\mathbf Z_r^\times$ (or after unramified base change by a unit). This uses the normalized ordinary $V$-operator on trivialized differentials; the differential pulled back by a degree-$r$ canonical quotient is normalized by $r$ before reading the new frame. The relation $dV=rVd$ shows that on the $(n-1)$st derivative the factor introduced by depletion at this center is $1+r^{2n-1}$ times a unit in the second summand, i.e. $1+r^{2n-1}u_n$ with $u_n$ a unit. Thus depletion has exactly the same vanishing as the undepleted derivative. At CM the unit-root splitting and the complex antiholomorphic splitting are the same algebraic CM splitting, up to the two nonzero period frames. Finally $n c_n$ is a nonzero frame and factorial factor times the $(n-1)$st Maass–Shimura derivative at $\tau$ of the weight-two form: differentiating $f(z(w))z'(w)$ uses $z(w)=(\tau-\bar\tau w/c)/(1-w/c)$ and gives the usual iterated weight-raising formula, where $c$ is the fixed Cayley scale. Thus the analytic function of $s$ just constructed has a nonzero integer value by the preceding paragraph. A nonzero restricted power series on a closed disk has only finitely many zeros there. This proves (3). For the measure, CM comparison and the support calculation see Castella–Hsieh, §§3.1, 3.4, proof of Proposition 3.8 and the proof using $U_r\widehat f^{\,b}=0$ in §4. [Heegner cycles and $p$-adic $L$-functions](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf).

For every positive integer $h$ and for each center, choose a multiple $n_h$ of $h$ with $c_{n_h}\ne0$ and $n_h\le C h$ for an absolute constant. Indeed $10h$ works except for finitely many $h$, and for these some sufficiently large multiple of $10h$ works by (3). For $h\le 2x^{33/100}$ the sum of the logarithms of the absolute norms of the numerator ideals of all these nonzero coefficients is $O(x^{66/100}\log x)$, by the height bound and the fixed field degree. Remove the primes underneath these ideals for both centers, together with the fixed exceptional primes. This costs $o(x/\log x)$ even if one counts each distinct prime only with weight $\log 2$. For the remaining primes the selected coefficient is a unit and $n_h<q-1$, as $q\ge p-1>x^{0.67}-1$.

## The full local angular sum at the varying inert prime

Work over the completion of the maximal unramified base at $q$. A conductor-$q$ child is the first quasi-canonical lifting in the complete deformation space of the marked special point. Its tame ramification index is $q+1$. The parameter $t_0=j(Q_q)-j(x_*)$ is a uniformizer $\lambda$ there. One can use Conrad's first quasi-canonical intersection computation: away from the elliptic branch points the deformation and coarse parameters agree; any two unramified lifts of the same special point differ by a multiple of $q$, of order $q+1$ in the ramified extension, which leaves this first-order assertion intact. [Conrad, *Gross–Zagier revisited*, Lemma 6.3 and Theorem 6.4 (pp. 95–97)](https://library.slmath.org/books/Book49/files/05conrad.pdf).

We specify the action in this parameter. For $g$ in $\mathbf F_{q^2}^\times/\mathbf F_q^\times=C$, choose a prime-to-$q$ integral $\beta\in\mathcal O_K$ representing it, congruent to one modulo $N\mathcal O_K$. Such choices follow by the Chinese remainder theorem; $\beta$ has norm prime to $qN$. On the maximal CM source, multiplication by $\beta$ sends the chosen $q$-line $D$ to $\beta D$. Its prime-to-$q$ kernel maps isomorphically under the quotient by $D$, giving the prime-to-$q$ isogeny between the two actual children. At the common reduction the identity
$$
 \operatorname{Fr}\circ\beta=\beta^{(\operatorname{Fr})}\circ\operatorname{Fr}
$$
identifies the induced special-fiber isogeny on the child with the Frobenius conjugate of the CM endomorphism on the source. On $x_*$ this is again a fixed CM endomorphism, with the embeddings interchanged if conjugate frames are used. Its prime-to-$q$ kernel has a unique étale lift to every deformation with identified closed fiber; the kernel on the physical child is exactly the preceding image of the source kernel. Isogeny, quotient and tame level therefore give the same completed local branch that fixes the marked center and comes on the complex fiber from this CM endomorphism. This fixes the phase for all the actual Artin translates at once. A choice of arithmetic rather than geometric Artin conventions can invert the whole parameter character. The normalized Cayley coordinate conjugates that local branch in characteristic zero to multiplication by $(\beta/\bar\beta)^{\pm1}$, by the ordinary action of its rational Möbius matrix at its fixed point. Modulo $q$, the multiplier is the faithful character
$$
 \vartheta:\mathbf F_{q^2}^\times/\mathbf F_q^\times\longrightarrow\mu_{q+1},\qquad
 \beta\longmapsto (\beta/\bar\beta)^{\pm1}.
$$
It is independent of the representative. All these branch comparisons can be made on strictly henselian deformations with marked closed fiber. Kernel étaleness, not a bound on the size of the endomorphism $\beta$, ensures integrality of the local isogeny. Any fine marking used to identify an elliptic curve locally can be discarded after forming the original $\Gamma_0(N)$ pair.

Use $w$ truncated through $n_h$, evaluated at $t_0$. It is a uniformizer because its first coefficient is one. In the quotient by $\lambda^{n_h+1}$, the integer $q$ vanishes. The truncation of the formal logarithm of $E$ is additive there, since denominators up to degree $n_h<q$ are units. For the sum of the actual $h$ points near their common center this gives
$$
 \log_{\le n_h}\big(P-[h]\Phi(x_*)\big)
  =h\sum_{\substack{1\le n\le n_h\\h\mid n}}\bar c_n w^n
       \pmod{\lambda^{n_h+1}}.
 \tag{4}
$$
The relevant sum is the ordinary sum of all $h$ powers of $\vartheta(H)$ in characteristic $q$. Changes of branch induced by changing the first Artin origin simply multiply $w^n$ in (4) by the corresponding unit. Take the least index with nonzero coefficient on the right, say $n_0$. It exists by the choice of $n_h$, and $1\le n_0<q+1$. On applying a lift of the generator $\sigma$ from a generator of $C$, the leading term is multiplied by $\vartheta(\sigma)^{n_0}\ne1$. Hence $(\sigma-1)P$ is a nonidentity point in the target formal group. This proof uses a finite quotient of the local ring. In particular it never evaluates the infinite formal Cayley series on its possible boundary of convergence.

There is no nonzero formal torsion in this extension. The curve $E$ has good supersingular reduction at the inert Gaussian prime $q$. Its $q$-series in a parameter over the unramified field has linear coefficient $q$, all intervening coefficients of degrees below $q^2$ divisible by $q$, and a unit in degree $q^2$. A nonzero formal point of order $q$ has $q$-adic valuation $1/(q^2-1)$ by the Newton polygon. The extension here has ramification index at most $q+1$, and prime-to-$q$ torsion cannot reduce to identity. Thus $P$ has infinite order.

## The physical sign and the integral lattice

The full $q$-neighbor sum is $a_q(E)\Phi(Q_1)=0$, by the pointed Hecke equation and $q$ inert in $I$. In particular $N_GP=0$ in the actual point group. Complex conjugation reverses the ideal flags. Composing with the full Fricke involution reverses them back; on the full class group its remaining action on the single initial point is a fixed Artin translation (depending on the origin). To see this, the reversed oriented $N$-isogeny is the dual of the conjugate ideal isogeny, and the composite recovers the same ordered ideal kernel on a lattice of conductor $q$. The two starting lattices then differ by a proper ideal class of that order. The Fricke eigenvalue of $f_{137}$ is $-1$: the weight-two global root number is $+1$, equivalently $137\equiv1\bmod8$ in the congruent-number family. The constant in $\Phi\circ w_N=-\Phi+\mathrm{constant}$ is a cuspidal torsion point by Manin–Drinfeld. As $H$ is stable under inversion, it follows that modulo torsion
$$
 S=2(1+\sigma^b)P
$$
for some actual integer $b$. This formula keeps both orientations. The factor is a unit of $\mathbf Z_p[G]$ since its augmentation is $4$ and $p$ is odd; in particular $S$ also has infinite order.

The standard isogeny height bound gives $h(j(Q_q))=O(\log q)$: the underlying elliptic curve is related to the fixed CM curve by an isogeny of degree $q$, and the stable Faltings height changes by at most $\frac12\log q$; the usual comparison with $h(j)$ adds only $O(1+\log(2+h(j)))$. Pullback along fixed finite $j:X_0(N)\to X(1)$ and the fixed morphism $\Phi$ then gives $\widehat h(\Phi(Q_q))=O(\log q)$. The triangle inequality for $\sqrt{\widehat h}$ and Galois invariance yield
$$
 \widehat h(S)\ll h^2\log q=o(p).
$$
On $M$, $\sigma$ acts through $\mathbf Z[\zeta_p]$. For the actual integral quadratic Gauss operator
$$
 A=\sum_{a=1}^{p-1}(a/p)\sigma^a
$$
one has $A^\# A=p$ on $M$, where $\#$ inverts $\sigma$. In $\mathbf Z[\zeta_p]$ the ideal $(A)$ is $(1-\zeta_p)^{(p-1)/2}$, by the quadratic Gauss sum identity. If (1) failed, then $S\in AM$ already integrally, because $M/AM$ is killed by $p$. Writing $S=A T$ modulo torsion would give $\widehat h(S)=p\widehat h(T)$ by Galois invariance of the Néron–Tate pairing. But non-torsion $T$ belongs to $E(K^{\rm ab})$, where the height is bounded below by a positive constant depending only on $E,K$. This contradicts the preceding estimate for large $q$. [Baker–Silverman, Theorem 0.1](https://arxiv.org/pdf/math/0312393).

Finally $M\otimes\mathbf Z_p$ is torsion free and hence free over the DVR $\mathbf Z_p[\zeta_p]$. Its element $S$ has valuation at most $(p-3)/2$. Modulo $p$, its cyclic submodule therefore has length at least $(p+1)/2$ over $\mathbf F_p$. The inclusion of $M$ into $E(L)/E(L)_{\rm tors}$ is saturated (its quotient is the image of an integral norm in a torsion-free group), so the same lower bound holds in the full Mordell–Weil lattice. It does not give the top augmentation layer required for the usual-Shafarevich–Tate criterion.