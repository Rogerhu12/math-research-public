# Integral radial congruences for the actual affine Kummer characters on a linear division field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $R=(-6,3)$, and take a sufficiently large inert prime $p$. Use the original adjoint Hecke character $\psi^2$ and the same fixed period normalization $\tau=2\pi i/(\Omega\Omega^\vee)$ as in [the integral norm tensor](2026-12-09-the-unsplit-integral-norm-tensor-for-the-adjoint-critical-values-on-the-inert-division-fields.md). Fix $j\ge1$. Put $V=K(E[p^j])$, $X=V(p^{-j}R)$, $S=\operatorname{Gal}(X/V)\simeq(\mathcal O_K/p^j,+)$, $q=p^2$, $d=[V:K]$, $D=v_{(p)}\operatorname{disc}_{V/K}$. The unique prime of $V$ above $(p)$ is denoted $\mathfrak P$. Let $e$ be the local divisibility depth of $R$ over $K_p$. The maximum conductor of the characters of $S$ is $\mathfrak P^a$, where $a=0$ for $j\le e$ and $a=2q^{j-e-1}$ for $j>e$. The relative torsion field is totally ramified of degree $d=(q-1)q^{j-1}$ at $(p)$. In particular $a\le d$ and $p\mathcal O_V\subseteq\mathfrak P^a$. These identities, including absence of ramification elsewhere in $X/V$, come from [the local computation and the induced affine Artin factorization](2026-12-09-the-affine-artin-quotient-of-the-fixed-division-point-and-its-two-rational-critical-values.md).

Choose a fixed square root of $p$ in $\overline{\mathbf Q}_p$. For $0\le h\le j$ let $\rho_h$ be any character of $S$ of exact order $p^h$, viewed by class field theory as a character over $V$. Define
$$
  w_h=p^{D/2+a}\tau^d L_V^{[\mathfrak P^a]}
                         ((\psi^2\circ N_{V/K})\rho_h,1).
$$
The notation omits the Euler factor at $\mathfrak P$ exactly when $a>0$ and retains all other primitive factors. These values depend only on $h$. Indeed $\operatorname{Gal}(V/K)$ acts by all linear units on the translations, transitively on their dual characters of each fixed order; it fixes the Hecke character and permutes the prime ideals. These are the original Kummer characters, explicitly determined prime by prime by [the elliptic resolvent, equations (10) and (11)](2026-12-09-the-two-elliptic-resolvent-matrices-on-the-fixed-division-fiber-and-the-integral-period-of-the-artin-quotient.md).

We prove for all $1\le h\le j$ and $1\le h<j$, respectively,
$$
              w_h\in\overline{\mathbf Z}_p,\qquad
              w_h-w_{h+1}\in p^{2(j-h)}\overline{\mathbf Z}_p.       \tag{1}
$$
Here $\overline{\mathbf Z}_p$ denotes the valuation ring of $\overline{\mathbf Q}_p$. When $j>e$, the values for $0\le h\le e$ vanish, and for $h>e$ they use the primitive $L$-function at every place. If $1\le e<j$, (1) gives $v_p w_h\ge2(j-h+1)$ for $h>e$. In the locally indivisible case $e=0$ we additionally prove
$$
                  v_p w_h\ge\min\{j-1,\ 2(j-h+1)\}
                             \qquad(1\le h\le j).                    \tag{2}
$$

## The simultaneous integral specialization

Write $\mu=(\psi^2\circ N_{V/K})/N_{V/\mathbf Q}$. Its finite conductor on $V$ is trivial. For the initial computation add a prime $\mathfrak g\nmid 90p$ of $V$ to the modulus and smooth by another such prime $\mathfrak c$. We choose their affine Frobenius translations in $S$ to be one common primitive element $b$. Such good primes exist by Chebotarev. Work first with the ray modulus $\mathfrak f=\mathfrak P^a\mathfrak g$. Its marked section has prime-to-$p$ component of exact order divisible by the residue characteristic of $\mathfrak g$, so is disjoint from the smoothing torsion in the special fiber if $\mathfrak c,\mathfrak g$ lie over different rational primes. The ray units have no $p$-power torsion, since a $p$-power root different from one cannot reduce to one at $\mathfrak g$.

