# Simultaneous reconstruction and the total exceptional depth at every true pole from one standard binary line

Use $Y=X_{\rm ns}^+(p)\times_{X(1)}X_0(2)$ with normalization, $r:Y\to X_{\rm ns}^+(p)$, and a normalized newform $f$ of exact level $2p^2$ with trivial character, fundamental nonsplit cuspidal type at $p$, split Steinberg at two and $w_{p^2}=+1$. Write $M=K_f$, $g=[M:\mathbf Q]$ and let $A$ be the optimal quotient of $J_Y$ for this orbit. Put
$$
       B(y)=\varphi([3y-r^*r(y)])\qquad(\varphi:J_Y\longrightarrow A).
$$
Let $F$ be a non-Galois cubic field with normal closure $L$. Fix a nontorsion trace-zero point $P\in A(F)$ with conjugates $P_i$. Suppose the standard multiplicity in $A(L)\otimes\mathbf Q$ is one over $M$, as for a nonzero [cubic CM comparison](R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection.md). We consider original exceptional curves with these three binary lines and their actual $p$-marking, $p>67$. Identify the three labels with the three embeddings of $F$ equivariantly. All estimates below are necessary conditions.

For a true pole $q$ write $m_q=-v_q J$, $b=m_q/(2p)$. Then $q\ge2p-1$, $q\equiv\pm1\bmod p$ and $b\in\frac12\mathbf Z_{\ge1}$ by the Tate condition. Use $v_q(q)=1$. In a chosen embedding into $\mathbf C_q$, let $i$ be the multiplicative binary line and $j,k$ the other two. For every embedding $\eta:M\hookrightarrow\mathbf C_q$ put
$$
 D_{\eta,i,j,k}=
   \frac{\log_\eta P_i}{\log_\eta(P_j-P_k)} ,                       \tag{1}
$$
where $\log_\eta$ pairs with any one nonzero algebraic eigen-differential for $\eta$. These are nonzero and finite by the independence of the two conjugate logarithms [in a common coefficient slot](R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding.md). Their valuations are determined at finite precision. None of the ratios (1) is assumed algebraic.

**Theorem.** There are explicitly computable nonnegative numbers $\delta_{q,\eta}$ depending only on the local type, satisfying
$$
 \sum_{q\ge2p-1}\frac1g\sum_\eta\delta_{q,\eta}\log q
              \ \le\ (p-1)\log\frac{p(p+1)}{p-1}.                  \tag{2}
$$
For each of the finitely many cusp choices and orderings there are computable nonzero algebraic leading coefficients $u_\eta,v_\eta$ of the two cusp expansions. If $2b>\delta_{q,\eta}$ then
$$
             \boxed{\displaystyle b=v_q\big(2v_\eta D_{\eta,i,j,k}
                                                   /u_\eta\big).}  \tag{3}
$$
In fact the same right-hand argument determines the entire parameter $z$ with $J=j(z^{2p})$ by a convergent inverse series on the indicated range. The values of $z$ obtained from every applicable $\eta$ must coincide, and the equations at all other embeddings must hold as well.

The true poles where no embedding is applicable have total mass
$$
       \sum_{q:\,2b\le\min_\eta\delta_{q,\eta}}m_q\log q
                   \ \le\ p(p-1)\log\frac{p(p+1)}{p-1}.             \tag{4}
$$
At any candidate prime an upper bound valid for each $\eta$ independently is
$$
     b\le\max\{\delta_{q,\eta}/2,\ v_q(2v_\eta D_{\eta,i,j,k}/u_\eta)\}.
                                                                    \tag{5}
$$
This gives a finite pole-depth test even where $q$ divides the index of a Hecke order. Outside the support of one explicit integer depending only on $p$, every embedding reconstructs the same parameter. In particular the depth is read just from $v_q(D_{\eta,i,j,k})$ there.

## 1. A finite character denominator

Put $n=p+1$, $G=\mathrm{PGL}_2(\mathbf F_p)$, and take $T$ a nonsplit torus of order $n$, $U$ a unipotent subgroup of order $p$. In the dimension $p-1$ cuspidal representation $V_\theta$ attached to a primitive character $\theta$ of $T$, take the averaging projector $e_T$ and the character projectors $e_\psi$ for nontrivial characters $\psi$ of $U$. All these projectors have rank one. Indeed the restriction to $T$ is regular minus $\theta,\theta^{-1}$, and on $U$ the character is $-1$ off the identity. The normalizer fixes the $T$-invariant line since the reflection acts there by $-\theta(\delta)=1$ for the torus involution $\delta$. See the character calculation in [the sign comparison, §3](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md), which works for any odd $p$ here.

