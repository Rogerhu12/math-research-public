# A Gaussian quartic Mordell–Weil orbit over a single original two-line and simultaneous fixed modular elliptic targets

Suppose that $E/\mathbf Q$ is non-CM and $p>37$ is an actual exceptional prime. Write $D=\mathbf Q(\mathbf P E[p])$, let $K$ be its rotation field, and $C=\operatorname{Gal}(D/K)$. By [R1](R1-exact-remaining-image.md) the group $\operatorname{Gal}(D/\mathbf Q)$ is dihedral with rotation group of order $n=p+1$ acting regularly on the lines. We use the simultaneous coefficient-prime calculation in [the faithful rotation theorem, §§1–3](R2119-a-faithful-rotation-character-at-the-coefficient-prime-of-every-original-curve.md).

Choose a two-line $H\subset E[2]$, put $L=\mathbf Q(H)$, and give $E/L$ a model with its marked point at $(0,0)$:

$$
 E:y^2=x^3+A x^2+B x,\qquad d_H=B(A^2-4B)\ne0 .

$$
Let $\epsilon\in\{1,-1\}$ be congruent to $p\bmod4$. For every original $p$-line $U$, let $E_U=E/U$, transport $H$ to $H_U$, and use the differential on $E_U$ whose pullback is the chosen source differential. Write $A_U,B_U$ in the same marked model. The following points all belong to one elliptic curve over $L$:

$$
 G_H:\ y^2=x^3+4d_H^\epsilon x,\qquad
 Z_U=(4B_U/a_U^2,\ 4 A_U B_U/a_U^3)\in G_H(L\mathbf Q(U)),\qquad
 a_U^4=\frac{B_U(A_U^2-4B_U)}{d_H^\epsilon}.
 \tag{1}

$$
There is a single normalization in (1) for which $gZ_U=Z_{gU}$ for every $g\in G_L$. In particular (1) requires no adjoining of fourth roots to $L\mathbf Q(U)$. The model attached to $H$ is insensitive up to $L$-isomorphism to a common quadratic twist of the marked source: the two coefficients have weights two and four, so a quadratic twist by $v$ multiplies $d_H$ by $v^4$.

Put $C_L=\operatorname{Gal}(DL/KL)\subset C$, $d=|C_L|$. The $\mathbf Q[C_L]$-span of $Z_U$ in $G_H(DL)\otimes\mathbf Q$ contains the full rational primitive representation of order $d$. In particular its dimension is at least $\varphi(d)$. Here $d=p+1$ except that it is $(p+1)/3$ if $\mathbf Q(E[2])/\mathbf Q$ is $S_3$ and $\mathbf Q(E[2])\subset D$. In that case its quadratic subfield is $K$. There is no loss for $p\equiv1\bmod3$. One can choose $H,U$ fixed by the same complex conjugation, giving

$$
 \operatorname{rank}G_H(L\mathbf Q(U))\ \ge\ \varphi(d)/2 .
 \tag{2}

$$
The base of the cyclic extension $DL/KL$ has degree at most six over $\mathbf Q$. Thus (1) and the earlier invariant-zero Mordell orbit apply simultaneously for every original prime, with distinct CM fields $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-3})$. At least one differs from the actual $K$.

## The fourth root on the rational Hecke correspondence

For a marked $2$-isogeny the normalized quotient of this model has coefficients $-2A,A^2-4B$. Its differential pulls back to the source differential. The discriminants of the two models are $16B^2(A^2-4B)$ and $256 B(A^2-4B)^2$, respectively. Their product is $2^{12}d_H^3$. On the Tate curve at the usual cusp $H=\mu_2$ the quotient map is $z\mapsto z^2$, hence the normalized target differential is $1/2$ times the standard Tate differential and its discriminant is $2^{12}\Delta(q^2)$. It follows from the rational Tate expansions and their leading coefficients that the weight-eight form $d_H$ equals

$$
 f(z)^4,\qquad f(z)=\eta(z)^2\eta(2z)^2.

$$
Indeed the cubes of both sides equal $\Delta(q)\Delta(q^2)$, and the rational leading coefficient of $d_H$ is 1.

Write $\kappa$ for the weight-two character of $f$ on $\Gamma_0(2)$. The equality of fourth powers gives a character into $\mu_4$. On $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ it is $i$, by the expansion at infinity. On $V=\left(\begin{smallmatrix}1&0\\-2&1\end{smallmatrix}\right)=W_2TW_2^{-1}$ it is also $i$, since the eta inversion formula makes $f|_2W_2$ a constant multiple of $f$. These generators together with $-I$ generate $\Gamma_0(2)$ (equivalently its signature has two cusps and one elliptic point of order two). The character is trivial on $\Gamma(8)$. In fact $f(4z)=\eta(4z)^2\eta(8z)^2$ has trivial character on $\Gamma_0(32)$: the two eta-product congruence sums are both 24 and $4^2 8^2$ is square, by the classical eta-product transformation criterion. Conjugating $\Gamma(8)$ by $\operatorname{diag}(1,4)$ gives upper-right entries divisible by 2 and lower-left entries divisible by 32, as required. This uses the inclusion in the character kernel. The conjugated level-32 subgroup itself has index 16 in $\Gamma_0(2)$, whereas the character kernel has index four.

