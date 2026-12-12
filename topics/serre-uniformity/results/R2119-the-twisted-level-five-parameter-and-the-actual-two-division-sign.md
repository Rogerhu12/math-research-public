# The twisted auxiliary level five and a Lucas index divisible by twelve

Let $E/\mathbf Q$ be non-CM, let $p_*>37$, $p_*\equiv1\bmod4$, be an actual nonsplit-normalizer prime, and write $\varepsilon$ for its Cartan quotient sign. Suppose that the original mod-five representation lies in a nonsplit Cartan normalizer with quotient sign $L=\varepsilon\lambda$, where $\lambda=(\cdot/5)$. Use $P_0$ for a product of attained levels as in [the auxiliary normalizer witness](R2119-a-quarter-power-witness-from-an-auxiliary-cartan-normalizer-of-either-type.md), including at least $p_*$. Write $J=j(E)$ and let $\delta=[J-1728]$ be the two-division sign, with brackets denoting the quadratic character of a squareclass.

**Theorem (proved).** For coprime integers $u,v$ giving the parameter of §1, set
$$
          Q=u^2+uv-v^2,\qquad B=8u^2-12uv+7v^2 .
$$
There is a nonzero signed integer $C$ prime to $30$ with
$$
 \varepsilon=[-5B],\quad Q=5C^{P_0},\quad
 \delta=\varepsilon[-C],\quad
 \operatorname{den}(J)=|C|^{5P_0},\qquad
             r\equiv\varepsilon(r)\pmod{5P_0}\quad(r\mid C).                                  \tag{1}
$$
Every prime $r$ with $(5/r)=-1$ occurs in $u+v$ to an exponent divisible by three. If $J$ is integral then $C=-1$, $\delta=\varepsilon$ and after simultaneous sign change
$$
          (u,v)=(L_{n-1},L_n),\qquad 0\ne n\in12\mathbf Z,             \tag{2}
$$
where $L_j$ is the Lucas sequence $L_0=2,L_1=1,L_{j+2}=L_{j+1}+L_j$ extended to all integer indices. Thus the index is restricted even without assuming that $J$ is a cube. In fact $v_5(J)\equiv1\bmod3$ in this case by the auxiliary rotation theorem.

## 1. The signs on the rational parameter

