# R2332 — One genus-one cover identifies independent usual classes with all everywhere locally zero Brauer constants

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-genus-one-cover-identifies-independent-usual-classes-with-all-everywhere-locally-zero-brauer-constants.md)。以下保留全部证明正文。

# One genus-one cover identifies independent usual classes with all everywhere locally zero Brauer constants

Let $k=\mathbf Q$, $E=389\mathrm a1$, $P=(0,0)$, $Q=(1,0)$ as in [R2324](../notes/2026-12-12-all-linear-isogeny-pullbacks-on-the-elliptic-square-have-exactly-the-order-of-their-visible-residues.md). Take a sufficiently large prime $p$ with full $p$-adic image, and $n=p^e$, $e\ge1$. For the final application to the four-boundary degree-three classes use a study prime of R2304. Write $V=E[n]$, $R=\mathbf Z/n$. Suppose a free subgroup
$$
                 H=\langle \xi_1,\ldots,\xi_d\rangle
                          \simeq R^d\ \subset\Sha(E/k)[n],
                     \qquad d\ge1
$$
is given, for the ordinary Tate–Shafarevich group. For $\xi\in H$ let $\beta_\xi\in\operatorname{Br}(E)$ denote its normalized algebraic Brauer class, with value zero at $O$. For a proper geometrically integral curve $T/k$ write
$$
 B_{\mathrm{c,loc}}(T)=
   \operatorname{im}\big(\operatorname{Br}(k)\to\operatorname{Br}(k(T))\big)
   \ \cap\
   \ker\left(\operatorname{Br}(k(T))\longrightarrow
                       \prod_v\operatorname{Br}(k_v(T))\right).
$$

There is a smooth projective genus-one $n$-covering $\pi:T\to E$ over $k$, of geometric degree $n^2$, with all the following properties.

1. Its Weil–Châtelet period and index are both $n$. It has points at every completion except exactly $d+1$ good primes $v_0,v_1,\ldots,v_d$, chosen outside any prescribed finite set. Its local period at each of these primes is $n$. They split completely in $k(E[n],n^{-1}P,n^{-1}Q)$.
2. The whole map $\operatorname{Br}(k)\to\operatorname{Br}(k(T))$ is injective, and pullback gives an isomorphism
$$
                 H\xrightarrow{\ \xi\mapsto\pi^*\beta_\xi\ }
                       B_{\mathrm{c,loc}}(T)\simeq R^d.              \tag{1}
$$
The unique rational constant corresponding to $\xi_i$ has local invariants $1/n$ at $v_i$, $-1/n$ at $v_0$, and zero elsewhere, after one uniform orientation choice.
3. For the four-boundary classes $z_{A,i}$ of R2304 on $A=E_x\times E_y$, the residues of $(1,\pi)^*z_{A,i}$ on $E_x\times T$ at the divisor $x=P$ realize exactly the same group (1). In particular these are independent field classes of full order at the matching thickness on an actual surface. Geometrically $\pi$ acts as $[n]$ on the Jacobian, while the displayed values are actual arithmetic constants over $k$.

Conversely, for any $p^e$-cover $T'\to E$ that faithfully detects a rank-$d$ subspace of $\Sha(E/k)[p]$ by these pullbacks, at least $d+1$ places must have local Weil–Châtelet period **exactly** $p^e$. Places of smaller positive period cannot take their place. The converse below allows a nonzero relative Brauer group. No claim that a nonzero $\xi$ exists is needed for the implications.

## Concentrating the pairings on $d+1$ primes

Choose ordinary Selmer lifts $y_i\in H^1(k,V)$ of $\xi_i$. Denote the Weil cup pairing $H^1(k,V)^2\to\operatorname{Br}(k)[n]$ by $(\ ,\ )$. It is symmetric, by the alternating Weil pairing and the sign of the degree-one cup. At each completion the Kummer image of $E(k_v)/n$ is self-orthogonal under local Tate duality. Thus
$$
                    (y_i,y_j)=0 \quad\text{in }\operatorname{Br}(k)
                                                                        \tag{2}
