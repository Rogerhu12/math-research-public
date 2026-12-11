# Small division points and the total pole mass with trivial Poincaré pairing

Here is a way to count all the residue directions of a fixed divisor together. The argument uses the Poincaré line bundle on a fixed abelian variety. The two division points may vary, as may the field of the actual point. A repeated-root argument on the base curve is needed to make the auxiliary evaluation nonzero.

## 1. A height inequality on a family of line bundles

Let $C/\mathbf Q$ be a smooth projective geometrically connected curve, $j:C\to\mathbf P^1$ finite and $D$ a nonempty finite set of algebraic points of $C$. Take a polarized abelian variety $A/\mathbf Q$ with a symmetric rigidified ample line bundle. Write $\mathscr P$ for the resulting Poincaré bundle on $A\times A$, namely the rigidified bundle obtained by pulling the ample bundle back by addition and dividing by its two individual pullbacks. Fix two maps $U,V:C\to A$ taking every member of $D$ to zero.

For $T=(P,Q)\in A^2(\overline{\mathbf Q})$ use the degree-zero line bundle on $C$
$$
       \mathcal L_T(y)=
           \big(\mathscr P(P,V(y))\otimes
                          \mathscr P(U(y),Q)^{-1}\big)^{\otimes2}.
                                                                    \tag{1}
