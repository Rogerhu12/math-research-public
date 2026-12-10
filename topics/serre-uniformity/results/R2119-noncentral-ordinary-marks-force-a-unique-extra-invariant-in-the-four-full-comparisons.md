# A noncentral ordinary mark forces a unique extra invariant on the four full comparisons

**Proved.** Use the full marked setting of the [four primitive Heegner quotients](R2119-a-primitive-heegner-quotient-with-exact-chabauty-rank-on-the-four-original-comparison-curves.md). Fix $d=19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $q=(d+1)/4=5,11,17,41$ respectively, and the maximal-CM reference $A=A_d$. Let $p>37$ be inert in $k$ and prime to $6d$. On $X=X_A^1(6p)$ put $O=(A,\mathrm{id})$. Write
$$
                    N=p+1=q^a n,\quad q\nmid n,\quad C=C_N
$$
for the order of the projective Cartan, its factorization and the rotation group. Fix constants $B,L$. Impose the two elementary conditions
$$
 \omega(n)\le B,\qquad
 \exists\,m\mid n,\ m\le L:\quad
 \ker((\mathbf Z/n)^\times\to(\mathbf Z/m)^\times)
                             \subset\langle q\bmod n\rangle .           \tag{1}
$$
They hold, for example, if all prime factors of $N$ belong to any prescribed finite set, with constants depending on that set and $q$. There is no restriction on $a$. We do not assume that an infinite sequence of such primes exists.

At $q$ an actual noncuspidal rational point $x$ reduces to the reference elliptic curve. Identify the reductions over $\mathbf F_q$, and let $r_x\in C$ be the induced projective change of the $p$-mark, with $r_O=1$. The choice of isomorphism does not affect it. Call it central if $r_x^2=1$. For all sufficiently large $p$ in (1) we have the following dichotomy.

* Either all such points have central mark at $q$;
* or there is exactly one invariant $J_*\ne j(A)$ among them, every point with this invariant has the same nontrivial $r_x^2$, and $v_q(J_*-j(A))=1$. The only other invariant is $j(A)$ itself.

In particular at most **four** projective $p$-marks occur in reduction, counting both central ones, even without assuming proximity modulo $q^2$. The all-central branch is not asserted to have just one invariant.

## 1. One ordinary family and its first two arrays

The prime $q$ splits in $k$, with a generator $(1+\sqrt{-d})/2$ of norm $q$. The reduction $A_0$ is ordinary with endomorphism ring $\mathcal O_k$ and Frobenius $\pi$ of trace $\pm1$: the only units are $\pm1$ and the two norm-$q$ ideals are conjugate. The field discriminant of the Frobenius is $1-4q=-d$. In particular the geometric invariant is neither 0 nor 1728. If $x$ is a noncuspidal rational point its full mark gives $E[p]\simeq A[p]$ as well as the same six-mark. The curve $E$ has good reduction at $q$ for large $p$. Indeed inertia on $E[p]$ is trivial. Potentially good inertia is finite on the Tate module and the congruence kernel has no torsion. In the potentially multiplicative case, after accounting for the quadratic splitting twist, the Frobenius eigenvalues give trace $\pm(q+1)$ modulo $p$, incompatible with $\pm1$ for large $p$. Thus the reductions have equal integer trace by Hasse. Their endomorphism orders contain the maximal order $\mathbf Z[\pi]$ and $h(k)=1$, so the ordinary isogeny class has a single geometric invariant. The two possible $\mathbf F_q$-twists have opposite nonzero traces. This proves the asserted identification over $\mathbf F_q$, unique up to sign.

On reduction the $p$-mark commutes with $\pi$, so is projectively a rotation. At two the Frobenius polynomial is irreducible and its centralizer acts by even permutations on the three labels. At three it is likewise irreducible, with projective centralizer of the matrix cyclic of order four. This preserves the reference opposite-pair partition of the three-lines, the unique such partition fixed by the full cyclic group. Hence the low marking discrepancy does not change the quotient map
$$
      h:X_A^{p\bmod6}(6)\longrightarrow M:\ y^2=x^3+27d^3
$$
of the primitive quotient theorem: it only uses the binary orientation and the three-partition. The same holds on all lifts in the ordinary disk by finite étaleness. This map has degree twelve, has good reduction and is étale at $q$. Indeed both genus-one curves have good reduction, the map extends by the abelian scheme mapping property after an unramified extension choosing basepoints, and the degree is prime to $q$. Thus $h^*\omega$ is nowhere zero for a good invariant differential $\omega$ on $M$.

