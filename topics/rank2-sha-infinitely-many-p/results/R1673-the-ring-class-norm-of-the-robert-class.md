# R1673 — The ring class norm of the Robert class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-ring-class-norm-of-the-robert-class-from-a-full-level-rank-zero-return.md)。以下保留全部证明正文。

# The ring class norm of the Robert class from a full-level rank-zero return

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $E_C,E_R$ be the rational CM curves $y^2=x^3+225$ and $y^2=x^3+5625$. Both characters $\psi_W$, $W=C,R$, have conductor $\mathfrak f=(90)$. Fix a sufficiently large good inert study prime $p$, the original coefficient $T=T_pE_C$, and the **rational** smoothing ideal $(11)$. Write $H_q$ for the ring class field of the order of rational prime conductor $q$. The conclusion is as follows. For every sufficiently large rational prime $q$ inert in $K$, the true corestriction of the twisted Robert class to $H_q$ at the bottom of the anticyclotomic $p$-tower is nonzero modulo $p$. Over $K^{\rm ab}$ its two Kummer coordinates generate a degree-$p^2$ extension. For every $n\ge1$ the two coordinates of the first operator $-\mathfrak D_n$ on this same ring-class transfer at $H_q D_n$ generate degree $p^{2n}$ over $K^{\rm ab}$. Here $[D_n:K]=p^n$. The threshold on $q$ is allowed to depend on $p$. In particular any compatible positive-density admissible condition on the inert prime $q$, including $q\equiv-1\bmod p^a$ with any fixed $a$, may be imposed.

The corestriction in this assertion includes the rational units of $(\mathcal O_K/q)^\times$. They have order $(q-1)/2$ in the full ray group. This extra norm distinguishes the conclusion from the [full ray specialization](../notes/2026-12-10-a-single-auxiliary-ray-with-full-original-robert-derivative-coordinates-through-all-levels.md).

## The two actual classes at the bottom

Set $N=90p^2$, $B=(\mathcal O_K/N)^\times$, and use the coefficients $\mathbb F=\mathcal O_K/p$. For a principal ideal away from $N$ write $\psi_W((r))=\epsilon_W(r)r$. On $B$ the residual coefficient of the original transfer is
$$
    \eta_W(r)=\bar\psi_{W,p}^{-1}(r)\bmod p
             =\epsilon_W(r_{\rm old})\,\bar r_p^{-1}\in\mathbb F^\times .
$$
This is trivial on the diagonally embedded global $\mu_6$. On any elliptic curve $A$ equipped with a full marking $i:\mathcal O_K/N\longrightarrow A[N]$ of its underlying abelian group, let
$$
       \Phi_W(A,i)=\sum_{r\in B}\eta_W(r)\,
                              \mathrm{Kum}\bigl(\theta_{11,A}(i(r))^{-1}\bigr)
$$
with residual coefficients and the indicated marking. Here the divisor of $\theta_{11}$ is $121[O]-A[11]$. Multiplicative Kummer values are written additively and extended from $\mathbf F_p$ to $\mathbb F$. A change of the function by a constant has no effect: $\sum_{r\in B}\eta_W(r)=0$ in $\mathbb F$, for example by the $p$-tame factor. At the CM marking $i(r)=[r]P$ for a generator $P$ of the true $N$-division module, this evaluates, on restriction to the marking field, to six times the Kummer coordinates of the actual class $z_{W,0}\bmod p$. Indeed $B\to\operatorname{Gal}(K(N)/K)$ has kernel $\mu_6$, and the full transfer, including the $p$-direction down to $K$, has the displayed weights. Any replacement of $P$ by another CM generator multiplies the vector by a nonzero scalar in $\mathbb F$. The curves $E_C,E_R$ are isomorphic over $\overline K$ as marked CM curves after such a choice, so the two formulae may be evaluated on a common geometric curve. Their old coefficients still differ.