$$
by its local invariants. We construct $t\in H^1(k,V)$ such that $b_i=(y_i,t)$ have the invariants in part 2, with $t$ locally zero on a chosen finite set $S$ containing the archimedean place, $p$, all bad places, and every other prescribed place.

Give $V$ the local condition $\mathcal F$ equal to zero on $S$ and unramified elsewhere. Enlarge $S$ if necessary for the marked cocycles. The old dual Selmer group $H^1_{\mathcal F^*}(k,V^\vee(1))$ is finite, with full conditions at $S$ and unramified conditions elsewhere. Here $V^\vee(1)=\operatorname{Hom}(V,\mu_n)$ identifies with $V$ by the Weil pairing. The $y_i$ and the two marked Kummer classes belong to the dual group.

Over $k(V)$ the cocycles of $P,Q,y_1,\ldots,y_d$ jointly take all values in $V^{d+2}$. Indeed their reductions modulo $p$ are independent globally by the Kummer exact sequence, the Mordell–Weil basis, and independence of the terminal classes $p^{e-1}\xi_i\in\Sha[p]$. They remain independent over $k(V)$ by the central element $-I$ and inflation–restriction. Simplicity and the scalar commutant of $E[p]$ give the full residual translation module, and Nakayama gives the full level $n$. Equivalently this is the evaluation argument used in [R2328](../notes/2026-12-12-abelian-and-nonlinear-covers-of-the-four-boundary-curves-and-an-exact-two-prime-detection-of-every-residue.md).

Take a finite Galois extension cutting out the modules and all the old dual cocycles, using their affine representations. Choose a primitive $u\in V$. For $1\le i\le d$ choose an element $g_i$ of this finite group acting trivially on $V$, having zero Kummer value on $P,Q$, with $y_i(g_i)=u$ and $y_j(g_i)=0$ for $j\ne i$. Such elements exist by the preceding surjectivity. In the **same** group put $g_0=g_1\cdots g_d$. Each old dual cocycle restricts to a homomorphism on the subgroup fixing $V$, so
$$
                           c(g_0)=\sum_{i=1}^d c(g_i)                 \tag{3}
$$
also for classes not given among the marked ones. Choose distinct good primes $v_i$ outside $S$ with these Frobenius classes, taking primes above them so that the representatives are the specified $g_i$. Chebotarev permits this even if two of the conjugacy classes agree. At all the primes $V$ and the two division fibers of $P,Q$ are split.

Use local duality to identify the singular quotient $H^1(k_v,V)/H^1_{\rm ur}(k_v,V)$ with the full character group of the nonsingular dual $H^1_{\rm ur}(k_v,V^\vee(1))$. At the selected primes the latter identifies, via evaluation at Frobenius, with the dual module itself. Choose a character $\lambda$ with $\lambda(u)=1/n$, using the Weil identification for $u$. Give the local quotients at $v_1,\ldots,v_d$ the class $\lambda$ and at $v_0$ the class $-\lambda$. Their sum of pairings with each old dual class is zero by (3). The finite-module Poitou–Tate change-of-local-conditions sequence, from $\mathcal F$ to the full conditions at these primes, thus gives a global $t$ taking exactly those classes, with zero condition on $S$ and unramified conditions at all other places. This is the same exactness used in R2328, here with a product of Frobenius elements to avoid doubling the number of primes.

At good places outside $S$ and away from $p$, the unramified subgroup of $H^1(k_v,E[n])$ is the Kummer subgroup. This follows from smooth reduction and Lang's theorem for the elliptic curve over the finite residue field, or by passing through the reduction-group Kummer sequence. Hence the initial $n$-cover for $t$ has a point everywhere except the $d+1$ selected primes, where its local Weil–Châtelet period is exactly $n$ since $\lambda$ is primitive. Its cup with $y_i$ is exactly $b_i$ with the stated two rational invariants by local duality. All these $b_i$ are independent of order $n$.

