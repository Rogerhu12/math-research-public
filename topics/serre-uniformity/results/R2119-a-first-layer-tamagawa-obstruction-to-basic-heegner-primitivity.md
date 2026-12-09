# A first-layer Tamagawa obstruction to basic Heegner primitivity for a prime-to-p residual image

**Scope.** This is a route audit for the actual Heegner consumer. It proves a restriction on a basic Heegner point, not a new exclusion of all original exceptional primes. The auxiliary Heegner field below is independent of the quadratic field cut out by the original normalizer quotient.

## 1. Statement

Let $C/\mathbf Q$ be an elliptic curve of conductor $N_C$. Let $p>3$, suppose that $C$ has good reduction at $p$, and put $V=C[p]$. Let $H$ be an imaginary quadratic field of discriminant different from $-3,-4$, with $p$ and every prime dividing $N_C$ split in $H$. Fix a modular parametrization

$$
 \varphi:X_0(N_C)\longrightarrow C,\qquad\varphi(\infty)=O,

$$
and its basic, conductor-one Heegner trace $y_H\in C(H)$.

Assume that the image of $G_H$ on $V$ has order prime to $p$ and that $V$ is absolutely irreducible as an $\mathbf F_p[G_H]$-module. Then

$$
 y_H\notin pC(H)\quad\Longrightarrow\quad
 p\nmid c_q(C/\mathbf Q)\quad\hbox{for every finite prime }q.       \tag{1}

$$
Equivalently, if one rational Tamagawa number is divisible by $p$, then

$$
                         y_H\in pC(H).                           \tag{2}

$$
The theorem concerns the actual basic trace and permits supersingular reduction at $p$. It neither assumes nor proves nonvanishing of a derived class at a prescribed higher ring-class conductor.

For an actual residual subgroup of the nonsplit Cartan normalizer, the order condition is automatic. Absolute irreducibility after restriction to the chosen independent $H$ must still be checked. A nontrivial rotation with two distinct eigencharacters, together with a reflection which exchanges the two eigenlines, checks it. One must not replace containment in the normalizer by equality with the full normalizer.

## 2. The Heegner inputs and the image hypotheses

Write $\tau$ for complex conjugation. We use the classical mod-$p$ Heegner classes

$$
 \kappa_1=\delta_p(y_H),\qquad \kappa_\ell\in H^1(H,V),

$$
where $\ell\nmid pN_C D_H$ is inert in $H$ and

$$
                         a_\ell\equiv0,\qquad\ell\equiv-1\pmod p. \tag{3}

$$
There is a sign $\epsilon\in\{1,-1\}$ such that $\kappa_1$ has sign $\epsilon$, whereas $\kappa_\ell$ has sign $-\epsilon$.

Here are the precise inputs needed from the published Heegner construction.

* Away from $\ell$, $\kappa_\ell$ satisfies the usual Kummer local condition; at $\ell$ it satisfies the transverse local condition.
* At each $v\mid N_C$, both classes satisfy the connected Kummer condition
  
$$
       L_v^0=\delta_p(C^0(H_v))\subset
       L_v=\delta_p(C(H_v))\subset H^1(H_v,V).                     \tag{4}
  
$$
* If $\lambda$ is the unique prime above $\ell$, then
  
$$
    \operatorname{loc}_\lambda(\kappa_\ell)
          =\phi_\lambda\bigl(\operatorname{loc}_\lambda(\kappa_1)\bigr), \tag{5}
  
$$
  where $\phi_\lambda:H^1_{\rm ur}(H_\lambda,V)\to
  H^1_{\rm tr}(H_\lambda,V)$ is an isomorphism. It reverses the
  complex-conjugation sign.

