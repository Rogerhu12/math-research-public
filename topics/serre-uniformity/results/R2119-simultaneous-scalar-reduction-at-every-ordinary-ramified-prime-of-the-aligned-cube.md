# Simultaneous scalar reduction at every ordinary ramified prime of the aligned cube

**Proved.** Work in case 1 of [the excess-order reduction](R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families.md). Thus $J=t^3$, $t=12-3w^2$, and the actual quadratic fields $K=D=K_3$ coincide. Put $F=w^4-12w^2+48$. Write $w=A/B$ in lowest terms with $B>0$. Every ramified prime $r$ of $K$ satisfies
$$
          r\ge5,\qquad r\equiv1\bmod3,\qquad
                  \left(\frac{-p}{r}\right)=1 .
$$
Moreover every such prime $r\equiv1\bmod4$ satisfies
$$
               r=a^2+(6pb)^2,\qquad a,b\in\mathbf Z,\quad b\ne0.       \tag{1}
$$
In particular $r\ge36p^2+1$. The denominator $B$ is a $p$-th power, and each of its prime divisors is $\pm1\bmod 3p$.

## 1. Local model

By the restrictions on $w$ at two and three, a prime $q\mid B$ is at least five. It has $v_q J=-6v_qB$. The Tate-curve inertia bound for an exceptional prime gives $q\ne p$, $p\mid v_q J$. In detail tame unipotent inertia cannot occur in the normalizer, and at $p$ potential multiplicative reduction would have split projective inertia of order at least $p-1$. At $q$ the semisimple projective Frobenius ratio is $q\bmod p$, so containment in the nonsplit normalizer requires $q\equiv\pm1\bmod p$. The plus gives the identity, the minus a split involution outside the nonsplit torus. Since $F/w^4\equiv1\bmod q$ locally, $K$ has local square class $-3$, proving the matching sign modulo three and the assertions for $B$.

A ramified prime $r$ is at least five and is different from $p$, which is inert in $K$. It does not divide $B$, and $v_rF$ is odd and positive. From $9F=t^2+12t+144=(t+6)^2+108$ it follows that $-3$ is a square modulo $r$, and $t$ is a unit. Also $t-12$ is a unit since otherwise $r\mid432$. Hence $J$ reduces to $1728$ and $v_r(J-1728)$ is odd.

Take a squarefree integer $d$ representing $J-1728$ and $v\in\mathbf Q$ with $J-1728=dv^2$. A convenient model up to quadratic twist has
$$
                    c_4=td,\qquad c_6=d^2 v,\qquad \Delta=d^3 .
$$
Indeed $c_4^3-c_6^2=1728\Delta$, and the short equation is obtained with coefficients $-c_4/48,-c_6/864$. It is integral at $r$, with $v_r(c_4)=1$, $v_r(c_6)\ge2$ and $v_r(\Delta)=3$. It has good reduction over the extension obtained by adjoining a fourth root of $d$: dividing the invariants by $d,d^{3/2},d^3$ respectively gives integral invariants with unit discriminant. The good special fibre has $j=1728$. The tame generator acts via a primitive fourth root in the coordinate scaling, hence has order four on the prime-to-$r$ Tate modules. Equivalently the discriminant valuation forces a multiple of four for the good-reduction ramification index. Over $K_r$ a quadratic twist is already good: twist by $\sqrt d$ and then scale by $\sqrt d$. Sign twists do not affect any of the scalar conclusions.

## 2. Linear centralizers

For each $\ell=3,p$, the image lies in a nonsplit linear Cartan normalizer with quotient field $K$. At three this follows from [the dihedral action on the four lines](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md), since the cyclic group of order four in $\mathrm{PGL}_2(\mathbf F_3)$ is a nonsplit torus. Here $P=9F$ is not a square, for otherwise $K_3=M$, ramified at three. At two the image is $S_3$, with order-three rotations and the same quotient field.

Take a tame generator $\tau$ and a Frobenius lift $g\in G_{K_r}$ for residue degree one. In all three linear representations the inertia generator is outside the Cartan and $g$ belongs to the Cartan. In the tame quotient $g\tau g^{-1}=\tau^r$. These equalities hold on the torsion, since the model just given is good over a tame extension. If $r\equiv1\bmod4$, the two elements commute **linearly**. Inside $\mathbf F_{\ell^2}^\times$ the centralizer of any element of the other coset in its normalizer is $\mathbf F_\ell^\times$, since conjugation is the nontrivial field automorphism. Thus $g$ is a scalar for all three primes. This includes $\ell=2$ where inertia acts as a transposition.

The good twist over $K_r$ reduces to an ordinary curve over $\mathbf F_r$. Its geometric endomorphism ring is $\mathbf Z[i]$, since the order-four automorphism generates that maximal order and the ordinary ring is quadratic. Write Frobenius as $\pi=a+ci$, of norm $r$. Reduction and the twist preserve scalar action on the three torsion modules. On each of them $i$ is nonscalar: otherwise the degree-one automorphism would act as a scalar with square $-1$ and determinant one, impossible for odd $\ell$, and at two its action interchanges the two nonzero roots of $x^2+a_0$ in a model $y^2=x^3+a_0 x$. Therefore $2,3,p$ all divide the **same** $c$. Since a prime is not an integer square, (1) follows. It gives $(r/p)=1$ and hence $(-p/r)=1$ by reciprocity.

If $r\equiv3\bmod4$ then $\tau^2=-1$ on the $p$-torsion, and $g\tau g^{-1}=-\tau$. Thus $g$ is conjugate to its negative and has trace zero. It has determinant $r$ modulo $p$ by the Weil pairing. Being nonscalar in the nonsplit Cartan, it has irreducible characteristic polynomial, so $(-r/p)=-1$. Quadratic reciprocity gives $(-p/r)=1$, completing the proof.