The global divisibility $z_{C}\in(\gamma-1)H^1_{\rm Iw}(K,T)$ from the [first global derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md) gives $z_{C,0}=0$. We justify the integral nonvanishing $z_{R,0}\bmod p\ne0$. The fixed reference has analytic rank zero and its quadratic $-3$ twist is rationally isogenous to it. Thus Gross–Zagier–Kolyvagin gives usual Selmer group $\operatorname{Sel}_p(E_R/K)=0$ outside finitely many primes. The residual Tate module is a line over $\mathbb F$ and is self-dual with the Tate twist under its $\mathbf F_p$ polarization. The local residual invariants vanish at $p$ by inert Lubin–Tate inertia, and at $2,3,5$ by the nontrivial cubic inertial character. Poitou–Tate then gives $H^2(G_{K,S},E_R[p])=0$: the strictly locally trivial dual subgroup is contained in the zero usual Selmer group, and every local degree-two term vanishes. Also $H^0=0$ and the global Euler characteristic gives $\dim_{\mathbb F}H^1=1$. Here $S$ contains $2,3,5,p$ and the archimedean places.

For the integral generator, apply the characterwise two-variable main conjecture of Johnson-Leung and Kings to the finite Teichmüller character $\chi_0=[\bar\psi_{R,p}^{-1}\bmod p]$. It is primitive at $2,3,5,p$. Over $\mathcal O_{K,p}[[\mathbf Z_p^2]]$ the reduction of their global perfect complex at the maximal ideal computes the preceding residual cohomology. Adding the old ramified primes does not change this calculation: the inertia invariants and the old Euler terms for this character vanish or are trivial as appropriate. A minimal free model is therefore one free module in degree one. The smoothed elliptic-unit submodule specializes by their §3 norm and twist construction. At $(11)$ its smoothing multiplier has residual augmentation $121-\bar\psi_R((11))=132$, a unit for the primes under consideration. Thus the smoothing ideal is the unit ideal. In the rank-one free complex their zero divisor for the generator means that its scalar is a unit in this regular local ring. A nonunit scalar would have a height-one divisor. This proves the asserted residual primitivity for the actual integral class. The specialization modulo $p$ is unchanged on replacing $\chi_0$ by the original character, since the two coefficient twists agree modulo $p$. The argument uses the characterwise theorem, which includes inert primes. [Johnson-Leung and Kings, §§3.2, 5.2, Theorem 5.2 and Corollary 5.3](https://arxiv.org/pdf/0804.2828)

## A residue prime detecting the reference vector

Take a finite field extension $k/K$ containing the two $N$-division fields, the ray field $K(N)$, $\mu_N$, and a CM isomorphism between $E_C$ and $E_R$. It may be taken abelian over $K$ and Galois over $\mathbf Q$: the sextic isomorphism only requires a Kummer root of the ratio of the coefficients over $K$. The restriction of $z_{R,0}\bmod p$ to $k$ is nonzero. For the inflation kernel use Sah's lemma in the abelian quotient: it contains an inertial element whose action on $E_R[p]$ minus one is invertible. Its restriction is a homomorphism to $E_R[p]$ whose image is all of $E_R[p]$ by the irreducible tame residual inertia.

Enlarge $k$ by adjoining the finite fields cut out over $k$ by this homomorphism and its conjugate under complex conjugation $c$. The new extension is Galois over $\mathbf Q$. Write $W$ for its group over $k$, an elementary abelian $p$-group, and $b:W\to E_R[p]$ for the first evaluation. For a tame $s$ whose residual CM scalar is a generator $a\in\mathbb F^\times$, $b(svs^{-1})=a b(v)$ and $csc^{-1}$ has scalar $\bar a$. There is a $v\in W$ with $b(v+cvc^{-1})\ne0$, in additive notation for $W$. Otherwise $b(cvc^{-1})=-b(v)$ for every $v$. Applying this equality to $svs^{-1}$ would give $-a b(v)=-\bar a b(v)$ for every $v$, an impossibility. Choose a good unramified rational prime $l$ with Frobenius $vc$ at a chosen place, by Chebotarev. It can avoid all fixed exceptional primes of the functions. Its restriction to $k$ is $c$, and its square evaluates nontrivially under $b$. Therefore $l$ is inert in $K$, $l\equiv-1\bmod N$, all the marked points over $k$ reduce over $\mathbf F_{l^2}$, and the reduction of $\Phi_R$ is nonzero in
$$
       \mathbf F_{l^2}^\times/(\mathbf F_{l^2}^\times)^p
                         \otimes_{\mathbf F_p}\mathbb F .
$$
This last assertion is the finite-field Kummer test at an unramified place, applied to the same coordinates. The reduction of $\Phi_C$ at its original marking vanishes by $z_{C,0}=0$. Fix this $l$ for the remainder of the proof. It can depend on $p$.

## A full marking carrying the two old coefficients into one another

There is a $\mathbf Z/N$-linear automorphism $h_0$ of $\mathcal O_K/N$ with determinant one such that $\eta_C(h_0r)=u\eta_R(r)$ on $B$, with $u\in\mathbb F^\times$, and $h_0$ preserves $B$. Its construction separates the three old places.

* At $2$ the two finite unit characters coincide, since $15$ and $75$ are cubes in $\mathbf Q_2^\times$. Take the identity.
* At $5$, $v_5(15)=1$ and $v_5(75)=2$. The base curve $E_1$ has good reduction, so the two tame cubic characters on $\mathbf F_{25}^\times$ are inverse. Conjugation interchanges them and has determinant $-1$, a square in $\mathbf F_5^\times$.
* At $\delta\mid3$ the ratio of the two old characters comes from the Kummer cubic of $5$. Its conductor exponent is two: in $\mathbf Q_3(x)$ with $x^3=5$, $x+1$ has Eisenstein polynomial $Y^3-3Y^2+3Y-6$ and different exponent three. Adjoining the tame quadratic $K_\delta$ gives different exponent $1+2\cdot3-3=4$ over $K_\delta$, hence conductor two for each of the two nontrivial cubic characters. Both original characters have conductor $\delta^4$. They therefore agree on $1+3\delta$ with a common primitive cubic value $\nu$. A unit modulo $9$ has the form $u_0+v_0\delta$ with $u_0$ a rational unit. Write $v_0/u_0=s_0+3t_0$ with $s_0\in\{0,\pm1\}$. The ratio character is trivial on rational units (the two restrictions are the same quadratic character) and has value $\omega^{j s_0}$ for some $j\bmod3$. The linear change $(u_0,v_0)\mapsto(u_0,(1+3k)v_0)$ multiplies $\epsilon_C$ by $\nu^{ks_0}$: the extra factor on $1+(s_0+3t_0)\delta$ is $1+3ks_0\delta$ modulo $9$. Choose $k$ to give the requisite ratio. The determinant $1+3k$ is a square modulo $9$.
* At $p^2$ take the identity; the residual local weight is the common $\bar r_p^{-1}$.

Rational scalar changes at $3$ and $5$ normalize the determinants to one, multiplying the finite characters by constants. Chinese remaindering gives $h_0$. To work with an inert $q$, compose with conjugation on all the local factors. The identity $\eta_W(\bar r)=\overline{\eta_W(r)}$ follows from CM over $\mathbf Q$. Conjugation on the rank-two rational lattice has determinant $-1$. Multiplication by a unit of $\mathcal O_K/N$ further changes the determinant by its norm, acting on each coefficient character by a scalar. At the ramified place $3$ the unit norms modulo $9$ are exactly the units congruent to $1\bmod 3$ (rational squares already give all three). At $2,5,p$ the unramified unit norm is onto. Since $q$ is $-1\bmod3$, these operations, using the inverse marking convention if necessary, give a bijection $h$ of the full lattice preserving $B$ such that
$$
                \det h=q\bmod N,\qquad
          \eta_C(h^{-1}r)=u_q\,\overline{\eta_R(r)}\quad(r\in B)
                                                                                      \tag{4}
$$
for a unit $u_q\in\mathbb F^\times$. In particular evaluating $\Phi_C$ at the marking $i_R h$ gives a scalar times the coefficient conjugate of the detected $\Phi_R$. Match the initial markings on the two curves by the chosen CM isomorphism, so their Weil pairing invariants agree before application of $h$. The conjugation in (4) acts on the coefficient factor only and preserves the nonzero residue.

## The isogeny return and the rational-residue norm

On the supersingular curve at $l$, take the graph of all full $N$-markings with cyclic $q$-isogenies as edges. From the vertex $(E_C,i_C)$ the Weil pairing moves to its $q$-th power. For all sufficiently large $q$ prime to $Nl$, every target in this next pairing fiber is joined by an edge from this vertex. To see the uniformity in the residue of $q$, write $d$ for the size of a pairing fiber. Full level has trivial automorphisms and the fibers are equipotent. On fiber-constant vectors adjacency acts as $(q+1)$ times the cyclic permutation. On their orthogonal complement it is normal of operator norm at most $2\sqrt q$ by Codogni–Lido, Theorem 1.6 and Proposition 2.2.2. Thus the number of edges to each specified vertex in the next fiber differs from $(q+1)/d$ by at most $2\sqrt q$. The finite set of vertices and $d$ depend only on $l,N$. [Codogni and Lido, *Spectral theory of isogeny graphs*](https://arxiv.org/pdf/2308.13913)

Apply this to $(E_R,i_R h)$ from (4). Some cyclic subgroup $J\subset E_C[q]$ reduces to a kernel leading to this target. It lifts to characteristic zero by the prime-to-$l$ torsion equivalence. Over the residue field the corresponding quotient, with its transported marking $\phi_J i_C$, is isomorphic to the chosen target over $\mathbf F_{l^2}$ itself: all markings are rational there and a full marking has no automorphisms. Write $Z$ for a generator of $J$. For an inert $q$, $Z$ is a primitive $\mathcal O_K/(q)$-generator.

For every old point $rP$, the subgroup product over $u\in\mathbf F_q^\times$ satisfies
$$
       \prod_{u\in\mathbf F_q^\times}\theta_{11,E_C}(rP+uZ)
       =c_J\,\frac{\theta_{11,E_C/J}(\phi_J(rP))}
                         {\theta_{11,E_C}(rP)}.                                       \tag{5}
$$
The norm over the complete subgroup has divisor $121[O]-(E_C/J)[11]$, since $\phi_J$ is prime to $11$, so it is the indicated quotient-side function up to a scalar. Removing $u=0$ proves (5). This argument also holds over $\mathbf F_{l^2}$, where $J$ is rational because the square Frobenius is the scalar $[-l]$. Thus one can use the reduced identity directly with a scalar in that field, even if the individual $q$-torsion generators require a larger residue field. The scalar vanishes in the weighted residual sum.

The relative transfer from the full ray field $K((q))$ to $H_q$ runs over $\mathbf F_q^\times/\{\pm1\}$. Inserting all of $\mathbf F_q^\times$ on the left of (5) gives twice this transfer: changing $u$ to $-u$ reindexes $r$ by $-r$, without changing either $\eta_C$ or the Weber value. In the residual coordinates of twice the bottom ring-class class, (5) therefore gives exactly
$$
                     \Phi_C(E_C/J,\phi_J i_C)-\Phi_C(E_C,i_C).
$$
Its reduction is nonzero by (4) and the choices of $l$ and $J$. Reduction may be taken in the compositum of the marking field $k$ and $H_q$: the rational principal ideal $(l)$ has trivial Artin action on the ring class field, so its residue extension over $K$ is trivial. This point matters because an unramified residue extension of degree divisible by $p$ could kill the multiplicative Kummer test. We obtain a genuinely nonzero residual bottom class over $H_q$.

Finally $H_q/K$ is unramified at $p$. A tame inertia element still acts on $E_C[p]$ by a primitive non-real scalar and fixes $H_qD_n$. Sah's lemma gives injectivity on restriction of residual global classes from these fields to $K^{\rm ab}$. A nonzero restriction has image all of $E_C[p]$, by normality and irreducibility of this tame action. The group-ring relation $(\gamma_1-1)(-\mathfrak D_1)=\mathrm N_{\Gamma_1}\bmod p$ shows that the restriction of $-\mathfrak D_1 z_{H_q,1}$ is nonzero: applying $\gamma_1-1$ gives restriction of the bottom ring-class class just detected. For every $n$, the norm-compatible factorization of $\mathfrak D_n$ modulo $p$ in the full auxiliary-ray calculation identifies its restriction modulo $p$ with that first level. Nakayama's lemma on the image in $(\mathbf Z/p^n)^2$ gives the asserted degree $p^{2n}$ at every level.

The remaining return to the fixed curve over $K$ includes the norm over the toric part of the ring class group, of order $(q+1)/3$. The argument gives a nonzero value on a cyclic-isogeny neighbor and pays the entire rational-residue norm. It does not assert that the further sum over the prime-to-$p$ toric subgroup, or its first $p$-primary Kolyvagin derivative, has a nonzero trivial-character component.


## 补证：The quadratic ring class trace of the original Robert value

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-quadratic-ring-class-trace-of-the-original-robert-value-at-the-rank-zero-return.md)。以下保留全部证明正文。

# The quadratic ring class trace of the Robert value at the rank-zero return

Use the two curves $E_C,E_R$, the smoothing $(11)$, the study prime $p$, and the detected supersingular place $l$ in the [full-level return to the rank-zero Robert value](../notes/2026-12-10-the-ring-class-norm-of-the-robert-class-from-a-full-level-rank-zero-return.md). For an inert auxiliary prime $q$, the ring class group of conductor $q$ is cyclic of order $(q+1)/3$. Denote its unique involution by $d$. For every sufficiently large such $q$, the bottom Robert class remains nonzero modulo $p$ after corestriction from $H_q$ to $H_q^{\langle d\rangle}$. At each degree-$p^n$ anticyclotomic layer, the first operator on this further corestriction still has two Kummer coordinates generating degree $p^{2n}$ over $K^{\rm ab}$.

Write $N=90p^2$. On the $q$-division module the action of $d$ sends a cyclic subgroup $J$ to $\delta J$. Indeed the class of $\delta$ has square rational, while $\delta/\bar\delta=-1$ does not lie in the squares of $\mu_6$. Every nonzero $q$-torsion point is an $\mathcal O_K/q$-generator. Multiplication by $\delta$ at the $q$-factor alone gives this ring class Artin action; by Chinese remaindering its lift may be taken identical on the old and $p$-factors. Alternatively the two cyclic-subgroup expressions in equation (5) of the preceding proof are defined before any choice of a generator or Artin lift.

Carry out the preceding return with full level $3N$ in place of $N$ when choosing the target isogeny in characteristic $l$. The detecting prime can be chosen with $l\equiv-1\bmod 3N$ by including $\mu_{3N}$ and the corresponding CM torsion fields in the auxiliary abelian field in the reflection-square argument; tame inertia at $p$ still gives the same residual injection. The functions and the weights are still evaluated only at level $N$. At $3$ lift the same shear $\operatorname{diag}(1,L)$, $L=1+3k$, to level $27$ in the basis $1,\delta$. Norm multipliers for an arbitrary determinant are still available at $27$, since the squares of rational units give all units congruent to one modulo $3$. Arrange the earlier construction so that, on each factor, the inverse marking $h^{-1}$ is multiplication by a unit followed (in its action on the argument) by the original local linear map with conjugation. More explicitly it can be written $m_t h_0 c$, with $c$ conjugation, where $h_0$ is the local map carrying the original coefficient to the reference coefficient before determinant correction and $m_t$ denotes multiplication by a CM unit of that finite ring. This gives the same equation (4), up to its allowed scalar.

Let $\phi_J:E_C\to E_C/J$. Since $\delta$ takes $J$ to $\delta J$, it induces a degree-three isogeny
$$
    \delta_J:E_C/J\longrightarrow E_C/\delta J,\qquad
                \delta_J\phi_J=\phi_{\delta J}[\delta].
$$
Its kernel is $\phi_J(E_C[\delta])$. On the return with target $(E_R,i_Rh)$, the marking preserves the subgroup killed by $\delta$: in the basis $1,\delta$ modulo $3$ it is the line spanned by $\delta$. The shear, conjugation and multiplication by units each preserve this line. Thus the kernel becomes $E_R[\delta]$. Identifying the second quotient with $E_R$ by its degree-three CM isogeny, the new marking modulo $N$ is
$$
                    h'=m_\delta h m_\delta^{-1}.
$$
At $3$ this identity is evaluated using the padded level $27$. Choose any $\delta$-preimage of an old point there and then apply $\delta_J$ on the quotient side. The ambiguity is killed by the kernel just identified. Equivalently conjugating the integral matrix uses a denominator $3$, and the extra level determines its result modulo $9$. Global CM unit changes in the target identification do not alter the Weber function.

We compute the coefficient after this second return. The inverse marking is $(h')^{-1}=m_\delta h^{-1}m_\delta^{-1}$. Away from $3$ the original map was linear or conjugate-linear over the CM ring, up to multiplication by a unit. Conjugating by $m_\delta$ consequently changes its effect on the coefficient by at most a constant: in the conjugate-linear case $\delta/\bar\delta=-1$. At $3$, conjugation sends the projective slope action $s+3t\mapsto L(s+3t)$ of the shear to the slope action with $L^{-1}$. Indeed
$$
   \begin{pmatrix}0&-3\\1&0\end{pmatrix}
      \begin{pmatrix}1&0\\0&L\end{pmatrix}
   \begin{pmatrix}0&-3\\1&0\end{pmatrix}^{-1}
       =\begin{pmatrix}L&0\\0&1\end{pmatrix}.
$$
The common cubic value $\nu=\epsilon_C(1+3\delta)=\epsilon_R(1+3\delta)$ is primitive. The two coefficient functions on units therefore differ, up to a scalar and a sign in the argument from the initial conjugation, by $\nu^{2ks}$, with $s$ the reduction of $v/u\bmod3$ for $r=u+v\delta$. This is a genuine nontrivial character of the unit group modulo $\delta^2$. In fact $k\not\equiv0\bmod3$ because the cubic of $5$ has conductor exactly $\delta^2$, so the original shallow adjustment is nonzero. Rational scalar changes do not affect this conclusion. Multiplying $r$ by a CM unit adds its fixed slope modulo $3$, so such changes can only add a constant to the exponent.

In particular the second coefficient $\eta_C((h')^{-1}r)$ is nontrivial on the global $\mu_6$ compared with the first, strictly neutral coefficient $u_q\overline{\eta_R(r)}$. The global unit $\omega=(-1+\delta)/2$ has slope $-1\bmod3$. Summing over each global $\mu_6$-orbit now kills this entire numerator: $\theta_{11}$ is invariant under those units, while the coefficient has a nontrivial cubic phase. At $J$ the numerator remains the detected reference value. Both denominators are the original $\Phi_C(E_C,i_C)=0$. Consequently adding the two cyclic subgroup evaluations at $J$ and $\delta J$ leaves the nonzero value at the same residue place in $\mathbf F_{l^2}$. This is exactly the involution trace of the genuine ring class class (up to the already accounted for factor two from rational residues).

The quadratic fixed field is unramified at $p$. Applying the same tame-inertia injection, the identity $(\gamma_1-1)(-\mathfrak D_1)=\mathrm N_{\Gamma_1}\bmod p$, and the all-level norm factorization proves the assertions for the two coordinates. The remaining toric group above $K$ has order $(q+1)/6$. This proof uses the fixed CM endomorphism $\delta$ for the order-two transfer. The other elements of this remaining group do not acquire fixed-degree endomorphisms from the argument.


## 补证：Simultaneous study primes in the quadratic ring class trace

完整补证原稿见 [来源笔记](../notes/2026-12-10-simultaneous-study-primes-in-the-quadratic-ring-class-trace-of-the-original-robert-system.md)。以下保留全部证明正文。

# Simultaneous study primes in the quadratic ring class trace of the original Robert system

Let $K=\mathbf Q(\sqrt{-3})$, let $E_C$ and $E_R$ be the curves $y^2=x^3+225$ and $y^2=x^3+5625$, and retain the integral Robert system for $T_pE_C$ with smoothing $(11)$. For an inert prime $q$, write $H_q$ for the ring class field of conductor $q$ and $J_q$ for the fixed field of its unique ring class involution. Thus $[J_q:K]=(q+1)/6$. There are constants $p_0,C>0$, depending only on this fixed input, with the following property. For each sufficiently large inert rational prime $q$ and **every** inert study prime $p>p_0$ satisfying
$$
                  C p^3\log p<\log q,                                            \tag{1}
$$
the bottom Robert class over $J_q$ is nonzero modulo $p$. At every anticyclotomic $p$-layer $D_n$, $[D_n:K]=p^n$, the two coordinates of the original first operator on this transfer at $J_qD_n$ generate degree $p^{2n}$ over $K^{\rm ab}$.

There are also simultaneous admissible primes. Given sufficiently large $Y$ and an integer $a\ge1$, there exists one prime $q\equiv-1\bmod 360$ for which these conclusions hold for all inert $p_0<p\le Y$ and all $n$, with
$$
          p^a\mid q+1 \quad (p_0<p\le Y,\ p\ \text{inert}),\qquad
          \log q\ll Y^3\log Y+aY.                                                \tag{2}
$$
In particular one may take $a=\lfloor Y^2\log Y\rfloor$ while retaining $Y\gg(\log q/\log\log q)^{1/3}$. The constants and the finite exceptional set are independent of $Y,a,n$.

## The marking needed at the bottom

Use the [rank-zero return](../notes/2026-12-10-the-ring-class-norm-of-the-robert-class-from-a-full-level-rank-zero-return.md) and its [involution trace](../notes/2026-12-10-the-quadratic-ring-class-trace-of-the-original-robert-value-at-the-rank-zero-return.md). In detecting the bottom residual class one may replace the evaluation at $90p^2$ by the evaluation at $90p$. In fact the residual coefficient $\eta_W(r)=\epsilon_W(r_{\rm old})\bar r_p^{-1}$ factors through $(\mathcal O_K/90p)^\times$. Above a fixed such $r$ the $p^2$ lifts at level $90p^2$ give precisely the translates by all points of $E[p]$. The Robert distribution for $[p]$ makes their product the original value at the $[p]$-image. It gives the same bottom vector with this choice of lower-level generator. Equivalently a constant in the divisor-normalized distribution cancels after the full $\eta_W$-weighted sum. This reasoning also applies to the transported full marking on a quotient by a cyclic $q$-subgroup. The reindexing at the old level, if a different compatible generator is used, is multiplication by a unit and changes the vector by its nonzero residual character value. The calculation of the involution uses level $270p$ to permit right division by $\sqrt{-3}$ at the prime over $3$. The subsequent group ring proof at every $D_n$ uses compatibility with this one bottom class.

## A small field for the residue prime

Put $\mathbb F=\mathcal O_K/p$ and $V=E_R[p]$. Let $k$ be the compositum of a fixed Galois extension of $\mathbf Q$ with $K(E_R[p])$. The fixed extension may be taken abelian over $K$ and may contain both old $270$-division fields, a CM isomorphism $E_C\simeq E_R$, and the roots of unity at the fixed bad places. Thus $k$ contains the needed level $270p$ points and their Weil pairings. It is abelian over $K$, Galois over $\mathbf Q$, and $[k:\mathbf Q]\ll p^2$ by the CM character on the rank-one $\mathbb F$-space $V$.

For all $p>p_0$ the rank-zero return gives
$$
      \dim_{\mathbb F} H^1(G_{K,S},V)=1,\qquad
                         0\ne z_{R,0}\bmod p\in H^1(G_{K,S},V),
$$
where $S$ consists of the primes above $2,3,5,p$ and the infinite places. Its proof uses the vanishing of the residual usual Selmer group of the reference, local invariants, the Euler characteristic and the integral rank-one specialization of the elliptic-unit main conjecture. Restriction to $k$ is injective by the nontrivial tame scalar and Sah's lemma. Its restriction $b$ is a homomorphism onto $V$, by irreducibility of the tame inertia action over $\mathbf F_p$. Let $M$ be the fixed field of its kernel inside $\overline{\mathbf Q}$. Complex conjugation $c$ acts semilinearly on the displayed one-dimensional cohomology space because $E_R$ is defined over $\mathbf Q$. Hence $c$ carries the class to a nonzero scalar multiple of itself. On the restriction to $k$ there are no coboundaries since $V$ is trivial there. Consequently its kernel is $c$-stable; it is also $G_K$-stable by the cocycle identity. We have
$$
        M/\mathbf Q\ \text{Galois},\qquad
        W=\operatorname{Gal}(M/k)\simeq V,\qquad [M:\mathbf Q]\ll p^4.           \tag{3}
$$
The ramification set is contained in a fixed set of rational primes together with $p$. This follows for $k$ from its construction and for $M/k$ by restriction of the global class in $H^1(G_{K,S},V)$.

The conjugation action of $c$ on $W$ is a semilinear involution for the nontrivial automorphism of $\mathbb F/\mathbf F_p$. Indeed conjugating an element of the CM residual tame group with eigenvalue $a$ gives eigenvalue $\bar a$. The action on $W$ transported by $b$ therefore intertwines $a$ and $\bar a$, and $a$ ranges over $\mathbb F^\times$. There exists $v\in W$ with $v+cvc^{-1}\ne0$ since this involution cannot be $-1$ on all of $W$. Then $\sigma=vc$ has order exactly $2p$ and $\sigma^2$ evaluates nontrivially under $b$.

Apply Thorner–Zaman to the conjugacy class of $\sigma$ using the cyclic subgroup $\langle\sigma\rangle$. Its fixed field has degree $d\ll p^3$, the relative degree is $2p$, and $\operatorname{rad}(D_M)\ll p$ with a bounded number of prime factors. In Theorem 12.1 the quantity $[M:M^{\langle\sigma\rangle}]^{3/2}d^{\omega(D_M)}\operatorname{rad}(D_M)^{5/2}$ is thus polynomial in $p$. The bound in that theorem gives an unramified rational prime $l$ of the prescribed class with
$$
                             \log l\ll p^3\log p .                                \tag{4}
$$
Fixed bad primes may be included in the ramification of the fixed field in $k$ by adjoining their cyclotomic fields (including fourth roots of unity at $2$). This preserves (3) and its other properties. With the place chosen to have Frobenius $\sigma$, restriction to $k$ is precisely $c$, and $b(\sigma^2)\ne0$. Thus $l$ is the residue prime detecting the marked rank-zero value over $\mathbf F_{l^2}$ required in the two preceding results. [Thorner and Zaman, Theorems 1.1 and 12.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf)

## Simultaneous return and admissibility

At full level $270p$ the number $d_l$ of supersingular vertices in a given Weil-pairing fiber satisfies $d_l\ll l(270p)^3$. Indeed there are $O(l)$ supersingular geometric classes and at most $|\operatorname{SL}_2(\mathbf Z/(270p))|\le (270p)^3$ full symplectic markings per class. The full-level adjacency bound of Codogni–Lido makes the number of edges to the specified rank-zero target at least $(q+1)/d_l-2\sqrt q$. In particular $q>4d_l^2$ suffices. Equations (1) and (4), after increasing $C$, ensure this inequality and $q>l$. [Codogni and Lido, Theorem 1.6 and Proposition 2.2.2](https://arxiv.org/pdf/2308.13913)

The old congruence and its conjugate by $\sqrt{-3}$ in the involution calculation are at the same fixed levels $90,270$. They give respectively the detected nonzero rank-zero value and a zero complete $\mu_6$-orbit sum. All full rational residues have already been multiplied on the quotient isogeny. The further trace to $J_q$ therefore survives modulo $p$. The all-level first-operator and Kummer-image calculation in the involution trace applies unchanged.

For (2), put $M_0=360\prod_{p_0<p\le Y,\ p\ {\rm inert}}p^a$. The elementary Chebyshev bound gives $\log M_0\ll aY+1$. Multiply $M_0$ by a power of $2$, taking the smallest nonnegative exponent for which the resulting $M_1$ exceeds $2\exp(CY^3\log Y)$. Thus $\log M_1\ll Y^3\log Y+aY$. The cyclotomic case of Thorner–Zaman Theorem 1.1 gives a rational prime $q\equiv-1\bmod M_1$ with $q\ll M_1^{521}$. Since $q\ge M_1-1$, (1) holds simultaneously for the indicated $p$. This proves (2). For $a=\lfloor Y^2\log Y\rfloor$ the upper and lower bounds give $\log q\asymp Y^3\log Y$.

The transfer left from $J_q$ to the original fixed base has group of order $(q+1)/6$. Equations (1) and (2) strengthen the quantifier over the study primes after the quadratic trace. At an admissible $q$ passage to the fixed base still requires its prime-to-$p$ toric trace and the appropriate first Kolyvagin operator on the $p$-part.
