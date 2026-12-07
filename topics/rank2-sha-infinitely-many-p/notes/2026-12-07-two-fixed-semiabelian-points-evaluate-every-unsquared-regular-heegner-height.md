# Two fixed semiabelian points evaluate every unsquared regular Heegner height

Use the original $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, its quadratic character $\eta$, the rational basis $P_1,P_2$ and the anti-invariant point $P_-$ of the [unsquared regular-prime theorem](2026-12-07-the-exact-unsquared-heegner-height-at-a-regular-inert-prime.md). In this note $p$ is outside the fixed exceptional set of that theorem, $q=p^j$, $R=\mathbf Z/q$. For every good inert $d$ prime to $7\cdot389p$, $q\mid d+1$, $p\nmid a_d$, we give a formula in a single algebraic group, fixed before either prime is chosen. No splitting condition at $p$ or at the bad primes is needed.

Let $D=\operatorname{Res}^1_{K/\mathbf Q}\mathbf G_m$. Define $G$ by Cartier duality of the 1-motive
$$
          [\,\mathbf Z(\eta)\longrightarrow E^\vee,\ 1\longmapsto-P_-\,]
$$
using the principal polarization and the Weil pairing $e$ of the regular-prime theorem. Its dual is $[0\to G]$ with $1\to D\to G\to E\to0$. Fix the character $1$ over $K$; thus $D_K=\mathbf G_m$, and rational conjugation acts by ordinary field conjugation followed by inversion on this coordinate. We construct points $Q_i\in G(\mathbf Q)$ over $2P_i$ below.

Put $N=d+1$, $m=\#E(\mathbf F_d)=N-a_d$, and set
$$
          t_i(d)=[m]\overline{Q_i}\in D(\mathbf F_d)
                   =\ker(\mathbf F_{d^2}^\times\to\mathbf F_d^\times).
\tag{1}
$$
For the original circle character $\chi=\chi_d$ and $t\in D(\mathbf F_d)$ define
$$
 C_{d,q}(t)=\iota_q\operatorname{inv}_{K_d}
       \big(\chi_d\cup\operatorname{ur}(t^{N/q})\big).
\tag{2}
$$
Here $\operatorname{ur}(\zeta)$ is the unramified $\mu_q$-valued character sending arithmetic Frobenius of $K_d$ to $\zeta$ in the canonical unramified identification with residue roots. Since $q\mid N$, $\mu_q$ is constant at $K_d$ and (2) induces an isomorphism $D(\mathbf F_d)/q\to R$ by tame local duality. Use the same circle generator for $D_d$ and $\chi_d$. Then
$$
 a_dh_d(P_i,P_-)=C_{d,q}(t_i(d)),\qquad
 v_d=\mu_p\{C_{d,q}(t_1(d))P_2-C_{d,q}(t_2(d))P_1\}\pmod q.
\tag{3}
$$
In particular the right side uses reductions of two fixed rational points of a single semiabelian surface. It still includes the original integral Heegner scalar $\mu_p$.

## The integral points

Over $\mathcal O_K$ the Néron model $\mathscr E$ has connected fibers: $E$ has reduction $I_1$ at $389$, unramified in $K$, and good reduction elsewhere. The Poincaré biextension extends canonically over the identity components of the two Néron models, by SGA 7 I, exposé VIII 7.3.2 and IX 1.4. Restricting its appropriate signed fiber at $P_-$ gives the integral model $\mathscr G$ over $\mathcal O_K$, an extension of $\mathscr E$ by $\mathbf G_m$. Equivalently take the fiber whose generic $q$-torsion is the dual calculated below. It is smooth with connected fibers. The unique extension is compatible with the twisted conjugation of $G$. Each fiber at $P_i$ is a $\mathbf G_m$-torsor on $\mathcal O_K$, hence trivial because this ring is principal. Choose an integral lift $R_i$ and put $Q_i=R_i+cR_i$, where $c$ is the rational Galois action on $G$. This is a rational point above $2P_i$ integral in the specified model at all places of $K$. In fact it is independent of the lift: changes by $\mathcal O_K^\times=\{\pm1\}$ have twisted norm one. At a good inert $d\ne7$ its reduction is rational in the unramified descended model.

## Cochains of the fixed extension

Use additive notation for $\mu_q$ in the cochain computations. Write $w(g)=gR_--R_-$ for a $q$-division point of $P_-$. Over $K$, the finite realization of the displayed 1-motive has coordinates $(v,k)\in E^\vee[q]\oplus R$ with action
$$
                  (v,k)\longmapsto(gv-kw(g),k).
$$
This follows by using $-R_-$ for the lift of the lattice generator. The finite realization of its dual is the Cartier dual via the 1-motive Weil pairing (Harari–Szamuely, §1, formula (3)). Pair $(s,t)\in\mu_q\oplus E[q]$ with $(v,k)$ by $ks+e(t,v)$. Direct dualization now gives the action on $G[q]$:
$$
           g(s,t)=(gs+e(gt,w(g)),gt).
