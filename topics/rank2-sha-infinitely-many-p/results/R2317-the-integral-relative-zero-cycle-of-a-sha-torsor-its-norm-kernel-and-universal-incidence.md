# R2317 — The integral relative zero-cycle of a Sha torsor, its norm kernel and universal incidence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md)。以下保留全部证明正文。

# The integral relative zero-cycle of a Sha torsor, its norm kernel and universal incidence

Let $k$ be a number field and let $E/k$ be an elliptic curve. This includes the curve $389\mathrm a1$ and the primitive point $P$ of the [single-residue construction](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md). Fix $\xi\in\Sha(E/k)$ of exact order $n=p^e$, $p>3$, and a torsor $T$ in this class. Let $F=k(E_x)$, where $x$ denotes the generic point. Let $\alpha=\beta_\xi(x)$ be the value of the normalized Brauer class. We work with ordinary integral Chow groups.

There are two results. First, for the Abel fiber $A$ of $\operatorname{Sym}^n T$ at $x$, and **any** smooth projective geometrically integral pointed curve $(B,b)$ over $F$, the group
$$
       K_B=\ker[\mathrm{CH}_0(A\times B)\to\mathrm{CH}_0(B)]
$$
has a concrete injective description by normalized functions modulo reduced norms. The kernel on $K_B$ of the associated degree-three field invariant is killed by $p^{e-1}$. In particular the invariant is injective at $e=1$. Second, on $B=E_F$ there is an explicit element $Z_P$ arising from the map $(x,y)\mapsto(x,x+ny)$. The universal divisor on $T$ annihilates $Z_P$ integrally, including at higher depth. This last assertion needs no assumption about its field invariant.

## The Abel fiber

For every finite $l/k$ the obstruction map
$\operatorname{Pic}_{T/l}(l)\to\operatorname{Br}(l)$ is zero. The torsor has local points everywhere, so this follows by the number field Brauer injection. The degree $d$ component of the Picard scheme of $T$ has torsor class $d\xi$ up to the common sign convention. Thus there is a line bundle $\mathcal L_0$ of degree $n$ on $T$. By Riemann–Roch it has a rational effective representative. Since the degree of every closed point is a multiple of the period, this gives a field of degree $n$ splitting $T$. The argument works over every finite extension, with the new period.

Identify $\operatorname{Pic}^n_{T/k}$ with $E$ by $\mathcal L_0$, and put
$$
    S=\operatorname{Sym}^n T,\qquad q:S\to E,\qquad A=S_x/F.
$$
The Abel morphism is geometrically a projective bundle, with Brauer class $\pm\beta_\xi$. Indeed it is the projectivization of the direct image of a universal degree $n$ bundle over a splitting field. Tensoring by the pullback of $\mathcal L_0$ reduces its descent obstruction to the degree-zero Poincaré bundle. Choosing an origin $t$ of $T_{\bar k}$, the conjugate of the normalized Poincaré bundle differs by a line bundle pulled back from the parameter $E$, corresponding to $\pm(\sigma t-t)$ by the translation formula. This gives the claimed cocycle in $H^1(k,\operatorname{Pic}^0\bar E)$. The possible constant difference vanishes at $O$ because that fiber is split. This also proves the assertion after any change of number field. Smoothness gives injectivity of $\operatorname{Br}(E)\to\operatorname{Br}(F)$, and $\operatorname{Pic}(\bar E)\to\mathbf Z$ is split by $O$. Consequently the period of $\alpha$ is $n$. Its index is also $n$ since $A$ has dimension $n-1$. More generally the index over $l(E_x)$ equals the order of $\xi_l$ by the same construction with its new period.

## A normalized function represents the entire relative class

Write $D$ for the division algebra of $A$, choosing the Brauer sign consistently. Changing to the opposite algebra has no effect on the reduced norm group. Put $H=F(B)$ and choose a local parameter at $b$. Then
$$
 K_B\ \simeq\
 \frac{\{h\in H^\times:\ \operatorname{ind}(D_{F(v)})\mid
                       \operatorname{ord}_v h\text{ for every closed }v\in B\}}
      {F^\times\operatorname{Nrd}(D_H^\times)}.                          \tag{1}
