# A two-character tame symbol for the original discriminant -959 divisor

**已证明。** 在一条正密度研究素数子射线上，原三边曲线上的两个 $j$ 函数给出一个函数域 $K_2$ 符号。其水平剩余符号在一个固定 $p$ 位的估值，经原外边移标、偶反转和负共轭投影，等于原完整属除子的单位倍数。以下保留全部 $2,137$ 标、两项导子 $p$ 的修正，以及导子 $p^2,p^3$ 的完整行。这个恒等式仍需配合同一个局部化雅可比类的非零证明。

Use $D=\mathbf Q(\sqrt{-959})$, $A=\operatorname{Pic}(\mathcal O_D)$, $\gamma=\chi_{137}\circ N$, and the original $32$ direction from [the original genus half](R1082-one-original-genus-half-and-its-frobenius.md). Let $j_a$ be the $j$-invariant for $a\in A$. Use the endpoint convention on ideal classes, in which composing forward horizontal isogenies multiplies their labels. Inverting the convention inverts all the prime classes together.

### Characters and actual endpoint functions

The class of either prime above $2$ has order nine. The element $(33+\sqrt{-959})/2$ has norm $2^9$ and odd trace, so its ideal is supported at just one such prime. For $d=1,3$ the equation $x^2+959y^2=4\cdot2^d$ forces $y=0$, and a rational element cannot generate a one-sided power. This excludes every proper divisor of nine. Let $L=[\mathfrak l_2]^5$ be the class shift for the specified $32$ direction. Choose a fixed $3$-power order character $\psi$ on $A$ giving a primitive ninth root on $[\mathfrak l_2]$: extend from the cyclic subgroup to the $3$-primary part by divisibility of the group of all $3$-power roots of unity. Put $\chi=\gamma\psi^{-1}$. Both characters are nontrivial.

On the existing study progression we can require that the forward class $P$ of the prime above $p$ equals $[\mathfrak l_2]$ and that $p$ split the character coefficients. Indeed the Hilbert class field $H_D$ is generalized dihedral over $\mathbf Q$. Its maximal abelian subextension over $\mathbf Q$ is its genus field $\mathbf Q(\sqrt{-7},\sqrt{137})$ by genus theory for a discriminant with two prime factors. The class of $[\mathfrak l_2]$ has odd order and is trivial on that field. The fixed congruences already split the genus field and allow $p=1\bmod\operatorname{ord}\psi$ since $p=1\bmod3$ and $\operatorname{ord}\psi$ is a power of $3$. This remains compatible with the additional $-55$ subray. Chebotarev in the compositum gives positive density. Choose the $p$-adic embedding so that the connected forward direction is $P$. Write $y=\psi(P)$ and fix an embedding of the character coefficients into $\mathbf Z_p$.

Let $Y=X_0(32p^3)$, $j_0=j(z)$ and $j_f=j(32p^3z)$, the invariants of the initial curve and its quotient by the entire cyclic subgroup. Use the element
$$
 \Theta=\sum_{a,b\in A}\chi(a)\psi(b)
       \{j_0-j_a,j_f-j_b\}
      \quad\text{in }K_2^M(H_D(Y))\otimes\mathbf Z[\chi,\psi].
$$
At a geometric point $x$ the tame-symbol convention is
$$
 \partial_x\{f,g\}=(-1)^{mn}(f^n/g^m)(x),
 \qquad m=\operatorname{ord}_x f,\quad n=\operatorname{ord}_x g.
$$
Choose $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_p$ and form the finite geometric divisor $V_p(\Theta)=\sum_x v_p(\partial_x\Theta)[x]$ using $v_p(p)=1$ and linearity in the character coefficients. Its coefficients initially may have $p$-power denominators. At a cusp the two pole orders and leading coefficients are independent of $a,b$, so both nontrivial character sums kill the entire tame symbol. At the other relevant points each vanishing difference has order one: maximal $D$ has $j$ neither $0$ nor $1728$, and both isogeny forgetful maps are étale there in characteristic zero.