Choose a generator of $C$ and let $Z$ denote the associated cyclic shift, writing vectors as elements of the cyclic group ring so that relabeling by a rotation acts by multiplication by its monomial. Fix one embedding at $q$. Over the maximal unramified base all reductions of $A$ with their prime-to-$q$ labels have a common deformation disk. Use a good parameter $z$ at the canonical lift $A$ defined over $\mathbf Z_q$, with $z=0$ there, for example the difference of the $j$-invariants. The lift is canonical since the CM endomorphisms split its ordinary divisible group. Here the parameter on the marked disk is meant; the $j$-map is étale since the special invariant is not stacky. For $x$ write $z_x\in q\mathbf Z_q$ and $w_x=z_x/q\bmod q$.

Use the local logarithm arrays $L(z)$ with the reference markings, i.e. logarithms of the images under $h$ after each of the $p$-quotients. The image of $x$ in this notation is $r_x L(z_x)$. The target $M$ has supersingular reduction with trace zero since $q\equiv2\bmod3$, so all its geometric residue points have order prime to $q$. Thus these logarithms belong to $qW(\overline{\mathbf F}_q)$, using prime-to-$q$ torsion lifts to compute them. Define the arrays over $\overline{\mathbf F}_q$
$$
          F=L(0)/q\bmod q,\qquad U=L'(0)\bmod q .