$$
Here $F(v)$ is the residue field. Requiring the leading coefficient at $b$ to be one gives a well-defined **injection** from (1) to $H^\times/\operatorname{Nrd}(D_H^\times)$.

In fact, project a representative zero-cycle to $B$. Its pushforward is a principal divisor, and the displayed divisibilities hold by the definition of index. Conversely the conditions lift a divisor to a zero-cycle, unique up to rational equivalence on the fibers by the injectivity of degree on $\mathrm{CH}_0$ of a Severi–Brauer variety. For this last theorem see Panin's calculation, cited in [Rost, Lectures on Norm Varieties, the discussion of injectivity](https://www.math.uni-bielefeld.de/~rost/lnv.html).

Rational functions on vertical curves push to zero as divisors. Those on horizontal curves give norms from finite extensions of $H$ splitting $A$. Conversely, for any such extension its normalized covering curve admits a map to $A$ by properness, using a generic splitting point. Pushing principal divisors from that curve realizes the corresponding norm relations. These field norms generate the reduced norm group by the norm principle, as recalled in [Hu and Wu, Section 2](https://arxiv.org/abs/1904.03635). This proves (1). At $b$, the algebra over the completed field is the Laurent series division algebra over $D$. If $d$ has initial term $d_j t^j$, its reduced norm has initial term $\operatorname{Nrd}(d_j)t^{nj}$, by taking the determinant after splitting the coefficients. Thus normalizing a reduced norm divides by a constant reduced norm. This proves the injection. Even the choice of parameter does not affect the injected class because the order at $b$ is a multiple of $n$.

The map
$$
      K_B\longrightarrow H^3(H,\mathbf Q_p/\mathbf Z_p(2)),\qquad
           [h]\longmapsto\alpha\cup(h)                                  \tag{2}
$$
is defined using that normalization. Equivalently one may omit normalization by the [curve Hasse calculation](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md) for $\alpha\cup F^\times$. Norms are in the kernel by the projection formula. The image is unramified along $B$ since each residue is up to sign $\operatorname{ord}_v(h)\alpha_{F(v)}$.

We claim
$$
                         p^{e-1}\ker(2)=0.                              \tag{3}
$$
Choose a constant extension $l/k$ splitting $p\xi$ of degree $p^{e-1}$ as above, allowing $l=k$ when $e=1$. Over $l(E_x)$ the algebra has index at most $p$, hence the same is true on adjoining $B$. The Merkurjev–Suslin theorem for prime index ([Theorem 12.2](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=1657&wshow=paper), also [Hu and Wu, Example 1.1](https://arxiv.org/abs/1904.03635)) makes the restriction of every function in the kernel a reduced norm. Taking norms down gives (3) by the norm principle, or equivalently by restriction and corestriction of cycles. This uses the special index drop caused by a locally soluble torsor. It makes no assertion that an arbitrary algebra of exponent $p$ has prime index.

## The marked cycle

Let $B=E_F$, $b=O$, and write $u(a)=[a]-[O]$. For $R=O,P$ with $P\in E(k)$ choose a point $D_R\in S_R(k)$, viewed also as an effective divisor on $T$. Translation of all points of a divisor gives a Cartesian square over $y\mapsto x+ny$, with top morphism
$$
        f:A\times E_F\longrightarrow S_F,\qquad (D,y)\longmapsto D+y.
$$
The inverse on the fiber product is $(D',y)\mapsto(D'-y,y)$. In particular $f$ is finite étale of degree $n^2$. Take a zero-cycle $a_0$ of degree $n$ on $A$. Define
$$
     Z_P=f^*([D_P]-[D_O])-a_0\times u(P).
$$
The choices of the points on the split fibers and of $a_0$ do not matter by the degree calculation. Its projection is
$$
       \operatorname{div}_y h=(x+[n]y)^*([P]-[O])-n([P]-[O]).             \tag{4}
$$
This divisor is principal by the dual isogeny on $\operatorname{Pic}^0$. Thus $Z_P\in K_B$, and it vanishes exactly when the leading-coefficient-one function (4) is an actual reduced norm. Vanishing of its cup alone gives $p^{e-1}Z_P=0$ by (3). In particular the [semiabelian identity](../notes/2026-12-12-every-centered-rank-one-isogeny-test-on-the-fixed-elliptic-square-vanishes-by-a-semiabelian-norm-identity.md) with $a=1$ gives this unconditional annihilator for the marked cycle of the fixed K3 construction. At $e=1$ the cycle itself vanishes.

## The integral cancellation under incidence

The universal effective divisor on $A\times T_F$ is finite flat of degree $n$ over $A$. Denote the resulting correspondence, keeping the $E_F$ coordinate unchanged, by $\mathcal U$. We prove
$$
                  \mathcal U_* Z_P=0\quad\text{in }\mathrm{CH}_0(T_F\times E_F).
                                                                          \tag{5}
$$
For an element $r\in E(F)$ of zero Picard obstruction on $T_F$ let $u_T(r)$ be the corresponding actual degree-zero divisor class. In particular $u_T(P)$ and $u_T(nx)$ are defined. No choice of an actual class $u_T(x)$ over $F$ is made. In $\mathrm{CH}_0(T_F)$ the incidence of $a_0$ is
$$
                       nD_O+u_T(nx).                                     \tag{6}
$$
This follows in the Picard scheme since every geometric constituent divisor is of class $\mathcal L_0+x$. Actual classes inject into the rational points of the Picard scheme.

For a divisor $D'$ on $T_F$, write $K_a D'$ for its image by $t\mapsto(t-a,a)$ and $\Delta_a=K_a-K_0$. The operation $\Delta_a D'$ is additive in $a$, by applying the map $y\mapsto(t-y,y)$ to $u(a)$ over each point field of $D'$ and taking transfers. Translation acts trivially on degree-zero divisor classes, so that
$$
 \begin{split}
    \Delta_a u_T(r)&=u_T(r)\times u(a),\\
    \Delta_a D_R&=-K_0u_T(na)+D_R\times u(a)-u_T(na)\times u(a).
 \end{split}                                                             \tag{7}
$$
The second equality uses that translating $D_R$ by $-a$ changes its class by $-u_T(na)$. The pullback of $[R-x]$ by $[n]$ has class $n^2[O]+n u(R-x)$ on $E_F$. Applying the same maps from the point fields gives
$$
              \mathcal U_* f^*[D_R]=n^2 K_0D_R+n\Delta_{R-x}D_R.
$$
Subtract at $R=P,O$ and use (6) and (7). The terms in $K_0u_T(P)$ cancel, leaving
$$
       (n-n^2)u_T(P)\times u(P)-u_T(P)\times u(nx)-u_T(nx)\times u(P).
                                                                          \tag{8}
$$
Take a constant splitting field of $T$ of degree $n$ and identify $T$ with $E$ there. On $E\times E$ the expression $u(a)\times u(c)+u(c)\times u(a)$ is zero by expanding additivity of the diagonal pushforward of $u(a+c)$. In particular $2u(P)\times u(P)=0$. Since $n$ is odd, transferring the latter identity annihilates the first term in (8). For the last two terms transfer the symmetric identity for $P,x$. The transfer of $u_T(x)$ from the splitting field is precisely $u_T(nx)$ by injectivity into the Picard scheme. This proves (5).

The restriction on what incidence can detect holds even before invoking any vanishing of (2). At higher depth the integral reduced-norm problem in (1) retains distinctions that a degree-three calculation alone would require further input to resolve. These arguments do not bound the number of primes supporting a nonzero usual divisible subgroup.