Here are the integral factors when the mark also has a $p$-part. For a ray-class representative $\mathfrak b$ prime to $p\mathfrak f\mathfrak c$ form the two Serre tensor products of the fixed elliptic curve with lattices $\Lambda=\mathfrak f\mathfrak b^{-1}$ and $\Lambda'=\mathfrak b^{-1}$. Both have integral $K$-bases, locally allowing denominators prime to $p$. The inclusion yields an integral isogeny $f:A_\Lambda\to A_{\Lambda'}$ killing the marked section $x=1\bmod\Lambda$. Its action on the common split complex coordinate $z$ is the identity. Apply $f_\#$ to the Poincaré sheaf and then take the zero-section moment on $A_{\Lambda'}$. Keep the exterior differential on $A_\Lambda$. No connection derivatives occur at the present multiweight. This gives an integral class in the mixed tensor with moment on $A_{\Lambda'}$ and exterior power on $A_\Lambda$. Functoriality of the zero-section moment in the final diagram of Kings–Sprang, Proposition 2.31, identifies it in characteristic zero with the original moment followed by $\operatorname{TSym}^d(f_\#)$. This only uses the forward integral sheaf map at the special fiber. [Kings and Sprang, proof of Propositions 2.30 and 2.31](https://arxiv.org/pdf/1912.03657#page=24)