Define
$$
  N(\theta,\psi)=\operatorname{tr}_{V_\theta}(e_\psi e_T),\qquad
  \mathcal N_p=\left|\operatorname{Norm}_{\mathbf Q(\zeta_p,\zeta_n)/\mathbf Q}
                                 (pn N(\theta,\psi))\right| .
$$
All pairs $(T,U)$ are conjugate since $T$ acts transitively on the possible fixed lines of $U$. Changing the identification can permute the nontrivial $\psi$. By the finite cuspidal character formula the values of the character of $V_\theta$ lie in $\mathbf Q(\zeta_n)$ and $pnN$ is integral. In a complex unitary realization both projectors are orthogonal, so $N\ge0$. Summing over $\psi\ne1$ gives one. All these values are conjugate over $\mathbf Q(\zeta_n)$ by independence of the two root-of-unity fields, so none vanishes. Arithmetic-geometric mean over the $p-1$ characters, separately for each primitive $\theta$, gives
$$
       1\le\mathcal N_p\le
        \left(\frac{pn}{p-1}\right)^{(p-1)\varphi(n)} .             \tag{6}
$$
The norm is independent of all primitive choices.

At $q\ge2p-1$ fix a local embedding of the cyclotomic fields and let $\theta_\eta$ denote the local type belonging to $\eta$, up to inversion. Set
$$
              \delta_{q,\eta}=\max_{\psi\ne1}v_q N(\theta_\eta,\psi).
$$
They are nonnegative since $q\nmid pn$. The inertial traces in the coefficient field give $\mathbf Q(\zeta_n)^+\subset M$ and each inverse pair of primitive types occurs equally often among the $g$ embeddings. Thus for each $q$
$$
           g^{-1}\sum_\eta\delta_{q,\eta}
                    \le v_q(\mathcal N_p)/\varphi(n).
$$
This proves (2). It also gives
$$
                 \sum_{q\ge2p-1}\max_\eta\delta_{q,\eta}\log q
                  \ \le\ \tfrac12\log\mathcal N_p                 \tag{7}
$$
by the repetition of inverse characters.

## 2. The leading functionals on the two cusps