\tag{4}
$$
In particular this convention fixes the otherwise relevant sign of the extension.

Write the Kummer cocycle for $Q_i$ in (4) as $(u,z)$, so $z$ represents the point $2P_i$. Define $f(g)=e(z(g),w(g))$ and $b=u-f$. With the inhomogeneous coboundary $du(g,h)=g u(h)-u(gh)+u(g)$, (4) gives
$$
       du=w\cup_e z,\qquad df=w\cup_e z-z\cup_e w,\qquad db=z\cup_e w .
\tag{5}
$$
The regular height constructed using $z,w$ can be computed, for arbitrary local induced finite plus lifts $(z,z'_v)$ of $z$, by
$$
        h_d(2P_i,P_-)=\sum_v\iota_q\operatorname{inv}_v
                        \big(\chi\cup b-z'_v\cup_e w\big).
\tag{6}
$$
Indeed for a global plus lift $(z,z')$, $dz'=-\chi\cup z$, and $z'\cup_e w-\chi\cup b$ is globally closed. Subtracting its zero sum of local invariants from the defining height after local finite orthogonality gives (6). This is the cochain computation in the [horizontal-reader proof](2026-12-07-simultaneous-horizontal-readers-of-the-two-regular-heegner-heights.md); it does not need its auxiliary Frobenius prescriptions.

## Why every old place, including $p$, contributes zero

For $v\nmid d$, the local fields of $K[d]/K$ are unramified. The norm on the integral points of $\mathscr G$ from any one such completion is surjective. On its connected special fiber this follows by Lang and the cyclic norm formula; successive formal quotients are additive residue spaces and their trace is onto. Lifting successively and taking the limit proves the claim, also when the degree is divisible by $p$ at a place over $p$. Norm a lift to $Q_i$. Its point Kummer, followed by induction and the positive dual-number projection, gives a local lift in
$$
                    G[q]\otimes_R R[\varepsilon]/(\varepsilon^2)
$$
with twist $1+\chi\varepsilon$. Its constant cohomology class is the Kummer of $Q_i$. Alter by a coboundary so its constant cocycle is precisely $(u,z)$. Write its linear coordinates $(u'_v,z'_v)$ in (4). The latter projects to an induced finite plus lift for $z$ by functoriality of the norm. With $f'_v(g)=e(z'_v(g),w(g))$, the full cocycle identity gives
$$
              d(u'_v-f'_v)=z'_v\cup_e w-\chi\cup b .
\tag{7}
$$
Explicitly the coboundary of $u'_v$ evaluated at $(g,h)$ is
$$
 e(w(g),g z'_v(h))-\chi(g)g u(h)+\chi(g)e(w(g),g z(h)).
$$
For $f'_v$ it is
$$
 -e(z'_v(g),g w(h))+e(w(g),g z'_v(h))
       +\chi(g)e(w(g),g z(h))-\chi(g)g f(h)
$$
since $dz'_v=-\chi\cup z$. Subtraction proves (7); thus these terms of (6) vanish. At the complex place there is no contribution.

## Evaluation at $d$

Here both $E(\mathbf F_{d^2})$ and its formal kernel have invertible $q$-multiplication on the respective prime-to-$p$ finite group and pro-$d$ group. Choose a division of $P_-$ in $E(K_d)$, and take a geometric division of $Q_i$ whose projection is the unique division of $2P_i$ in $E(K_d)$. One can make these choices in the original global algebraic division fibers at the chosen place: they are finite étale, and translations by geometric $E[q]$ lift to $G[q]$. Thus $w|_d=z|_d=0$ literally, and $b|_d=u|_d$ is a $\mu_q$-cocycle, unramified since $d$ is good and $d\nmid q$. It is the unique toric coordinate of the Kummer of $Q_i$; the reduction map on prime-to-$d$ torsion is an isomorphism and $E[q]$ has no invariants at $K_d$.

In the residue group $m\overline{Q_i}=t_i(d)$. Consequently $m u(\operatorname{Frob}_{d^2})=t_i(d)^{(d^2-1)/q}$. This can also be read directly by taking a multiplicative $q$th root of $t_i(d)$ in the residue field closure. The $E[q]$ invariants vanish, so passage from this toric Kummer to the semiabelian Kummer has no kernel. Now (6) gives
$$
 2m\,h_d(P_i,P_-)=(d-1)C_{d,q}(t_i(d)).
$$
Since $m\equiv-a_d$, $d-1\equiv-2\bmod q$, both units, this is exactly (3) including the cancellation of $a_d$. This proof uses neither point divisibility conjectures nor a nonvanishing assumption for the study-prime derivative.

References for the geometric constructions: [SGA 7 I, IX 1.4](https://grothendiecksga.com/read/sga7/en/9-1.html), [Harari–Szamuely, *Arithmetic duality theorems for 1-motives*, §1](https://arxiv.org/abs/math/0304480).