# No loss to the class group on the signature components and a lift criterion with arbitrary poles

**Theorem (proved).** In the [fifth-power height and balance theorem](R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md), restriction (1) there on the half-divisor class is **automatic**. Thus the full space $V$ there gives the stated balance alternative without a class-group hypothesis.

There is also a version for arbitrary denominators. Let $p\equiv3\bmod4$ be a sufficiently large nonsplit-normalizer prime, $F=\mathbf Q(\zeta_p)^+$, $G=\mathbf F_p^\times/\{\pm1\}$ of odd order $s$, $J=A/B^p$ reduced, and suppose only $v_2(J)=0$. Use
$$
              U(v)={\bf1}_{\text{least positive square lift of }v>s}.
$$
Here the lift is the unique square in $\mathbf F_p^\times$ representing $v$. Count the Frobenius orbits of nontrivial characters $\psi:G\to\overline{\mathbf F}_2^\times$ satisfying
$$
         \psi(2)=1,\qquad \psi(7)\ne1,\qquad
                          \widehat U(\psi)\widehat U(\psi^{-1})\ne0.     \tag{1}
$$
Call their number $r_0$. For **any** $B$, the height and mass alternatives (2)–(3) of the fifth-power theorem hold with $r=r_0$. Each such orbit gives one split direction, without an extra order equation. For square $B$ one can add all $r_0$ directions to the previous matching space. In particular, for an odd integral point the existence of even one orbit in (1) suffices for
$$
                               h(J)\ll p^5\log p.                       \tag{2}
$$
For $r_0\ge1$ and arbitrary poles, either $H=h(J)\ll p^5\log p$ or every one of $H_\infty$ and $H_q$ is at most $3H/4$, by taking $\delta=1/4$ and one such orbit. All the stronger simultaneous conclusions with variable $\delta$ remain valid.

## 1. The applicable two-part of the Gras theorem

