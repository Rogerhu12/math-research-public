# The nonzero coarse descent branch is empty on the pure cubic unit line

Let an integral actual B2 point satisfy
$$
           J=6912c^3(1-c^3),\qquad c\in\mathbf Z,\qquad 9\mid p+1.
$$
This includes the second index-three row in [the large-height unit theorem](R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md). We require no hypothesis on the unit index here. As usual the source is non-CM, so $c\ne0,1$. Set $D=1-c^3$, $Y=2c^3-1$, $d=1-Y^2=4c^3D$, $m'=(p+1)/3$.

**Theorem.** With the notation of [the coarse ordered blocks](R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md),
$$
               k=0,\qquad c_+=c_-=0 .
$$
In particular both actual rational thirds have trivial projected descent. The assertion for $k$ is unchanged if the opposite binary orientation is used.

## An explicit division of the source difference

Put $M=\mathbf Q(\omega)$, $\theta=1+2\omega$, $\pi=1-\omega$, $A:y^2=x^3+1$, $P=(0,1)$, $a^3=4D$ and $R=(-ca,Y)$. One has
$$
 R-P=\left(\frac{ca}{D},\frac{1+c^3}{D}\right),\qquad
 T=\left(\frac{\omega a}{c-1},\frac{\theta(c+1)}{c-1}\right),
                 \qquad \pi T=R-P .
$$
The first equality follows by the chord through $R,-P$. For the last one use $x(T)^3=-4(c^2+c+1)/(c-1)^2$ in the formula for $\pi$ of [the ordered lift](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md), §1. Crucially the next division is governed by an element of the **fixed** field $M$,
$$
        \gamma=\frac{y(T)-1}{y(T)+1}
               =\frac{c-\omega}{1-\omega c}
               =-\omega^2\frac{c-\omega}{c-\omega^2}.
$$
Indeed $h(W)=(y(W)+\theta)/(y(W)-\theta)$ satisfies $h(W)^3=\gamma$ for $\pi W=T$, and $h(W+P)=\omega h(W)$. Thus over a field containing $\omega,T$ of characteristic prime to six where $y(T)\ne\pm1$, a cube value of $\gamma$ implies divisibility of $T$ by $\pi$. All three lifts are distinguished by $h$.

## A rational cubic character

Since $\bar\gamma=\gamma^{-1}$, $M(\sqrt[3]\gamma)$ is abelian over $\mathbf Q$. In fact complex conjugation inverts the cube root as well as $\omega$, so commutes with the Kummer rotations. The Kummer character over $M$ therefore extends to a cubic character $\psi$ over $\mathbf Q$ trivial on complex conjugation, with the zero character allowed.

Away from three, ramification of $\psi$ is confined to primes $q$ dividing $c^2+c+1$, by the displayed quotient for $\gamma$ and unramifiedness of $M$. Each such $q\ne3$ is split, since $c$ has order three modulo $q$. It divides $D$ and is prime to $6p$ since $p\equiv2\bmod3$. By Kronecker–Weber, $\psi$ is a product of Dirichlet characters of order dividing three. The components away from three factor modulo $q$ since higher unit groups are pro-$q$, and the component at three factors modulo nine since $1+9\mathbf Z_3$ consists of cubes.

Suppose $k\ne0$. By [the all-contact residue theorem](R2119-a-single-cubic-residue-test-at-all-elliptic-contacts-in-the-deep-b2-branch.md), $p$ is a cube at every one of the possible ramified primes away from three. Its residue $-1$ modulo nine kills the remaining component. Thus $\psi(\operatorname{Frob}_p)$ is trivial. As $p$ is inert in $M$ the Frobenius there acts by the square, so $\gamma$ is a cube in $\mathbf F_{p^2}$.

## Reduction at the exceptional prime

If $p\mid cD$, the rational reduction of $R$ is $\pm P$ and $3\mid m'$ immediately gives $k=0$. Otherwise take $a$ reducing to the unique cube root in $\mathbf F_p$. All division formulas above specialize over $\mathbf F_{p^2}$ and $x(T)\ne0$ there. It follows that
$$
       \bar R-P\in\pi^2 A(\mathbf F_{p^2})=3 A(\mathbf F_{p^2}).
$$
The trace of $A$ at $p$ vanishes by the cube permutation, so squared Frobenius equals $[-p]$ and $p+1$ annihilates $A(\mathbf F_{p^2})$. Hence $m'(\bar R-P)=O$. Again $m'P=O$, contradicting $kP=-m'\bar R\ne O$. The formula $c_i=ik[p]$ for the actual coarse points finishes the proof.

Only the vanishing of these projections follows. In particular the argument does not assert that a coarse point is zero or globally divisible by three.