## Removing the global degree-$n$ divisor obstruction without changing the constants

Recall the theta obstruction $\Delta=\Delta_n:H^1(k,E[n])\to\operatorname{Br}(k)$. A class $a$ corresponds to a genus-one $n$-cover with an invariant degree-$n$ divisor class $\mathcal L_a$, and $\Delta(a)$ is its Brauer obstruction to representation by a $k$-rational divisor. Its values are $n$-torsion: it is the class of the twisted projective space of dimension $n-1$ associated to this linear system. With consistent signs,
$$
                   \Delta(a+b)=\Delta(a)+\Delta(b)+(a,b).            \tag{4}
$$
This follows by lifting cocycles to the theta group of $n[O]$: interchanging the lifts in the product cocycle inserts their commutator, the Weil pairing. Either opposite convention for the obstruction changes only the uniform sign in the correction below. If the covering has a point over a field then every invariant divisor class has zero Brauer obstruction there. Thus $\Delta(s)=0$ for any ordinary Selmer class $s$ by Brauer–Hasse–Noether. See [J. Cremona, T. Fisher, C. O'Neil, D. Simon and M. Stoll, *Explicit $n$-descent on elliptic curves I. Algebra*, §§1–2](https://www.dpmms.cam.ac.uk/~taf1000/papers/n-descent-I.pdf).

In particular $\Delta(t)$ is zero locally away from the $d+1$ chosen places. The $b_i$ form a basis of **all** rational $n$-torsion Brauer classes with this support: a tuple in $(\frac1n\mathbf Z/\mathbf Z)^{d+1}$ occurs exactly when its sum is zero. Write $\Delta(t)=\sum_i c_i b_i$ in this basis and put
$$
                             t'=t-\sum_i c_i y_i .
$$
Equations (2) and (4) give
$$
                       \Delta(t')=0,\qquad (y_i,t')=b_i.             \tag{5}
$$
Every $y_i$ is locally Kummer, so the local Weil–Châtelet class of $t'$ is exactly that of $t$ at every place. In particular this changes none of the support or local-period assertions. Its finite-module cocycle need not remain locally zero on $S$.

Let $\eta\in H^1(k,E)$ and $\pi:T\to E$ be the Weil–Châtelet class and $n$-cover for $t'$. Its period is $n$, since a local period is $n$ and it is globally killed by $n$. The first part of (5) gives a rational divisor of degree $n$ on $T$; since the period divides the index, the index is $n$.

## Why no global Brauer constant is lost

For any smooth projective genus-one torsor the low-degree Hochschild–Serre sequence identifies
$$
          \ker\big(\operatorname{Br}(k)\to\operatorname{Br}(T)\big)
              =\operatorname{im}\big(\operatorname{Pic}(\bar T)^{G_k}
                            \xrightarrow{\delta_T}\operatorname{Br}(k)\big).
$$
The field map has the same kernel by regularity of $T$. The subgroup of invariant degree-zero classes identifies with $E(k)$, and its obstruction $\delta_T(R_0)$ is, up to sign, the local and global Poincaré pairing of $R_0$ with the torsor. This follows also by lifting the translation descent cocycle for $T$ to the rigidified degree-zero line bundle for $R_0$; its multiplicative scalar $2$-cocycle is the Picard obstruction, as in R2324.

At the places where $T$ has a point this obstruction vanishes. At each of the other places $P,Q$ are both $n$-divisible, and the local torsor has exponent $n$. Thus the pairing vanishes on both global generators there as well. Brauer reciprocity gives $\delta_T(E(k))=0$. The group of degrees of invariant divisor classes is $n\mathbf Z$: the degree-$m$ Picard component is a torsor of class $m\eta$, and the global period is $n$. The invariant degree-$n$ class from (5) has obstruction zero. Subtracting its multiples reduces every invariant class to degree zero, where the obstruction is zero. This proves that the entire constant Brauer group injects into $\operatorname{Br}(k(T))$.

At each exceptional $v_i$, the local map $\delta_{T_v}:E(k_v)\to\operatorname{Br}(k_v)$ has image of order exactly $n$ by local Tate duality and the local period $n$. In a nonarchimedean local Brauer group this image is its full $n$-torsion. The entire local relative Brauer group has exponent dividing $n$ by the actual local degree-$n$ divisor and restriction–corestriction over its closed points. Hence the full local relative Brauer group there is $\operatorname{Br}(k_v)[n]$. At every other place it is zero because $T$ has a point. Together with global injectivity, this computes the whole $B_{\mathrm{c,loc}}(T)$ as the group with basis $b_i$.

It remains to identify the pullback rather than just the sizes of two groups. For every extension field $F/k$ and $s\in E(F)$ the normalized Brauer class for the image of $y_i$ has
$$
                      \beta_{\xi_i}(s)=\pm(y_i|_F,\kappa_n(s)).
$$
One verification is to take the universal Kummer torsor $[n]:E\to E$, cup its class with $y_i$ using the Weil pairing, and take the image in $\operatorname{Br}(E)$. Its arithmetic-degree-one Hochschild–Serre edge maps to $\xi_i$: the geometric Kummer torsor induces the identity on $E[n]$ under the elliptic Abel map and the Weil identification. Its constant at $O$ is zero, so this is the normalized Brauer class up to the same sign. Equivalently this is the finite Kummer description of the Poincaré pairing. Over $F=k(T)$ the generic point of the $n$-cover gives $\kappa_n(\pi(T_{\mathrm{gen}}))=t'|_F$ up to the twist convention. Its value is therefore the actual class $b_i|_F$ by (5). This proves (1) with the asserted local invariants. For the surface pullback, $(1,\pi)$ is finite étale, so its residue at the divisor $x=P$ is the restriction of the original normalized residue $\pm\beta_{\xi_i}$ under $\pi$. The independence assertion in degree three follows immediately.

## The local-period cost for every possible $n$-cover

Let $\pi':T'\to E$ be an arbitrary $n=p^e$-cover with class $t_0\in H^1(k,V)$ and Weil–Châtelet class $\eta_0$. For $\xi\in\Sha[p^h]$, $1\le h\le e$, choose a Selmer lift at its own thickness $p^h$ and include its cocycle in $E[p^e]$. Locally it is the $p^e$-Kummer class of $p^{e-h}Y_v$ when its $p^h$-lift is the Kummer class of $Y_v\in E(k_v)$. A rational Brauer representative of $\pi'^*\beta_\xi$ is the Weil cup with $t_0$ just computed. Its invariant at $v$ is, up to sign, the local Tate pairing with $\eta_{0,v}$ of that $p^{e-h}Y_v$. In particular its order divides
$$
             p^{\max(0,\ h+v_p(\operatorname{ord}\eta_{0,v})-e)}.       \tag{6}
$$
Here a trivial torsor has order one. If the relative Brauer group of $T'$ is nonzero, the formula supplies a representative with this bound. For a finite-dimensional $\mathbf F_p$-subspace of $\Sha[p]$ select lifts linearly at level $p$. Formula (6) gives a linear family of representatives supported only where $\eta_{0,v}$ has full order $n$. All invariants have denominator at most $p$ and sum zero. If there are $m$ such places, the dimension of the image of the restriction under $\pi'$ is therefore at most $\max(0,m-1)$, also after passage through a nonzero relative Brauer group. This proves the converse and the sharpness of $d+1$ full-period local failures in the theorem.

For the constructed covers Hasse's bound and full $E[n]$ over each residue field force $v_i\ge(n-1)^2$. The construction permits an arbitrary finite avoidance set. Both the auxiliary primes and the covering curve may vary with the given subgroup and the thickness. These exact local and global assertions leave open an upper bound for the usual $\Sha(E/k)[p^\infty]$ for infinitely many distinct $p$.
