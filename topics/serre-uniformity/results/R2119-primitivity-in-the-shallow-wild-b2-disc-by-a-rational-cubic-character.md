# Primitivity in the shallow wild B2 disc by a rational cubic character

Assume integral actual B2 with $v_3(p+1)=1$ and $v_3(u)=v_3(d)=1$. Keep the notation of [the exact rational thirds](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md). Use additive rational cube classes, including the identity $0$. Put
$$
 p+1=3m,\quad Y=u/24,\quad d=1-Y^2,\quad
 U=[(Y-1)/(Y+1)],\quad V=[\kappa_p],\quad
 \xi_\sigma=d^2\kappa_p^\sigma,\qquad
 a_\sigma=[2\xi_\sigma]=[2]-[d]+\sigma V.
$$
For the normalized rational points $3Q_\sigma=W_\sigma$ on $E_{\xi_\sigma}:y^2=x^3+\xi_\sigma^2$ write $Z_\sigma=y(Q_\sigma)/\xi_\sigma$ and $c_\sigma=[(Z_\sigma-1)/(Z_\sigma+1)]$, with zero class at the origin. We prove
$$
       \text{for some }\sigma,\quad c_\sigma\notin\langle a_\sigma\rangle,
       \qquad W_\sigma\in 3E_{\xi_\sigma}(\mathbf Q)
                           \setminus9E_{\xi_\sigma}(\mathbf Q).  \tag{1}
$$
No restriction on split primes of cubic defect is needed. We give a stronger test with one additional fixed class below.

## 1. The two local labels

Let $\epsilon=\pm1$ be the residue of $Y$ at three and put $x=\epsilon Y$. Globally $U=\epsilon([d]+[x+1])$. Write $x=1+3n$ with $n$ a three-adic unit. If $n=-1\bmod3$ then $x+1$ is a cube at three, contradicting $[d]_3\notin\langle U_3\rangle$ from [the wild test](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md). Thus $n=1\bmod3$, $[x+1]_3=-[2]_3$ and
$$
          U_3=\epsilon([d]_3-[2]_3),\qquad V_3=\eta U_3,\quad\eta=\pm1.
$$
The last equality follows because the binary and projective $p$ actions see the same wild kernel, $3\parallel p+1$ retains it, and restriction of rational local cubic characters to wild inertia over $M=\mathbf Q(\omega)$ is injective as proved in that test. Label the indices $i=\eta\epsilon$ and $j=-i$. Then
$$
      [\xi_i]_3=-[2]_3,\quad a_{i,3}=0,\quad
      [\xi_j]_3=[d]_3+[2]_3 .
$$
For a nonzero normalized point, formality on $y^2=x^3+1$ gives $v_3Z<0$ and $v_3 Z\equiv-v_3\xi\bmod3$, since the cube of its scaled abscissa is $Z^2-1$ and the unscaled abscissa is rational. Thus $v_3Z_i\le-3$, so $c_{i,3}=0$, while $c_j$ is at least a three-adic unit class.

The exact product and the dyadic calculation give
$$
           c_i+c_j=mU+A[d]+BV,\quad
         v_2([d])=v_2(V)=0,\quad v_2(U)\ne0                      \tag{2}
$$
for $A,B\in\mathbf F_3$, with valuations modulo three. Here $v_2(2\xi_\sigma)=1\bmod3$ for both indices.

## 2. Adding even the fixed class of two

Suppose both $c_\sigma\in\langle a_\sigma,[2]\rangle$. At three the preceding formulas and $v_3(a_j)\ne0$ force
$$
                     c_i=k a_i,\qquad c_j=l[2].
$$
By (2), $K=(k+l)/m\ne0$. Comparing (2) with this pair gives $U=K[2]+L[d]+\nu V$. At three compare coefficients in the independent basis $[d]_3,[2]_3$. One obtains $L=-K$ and $K=-\epsilon(1-\nu\eta)$. Thus there are just two possibilities
$$
\begin{array}{lll}
 \mathrm{I}&U=\epsilon([d]-[2]),& x+1=4z^3,\ z\in\mathbf Q,\\
 \mathrm{II}&U=\epsilon([2]-[d])-\eta V,&
 V=i[2(x-1)],\quad a_i=-[2(x+1)] .
\end{array}                                                       \tag{3}
$$
The identities in the last column follow by substituting $[d]=[x-1]+[x+1]$.

