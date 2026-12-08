# R1320 — 水平三同源分支与权十四全局向量

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-horizontal-degree-three-branch-and-the-nonzero-global-weight-fourteen-output.md)。以下保留全部证明正文。

# The horizontal degree-three branch and the nonzero global weight-fourteen output

Use the original Heegner numerator, the canonical ordinary branch $\varphi$, and the negative-power polynomial $Q_p$ of R1317. The following two assertions concern respectively a rational weighting and the modular differential after multiplication by that weighting. The first shows exactly where the degree-three comparison fails globally. The second proves the weight-fourteen vector nonzero at every sufficiently large inert prime, while identifying a local symmetry that prevents this fact alone from evaluating the required second jet.

## The horizontal and descending branches of degree three

On $X_0(3)$ use $t=(\eta_{\rm Ded}(z_0)/\eta_{\rm Ded}(3z_0))^{12}$, $z=(t+27)/(t-27)$. The classical degree-three parametrization gives
$$
 w_3z=-z,\qquad J(z)=j=\frac{432z(5z-4)^3}{(z-1)(z+1)^3},\qquad j'=J(-z).
 \tag{1}
$$
Indeed $w_3t=729/t$ and $j=(t+27)(t+243)^3/t^3$. These formulas also follow from Maier, *On Rationally Parametrized Modular Equations*, Tables 2 and 4, with the two reciprocal Hauptmodul conventions interchanged as needed ([paper](https://arxiv.org/pdf/math/0611041)). At $z=0$ the two $j$ values are zero, and $J'(0)=27648$. This is the cyclic kernel of the CM element $\delta=\sqrt{-3}$: its quotient has the same maximal CM order, and $\delta$ generates the unique norm-three ideal of that order. Both coarse maps are unramified here. At $z=4/5$ and $-4/5$ precisely one of $J(z),J(-z)$ has a triple zero and the other equals $-12288000$, the $j$ of the index-three CM order. These properties persist for all sufficiently large primes. The coarse point at zero has stabilizer of order three modulo the center. On a full fine level above it $z$ has a zero of order three. At the descending point the common stabilizer instead has trivial quotient by the center.

In particular $Q_p(J(z))-Q_p(J(-z))$ has a pole of exact order $6N$ at both descending points, where $N=(p+1)/3$. At the original horizontal point we have the stronger local identity
$$
 \operatorname{pp}_{z=0}\{Q_p(J(z))-Q_p(J(-z))\}=0\quad\bmod p . \tag{2}
$$
The difference of the two rational functions is odd, so that its regular value there is also zero. Pullback to the fine disk preserves this regularity.

Here is a verification that includes both digits defining $Q_p$. In its Frobenius formula choose $K=U/U_0$ itself over $\mathbf Z_p$, and put $r(Y)=Y/K(Y)^3$. On the ordinary $X_0(3)$ lift the canonical quotient together with the transported cyclic order-three subgroup. Write $\zeta$ for its $z$ value; it reduces to $z^p$. The diagram of commuting prime-to-each-other subgroup quotients gives
$$
 J(\zeta)=\varphi(J(z)),\qquad J(-\zeta)=\varphi(J(-z)).
 \tag{3}
$$
One may construct this in the ordinary function ring and pass to its $p$-completed punctured Laurent expansion. To precision $p^3$ there is a direct local check: $J$ has an integral composition inverse at zero because $J'(0)$ is a unit, and the $i$th digits of $\varphi(J(z))$ begin at degree $p-iN$ for $0\le i\le2$. Substituting into that inverse gives the same bounds for $\zeta$. In particular all these digits are regular and vanish to positive order. The second equality in (3) is functoriality for the fixed order-three isogeny, or uniqueness of the canonical ordinary branch on its target. The branch selected on $X_0(3)$ is the lift reducing to $z^p$, so this argument does not identify two unrelated branches at their supersingular centers.

Put $h(z)=J(-z)/J(z)$. This is an integral unit at zero with $h(0)=-1$. The difference of the two $\log G$ in R1317 is the logarithm of $h(\zeta)/h(z)^p$. This ratio reduces identically to $1$ and is regular through digit two by (3). Its logarithm therefore has no negative terms through $p^2$. For the other Frobenius quotient put $h_r(z)=r(J(-z))/r(J(z))$. The equality
$$
 \Xi(J(-z))=-\Xi(J(z)) \tag{4}
$$
holds for the characteristic-zero projective-period frame used in R1296 and R1313: the horizontal degree-three self-isogeny acts in the two fixed CM eigenlines by $\delta$ and $\bar\delta$, with ratio $-1$, and $\Xi=\tau^3$. Choosing the conjugate or dual ratio gives the same sign. The three possible fine lifts differ by a cube root on $\tau$, which disappears on $\Xi$. The relation $K\equiv[(\Xi/(\xi Y))^{-1/3}]_{<N}\bmod p$ now gives $h_r(0)=-1$ and $h_r\equiv-1\bmod(p,z^N)$. Indeed the first $N$ coefficients of $r(Y)/Y$ are those of $\Xi(Y)/(\xi Y)$ modulo $p$; dividing two unit series after composition with the simple roots (1) needs no higher coefficients.

It follows that $h_r(\zeta)/h_r(z)^p$ reduces to $1$ everywhere in the reduced Laurent ring, using our rational choice of $K$. Its first nonconstant $p$-digit starts at least at $z^N$. In its numerator the terms involving the first digit of $\zeta$ start at $z^{p-N}$ or later, while integral powers of its reduction have degrees at least $p$. In the denominator the coefficients of $h_r+1$ below degree $N$ are $p$-multiples, so after taking the $p$th power all these terms are zero modulo $p^2$ and degree $<N$. The constant ratio is $1$. The second digit is regular by (3). The two corresponding $G_r$ in R1317 thus differ by multiplication by a ratio $1+pz^N O[[z]]+p^2 O[[z]]\bmod p^3$. In forming its difference with $G_r$, the latter has first-digit pole of order at most $N$; the resulting principal part vanishes modulo $p^3$. The constants $c$ normalizing the two terms are equal because each was defined in the original $Y$ coordinate, before either substitution. R1317 now proves (2).

## The local toric sign

The underlying source $j$-function is invariant under the old units of $\mathcal O_{K,3}^\times$ acting on the marking. Modulo rational scalars the full local torus has just one further coset, represented by $\delta$. Hence multiplying a vector of toric character $\chi=\eta^{\pm1}$ by $Q_p(j)$ allows at most $\chi$ and $\chi\nu$ under the full torus, where $\nu$ is the unramified quadratic character of $K_3^\times$ trivial on $\mathbf Q_3^\times$. The even and odd parts are obtained using the two translates $Q_p(j)$ and $Q_p(j')$ on the common fine correspondence. The second rational function need not be invariant for every degree-three kernel simultaneously; (1) uses the actual subgroup chosen in the marked torus.

For the fixed rank-one representation $\pi_A$ the split toric Hom for $\chi$ vanishes as in R1307. The local sign for $\chi\nu$ is the opposite. Indeed its two base-change characters before unramified twisting are the $B$ and $E$ CM characters up to complex conjugation and unramified norm normalization, by R1290 (2). Their conductor exponents over $K_3$ are $1$ and $4$. To see the first, $B=E_{-8}$ is the quadratic twist of $E_1:y^2=x^3+1$ by $-2$, a square in $\mathbf Q_3$. The latter curve has conductor $36$ (Cremona 36a1), and the induction conductor formula for the ramified quadratic extension subtracts its discriminant exponent $1$ from $v_3(36)=2$. For the second, the ring of integers of $\mathbf Q(\sqrt[3]3)$ is $\mathbf Z[\sqrt[3]3]$: only $3$ could divide the index, and $X^3-3$ is Eisenstein at $3$, with its root a uniformizer generating the integer ring of its totally ramified local extension. Its discriminant is $-243$. The permutation representation of its three embeddings is $1\oplus\operatorname{Ind}_{K}^{\mathbf Q}\eta$; Artin's conductor-discriminant and induction formulas give $a_{K_3}(\eta)=5-1=4$. Since $\varphi_E=\varphi_B\eta$, the unequal conductors give $a_{K_3}(\varphi_E)=4$. The unramified twist law for a local epsilon factor multiplies the two-dimensional sign by $(-1)^{1+4+2n(\psi)}=-1$. The central-character and the $\eta_{K_3/\mathbf Q_3}(-1)$ conventions of the toric criterion remain unchanged. Thus the opposite sign is locally permitted on the split side. This gives no assertion of a nonzero global $\pi_A$ projection of a given vector. Moreover (2) makes the odd weighting regular on the very branch which reads the original residue.

## The global vector is nonzero at every sufficiently large inert prime

At a full fine point over $j=0$, choose a tame Hodge frame and a compatible local root of $\Delta$ so that $s=E_4/\Delta^{1/3}$ satisfies $s^3=j$. Kodaira--Spencer and Ramanujan's identities, with $\Theta=q\,d/dq$, give
$$
 \frac{\omega_B}{ds}=-\frac{3(f_B/\Delta^{1/6})}{\sqrt{s^3-1728}},\qquad
 \frac{d(f_B/\Delta^{1/6})}{ds}
    =-\frac{3\Delta^{1/6}}{E_6}\left(\Theta f_B-\frac16 E_2 f_B\right).
 \tag{5}
$$
Indeed $\Theta s=-E_6/(3\Delta^{1/3})$ and $E_6^2=(s^3-1728)\Delta$. A constant at a cusp from scale conventions multiplies the forms throughout by the same nonzero scalar. Thus $[s]\omega_B/ds\ne0$ exactly when the fixed weight-four Serre derivative of $f_B$ is nonzero at this point.

This weight-four derivative is a nonzero cusp form on the whole fine cover. To prove nonzero, suppose it vanished. On every connected complex component the differential equation $\Theta f_B=(E_2/6)f_B$ would give $f_B=c\,\eta_{\rm Ded}^4$, with $c$ constant on that component, since $\Theta\Delta=E_2\Delta$. The character of $\eta_{\rm Ded}^4$ on $\mathrm{SL}_2(\mathbf Z)$ is trivial on $\Gamma(6)$. In detail its values on $S,T$ are $-1,e^{\pi i/3}$, and these are the values of a product of the sign character of $\mathrm{SL}_2(\mathbf F_2)$ and a suitable cubic character of $\mathrm{PSL}_2(\mathbf F_3)$ (the latter abelianization is cyclic of order three). These two generators determine the character. This rules out the supposed collection of functions for our actual vector, even allowing different constants on determinant components. Namely $a_{K_3}(\eta)=4$ supplies $u\in1+\delta^3\mathcal O_{K,3}$ on which $\eta$ is nontrivial. Set $\theta=u/\bar u$. Its norm is one, it acts by the nontrivial value $\eta(u)^2$, and multiplication by $\theta$ is the identity modulo $3$ on the maximal CM starting lattice. Take the identity at the other old primes. On the chosen full fine level this is a determinant-one deck transformation, induced on each component by an integral modular matrix congruent to $1$ modulo $6$ (use surjectivity of $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/M)$ for a common fine level $6\mid M$; on other determinant components conjugation by integral changes of basis preserves congruence to one). It fixes the hypothetical form on every component and acts on the actual projected form by the nontrivial original cubic character. The projected numerator differential is nonzero in characteristic zero by R1290 and R1296. This proves the claim.

If this Serre derivative vanished at every fine $j=0$ mark, division by $E_4$ would give a holomorphic weight-zero cusp form, zero on every complete component. The contradiction selects a fixed marked CM point $P_1$ with $[s]\omega_B/ds\ne0$. After removing finitely many primes this number is nonzero in the residue field (choices of roots in (5) only enlarge the fixed coefficient field). At this point the coefficient of $s^{-2p-1}ds$ in $Q_p(j)\omega_B$ is exactly
$$
 -\tfrac32 U_0^2\,[s]\omega_B/ds .
$$
Indeed the highest pole of $Q_p(s^3)$ has order $2p+2$ and the next has order at most $2p-1$. Cartier therefore has an exact triple pole at $P_1$ for every sufficiently large inert $p$. Equivalently $g_p$ of R1317 has a nonzero value there.

The distinguished original torus-aligned point $P_*$ has an additional symmetry. The old adelic units given by a global CM cube root of unity lie in its modular stabilizer at this point; the corresponding old ray character is trivial there, since it is the finite part of the finite-order global Hecke character at a principal unit (the away-from-$2,3$ units and the infinity component are trivial). The fixed twist scalar in $\omega_B$ does not change this right action. The stabilizer acts on $s$ by a nontrivial cube root. Hence invariance of $\omega_B$ forces its coefficients in $s^m ds$ to vanish unless $m+1$ is divisible by three. At $P_*$ the $s^1ds$ term vanishes. In fact the weight in R1317 is invariant too, so its Cartier output has at most a simple pole there. A nonzero residue at this particular point would establish the desired individual prime criterion. The nonzero triple pole at $P_1$ establishes a different coordinate of the same genuine global vector.