$$
The bundle has a specified unit section at every point of $D$ by rigidification. Equip it with the canonical metrics induced from the abelian variety. For clarity, these are formed by taking the unique rigidified metric for which the bundle isomorphism $[2]^*\mathscr H\simeq\mathscr H^{\otimes4}$ on the original symmetric ample bundle is an isometry. Existence and uniqueness follow by contraction on the logarithms of continuous metrics at each place, starting with adelic model metrics. At good places where the rigidified bundle extends symmetrically on the abelian scheme the model metric already satisfies this equation by the theorem of the cube. The same uniqueness makes all rigidified isomorphisms of the resulting symmetric bundles under group homomorphisms isometric. Indeed the discrepancy of two such metrics is bounded and its logarithm is multiplied by four under doubling. See also [de Jong and Shokrieh, §5](https://www.cambridge.org/core/journals/compositio-mathematica/article/faltings-height-and-nerontate-height-of-a-theta-divisor/EEEA4CD22A6248EAC82F11C339C6F6F1).

Let $x\in C(K)\setminus D$ and $T\in A^2(K)$ with $[K:\mathbf Q]\le6$, and let $z$ be a nonzero vector in $\mathcal L_T(x)$ defined over $K$ with norm one at every place. Suppose $\mathcal L_T$ is nontorsion in $\operatorname{Pic}^0(C_{\overline{\mathbf Q}})$. At finitely many rational primes $q$ choose one place over each, extending further to a fixed number field of definition for $D$ if necessary. Assume good models of the curve, abelian variety, maps and rigidified bundles at these primes. Suppose $(x,z)$ is congruent to $(d_q,1)$ for some $d_q\in D$ to depth $a_q>0$ in the total space of this line bundle with the same parameter $T$. Depth uses $v_q(q)=1$. In particular $x$ is congruent to $d_q$ to that depth. All model hypotheses here hold for the modular application below.

**Lemma.** For every $\epsilon>0$ one has
$$
         \sum_q a_q\log q
              \le\epsilon h(j(x))+
                    C_\epsilon(1+\widehat h(P)+\widehat h(Q)),      \tag{2}
$$
where the constant depends only on the fixed geometric data and $\epsilon$. No nonvanishing assumption on a chosen auxiliary polynomial at $x$ is necessary.

*Proof.* Work over a fixed number field $E$ containing the fields of definition of all the points in $D$. Let $\mathscr B=j^*\mathcal O_{\mathbf P^1}(b)$, with $b$ fixed and $d=\deg\mathscr B>2g_C$. Give it the pullback of the ordinary projective metric. Choose $m>d$ large and then $k$ large with
$$
            (k+1)(d+1-g_C)>|D|m(m+1)/2.
$$
By Riemann–Roch and the two-variable jet count we have a nonzero polynomial on the total line bundle of the form
$$
          F(y,Z)=\sum_{i=0}^k s_i(y) Z^i,
            \qquad s_i\in H^0(C,\mathscr B\otimes\mathcal L_T^{-i}),
                                                                    \tag{3}
$$
valued in $\mathscr B$, vanishing to order at least $m$ at each $(d',1)$ with $d'\in D$. Here $Z$ denotes the variable vector of the line, not a scalar chosen in a fixed trivialization.

We give the uniformity details for these choices. The $\mathcal L_T$ are fibers of a line bundle on $C\times A^2$ by (1). The spaces of sections of each summand form vector bundles on $A^2$ by cohomology and base change, since $d>2g_C$ and $H^1=0$. The jet evaluations form a morphism to a bundle of the stated jet rank. Stratifying by rank, and choosing local frames, gives a finite locally closed cover of $A^2$ over $E$ on each piece of which one algebraic choice of (3) is nonzero on every fiber. Take the pieces reduced. Refining further, each is a principal open of its projective closure in a fixed projective embedding of $A^2$. Multiplying every coefficient on a piece by one common power of the defining homogeneous polynomial of the open extends the sections to the closure twisted by a fixed power of $\mathcal O_{A^2}(1)$, by clearing poles. This changes neither the zero conditions nor the order of any root on the open. All jet identities extend to the closure by density.

The same extended coefficients are integral over the good models after multiplication by one constant of $E^\times$ on each piece. Indeed take scheme-theoretic flat closures over the ring of good places, extend the line bundles using the indicated models and clear the finitely many remaining vertical denominators of the sections. The jet identities still hold, since the relative jets at the specified sections are locally free over the flat parameter closure. If needed one may start over a localization and extend at the remaining good primes individually by that same denominator clearing. Thus these claims include points whose reductions leave the locally closed piece. At the finitely many other places, the metrics of the extended sections on the projective closure are bounded. This last bound uses compactness of the analytic projective space, or its nonarchimedean analytification. All these choices are fixed once $b,m,k$ are fixed.

We next bound the number of vertical differentiations needed for a nonzero value. On the ruled surface $\mathbf P(\mathcal O_C\oplus\mathcal L_T)$ the zero and infinity sections are disjoint with self-intersection zero and are numerically equivalent, since $\deg\mathcal L_T=0$. Any horizontal irreducible curve distinct from them must meet the zero section. Otherwise its normalization is a finite cover of $C$ avoiding both sections and the pullback of $\mathcal L_T$ has a nonvanishing section. Taking norms makes $\mathcal L_T$ torsion, a contradiction. Homogenize (3) and remove any zero and infinity components. The total intersection number with the zero section is $d$, since the bundle restricts there to $\mathscr B$ up to a degree-zero twist. Each nonboundary horizontal component therefore has multiplicity at most $d$. Characteristic zero makes its generic projection separable. It follows that on the generic fiber above $C$ every nonzero finite root of (3) has multiplicity at most $d$.

For each fixed piece the set of pairs $(T,y)$ where some nonzero finite root has multiplicity greater than $d$, including an identically zero polynomial at that fiber, is constructible. Use the simultaneous vanishing of the first $d+1$ Euler derivatives $(Z\partial_Z)^iF$ for $0\le i\le d$ and project from the punctured bundle. For any $T$ in the lemma this set is finite over that $T$ by the preceding paragraph. Its image in $A^2\times\mathbf P^1$ by $j$ is constructible too. Write the latter as a finite union of locally closed sets using bihomogeneous equations and inequations. At any point of such a finite fiber some defining equation must remain a nonzero polynomial on $\mathbf P^1$ after specialization at $T$, since otherwise any nonempty piece of that fiber would contain an open set. The elementary height bound for a root therefore gives
$$
             h(j(y))\ll_{b,m,k}1+\widehat h(P)+\widehat h(Q).
                                                                    \tag{4}
$$
This also handles zeros of all coefficients in the fiber. In this exceptional case bound the entire sum of contact depths by $O(1+h(j(x)))$ provided $x$ is not itself one of the designated points of $D$. For instance use a fixed projective embedding of $C$ and, for each such $d'$, a linear form zero at $d'$ and nonzero at $x$ from a fixed finite list, applying the product formula with height comparison for $j$.

Outside (4), one Euler derivative $G=(Z\partial_Z)^iF$, $i\le d$, is nonzero at $(x,z)$. It still vanishes to order at least $m-d$ at every designated point. It has the same coefficient estimates, since the Euler operator just multiplies coefficients by integers. Evaluating the extended section and taking its adelic height yields
$$
      \frac{m-d}{6[E:\mathbf Q]}\sum_q a_q\log q
          \le b h(j(x))+O_{b,m,k}(1+\widehat h(P)+\widehat h(Q)).
                                                                    \tag{5}
$$
Indeed the selected places give the stated lower bounds for minus the log norm of this nonzero vector, with local degree at least one over a field of degree at most $6[E:\mathbf Q]$. Away from them the norm is at most one at the good integral places, and uniformly bounded at the rest, because $z$ has norm one. The evaluated vector is in the line $\mathscr B(x)$ tensored with the fixed parameter twist. Its total height is $b h(j(x))$ plus the height of that twist. Taking $m$ sufficiently large gives (2). $\square$

## 2. The fixed curve for the binary problem

Use the notation of [the split reduction kernels](R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles.md) with full $O=\mathcal O_M$ action. Take for $C$ the nonsplit normalizer curve with all three binary labels ordered, and $D$ its cusps. This is the normalized product with $X(2)$, geometrically connected by independence of the full levels $2$ and $p$ on $\mathrm{SL}_2$ by the Chinese remainder theorem. The three label maps give $B_i$ as morphisms on $C$. Take
$$
                U=2tc B_1,\qquad V=2tc(B_2-B_3).
$$
Here $c$ kills all cusp images, and $t$ kills torsion over degree at most six. Thus $U,V$ vanish on $D$. These data have good models at the true poles, by the prime-to-residue-characteristic level structures and the Néron property. At a true pole $q$ our actual $x\in C(L)$, $j(x)=J$, is at depth $b_q=-v_q(J)/(2p)$ from a cusp, since with all three binary labels the Tate width is $2p$. See [the mixed Tate charts, §2](R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md). In particular $U(x),V(x)$ vanish modulo that depth.

For every pair of nontorsion points $P,Q$ the line bundle (1) is nontorsion. The transposition of the last two labels fixes $U$ and negates $V$. Taking the ratio of (1) with its pullback by this transposition gives the fourth power of $V^*\mathscr P(P,-)$ up to inversion. The map $V$ induces a surjection of the Jacobian onto $A$: it is defined over $\mathbf Q$, nonconstant by the nonzero actual value and its zero cuspidal value, and $A$ is $\mathbf Q$-simple. Thus the dual map has finite kernel, while the polarization sends $P$ to a nontorsion point.

Keep the saturation ideal $\mathfrak s$ and write $N=\mathrm N\mathfrak s$, $H=\widehat h(B_1(x))$. Use the same maps $Z_X,Z_W$ as in the kernel result. For all $q$ we may take the reduction kernel $K_q$ with values in $A(\overline{\mathbf F}_q)$ using the selected place of $L$, including the nonsplit cases. For $\mathfrak l\mid\mathfrak s$ put $n_\mathfrak l=v_\mathfrak l(\mathfrak s)$ and let $\kappa_{\mathfrak l,q}$ be the $O_\mathfrak l$-length of the $\mathfrak l$-part of $K_q$. Define
$$
       \mathfrak b_q=
          \prod_{\mathfrak l\mid\mathfrak s}
            \mathfrak l^{\min(n_\mathfrak l,\kappa_{\mathfrak l,q})}.
$$
The kernel at a residue prime above $q$ has length at least $n_\mathfrak l$ by the determinant and specialization argument of the split kernel result. At split poles we have the stronger explicit conclusion that Frobenius acts as the identity on
$A[\mathfrak s/\mathfrak b_q]$ by that same Smith calculation.

**Theorem.** For every ideal divisor $\mathfrak a\mid\mathfrak s$ and every $\epsilon>0$,
$$
        \boxed{\displaystyle
          \sum_{q:\ \mathfrak a\mid\mathfrak b_q} b_q\log q
                 \le \epsilon h(J)+
                        C_\epsilon\left(1+\frac H{(\mathrm N\mathfrak a)^{2/g}}\right)
                           + \log(C_M\,\mathrm N\mathfrak a) .}     \tag{6}
$$
Here $g=[M:\mathbf Q]$, $C_M$ depends only on $M$ and $C_\epsilon$ only on the fixed modular, height and coefficient data and $\epsilon$. In particular there is no factor counting the possible residue directions. Unlike a separate bound for one fixed kernel, (6) counts a length defect even if the kernel changes at every prime.

## 3. The two small lifts and their canonical comparison

Write $D_M$ for the field discriminant. Choose $0\ne\alpha\in\mathfrak a$ with
$$
          \|\alpha\|_\infty\le D_M^{1/(2g)}(\mathrm N\mathfrak a)^{1/g}
$$
by Minkowski. Thus $(\alpha)=\mathfrak a\mathfrak h$ with $r=\mathrm N\mathfrak h\le\sqrt{D_M}$. Also each real absolute value of $\alpha$ is at least $D_M^{-(g-1)/(2g)}(\mathrm N\mathfrak a)^{1/g}$, by its norm. We have $r/\alpha\in\mathfrak a^{-1}\subset\mathfrak s^{-1}$. Put
$$
          P=Z_X(r/\alpha),\qquad Q=Z_W(r/\alpha).
$$
These are in $A(L)$ and satisfy exactly
$$
       \alpha P=rU(x),\qquad \alpha Q=rV(x),\qquad
       \widehat h(P)+\widehat h(Q)\ll_A H(\mathrm N\mathfrak a)^{-2/g}.
                                                                    \tag{7}
$$
We have used $O$-linearity after clearing torsion, the operator norm on the real height space and $\widehat h(W)=3H$.

Apply the lemma with the maps $rU,rV$ in place of $U,V$. Only boundedly many map pairs occur. The Rosati involution fixes $\alpha$, so there is a canonical rigidified identification on $A\times A$
$$
                 \mathscr P(P,\alpha Q)\simeq
                               \mathscr P(\alpha P,Q).              \tag{8}
$$
This follows from the universal rigidified Poincaré bundle and the definition of the dual homomorphism. In particular it is compatible with addition in each variable, with the two rigidifications, and with moving another commuting self-adjoint endomorphism between variables. Each compatibility also follows by uniqueness of rigidified isomorphisms of the line bundles on the corresponding product. This construction works over the good abelian scheme as well. The square of the isomorphism or its inverse in (8) gives a specified vector $z$ in (1) at $x$ for the new maps by (7), of norm one at every place since (8) is an isometry.

We detail its specialization at a true pole. Trivializing the two sides of (8) by the rigidifications on $\ker\alpha\times\ker\alpha$ gives the usual pairing for the isogeny and the polarization, or its inverse. We need only the following elementary properties. It is multiplicative in each variable, is balanced over $O$ and is inverted by interchanging the variables. The first two properties are the compatibilities just noted and the third uses symmetry of $\mathscr P$ and uniqueness after interchanging variables in (8). Its square is therefore alternating, and all its values on $\ker\alpha$ have order dividing $|\mathrm N_{M/\mathbf Q}\alpha|$, since this integer kills the kernel. These assertions apply over arbitrary quotients of the good local ring. In particular the squared pairing on a rank-two $O/\mathfrak l^d$-module is one on any pair whose determinant is zero in that ring: expand on two generators, move coefficients across by balance, and use that $e(au,u)=1$. For the last identity before squaring, balance and skew symmetry give a value with square one. Distinct primary parts are orthogonal by balance.

At the chosen place above $q$, reduce to the residue field first. For $\mathfrak l\nmid q$ put $n=n_\mathfrak l$, $a=v_\mathfrak l(\mathfrak a)$ and $d=v_\mathfrak l(\alpha)\ge a$, using zero exponents if necessary. The map on the $\mathfrak l$-part of the source of $\Phi_q$ is a two by two matrix modulo $\mathfrak l^n$ in torsion bases. Its determinant is divisible by $\mathfrak l^a$ whenever $\mathfrak a\mid\mathfrak b_q$, by Smith reduction and the definition of kernel length. To see the effect on the reductions of $P,Q$, choose compatible bases of the geometric $\mathfrak l$-power torsion. The two columns on denominator $\mathfrak l^n$ are the values on the two copies of $\varpi^{-n}$. Restriction to denominator $\mathfrak l^a$ reads the same columns modulo $\mathfrak l^a$ in the corresponding bases, because the input is multiplied by $\varpi^{n-a}$. Replacing $\varpi^{-a}$ by $r/\alpha$ just multiplies by an integral local scalar. In $\mathfrak l^d$-torsion both columns acquire the additional factor $\varpi^{d-a}$. Thus their determinant is divisible by $\mathfrak l^{a+2(d-a)}$, hence zero modulo $\mathfrak l^d$. For $a=0$ both columns are zero. At $\mathfrak l\mid q$ the pairing on this primary part is already one in the residue field because a field of characteristic $q$ has no nontrivial roots of unity of $q$-power order. This proves that the specialized $z$ is one for every prime counted by (6).

Modulo depth $b_q$, the two points $P,Q$ are still in the kernel of $\alpha$, by (7) and the exact cusp contacts. Hence under the rigidifications $z$ is a root of unity of order dividing $|\mathrm N\alpha|$ modulo this depth, with residue one. On a local field of ramification index at most six, the logarithm on principal units preserves valuations since $q-1>6$. The cusp field is unramified here. Lifting the unit arbitrarily and raising to the indicated order now shows that $z$ equals one modulo depth at least $b_q-v_q(|\mathrm N\alpha|)$ when this is positive. The same comparison holds in the line bundle, since the base point is congruent to the cusp to depth $b_q$ and the identifications used were the rigidifications on those same zero images.

Applying (2), then restoring at most $\log|\mathrm N\alpha|\le\log(\sqrt{D_M}\,\mathrm N\mathfrak a)$ of lost depth, proves (6).

## 4. Almost all the saturation at split poles

The norm bound $N\ll_A H^{g/2}$ follows from the degree-six nontorsion height lower bound and Minkowski on $\mathfrak s^{-1}$, as in [the saturation estimate](R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles.md). Further $H\ll_A1+h(J)$ by height comparison on $C$. Put $\mu_q=b_q\log q$. Since $\sum_q\mu_q\le h(J)/(2p)$, (6) gives
$$
     \sum_q\mu_q\log\mathrm N\mathfrak b_q
                = o_A\big(h(J)\log N\big)
                  \qquad (N\ \text{large with fixed quotient data}). \tag{9}
$$
Here is the precise tolerance argument. Write $\log\mathrm N\mathfrak b_q$ as the sum of $\log\mathrm N\mathfrak l$ over prime powers $\mathfrak l^a\mid\mathfrak b_q$, $a\ge1$. For those prime powers with norm at most a fixed $B$, bound the total retained contribution by $O_{B,M}(h(J))$. For the rest apply (6) to each prime power divisor of $\mathfrak s$. Their weights sum to at most $\log N$, so their total is at most
$$
      \big(\epsilon h(J)+C_\epsilon(1+H B^{-2/g})+
                       \log(C_M N)\big)\log N .
$$
Take $\epsilon$ small first, then $B$ large and finally the threshold for $N$ large. This proves (9) in quantitative threshold form.

Thus on any set of split true poles carrying at least $\delta h(J)$ mass for fixed $\delta>0$, all but a fraction tending to zero of that mass has Frobenius equal to one on $A[\mathfrak d_q]$ with $\mathrm N\mathfrak d_q=N^{1-o_A(1)}$, taking $\mathfrak d_q=\mathfrak s/\mathfrak b_q$. In particular $\mathfrak d_q^2\mid(q+1-a_q(f))$, so $(\sqrt q+1)^{2g}\ge N^{2-o_A(1)}$ there. This conclusion no longer depends on the entropy of the residue directions. The constants depend on the modular quotient, and saturation need not be large without further information.