At each $q\nmid6p$ the support calculation in Section 4 of [the three-descent theorem](R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md) uses only integrality, the identity for $J$ and $3\parallel p+1$, hence applies here. Both $U,V$ have valuation zero modulo three if $3\mid v_qd$. Otherwise $v_qU=\epsilon_q v_qd$ and $v_qV=s_q v_qd$ with both signs in $\{\pm1\}$.

In I, at any split prime with $v_q a_i\ne0$ modulo three one has $q\nmid6p$ since $2,p$ are inert. There $x\equiv1\bmod q$: the other sign would give $v_qd=v_q(x+1)$ divisible by three. Thus $4z^3\equiv2\bmod q$ and $2$ is a cube. In II, every defect satisfies $\epsilon_q+\eta s_q=-\epsilon$ in $\mathbf F_3$, forcing $\epsilon_q=\eta s_q=\epsilon$. Hence $s_q=i$ and $v_q a_i=0$ modulo three. In particular every possible split prime of nontripled valuation of $a_i$ has $2$ cubic in either case.

## 3. A rational cubic character forces k to vanish

Take the actual Kummer cocycle of $Q_i$. In the normalization of [the reciprocity calculation](R2119-a-reciprocity-law-for-the-formal-thirds-on-the-two-variable-cubic-twists-of-nine.md), §1, write $P=(0,\xi_i)$, $R=(-t^2,\sqrt{-3}\xi_i)$, $t^3=2\xi_i$. Its coordinates can be chosen as $z(g)P+k\chi_a(g)R$ with $a=2\xi_i$, since the second class is exactly $c_i=k[a]$. Equation (4) there gives a genuine additive character of $G_{\mathbf Q}$
$$
                         \psi=z-k\chi_a^2.
$$
The alternating right side is zero. If $Q_i=O$ we already have $k=0$ by the dyadic valuation. Otherwise this character is unramified at three. Indeed $a$ is a local cube, $c_{i,3}=0$ and $v_3 Z_i\le-3$. In §§3–4 of [the explicit central descent](R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer.md), the ratio of the two cube roots of $y\pm\xi_i$ can be taken in $1+9\mathbf Z_3$ because their cubed ratio lies in $1+27\mathbf Z_3$. Thus the integer called $k$ in (13) there is zero modulo three, and the central Kummer representative belongs to $1+(1-\omega)^3\mathcal O_{M_3}$ up to cubes. This gives an unramified cubic by the separable residue equation there. The computation already takes place over $M_3$ since $a$ is a cube here. Its quadratic degree suffices to descend unramifiedness.

Away from three the division field over $M(\sqrt[3]a)$ is unramified by the good equation $Y'^2+Y'=X'^3$ in §2 of that proof. Where $3\mid v_q a$ the base extension over $M$ is itself unramified, and $\psi$ restricts to the central coordinate over it. Hence a conductor prime for $\psi$ can only be a prime of nontripled valuation of $a$ that is $1\bmod3$ (tame rational cubic ramification). By Section 2 all such primes have $2$ cubic. Kronecker–Weber gives $\psi(\mathrm{Frob}_2)=0$ because every local Dirichlet factor takes the trivial value on $2$.

But (5)–(8) of the reciprocity calculation apply at two since $v_2a=1\bmod3$. They give $\psi(\mathrm{Frob}_2^2)=k\beta(\mathrm{Frob}_2^2)=-k$. Equivalently $P$ generates the local group modulo three, the projected valuation detects its coefficient $k$, and the centered character for $P$ is nonzero at two. Therefore $k=0$.

It follows that under the enlarged-span hypothesis the pair is necessarily $(c_i,c_j)=(0,l[2])$ with $l=m v_2(U)\ne0$, in one of (3). In particular $c_j\notin\langle a_j\rangle$ by the valuation at three. If the enlarged-span hypothesis fails, we already have (1)'s first assertion. This proves it unconditionally.

Finally rational three-torsion is generated by $P_\sigma=(0,\xi_\sigma)$ (the other abscissae would require $-4\xi_\sigma^2$ to be a cube, impossible at two). If $W_\sigma$ were nine-divisible then $Q_\sigma$ would be a rational three-torsion translate of a triple. Its projected Kummer class would lie in $\langle a_\sigma\rangle$. This proves (1).

The argument leaves open whether the shallow residual class is locally trivial at three. It does not presume an unramified third-division extension there.