If $z=M t=M't'$ are the embedding matrices of the two lattices, the relevant moment vectors $(\bar M)^{-1}\mathbf e_i$ map to $(\bar M')^{-1}\mathbf e_i$, since $t'=(M')^{-1}M t$. Contract with the integral conjugate norm polynomial on $\Lambda'$. The coefficient of the monomial with all exponents one is one, as in the linked tensor proof, including when $p\mid d!$. Projection to the required $K$-component is integral at inert $p>3$. The exterior factor remains $\det M$, with valuation $D/2+a$: the lattice $\mathfrak P^a$ has index ideal $(p)^a$ over $\mathcal O_{K,(p)}$ because the relative residue degree is one. The other two ideals in $\Lambda$ are units at $p$. Thus multiplying every partial ray value by the same $p^{D/2+a}$ clears its period lattice denominator. Changing $\mathfrak b$ changes the local exterior determinant by a unit and its Hecke label is also a unit. The subgroup of relative-norm-one ray units can be taken torsion free with index prime to $p$ here. The analytic evaluation at the character remains that of Kings–Sprang, Proposition 3.27 and the smoothing distribution of Proposition 4.12.

It follows in the *group ring*, before the finite-character evaluations, that the following element lies in $\overline{\mathbf Z}_p[S]$. In characteristic zero let $H\in\overline{\mathbf Q}_p[S]$ have evaluations $w_h$ at every character of order $p^h$. The integral element is
$$
                 P H,\qquad P=(1-u[b])(1-v[b]),                     \tag{3}
$$
up to a sign or replacing the group elements by their inverses according to the reciprocity convention. Here $u=\mu(\mathfrak g)$ and $v=\mu(\mathfrak c)N\mathfrak c$ are units. More explicitly one collects each integral, smoothed partial ray value in its image class in $S$. No character idempotent is applied in this construction. Summing with a character gives its Euler factor at $\mathfrak g$ and smoothing factor at $\mathfrak c$, which proves (3) by finite Fourier uniqueness in characteristic zero. One can choose the Frobenius sign at either prime so that both group labels in (3) are $b$. The scalar sign changes no valuation.

## Extracting the differences on the original translation group

Invariance of the evaluations defining $H$ under the linear units implies invariance of its coefficients. Write $A_i$ for its coefficient at a point in $p^iS\setminus p^{i+1}S$, taking $A_j$ at zero. Translate the three coefficients of $P$ to such a point $t$ with $i\ge1$. Then $t-b$ and $t-2b$ are primitive, so the coefficient of $PH$ is $A_i+(uv-u-v)A_0$. At a point whose reduction is outside $0,b,2b$, it is $(1-u)(1-v)A_0$. Subtraction proves $A_i-A_0$ integral for every $i\ge1$.

Put $B_i=A_i-A_{i-1}$ for $i\ge1$. Decompose $H$ as $A_0\sum_{S}[t]+\sum_{i=1}^j B_i\sum_{p^iS}[t]$. For a character of order $p^h$ with $h\ge1$ the resulting value is
$$
              w_h=\sum_{i=h}^j q^{j-i}B_i,\qquad
              w_0-w_1=q^j A_0.                                     \tag{4}
$$
The first formula gives (1). For $j>e$ the characters of order at most $p^e$ have trivial restriction over the whole local torsion field: there is a $p^e$-division of $R$ over $K_p$, and a character of order $p^h$ factors through the corresponding lower division cocycle. The local Frobenius value of $\mu$ is one, from $\psi((p))=-p$. Omission of that factor therefore gives $w_0=\cdots=w_e=0$. The characters of order $p^h$ for $h>e$ ramify, as seen by restriction to the corresponding lower torsion field and base change, or directly as follows. Locally after removing the $p^e$-divisible factor the Kummer image over $V$ is the full subgroup $p^e S$. For the first translation modulo $p$ this follows from the degree-$q$ Eisenstein division of a formal uniformizer and its non-Galois field: if this division were defined over the abelian torsion extension, its Galois conjugates would all be there, and the translation action together with tame scalars would give a nonabelian Galois group. More explicitly the degree-$q$ point field cannot itself be abelian since a normal such field would contain $E[p]$ of degree $q-1$. The image modulo $p$ is stable under $\mathbf F_q^\times$ and hence full; Nakayama gives the full image at the remaining level. Its inertia image is also full: the quotient by inertia is cyclic unramified with trivial conjugation by local Galois, whereas the tame scalar action on a nonzero translation quotient includes $-1$. Thus the Euler at $\mathfrak P$ is absent for precisely these ramified characters. Telescoping (1) gives the assertion when $1\le e<j$.

## A smoothing supported away from the origin

It remains to control $A_0$ in the case $e=0$. Now $a=2q^{j-1}$. Use just $\mathfrak P^a$ as modulus. Although the marked section reduces to the origin, one can smooth with a degree-zero function supported on prime-to-$p$ torsion away from the origin. Choose two split degree-one primes of $K$, each splitting in $V$, with primes $\mathfrak c_i$ over them. Prescribe their level-$j+1$ CM Frobenius coefficients to be $1+p^j t_i\bmod p^{j+1}$, say with $t_1=1,t_2=2+\sqrt{-3}\bmod p$. Prescribe their translations modulo $p^j$ to be $b,2b$. Both prescriptions are compatible by the full affine group in level $j+1$. The trace values of $t_1,t_2$ are different, and $t_1,t_2$ are $\mathbf F_p$-independent. Choose distinct residue characteristics away from the old ones. Define
$$
 U_i=(N\mathfrak c_i-1)/p^j,\qquad
 F=U_2 f_{[\mathfrak c_1]}-U_1 f_{[\mathfrak c_2]},
 \qquad f_{[\mathfrak c]}=N\mathfrak c\,1_0-1_{A[\mathfrak c]} .
$$
This integer function has total mass zero and its coefficient at the origin is exactly zero. Regard it as supported on the smoothing torsion of $\mathfrak c_1\mathfrak c_2$ with the zero section removed. These are disjoint finite étale sections after a harmless base extension, and the marked section is disjoint from that support. The integral class of Kings–Sprang, Theorem 2.20, applies to this finite étale support, including their option of deleting the zero section. Its characteristic-zero distribution is the linear combination of the two original distributions. It introduces no additional Euler zero.

The precise index issue for the modulus $\mathfrak P^a$ is as follows. In the local torsion field the valuation of $\zeta_{p^k}-1$ normalized to uniformizer valuation one is $d/((p-1)p^{k-1})$ when that root is present. For $a=2q^{j-1}$ the ray condition holds for $k=1$ and fails for every $k\ge2$. Roots of order $p$ are in $V$ by the Weil pairing. The torsion subgroup of the ray units has $p$-part of order $p$. Removing it and killing the relative norm therefore cost at most one power of $p$. The integral specialization above consequently gives $pP'H\in\overline{\mathbf Z}_p[S]$, where the augmentation of $P'$ is
$$
      P'(1)=U_2(\psi(N_{V/K}\mathfrak c_1)^2-1)
               -U_1(\psi(N_{V/K}\mathfrak c_2)^2-1).
$$
Its valuation is precisely $j$. Indeed division by $p^j$ gives modulo $p$ the nonzero element $2(t_1\bar t_2-t_2\bar t_1)$, using $U_i\equiv t_i+\bar t_i$. All nonconstant coefficients of $P'$ are supported at $b,2b$ up to inversion of these two signs. Choose any point of $S$ whose reduction avoids the supports of $P'$ including zero. At this point the coefficient of $pP'H$ is $pP'(1)A_0$. Hence $v_p A_0\ge-j-1$. Now $w_0=0$ and (4) gives $v_p w_1\ge j-1$. Summing the remaining differences in (1) yields (2).

These are integral comparisons on the actual Kummer twists over the common field $V_j$. The factor $p^{D/2+a}$ records the exterior lattice for this field and its conductor. Its growth remains relevant when comparing these congruences to the size of the original strict adjoint class group.