On $\Gamma_0(2p)$ consider the following modular form, allowing poles at cusps:

$$
 g_p(z)=p^2\frac{f(pz)}{f(z)^\epsilon}.

$$
For $\gamma\in\Gamma_0(2p)$, let $\delta=\operatorname{diag}(p,1)\gamma\operatorname{diag}(p,1)^{-1}\in\Gamma_0(2)$. Modulo 8 this conjugation sends $T,V$ to $T^p,V^{p^{-1}}$, with the inverse taken modulo 8. Both exponents are $p\bmod4$, so $\kappa(\delta)=\kappa(\gamma)^p$. Thus $g_p$ has trivial character and weight $2(1-\epsilon)$. Its expansion at infinity is rational in integral powers of $q$, starting with $p^2 q^{(p-\epsilon)/4}$. The rational cusp and the $q$-expansion principle give a form on the rational modular curve. It is nonzero and regular away from the cusps. On the Tate representative $H=\mu_2,U=\mu_p$, the normalized differential on the quotient by $U$ is the standard one divided by $p$. The weight-eight target invariant is therefore $p^8 f(pz)^4$. Comparing fourth powers on this cusp gives the identity of rational modular forms

$$
 g_p(E,H,U)^4=d_{H_U}/d_H^\epsilon .

$$
The weights agree for the source and normalized quotient differentials. This provides $a_U=g_p(E,H,U)$ over its stated field and proves exact Galois transport. Substitution into the equation of $G_H$ gives (1), using $(4AB)^2=(4B)^3+4d_H(4B)$.

## Nonzero first variation on the Gaussian curve

After choosing a full source eight-mark and transporting it to every quotient, take the same target pairing component for all $U$. On that component $s=f$ is a weight-two section with $s^4=d_H$. In the universal cyclic-$p$ correspondence the fourth-root normalization $a_U s_{\rm source}^{\epsilon}/s_{\rm target}$ has fourth power one with the normalized differentials. It is constant on each fixed full-eight source pairing component: $\Gamma(8)$ surjects onto $\mathrm{SL}_2(\mathbf F_p)$ by CRT, so the choice of the $p$-line gives a geometrically connected cover. In particular a single scalar extension and deck change sends all the points in (1) to the points with target coordinates

$$
 (4B/s^2,\ 4AB/s^3)\quad\text{on }G^0:y^2=x^3+4x.
 \tag{3}

$$
At $p$, $s$ is a unit on a good elliptic disk with an integral local differential, since $s^4=B(A^2-4B)$ and the elliptic discriminant is a unit. The weight-two section and its inverse extend on this disk by normality and their integral fourth-power equations. The map to (3) is étale at every noncuspidal full-level point in characteristic $p$, including points with $j=0,1728$. Indeed one can normalize the differential so $s=1$ after an étale square root of a unit. The normalized marked model has $B(A^2-4B)=1$ and is recovered from $x,y$ in (3) by $B=x/4,\ A=y/x$, with $x\ne0$. Conversely giving the additional full eight-mark on this family is étale. Equivalently the choices of differential satisfying $d_H=1$ form an étale $\mu_8$-torsor on the marked elliptic stack; the residual sign in the differential does not affect these short coefficients. This proves the assertion on tangents.

Take a common local good model at the original $p$, make a prime-to-$p$ full marking, and fix an original line $U_0$. The faithful rotation theorem proves that all quotient isogenies reduce to the same marked Frobenius. Its equation (3) and simple-Hasse-zero argument show that in a common parameter centered at an unramified lift of the common reduced target the first coefficient for $c U_0$ is a nonzero fixed scalar times $\bar\vartheta(c)$, of valuation $1/(p+1)$. Here $\bar\vartheta:C\to\mathbf F_{p^2}^{\times}$ is faithful. The same calculation holds on the full-eight target disk: (i) the reduced maps and their duals agree with the transported prime-to-$p$ mark, (ii) their normalized differentials and the coefficient of $T^p$ of multiplication by $p$ are exactly the same calculation on the universal elliptic disk, and (iii) the full-six and full-eight disks can also be compared through common full level 24, étale over both. By the étaleness just proved this gives the same nonzero leading character on (3). The common fourth-root change of the target is harmless.

If $\sigma$ generates $C_L$, apply

$$
 A_d(\sigma)=\prod_{\ell\mid d,\ \ell\ {\rm prime}}(1-\sigma^{d/\ell})