$$
Hereafter $F$ denotes an array, not a field. Integrating the integral differential series gives
$$
 \begin{split}
   L(z)/q&\equiv F+(z/q\bmod q)U\pmod q,\\
   (L(z)-L(z'))/(z-z')&\equiv U\pmod q\quad(z\ne z')
 \end{split}                                                           \tag{2}
$$
for $z,z'\in q\mathbf Z_q$, since $i-1-v_q(i)>0$ for $i\ge2$.


We need two facts on the first digits beyond their cardinality. In the notation of the [ordinary local image theorem, §§1–2](R2119-many-independent-local-images-on-the-original-projective-field-at-an-ordinary-prime.md), let $T_V$ be the reduced marked target with its transported étale generator. Then
$$
                 F_V^{q^2}=R(T_V),\qquad
                 U_V=\lambda_p D_1(T_V) .                            \tag{3}
$$
Here $\lambda_p\ne0$ ranges over a fixed finite set. Indeed that proof only used that the map from the six-mark curve is good étale and defined over $\mathbf Q_q$; the present degree-twelve $h$ has these properties. For the first equation, the trace of $M$ is zero, and the canonical lift of the quotient is the quotient of the canonical lift. Taking logarithms of the Weil numerator $\sigma^2 Y+[q]Y$ and dividing by $q$ gives $F^{q^2}$ modulo $q$. The second equation is the Serre–Tate transport of the tangent, multiplication by $p$ times the fixed nonzero change of parameter. The Galois action also gives $F_{sV}=F_V^q$, with $s$ the local Frobenius rotation, and similarly for $U$ since $z$ and $\omega$ are rational locally.

## 2. No short joint relation for these two arrays

For any fixed support bound and fixed finite coefficient field inside $\overline{\mathbf F}_q$, for sufficiently large $p$ there is no relation
$$
                  P(Z)F+Q(Z)U=0                                     \tag{4}
$$
with $P,Q$ in that cyclic group ring, not both zero, and each having at most that many nonzero coefficients. This assertion does not use (1). It concerns a relation of entire vectors, not a scalar relation at a single line.

Suppose otherwise, and pass to a sequence with fixed number of distinct shifts, fixed coefficients per shift, and fixed local data. Raise the pointwise relation to $q^2$ and use (3). Form the closed set of tuples of the $T_{\gamma_i V}$ over all original lines and the sequence of $p$'s, where $\gamma_i$ are the shifts. By [the exact-order local image theorem, §§1–2](R2119-exact-order-local-images-and-long-jordan-blocks-on-the-ordinary-original-orbit.md), a maximal-dimensional component is a product of its generic isogeny groups. Indeed the simultaneous steps by powers of one principal split prime exist independently of any bound on the orders of the shifts; the order assumption there was used only after taking this product. Thus the linear combination of $R,D_1^{q^2}$ on each isogeny group is constant.

Here is the stronger separation within a group that allows arbitrary shifts. By (8) of that theorem, relative to one representative all the shifts in this group are the reductions of fixed elements $\alpha_i\in\mathcal O_k$ up to scalars, on a dense set of the component. Indeed there are finitely many bounded norms from the generic isogenies. Use a common dense open and then one of the finitely many choices with dense intersection. The elements are distinct modulo rational scalars by distinctness of the original shifts. Remove rational factors; at the split prime $q$ write the projective $\alpha_i$ as $\pi^{b_i}\beta_i$, where $b_i\in\mathbf Z$ and $\beta_i$ is integral primitive and prime to $q$. Because the class number is one and the only units are signs, the class of $\beta_i$ is specified by:
 
* at each split prime $l\ne q$, its two valuations with minimum zero;
* at the ramified prime $d$, its valuation zero or one.

Inert primes, including 2 and 3, make no contribution. Shift the representative line by the minimum power of $\pi$ so that all remaining exponents $b_i$ are nonnegative. On the selected original tuples this means writing the indices as $s^{b_i}\beta_i V'$ for a common line $V'$. There are infinitely many distinct underlying $j$ at $V'$, as in §2 of the cited theorem. The original combination is therefore a constant linear combination of the functions $R^{q^{b_i}}$ and $(D_1^{q^2})^{q^{b_i}}$ on the targets indexed by $\beta_i V'$; here we used Frobenius equivariance in (3), not an inseparable pullback of a differential.

Give the representative target a fixed auxiliary full level $D$ prime to $6q$, divisible by all $N(\beta_i)$, transported from $A_0$. Pass to a fixed pairing component. From it quotient by the transported kernels of the $\beta_i$. Correct the transported six-mark by precomposition with $\beta_i^{-1}$ on $A_0[6]$, and the étale generator by the inverse of its scalar on $A_0[q]^{\rm et}$. These maps recover precisely the marked targets at $\beta_i V'$: the two paths from $A_0$ have the same kernel and the corrections restore the labels. Thus the asserted identity holds on the entire ordinary Igusa cover of this component, by the infinitely many points just obtained. Here the prime-to-$q$ full level on fixing pairings is geometrically connected. The generator cover of degree $q-1$ is geometrically connected as well: it is the torsor of trivializations by a $(q-1)$-st root of the Hasse invariant on the ordinary open, totally ramified at a simple supersingular zero. See Katz and Mazur, *Arithmetic Moduli of Elliptic Curves* (1985), §§12.3–12.6. The extra level is étale there.

The deck transformations scaling the generator by $u\in\mathbf F_q^\times$ fix each $R$ and scale every $D_1$ by the same nontrivial weight $u^{\pm2}$, by the two generator slots in the Serre–Tate pairing. This weight is unchanged by any $q$-power. Thus the $D_1$ terms vanish separately and the $R$ terms have constant sum.

At each six-mark Tate cusp $R$ differs from its constant by a function of order exactly one by (3) of the ordinary local image theorem. The function $D_1$ has order one as well: the Igusa generator is unramified there, the distinguished Kodaira–Spencer cotangent is a unit times $du/u$ for a Tate parameter $u$ (the multiplicative differential trivializes the Hodge line), and $h^*\omega$ is a nonvanishing regular differential. We now distinguish the pulled-back orders on the common cover.

For each split $l\mid D$, fix one of its two CM eigendirections. At $d$ if present use the kernel of the ramified degree-$d$ endomorphism. Choose a single cusp where these chosen directions become multiplicative subgroups, to the required depths in the split cases. This is possible by extending primitive vectors to bases of prescribed determinant, then using Chinese remaindering in the full level. If $m_i=N(\beta_i)$ and $c_i$ is the order of the multiplicative part of its cyclic kernel at this cusp, the order of the target width-six parameter on the common width-$6D$ disk is
$$
                              e_i=D\,c_i^2/m_i .
$$
Indeed quotient by the multiplicative part raises the Tate parameter to power $c_i$, and the remaining quotient of order $m_i/c_i$ takes that root up to a root of unity. At each split place the valuation of $e_i/D$ is the signed difference of the two valuations of $\beta_i$: the opposite eigenline is transverse. At $d$ it records the possible ramified factor. These data distinguish the $\beta_i$ modulo rational scalars. Since $q\nmid e_i$, the integers $e_i q^{b_i}$ are all distinct. The first nonconstant orders in the $R$ identity are precisely these integers, and the orders in the $D_1$ identity are $q^2$ times these integers. In either identity a nonzero coefficient of least order is impossible. This proves (4).

## 3. Keeping both inverse characters, including the $q$-part

Work now in $\overline{\mathbf F}_q[Z]/(Z^N-1)$. Write $Q_0=q^a$ and $\nu_\zeta$ for order at an $n$-th root of unity, capped at $Q_0$. Let $F^*$ denote inversion of the group index, with no coefficient conjugation. We claim that for **each** primitive $n$-th root $\zeta$ and every $w\in\mathbf F_q$,
$$
            \nu_\zeta(F+wU)<Q_0/q .                                  \tag{5}
$$
For $a=0$ this means order zero. In particular the same bound holds for $F^*$.

Take the bounded support mask
$$
  B_n=\prod_{l\mid n,\ l\ {\rm prime}}(1-Z^{N/l}),\qquad
  B_{\zeta,m}=B_n\sum_{j=0}^{m-1}(\zeta^{-N/m}Z^{N/m})^j .
$$
The first factor is a unit on every primitive block and zero on every other block; this is exact because its monomials have prime-to-$q$ order. The extra sum selects among the primitive blocks precisely those $\zeta^u$ with $u\equiv1\bmod m$, taking the nonzero value $m$ on them. By (1) they are in the same Frobenius orbit as $\zeta$. Coefficient Frobenius takes $F+wU$ to its translate, so its orders are equal throughout that orbit. If (5) fails and $a=0$, the mask kills this array. If $a>0$, multiply the mask by
$$
                     \sum_{i=0}^{q-1}Z^{iN/q};
$$
the extra factor has order $Q_0-Q_0/q$ at every block since it is $(Z^{N/q}-1)^{q-1}$. The enlarged nonzero mask again kills the array. Both masks have bounded support and coefficients in a fixed finite field, contradicting (4). This proves (5) without claiming unit values when $a$ is unbounded.

For later use suppose bounded-support polynomials $P,Q$ with coefficients in a fixed finite field satisfy
$$
                         (PF+QU)F^*=0.                                \tag{6}
$$
At primitive blocks $PF+QU$ has order greater than $Q_0-Q_0/q$ in the uncapped sense when $a>0$, and vanishes there if $a=0$. Hence $B_n B'(PF+QU)=0$ where $B'=1$ if $a=0$, and $B'=1-Z^{N/q}$ otherwise. By (4) **both** $B_n B'P$ and $B_n B'Q$ vanish.

In particular, if either $P$ or $Q$ is a nonzero scalar times a difference of two monomials, those monomials must coincide in the original cyclic group. Indeed at a primitive $\zeta$, a difference of distinct monomials has order zero unless the exponents agree modulo $n$, and otherwise order at most $Q_0/q$ if $a>0$. Multiplication by $B'$ cannot annihilate it. The same order comparison shows directly that
$$
                (T-1)(F+wU)F^*=0\quad\Longrightarrow\quad T=1          \tag{7}
$$
for any rotation monomial $T$, since $3Q_0/q<Q_0$ and (5) holds.

## 4. Comparing arbitrary lifts

By [the all-rotation convolution, (3)](R2119-all-rotation-convolutions-and-a-two-jet-test-on-the-four-original-comparison-disks.md) applied at this ordinary source prime, with $T_x=r_x^2$, every rational point in question satisfies
$$
                 T_x L(z_x)L(0)^*=L(0)L(z_x)^* .
$$
Divide by $q^2$ and use (2). Writing $T=T_x$ and $w=w_x$ gives
$$
             (T-1)FF^*+w(TUF^*-FU^*)=0 .                             \tag{8}
$$
Thus $w=0$ forces $T=1$ by (7). Two points with the same $w$ have the same $T$ by subtraction and (7).

Suppose there is a noncentral $x$. It has $w\ne0$. If another point has $w'\ne0$ different from $w$, write $T'$ for its squared rotation. Dividing the two equations (8) by $w,w'$ and subtracting gives (6) with
$$
                 P=(T-1)/w-(T'-1)/w',\qquad Q=T-T'.
$$
The difference test first gives $T=T'$, then $T=1$, impossible. If instead $w'=w$ but the parameters are distinct, their $T$'s agree. Subtract the characteristic-zero equations, divide by $q(z_x-z_{x'})$ and reduce using (2). This gives $TUF^*=FU^*$ and then $(T-1)FF^*=0$, again impossible.

Finally a point with $w'=0$ is central. If its parameter differs from zero, compare its exact equation with that of $O$ by the same difference quotient. It gives $UF^*=FU^*$. Substitution in (8) yields $(T-1)(F+wU)F^*=0$, contradicting (7). Hence all such central points have $z=0$. This proves the dichotomy, including uniqueness at arbitrarily deep contact within a disk.

To check the fixed-prime-set example of (1), let $S$ be that set with $q$ removed. Take a positive even power $q^u$ congruent to one modulo every odd member of $S$ and modulo four if $2\in S$. Its logarithm at each member is nonzero. The closure of its integer powers contains the product of the corresponding principal unit subgroups of depths $v_l(q^u-1)$: use the local logarithms there and simultaneous approximation of the exponent by Chinese remaindering. Thus one may take $m=\gcd(n,\prod_{l\in S}l^{v_l(q^u-1)})$. The proof of (1) in this example uses no unproved assertion on primes of a prescribed form.

The conclusion constrains the actual rational points of the full comparison curve. It does not produce a noncentral point, remove the finite-orbit hypothesis (1), or exclude the possibility of a further invariant on the central disks.