Here we give the integral estimate explicitly. For comparison, [Darmon–Merel, *Winding quotients and some variants of Fermat's Last Theorem*, Lemma 8.2](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=22) concerns the map to a nonzero optimal quotient compatible with the prime-to-$p$ Hecke operators. Our optimal orbit quotient satisfies these hypotheses as in [the whole-augmentation calculation, §1](R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md). The assertion of formal immersion for an entire quotient would not on its own imply a unit leading term in every coefficient embedding. We do the calculation for each embedding without using such an implication or any first-coefficient identity at a fixed cusp.

Pull back to the compact curve with projective basis level at $p$ and subgroup level at two, retaining its geometric components. At the multiplicative binary cusp of width $p$ write the leading coefficient functional in the Tate parameter $x=Q^{1/p}$, with $Q$ the level-one Tate parameter. For the given embedding, the full projective-level differential space is $V_{\theta_\eta}$ with one copy by the finite cuspidal type at $p$, the Steinberg new line at two and multiplicity one elsewhere. The downstairs differential pulls back to its normalizer invariant line.

Over a sufficiently large finite extension of $\mathbf Q_q$ take the lattice of regular differentials on the good model intersected with this space. The leading coefficient functional on this lattice is primitive. Here are the cusp details, in the same normalization as [the full-level leading functional, §1](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md). At a standard cusp quotient the elliptic curve by the vertical $p$-line, then use the dual followed by the quotient by the original horizontal $p$-line. This is the cyclic $p^2$-chain with source Tate parameter $Q^{1/p}$ and horizontal kernel $\mu_{p^2}$. The original $\mu_2$ is transported to $\mu_2$. Thus the normalized differential of $f^\eta$ on $X_0(2p^2)$ pulls back there to
$$
                       \sum_{d\ge1}a_d(f^\eta)x^{d-1}\,dx .
$$
Its coefficients are integral with $a_1=1$. The differential is integral on the good model of $X_0(2p^2)$ by its expansion and irreducible special fiber. The prime-to-$q$ moduli maps extend at the cusp by the Tate charts and on the elliptic locus by the cyclic marking. Equivalently pull back the invariant differential via the induced map on the good Jacobians. The projective group translates this test to every full-level cusp over infinity, with a unit change of parameter. These constructions use $q>3$, $q\nmid 2p$.

The stabilizer $U$ acts on $x$ by a faithful character. Consequently the leading functional extracts one $\psi$-line. On that line choose an integral vector of unit leading coefficient by projecting a primitive test vector, using $q\nmid p$. The identity
$$
                  e_\psi e_T e_\psi=N(\theta_\eta,\psi)e_\psi
$$
shows that projecting this vector by $e_T$ gives a normalizer invariant vector whose leading coefficient has valuation at most $\delta_{q,\eta}$. Thus a primitive generator of the normalizer line in the full integral lattice has leading valuation between zero and $\delta_{q,\eta}$. The lattice and generator may be taken over a finite local coefficient ring. Integrality and the leading estimate pass to the downstairs expansion, since the extra full-level marking map at this cusp has unchanged width and is étale. For the other binary cusp apply $w_2$ first. It acts by minus one on the differential, preserves the full projective integral lattice by the prime-to-$q$ isogeny, and changes a uniformizer by a series of unit linear coefficient. The same bounds therefore hold for this **one normalization** at both cusps. The ratio of their leading coefficients is independent of the local scalar normalization, and is algebraic using algebraic cusp parameters and the original eigen-differential.

## 3. The two local series

At the original pole let $Q$ be the Tate parameter. There is one multiplicative branch, with parameter $z^2$, and two other branches, with parameters $z,-z$, where $z^{2p}=Q$. Fix compatible choices of the roots in the cusp charts. This is the normalization of the two Tate covers of widths $p$ and two, as in §2 of the whole-augmentation calculation. The latter two points are on the same cusp chart. The local parameters in these exact Tate conventions differ from any other integral parameters by series with unit linear coefficient. Since $f$ is $2$-new the pullback of the eigen-differential via $B$ is three times its pullback via the based Abel quotient. Integrate the normalized differential of §2 at the two cusps with zero constant, writing
$$
       U(X)=\sum_{d\ge1}u_d X^d/d,\qquad
       V(X)=\sum_{d\ge1}v_d X^d/d,\qquad
       u_\eta=u_1,\quad v_\eta=v_1 .
$$
Here the coefficients before integration are integral and the first coefficients have valuations at most $\delta_{q,\eta}$. These series give the actual abelian logarithms of the cusp differences by integration in the good formal group. Cuspidal corrections have zero logarithm by Manin–Drinfeld. More explicitly $B$ on each cusp is the image of a degree-zero cuspidal divisor, so its constant has zero logarithm too.

By standard multiplicity one the triples of actual and reference points are proportional over $M$ modulo torsion: the space of equivariant maps from the standard representation is a line. Applying the same eigen-differential gives, even if the actual multiple were zero,
$$
                      U(z^2)=D_{\eta,i,j,k}\big(V(z)-V(-z)\big).
                                                                    \tag{8}
$$
This equality requires no divisibility estimate on the global multiple.

## 4. Exact recovery on the leading range

Assume $2b>\delta_{q,\eta}$. Put
$$
          K(z)=\frac{2v_\eta}{u_\eta}\frac{U(z^2)}{V(z)-V(-z)}
           =z\,\frac{1+\sum_{d\ge2}u_d z^{2d-2}/(d u_\eta)}
                     {1+\sum_{d\ge3,\ d\ {\rm odd}}v_d z^{d-1}/(d v_\eta)} .
$$
On the closed disc $v_q(z)\ge b$, both tails inside the fraction have Gauss valuation at least $2b-\delta_{q,\eta}>0$. Indeed $b\ge1/2$ and the higher powers absorb $v_q(d)$, using $q\ge2p-1$. After scaling this disc to radius one, the series for $K$ with the same output scaling is the identity plus a series all of whose coefficients have positive valuation bounded away from zero. It is therefore an isometry and a bijection of the disc by contraction. In particular (8) gives (3) and a unique possible nonzero $z$ in the leading range. Once the valuation of the argument is computed, inversion proceeds by iteration on that disc. All cusp choices, the multiplicative index and the order of the other two indices give finite lists. Changing the compatible Tate roots only permutes the lists.

Thus a failure of any simultaneous equation at any finite precision eliminates that entry. This does not assert that agreement to a given precision suffices to certify a rational invariant. Equations (4) and (5) follow immediately from (2) and the complementary range $2b\le\delta_{q,\eta}$.

Even without the leading inequality one gets a zero count for (8) at each fixed choice. Normalize the two scalar multipliers $1,-D_{\eta,i,j,k}$ to have minimum valuation zero, divide the difference by $z$ and put $z=\sqrt q\,x$. The even and odd branches give disjoint parities of powers of $x$. At least one of the first two coefficients has valuation at most $\delta_{q,\eta}+1/2$, while the coefficient of degree $s$ has valuation at least $s/2-v_q(s+1)\ge s/3$. Thus the number of candidates with $v_q(z)\ge1/2$ is at most $\lfloor3\delta_{q,\eta}+3/2\rfloor$ by Strassmann. This counts roots also over the completed algebraic closure.