The ordinary Kummer conditions and the sign are the classical derivative construction. The connected condition is Jetchev, Proposition 4.1; its geometric ingredient is Lemma 4.2. The comparison is Proposition 4.4 there and Howard, Proposition 1.7.4. These are local construction statements, not an invocation of Jetchev's global theorem under its full-image hypothesis. [Jetchev, §§4.1–4.4](https://doi.org/10.1112/S0010437X08003497); [Howard, §§1.1 and 1.7, primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1BF8414258216C1575963BBDA814CB2F/S0010437X04000569a.pdf/the-heegner-point-kolyvagin-system.pdf).

We spell out why the residual hypotheses in the present statement suffice for their use. Every ring class field $H[n]$ is abelian over $H$. If $C(H[n])[p]\ne0$, its invariants in $V$ form a nonzero $G_H$-stable subspace. Irreducibility makes that subspace all of $V$. The image on $V$ would consequently be an abelian quotient of $G_H$, incompatible with absolute irreducibility in dimension two. Thus

$$
                            C(H[n])[p]=0.                        \tag{6}

$$
The same holds for every positive $p$-power torsion group. Inflation–restriction therefore gives the unique descent of the derivative Kummer classes. No surjectivity is needed for this descent.

At a bad place different from $p,\ell$, $H[\ell]/H$ is unramified. Heegner points, up to a rational torsion translation, reduce to the identity component. The rational torsion is $p$-divisible, since $C(\mathbf Q)[p]=0$. In the derivative identity

$$
             (\sigma_\ell-1)D_\ell=(\ell+1)-\operatorname{Tr}_\ell,

$$
both coefficients $\ell+1$ and $a_\ell$ are divisible by $p$. After taking a trace over the Hilbert class field, the required division of a Galois difference is an integral combination of the same Heegner points. Its component is therefore zero after the torsion translation. The connected group over the maximal unramified extension is $p$-divisible; Lang's theorem then descends the resulting cocycle to (4). This is the proof of the cited connected condition and uses (6), not a full $\mathrm{GL}_2$ image.

There is no omitted condition that both $v_p(\ell+1-a_\ell)$ and $v_p(\ell+1+a_\ell)$ be minimal. To see the point in Howard's local comparison, put
$M_\ell=v_p(\gcd(a_\ell,\ell+1))$.
The two Frobenius eigencomponents of the reduction over
$\mathbf F_{\ell^2}$ have lengths
$v_p(\ell+1-a_\ell)$ and $v_p(\ell+1+a_\ell)$.
The operator

$$
                 p^{-M_\ell}(a_\ell-(\ell+1)\operatorname{Fr}_\ell)

$$
maps their quotient by $p^{M_\ell}$ onto the corresponding
$p^{M_\ell}$-torsion lines. Composing with the Kummer identification
gives the local comparison automorphism. Its reduction at level $p$
is invertible on both lines. Only (3) is needed here.

Finally, if $y_H\notin pC(H)$, the corrected primitive-point theorem
of Matar–Nekovář gives

$$
 C(H)\otimes\mathbf Z_p=\mathbf Z_p y_H,\qquad
 \Sha(C/H)[p^\infty]=0.

$$
In particular

$$
           S:=\operatorname{Sel}_p(C/H)=\mathbf F_p\kappa_1,
       \qquad S^\epsilon=S,\quad S^{-\epsilon}=0.                 \tag{7}