$$
to the genuine point $Z_{U_0}$. The augmentation is zero. After the isomorphism (3) the resulting sum is in the formal group of $G^0$. Its leading residue is multiplied by $\prod_{\ell\mid d}(1-\bar\vartheta(\sigma)^{d/\ell})\ne0$. Signs from using the inverse character do not change this conclusion. Its formal parameter has valuation exactly $1/(p+1)$, normalized by $v(p)=1$.

This excludes torsion. On an elliptic curve of good reduction over $\mathbf Z_p$, torsion in the formal group is $p$-primary. For formal height $h=1$ or 2 the nonzero points killed by $p$ have valuation $1/(p^h-1)$: the reduced multiplication series begins in degree $p^h$ with unit coefficient and all preceding coefficients except the linear $p$ are divisible by $p$. Below this valuation multiplication by $p$ multiplies the valuation by $p^h$, giving $1/(p^{h(k-1)}(p^h-1))$ for exact order $p^k$ by induction. None is $1/(p+1)$ for $p>37$. This argument is applied over the unramified model of (3), after an isomorphism, so no good-reduction assumption on the original quartic coefficient is required.

The operator $A_d$ vanishes on every nonprimitive character of $C_L$. Hence the rational cyclic span contains the irreducible rational representation $\mathbf Q(\zeta_d)$. Since $[L:\mathbf Q]\le3$ and $p>37$, $d>2$. In fact the mod-two action has no invariant line for an actual $p>37$, by Lemos's rational-isogeny theorem, so $[L:\mathbf Q]=3$. The cyclic rotation degree loses a factor three exactly when $KL\subset D$. A cyclic cubic $L/\mathbf Q$ cannot lie in a dihedral field whose abelianization has exponent two. Otherwise $L$ is nonnormal with normal closure $\mathbf Q(E[2])$ of group $S_3$. If $L\subset D$ then so is that closure. Conversely inclusion of the closure puts $KL\subset D$. The rotations must map surjectively onto the order-three rotations of $S_3$, so its quadratic field is $K$. This proves the exact alternatives.

One can choose $H$ fixed by complex conjugation, and take a $p$-line $U_0$ also fixed by it. On $DL/L$ conjugation acts by inversion on $C_L$ and fixes $Z_{U_0}$. Its invariants in the primitive summand have dimension $\varphi(d)/2$, by the invertible operator $\sigma-\sigma^{-1}$ exchanging the two signs. The subgroup fixing $L\mathbf Q(U_0)$ in $DL/L$ is the reflection subgroup: restriction to $D$ is injective and the stabilizer of a line in the original dihedral group has order two. This gives (2).

## Two fixed rational elliptic curves from the same $p$-isogenies

Take $m=11$ or $32$ and a cyclic order-$m$ subgroup $H_m$ of the original $E$, with $L_m=\mathbf Q(H_m)$. The rational elliptic curve $A_m=X_0(m)$, with origin the rational cusp, is independent of the source $E$. In particular $A_{11}$ is non-CM (it has multiplicative reduction at 11) and $A_{32}$ has Gaussian CM. The transported pairs $Z_{U,m}=(E_U,(H_m)_U)$ are actual points of $A_m(L_m\mathbf Q(U))$. Let $d_m=[DL_m:KL_m]$, so $d_m\ge(p+1)/\psi(m)$, with $\psi(11)=12,\psi(32)=48$. For every $d_m>1$ their cyclic span in $A_m(DL_m)\otimes\mathbf Q$ contains the primitive order-$d_m$ rational orbit.

Indeed both congruence groups have no nontrivial elliptic stabilizers modulo $\{\pm1\}$ and both compactifications have genus one, by the modular genus formula. At 11 the two elliptic congruences are obstructed by $11\equiv 3\bmod4$ and $11\equiv2\bmod3$; at 32 they are obstructed already modulo four and two. Their smooth noncuspidal disks with these cyclic markings thus have the same tangent as the fine source disk. The transported prime-to-$p$ marks again reduce to one common target and the first coefficient is the same faithful character on the lines. Use the preceding augmentation-zero operator on $C_{L_m}$ and the same formal torsion calculation on the good $\mathbf Z_p$-model of the fixed curve $A_m$ to conclude. A real source marking and real $p$-line again give half the primitive dimension in $A_m(L_m\mathbf Q(U))$ when $d_m>2$. These are modular points obtained from isogenous sources; for the earlier self-point construction in the case where the parametrized target is itself the source see [Wuthrich, *Algebra & Number Theory* 3 (2009), introduction](https://msp.org/ant/2009/3-3/ant-v3-n3-p02-p.pdf). The Gaussian descent in (1) uses just a two-line instead of these higher-level cyclic markings.

These rank lower bounds hold for isolated exceptional primes and integral invariants. The fields $D,L$ and the quartic class $d_H^\epsilon$ can vary. An upper bound contradicting the forced primitive ranks on all such original fields is not proved here.