We use C. Greither, [*Class groups of abelian fields, and the main conjecture*](https://doi.org/10.5802/aif.1299), Ann. Inst. Fourier 42 (1992), Theorem 4.14 and the proof of Corollary 4.15, pp. 495–496. In that result take the coefficient prime **two**, the field $F$ of odd degree, and the small circular unit group $C_F$ of the theorem. To avoid any convention on the larger group, the exact consequence we use for each nontrivial two-adic component is the equality of lengths
$$
        \operatorname{length}_{\mathcal O}((E_F/C_F)_\psi)
                    =1+\operatorname{length}_{\mathcal O}
                                            (\operatorname{Cl}(F)_{2,\psi}).
                                                                            \tag{3}
$$
Here $E_F$ denotes ordinary units, the left is taken two-adically, and $\mathcal O$ is the unramified coefficient ring of the character orbit lifted by Teichmüller. Indeed the correction in the cited proof is one copy of the augmentation module modulo two, since the group order is prime to two. The field is cyclic, real and unramified at two. The $\psi$ notation in (3) indexes the simple module for the action on units; one can take both inverse components throughout.

Let $a$ be a primitive generator modulo $p$. The unit
$$
                        u=\frac{\zeta^a-\zeta^{-a}}{\zeta-\zeta^{-1}}
$$
has signature $U(av)+U(v)$ up to a constant in the square-lift indexing. Its **square** belongs to the small circular group, since it is a quotient of norms of $1-\zeta^{2a}$ and $1-\zeta^2$ from the full cyclotomic field. If $\widehat U(\psi)\ne0$, the translates of the unit therefore generate the corresponding component of the full unit lattice modulo two: their signatures are nonzero there, and that component has multiplicity one by the ordinary logarithmic representation. The lattice over $\mathcal O$ is free of rank one there, so this generator is primitive. The quotient by $C_F$ thus has length at most one. By (3),
$$
                           \operatorname{Cl}(F)_{2,\psi}=0.              \tag{4}
$$
This argument uses the extra one in (3); replacing the small circular group by the ordinary units of full signatures without that correction would not justify (4).

For the old detecting orbits, nonvanishing of both coefficients of $U$ follows from $H=(1+T_{1/2})U$ up to a constant and the nonvanishing of the autocorrelation. The finite half-divisor map in §1 of the fifth-power theorem is equivariant up to the square relabeling. Its target is killed on the selected summands by (4) and its inverse-character version. This proves the first assertion.

## 2. A geometric independence test also for even orders

We record a direct argument for the adjacent ratios. In the notation of [the splitting theorem](R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md), a nonzero augmentation vector $e$ of half-product exponents modulo two gives a product $W_e$ which is not a square even geometrically on the full level curve. In particular this conclusion does not require an odd order at some cusp.

In the abstract torsion plane let $E(x,y)$, away from the origin, be the bit of $e$ at the color of $(x,y)$, so $E(-v)=E(v)$. At a full-level Tate frame let $(v,u)$ be the basis corresponding to arguments with first and second coordinate respectively one. Use the parameter $w=Q^{1/p}$ with chosen primitive $\zeta$. After stripping its leading monomial and coefficient, the first coefficient of $W_e^p$ reduces in characteristic two to
$$
                        \sum_{b\bmod p} E(v+bu)\overline\zeta^{\,b}.   \tag{5}
$$
Indeed the only linear factors at this order are $1-\zeta^b w$ from the opposite pairs with first coordinate $\pm1$. The powers on the pairs are $p$ times their half-product exponents by signed descent, with $p$ odd. The even lifts affect only the constant phases.

If the function were geometrically a square, the normalized series would be a square over the local integer ring at each place above two after a finite extension. To justify integrality, the full-level compactified model at a cusp in residue characteristic two is smooth with parameter $w$ since the level is prime to two. After a finite extension the square root is a rational function and lies in the fraction field of the completed local ring. Remove the even monomial order and a square root of the leading unit. The result is integral over that ring by its monic equation and belongs to it by normality. Equivalently the normalized product belongs to $\mathcal O[[w]]^\times$ and its rational square root after this scaling lies in $\operatorname{Frac}(\mathcal O[[w]])$. Thus (5) must vanish. This is stronger than formal squareness in characteristic zero alone.

We can reduce at all primes over two and all residue embeddings. Hence $\sum E(v+bu)X^b$ vanishes at every primitive $p$-th root over $\overline{\mathbf F}_2$. Its degree is at most $p-1$, so its coefficients are constant. This applies to every affine line missing zero: the direction generator $u$ can always be scaled to give the prescribed determinant with any $v$ on that line, and all such frames occur under the full-level group. Two independent vectors lie on such a line, and two dependent nonzero vectors can be compared to a third independent one. Therefore $E$ is constant throughout the punctured plane. Since all colors occur and $s$ is odd this contradicts nonzero augmentation. The same proof applies after multiplying by any constant.

## 3. Directions with all cusp orders even

For any orbit in (1), use the inverse input summand as in §2 of the splitting theorem. On it the parity of the order of $W_e$ vanishes at **every** cusp: the order row is a translate of $H$, whose coefficient on the tested character is zero since $\psi(2)=1$. Thus at the true poles $W_e(P)$ has even finite valuations even for odd $v_q(B)$. Elsewhere it is a unit, and (4) shows it is an ordinary unit modulo squares. Its signatures detect the corresponding unit component by the argument in §1.

We check what is forced at infinity without assuming $B$ square. Compare with the CM point $P_*$ of discriminant $-7$ or $-28$ in the same dyadic disk. The [marked comparison modulo four](R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md) holds independently of the poles. Consequently $W_e(P)/W_e(P_*)$ is $1\bmod4$ at two, with even finite valuations everywhere. Hilbert reciprocity gives orthogonality of its signature against all ordinary unit signatures. The ratio signature is supported on the selected output summand, up to a constant, and the inverse component of the circular unit signatures is full by (1). Thus these signatures agree there. Here $W_e$ uses an augmentation vector of adjacent ratios, so constants in the reference sign calculation have no effect.

To make the resulting restriction on the real marking explicit, use $c,t$ of the splitting theorem. For $\psi(2)=1$, the signature expression there on this component has multiplier
$$
                          \psi(c)+\psi(c)^{-1}
$$
times the common upper-half transform, independently of $t$: in (5) there, substitute $u(b')=\sum e(v)U(b'v/c)$ and $\psi(2)=1$. Comparing for all $e$ with the CM reference gives equality of this multiplier with its reference value. Hence $\psi(c)$ agrees with the reference or its inverse. The reference fourth powers are $4/7$ or $1/7$, so $\psi(c^2/2^t)=\psi(\sqrt7)^{\pm1}\ne1$ in either case.

The matching solution (7) of the splitting theorem therefore works on each of these orbits, and all have even order already. The sign at the actual real path gives a positive square ratio between the value and leading coefficient as there. The new summands are disjoint from the old ones because the old test has nonzero $H$ coefficient. Section 2 proves geometric independence for their entire sum, even when no odd order is present.

The proofs of the small-order basis estimate and the fifth-power height alternative need only one nonzero matched class at a time, with an $F$-lift and a split real cusp, and the same total-order estimate by choice of representatives. These have just been verified, completing the proof. In particular these new double covers are unramified even at the cusps. There may be no character satisfying (1), for instance when $[2]$ generates $G$. The alternative still permits many poles with balanced masses.