$$
This theorem requires residual irreducibility over $\mathbf Q$, which follows from our assumption over $H$. It does not impose ordinarity at $p$ or a Tamagawa-unit assumption. [Matar–Nekovář, corrected author version, Theorem 0.12 = 6.7](https://webusers.imj-prg.fr/~jan.nekovar/pu/anticycl_v2.pdf).

## 3. A Tamagawa factor creates an opposite-sign dual class

Suppose for a contradiction that $y_H\notin pC(H)$ and that
$p\mid c_q(C/\mathbf Q)$. Since $C$ is good at $p$, $q\ne p$.
For $p>3$, an elliptic component group can have $p$-torsion only
in the split multiplicative case. Thus $q$ is split multiplicative.
The Heegner hypothesis gives $q=v\bar v$ in $H$ and
$H_v=H_{\bar v}=\mathbf Q_q$.

Let $\mathcal F$ be the usual Kummer Selmer structure on $V$.
Let $\mathcal F_0$ change its conditions only at $v,\bar v$,
replacing $L_v,L_{\bar v}$ by $L_v^0,L_{\bar v}^0$.
The connected condition (4), together with (7), gives

$$
                          S_{\mathcal F_0}=S_{\mathcal F}=S.      \tag{8}

$$
We need the quotient at level $p$ itself. It is

$$
 L_v/L_v^0
 \simeq C(H_v)/(C^0(H_v)+pC(H_v))
 \simeq \Phi_v(\mathbf F_q)/p\Phi_v(\mathbf F_q)
 \simeq\mathbf F_p,                                              \tag{9}

$$
because the split component group is cyclic and its order is
divisible by $p$. The same holds at $\bar v$. Formula (9) does
not require the exponent $1$ to exceed $v_p(c_q)$.

Put

$$
 Q=(L_v/L_v^0)\oplus(L_{\bar v}/L_{\bar v}^0).

$$
Conjugation exchanges the two summands, so
$\dim Q^+=\dim Q^-=1$.
The usual Kummer structure is self-dual. The orthogonal-complement
form of Poitou–Tate says that the images of

$$
 S_{\mathcal F}\longrightarrow Q,\qquad
 S_{\mathcal F_0^*}\longrightarrow Q^\vee

$$
are exact annihilators. The first image is zero by (8), so the second
map is onto, with kernel $S_{\mathcal F}$. All maps are
$\tau$-equivariant; the Tate invariant is invariant under $\tau$.
Taking the $-\epsilon$ part and using (7) yields a nonzero class

$$
       \kappa'\in S_{\mathcal F_0^*}^{-\epsilon},
       \qquad
       \dim_{\mathbf F_p}S_{\mathcal F_0^*}^{-\epsilon}=1.          \tag{10}

$$
This use of finite duality is also the mechanism of Jetchev's
Theorem 3.3; we require only its level-$p$ exact-annihilator
statement.

## 4. Simultaneous localization with a prime-to-p image

Here is the required Chebotarev step under our exact image hypotheses.
Put $L=H(V)$, $\Gamma=\operatorname{Gal}(L/H)$. Since
$p\nmid|\Gamma|$, restriction gives an injection

$$
 H^1(H,V)\hookrightarrow
             \operatorname{Hom}(G_L,V)^\Gamma.                  \tag{11}

$$
The two nonzero classes $\kappa_1,\kappa'$ are linearly independent:
they have opposite $\tau$-signs. Their joint restriction has image
all of $V\oplus V$. Indeed both projections are onto by
irreducibility. A proper submodule with both projections onto would
be a graph of an element of
$\operatorname{End}_\Gamma(V)=\mathbf F_p$, contrary to their
linear independence and (11).

The field cut out by this joint homomorphism is Galois over
$\mathbf Q$. Its translation subgroup is $V\oplus V$.
Conjugation by a lift of complex conjugation acts on it as

$$
 (x,y)\longmapsto
       \bigl(\epsilon\,\rho(\tau)x,-\epsilon\,\rho(\tau)y\bigr).

$$
Choose a translation $g=(x,y)$ with $x\ne0$ in the
$\epsilon$-eigenline of $\rho(\tau)$, and $y\ne0$ in its
$-\epsilon$-eigenline. For $b=\tau g$, the translation of $b^2$
is then $(2x,2y)$, which has both components nonzero.

Chebotarev supplies a good rational prime $\ell$, outside any
specified finite set, with Frobenius conjugate to $b$. It is inert
in $H$, and its image on $V$ is conjugate to $\rho(\tau)$, so
(3) holds. At the unique place $\lambda\mid\ell$, Frobenius over
$H$ is $b^2$. Evaluation of unramified cocycles gives

$$
       \operatorname{loc}_\lambda(\kappa_1)\ne0,\qquad
       \operatorname{loc}_\lambda(\kappa')\ne0.                   \tag{12}

$$
This reproduces the first-layer instance of Jetchev's Lemma 5.1.
His following Remark 2 explicitly explains why the Chebotarev
argument can use absolute irreducibility instead of surjectivity.

## 5. The single nonzero local pairing

Take $\ell$ from (12). By (5),
$\operatorname{loc}_\lambda(\kappa_\ell)\ne0$, and
$\kappa_\ell$ has sign $-\epsilon$.
The two global classes $\kappa_\ell,\kappa'$ have zero local
Tate pairing at every place except possibly $\lambda$:

* at $v,\bar v$, their conditions are $\mathcal F_0$ and
  $\mathcal F_0^*$;
* at all other finite places different from $\lambda$, they both
  satisfy the self-dual Kummer condition;
* the archimedean groups vanish for odd $p$.

At $\lambda$, $\kappa'$ is unramified and $\kappa_\ell$ is
transverse. Since $\operatorname{Fr}_\ell$ has eigenvalues $1,-1$
on $V$, each sign of the unramified and transverse spaces is
one-dimensional. Both full spaces are self-orthogonal, their sum
is $H^1(H_\lambda,V)$, and the opposite signs are orthogonal.
Consequently the pairing between the unramified and transverse
lines of the same sign is perfect. Both localized classes are
nonzero of sign $-\epsilon$, so their pairing is nonzero.

This contradicts the global reciprocity law for the sum of the
local Tate pairings. The contradiction proves (1)–(2).

## 6. Exact consequence for the original route

At a split multiplicative pole $q\ne p$ of an actual curve $C$,

$$
                        c_q(C/\mathbf Q)=-v_q(j(C)).

$$
If the original attained depth $p^a$ divides this valuation, then
the theorem gives $y_H\in pC(H)$ for every auxiliary $H$ satisfying
the hypotheses. Thus a proposed first-layer consumer requiring a
nonzero local image of this basic $y_H$ modulo $p$ cannot be
certified on this split-pole branch: the global point already has
zero image in $C(H)/pC(H)$.

This statement does not imply $p^a\mid y_H$ globally, does not claim
the full Tamagawa product divides a Heegner index, and does not
bound an original exceptional $p$. It leaves the branches in
which all rational Tamagawa numbers are $p$-units, including
nonsplit multiplicative poles. At such a pole the smooth norm-one
torus may still have $p$-torsion, while the rational component
group has order at most two; (9) then has no nonzero quotient.

The closest previous registration is
[R2112, strict-pole Heegner consumers, §6](R2112-heegner-strict-pole-consumers.md).
It used the connected geometric reduction lemma, and explicitly
did not use Jetchev's full-image global theorem. The present
first-layer argument supplies the additional global implication
under the stated prime-to-$p$, absolutely irreducible image
hypotheses. It is a proof of the boundary of that method and of
the newer basic-point primitivity test. It is not a reduction of
the unresolved full Serre-uniformity quantifier.


For the actual rotation pair $C,C'=C^{(\chi_K)}$, suppose both curves are good at $p$ and each has a basic Heegner trace which is nonzero modulo $p$ over an auxiliary field satisfying the hypotheses (the two auxiliary fields may differ). Then every pole at which $C$ is multiplicative must split in $K$, and $C$ must be nonsplit multiplicative there. Indeed at a $K$-inert multiplicative pole the unramified rotation twist switches splitness, so one of the curves has Tamagawa number divisible by $p$; at a $K$-split multiplicative pole both have the same splitness. Each alternative with a split member contradicts (2). Poles at which both curves are additive are outside this corollary: their rational component groups are of order at most four. This further limits where a two-basic-point primitive test can operate, without asserting that a surviving pair of primitive traces exists.