Use [Zywina, *On the possible images of the mod $\ell$ representations associated to elliptic curves over $\mathbf Q$*, (2015), §1.3, Theorem 1.4(ii), $G_7=N_{\rm ns}(5)$](https://arxiv.org/pdf/1508.07660#page=4) as in R1324. The map from $X_{\rm ns}^+(5)$, including $v=0$, and a direct factorization give
$$
\begin{split}
 J&=\frac{125(u+v)(2u+v)^3(2u^2-3uv+3v^2)^3}{Q^5},\\
 J-1728&=\frac{(4u^2-6uv-9v^2)^2(7u^2+2uv+3v^2)^2B}{Q^5}.           \tag{3}
\end{split}
$$
We first determine the auxiliary quotient sign on the parameter line. The degree-two cover given by retaining the Cartan rather than its normalizer corresponds to the quadratic character $L$ on the open set $J\ne0,1728,\infty$. The scalar automorphisms act trivially on the quotient, so specializing this cover gives the sign of the original representation, unchanged by quadratic twisting. At an actual pair the choice of the auxiliary Cartan is unambiguous. Indeed its projective rotation subgroup has order $>2$ by §1 of [the auxiliary rotation theorem](R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test.md), so is the unique cyclic subgroup of index two in this dihedral image. A generator of order $>2$ identifies its Cartan by the centralizer of a representing matrix.

Over characteristic zero the projective inertia on the $J$-line has orders $3,2,5$ at $0,1728,\infty$ and is trivial elsewhere. This is seen from the automorphisms of the two special elliptic curves modulo the scalar signs, and the unipotent action at a cusp. After the pullback in (3), inertia at $0$ and the cusps contributes nothing to a quadratic sign. Above $1728$ it is trivial at points of even multiplicity. At each of the simple zeros of $B$ the projective involution is represented by the order-four automorphism, with polynomial $X^2+1$ on five-torsion. It has two distinct rational eigenvalues, so is outer. Thus the cover is ramified exactly at the two zeros of $B$. The squareclass of its function is $c B(u,v)$ for a constant $c\in\mathbf Q^\times$, since on the rational parameter line a function with all valuations even is a constant times a square.

To fix this constant take $(u,v)=(0,1)$, giving $J=-3375$. The model
$$
                      y^2+xy=x^3-x^2-2x-1
$$
has this invariant and discriminant $-343$. It has good reduction outside seven and good supersingular reduction at five. The sign at five is unramified. In fact its inertia is cyclic since the normalizer has order prime to five, and its order is at least $24$ by the sum of the valuations of the $24$ nonzero formal parameters, as in §3 of the auxiliary rotation theorem with $e=1$. Its generator cannot be outer, since outer elements have order dividing eight. The sign is odd by complex conjugation, so it is $[-7]$, the only odd quadratic character unramified at every finite prime except possibly seven. Since $B(0,1)=7$, this proves $L=[-B]$ and hence $\varepsilon=[-5B]$.

## 2. Poles and cubic inertia

By the local theorem at five, $\varepsilon$ is unramified at five. Thus $5\mid B$ and $u\equiv2v\bmod5$ since $B\equiv3(u-2v)^2\bmod5$. In particular $5\nmid v$ and
$$
                     (2u+v)^2=4Q+5v^2
$$
gives $v_5(Q)=1$. Outside five, no prime of $Q$ divides the numerator of $J$ in (3). Indeed $(Q,v(u+v))=1$, the displayed identity handles $2u+v$, and $2u^2-3uv+3v^2\equiv5v(v-u)\bmod Q$ with $(Q,v-u)=1$. Moreover $Q$ is prime to $6$ by reduction modulo two and three. At each prime $r\ne5$ in $Q$, the Tate criterion implies $P_0\mid5v_r(Q)$, hence $P_0\mid v_r(Q)$, and the displayed identity gives $(5/r)=1$. At such a pole the Tate representation up to a scalar has Frobenius eigenvalues $r,1$. Modulo five its ratio is $1$ for a rotation (a nonsplit rotation with rational eigenvalues is scalar), and $-1$ otherwise by trace zero. Hence $r\equiv L(r)=\varepsilon(r)\bmod5$. Together with the original Tate congruences this gives the last assertion of (1). There is no pole at five. Since $P_0$ is odd we obtain $Q=5C^{P_0}$ and $\delta=[B/Q]=\varepsilon[-C]$, proving (1).

If $(5/r)=-1$ and $r\ne p_*$, the place is potentially good by (1). Its good geometric inertia has order prime to three. Otherwise the projective geometric inertia contains a unique subgroup of order three, since it embeds in a dihedral group at $p_*$. The identification is faithful modulo the scalar signs both on $E[p_*]$ and on $E[5]$. On that subgroup the entire local Galois group acts by conjugation through $\varepsilon$ and also through $L$, since rotations centralize it and reflections invert it. This contradicts the nontrivial unramified local quotient $\lambda$. The argument applies at two and three. Taking a good model over an extension of ramification index prime to three now gives $3\mid v_r(J)$ by $J=c_4^3/\Delta$. When $r=p_*$ and $(5/r)=-1$, the original good fibre is potentially supersingular and the original sign is unramified inert. Thus $L$ is locally trivial. If $3\nmid v_r(J)$ the good inertia order is divisible by three. Frobenius inverts its order-three subgroup since $p_*\equiv5\bmod12$ by the auxiliary rotation theorem. This contradicts the local Cartan at five. Applying (3) gives $3\mid v_r(u+v)$ for all the indicated primes.

At each of $r=2,3$, take a Frobenius lift on a totally ramified good model as in R2118 §4. Since $\lambda(r)=-1$, one of its two matrices lies in the outer coset. The common integral trace is divisible by either $5$ or $p_*$, so is zero by the Hasse bound. Thus the reduction is supersingular, with $j=0$ in these two characteristics. We have proved
$$
                      3\mid v_r(J),\qquad v_r(J)>0
                              \quad(r=2,3).                           \tag{4}
$$

## 3. The integral case

Now $Q=\pm5$. Put $d=(2u+v)/5$. The identity above gives $v^2-5d^2=-4Q/5$, so $(v+d\sqrt5)/2$ is a unit of $\mathbf Z[(1+\sqrt5)/2]$. Up to sign this unit is $\phi^n$ with $\phi=(1+\sqrt5)/2$ and $n\in\mathbf Z$. Indeed there is no positive unit strictly between $1$ and $\phi$, by subtracting its conjugate as in R1324 §2. With $F_n=(\phi^n-\bar\phi^n)/\sqrt5$ one gets
$$
    v=L_n,\quad d=F_n,\quad u=(5F_n-L_n)/2=L_{n-1},\quad
    u+v=L_{n+1},\quad Q=(-1)^{n+1}5 .                                \tag{5}
$$
The index zero gives $J=0$ and is excluded.

Lucas numbers are even exactly at multiples of three, and there their valuations at two are either one or two. This follows directly from the recurrence modulo eight, with period twelve. Thus §2 gives $3\nmid n+1$. If $n\equiv1\bmod3$, then $u$ is even and $v$ odd, making the numerator in (3) odd, contrary to (4). Hence $3\mid n$.

Modulo three the Lucas numbers vanish exactly at index $2\bmod4$. Thus $n\equiv2\bmod4$ gives $3\mid v$, $3\nmid u$, hence $3\nmid J$, impossible by (4). If $n\equiv1\bmod4$, then $n+1\equiv2\bmod4$ and $3\nmid n+1$, so $v_3(L_{n+1})=1$. For instance the recurrence modulo nine has period 24, and at indices $2,10,14,22$ the residues are $3,6,6,3$. This contradicts §2. It follows that $n\equiv0,3\bmod12$.

## 4. The obstruction at seven

Suppose $n\equiv3\bmod12$. The projective Lucas pair has period dividing eight modulo seven, since $(L_7,L_8)=(29,47)\equiv(1,5)$ is proportional to $(-1,2)$. At indices $3,7$ the pairs reduce to $(3,4),(4,1)$. In these representatives $-5B$ reduces respectively to $3,6$, both nonsquares. Hence $\varepsilon$ is unramified negative at seven. On the totally ramified good model, a Frobenius lift has trace divisible by $p_*$ and thus zero, making the invariant supersingular.

Yet (3) gives the residues $0,3$. The first is ordinary since $7\equiv1\bmod3$. For the second use $y^2=x^3+3x+2$ over $\mathbf F_7$, of invariant $3$. The seven Legendre symbols on the right are $+,-,+,-,+,+,-$, giving nonzero trace $-1$. Thus $12\mid n$, and (5) gives $Q=-5$, $C=-1$ and $\delta=\varepsilon$ as claimed. In particular the two-division sign agrees with the original sign even though the mod-five sign does not.