### The horizontal derivative and the two one-sided costs

A point at which one difference vanishes is isogenous to a maximal $D$-curve. The $2$ and $p$ isogenies commute. If its $2$ path from the maximal end is not horizontal, the order at its other end has nontrivial $2$-conductor. Reduction at the split ordinary $p$ changes only the $p$-part of the CM conductor. The canonical endpoint for a nontrivial $2$-conductor cannot reduce to any of the fixed maximal $j_b$ for all sufficiently large $p$: the finite sets of characteristic-zero values of conductor $2^i$, $1\le i\le5$, and conductor one are disjoint. Also omit the finitely many primes at which two of the maximal $j_a$ collide or one becomes a branch value. Thus only the two genuine horizontal $32$ directions $\delta=\pm1$ can contribute valuations. Their class shifts are $L^\delta$.

The ordinary canonical lift has multiplicative Serre–Tate parameter $1$. A quasi-canonical lift of $p$-conductor $p^l$ has a primitive $p^l$th root of unity as its parameter. At each of our nonbranch canonical values the $j$ difference is the parameter minus one times an integral unit. For a horizontal connected $p$ quotient the parameter at the endpoint is the $p$th power of the initial one up to unit changes of frames, and for an étale horizontal quotient the reverse relation holds. This follows from the functorial pairing for the isogeny and its dual: their indices on the étale Tate modules are $1,p$ in the first case and $p,1$ in the second. All $32$ degree factors are $p$-units. See [Goren–Kassaei, Prop. 4.2.1 and its proof, pp. 402–403](https://www.numdam.org/item/10.5802/jtnb.1165.pdf#page=17).

When both ends are maximal, all five $2$ steps and all three $p$ steps are horizontal. Indeed after descending a crater its unique ascending edge is the forbidden reversal. Label this path by $(a,\delta,\epsilon)$, with $+$ denoting the connected $p$ direction, so $b=aL^\delta P^{3\epsilon}$. The derivative ratio of the terminal to initial $j$ at the two simple zeros has valuation $3\epsilon$ by the preceding deformation calculation. Therefore the coefficient is
$$
       -3\epsilon\,\gamma(a)\psi(L)^\delta y^{3\epsilon}.      \tag{1}
$$

If only the initial end is maximal, the terminal $p$-conductor is $p^l$, $1\le l\le3$. The path begins with $3-l$ horizontal steps and then descends $l$ times. Only the canonical endpoint label $b_0$ contributes and its $j$ difference has valuation $1/\varphi(p^l)$. The entire coefficient is $-\chi(a)\psi(b_0)/\varphi(p^l)$. More explicitly, a split cyclic kernel of length three with connected length $k$ and étale length $3-k$ has canonical endpoint $aL^\delta P^{2k-3}$. In the split lattice of the maximal canonical source write its generator $(u,v)$ in connected and étale coordinates modulo $p^3$. Then $k$ is the truncated valuation of $v$. At a first nonhorizontal step the two coordinates in the current canonical bases are both nonzero modulo $p$, so the special quotient at that step is étale. If a prefix has already descended, all its free forward continuations have the same canonical endpoint as one ranges over the last choices: at that earlier stage the étale coordinate was already nonzero modulo the prefix modulus and stays of the same valuation upon the next lift (including throughout the case of unit étale coordinate). These statements also apply looking backward from a maximal terminal end.

Let $S_{\mathbf Z}$ be the actual integral outer-edge correspondence using centered integer representatives of the slope products $ij$ on the two affine fibers. Its complete rows and columns sum to zero over the integers. For $l\ge2$ all $p$ allowed last edges of any fixed prefix descend, with identical $a,b_0,\delta,l$. Their $S_{\mathbf Z}$-image is exactly zero before dividing by $p$ or $p^2$. For $l=1$ the $p-1$ descendants are the whole fiber minus the unique continuing horizontal edge, so their image equals minus the image of that horizontal continuation. After two horizontal steps with direction $\epsilon$, their common canonical terminal label is $aL^\delta P^{2\epsilon-1}$ since the last special quotient is étale. The full replacement coefficient on the horizontal path is consequently
$$
       \gamma(a)\psi(L)^\delta\, y^{2\epsilon-1}/(p-1).        \tag{2}
$$

For the packet with only the terminal $b$ maximal, the reverse description uses $-\delta,-\epsilon$. The tame-symbol sign changes because now the terminal function has the simple zero. The first-fiber cancellation for $l\ge2$ is exact. For $l=1$, the canonical initial label is $bL^{-\delta}P^{-2\epsilon-1}=aP^{\epsilon-1}$ at the matching horizontal path. Since $\chi(P)=y^{-1}$, the coefficient after the first-fiber replacement is
$$
       -\gamma(a)\psi(L)^\delta\,y^{2\epsilon+1}/(p-1).        \tag{3}
$$
Formulas (1)–(3) give an equality after applying $S_{\mathbf Z}$ to the geometric divisors. In particular $S_{\mathbf Z}V_p(\Theta)$ is integral at $p$. No division by the size of a ramified ring-class orbit was used. The preceding list includes the entire horizontal tame boundary of the function-field symbol; it does not invoke a proper-curve regulator or identify horizontal coefficients with vertical divisors on a regular model.

### Directed class signs and the original divisor

Combining (1)–(3), the effective coefficient on $(a,\delta,\epsilon)$ before $S_{\mathbf Z}$ is
$$
    \gamma(a)\psi(L)^\delta
        \left[-3\epsilon y^{3\epsilon}
                    +\frac{y^{2\epsilon}(y^{-1}-y)}{p-1}\right].
$$
The rational reversal $W=W_{p^3}$ takes this path to $(aP^{3\epsilon},\delta,-\epsilon)$ and transports the full $32$ flag. It commutes with $S_{\mathbf Z}$. Thus $e_+=(1+W)/2$ averages the two brackets with no change of $\gamma(a)$, and gives
$$
 A_y=-\frac32(y^3-y^{-3})+
          \frac{(y^2+y^{-2})(y^{-1}-y)}{2(p-1)} .
$$
Both directions now have the same effective coefficient $\gamma(a)\psi(L)^\delta A_y$. Apply $1-c$ **to this geometric divisor after the chosen valuation**, with linear action on the fixed coefficient ring. Complex conjugation inverts the class of the initial curve and exchanges both orientations, so it gives $\delta\gamma(a)(\psi(L)-\psi(L)^{-1})A_y$. No commutation of $c$ with the initial chosen $p$-adic valuation is assumed. The original $D_*=2(1-c)\sum_a\gamma(a)y_a$ has coefficient $\delta\gamma(a)$ on each horizontal path after $e_+$; indexing at its first middle vertex instead of its initial end changes the class by a power of $P$ of genus sign $+1$. It follows that
$$
 (1-c)e_+S_{\mathbf Z}V_p(\Theta)
     = (\psi(L)-\psi(L)^{-1})A_y\,S_{\mathbf Z}e_+D_* .       \tag{4}
$$
The scalar in (4) is a $p$-unit on the positive-density subray after fixed finite exclusions. Its varying factor satisfies
$$
 A_y\equiv-\tfrac12(y-y^{-1})\big(2(y^2+y^{-2})+3\big)\pmod p .
$$
Neither a primitive ninth root nor its fifth power equals its inverse. The algebraic integer $y^2+y^{-2}$ cannot equal the nonintegral rational number $-3/2$; the finitely many primitive choices therefore cost only a fixed finite set of norm divisors. This proves (4) for the full geometric divisors and hence after passage to their completed Jacobian and the original good Hecke projector. The symbol has an explicit horizontal boundary; no unramified $K_2$ class of the proper curve has been asserted. Nonvanishing of the resulting specific localized Kummer image remains necessary for the original conclusion.
