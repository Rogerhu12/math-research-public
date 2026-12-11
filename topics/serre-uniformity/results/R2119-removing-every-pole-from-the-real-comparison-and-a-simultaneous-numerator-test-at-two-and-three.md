# Removing every pole from the real comparison and a simultaneous numerator test at two and three

**Theorem (proved).** Let $p>37$ be a nonsplit-normalizer prime for a non-CM elliptic curve over $\mathbf Q$. Write
$$
             J=A/B^p,\qquad (A,B)=1,\qquad B>0,\qquad
                        \epsilon=\operatorname{sign}(J-1728).
$$
Here we use the usual $p$-divisibility of pole orders. Let $G=\mathbf F_p^\times/\{\pm1\}$, $s=|G|$, and put $o_q=\operatorname{ord}_G([q])$ for $q\ne p$. Suppose $o_2$ is even. Then
$$
 \begin{aligned}
   2\nmid A &\quad\Longrightarrow\quad A\equiv-\epsilon\bmod4,\\
   3\nmid A,\quad v_2(o_3)<v_2(o_2)&\quad\Longrightarrow\quad
                                              A\equiv-\epsilon\bmod3 .
 \end{aligned}                                                           \tag{1}
$$
In particular, if $p\equiv13\bmod24$ and $(A,6)=1$, then $A\equiv-\epsilon\bmod12$. For $p\equiv5\bmod8$ the first implication always applies to an odd numerator. The conclusion concerns the **numerator** and allows arbitrary odd and even pole orders in $B$. The second implication does not require ordinary reduction at two.

More generally we give a square-class identity including all poles, and a comparison at any prime $q\equiv3\bmod4$ with $v_2(o_q)<v_2(o_2)$ where the marked point reduces to a specified integral CM marking.

## 1. The subfield and the pole correction

The hypothesis implies $p\equiv1\bmod4$. Use the notation of [the Sylow comparison](R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four.md), writing $a$ for a primitive root, $[2]=[a^b]$, $N=2^{v_2(s)}$. Define
$$
               M=2^{1+v_2(b)}\le N,\qquad
               F=\mathbf Q(\zeta_p)^+,\quad [T:\mathbf Q]=M,\quad T\subset F.
$$
The value of $M$ is independent of the lift. In particular $q$ as above splits completely in $T$: its exponent in $G$ is divisible by $M$. For the adjacent signed modular unit $R$ of [signed descent](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md), set
$$
                       r(P)=N_{F/T}R(P).
$$
At every finite prime of $T$, **$r(P)/B$ has even valuation**. Indeed the [pole parity formula (3)](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md) computes the order row of $R$ modulo two, up to translation, by
$$
           (1+z^{-1})\mathcal H(z^2),\qquad
           \mathcal H(z)=\sum_{j=0}^{s-1}H(a^j)z^j .
$$
Here $H$ is the parity of the least absolute representative. At a pole the row is translated or inverted according to the indexing and multiplied by $v_q(B)$. All poles split completely in $F$. The norm to $T$ therefore reduces the row modulo $1+z^M$.

As in §2 of the Sylow comparison, $\mathcal H$ is $U(z)L_{-b}(z^{-1})$ up to a constant vector, where $U(1)=1$ and $L_j(X)=(1+X^j)/(1+X)$. The constant vector has order at least $N-1$ at one, and the displayed term has order $M/2-1<N-1$. The row thus has exact order $M-1$ at one. Modulo $1+z^M=(1+z)^M$ it equals
$$
                        (1+z)^{M-1}=1+z+\cdots+z^{M-1}.
$$
Translations and inversion preserve this vector. This proves the assertion at all poles and elsewhere it follows from the unit property of $R$. In particular the correction by $B$ requires no information about the individual cusp labels.

## 2. Two injectivity facts

There is no nontrivial quadratic extension of $T$ unramified at all finite places. Otherwise adjoining all its conjugates gives a Galois extension of $\mathbf Q$ with a finite two-group as Galois group. The compositum is unramified over $T$ at finite places and can ramify only at $p$ over $\mathbf Q$. The inertia group there is cyclic by tameness and has order $M$. Its normal closure is the whole group by Minkowski's discriminant bound applied to the field fixed by that closure. A proper subgroup of a finite two-group lies in a normal subgroup of index two. Thus inertia itself is the whole group, a contradiction. In particular the ordinary class number of $T$ is odd, by the Hilbert class field theorem.

Consequently an element of $T^\times$ with all finite orders even is a unit modulo squares. If it belongs to $1+4\mathcal O$ at every dyadic place it is a square: adjoining a square root is everywhere unramified at finite places by the étale equation $t^2+t=(x-1)/4$ at two.

At an odd $q\equiv3\bmod4$ split in $T$, a unit class is determined by its quadratic residue symbols at all primes over $q$. The kernel is a submodule of $\mathcal O_T^\times/\mathcal O_T^{\times2}$ for the cyclic two-group $\operatorname{Gal}(T/\mathbf Q)$. That module is regular: the norm to $T$ of the circular unit with signature $U$ has signature polynomial $U\bmod (1+z^M)$, invertible since $U(1)=1$. Its translates give $M$ independent signatures, exhausting the dimension by Dirichlet's unit theorem. In a regular cyclic two-group module over $\mathbf F_2$ any nonzero submodule contains the invariant line. Here the line is generated by $-1$, which has nonsquare residue at $q$. This proves injectivity. It applies as well to even-valuation elements that are units at $q$, by first removing the global square factor.

## 3. Reading the sign

Let $P_0$ be an integral rational nonsplit CM point with the real diagonal description of the Sylow comparison, and $\epsilon_0=\operatorname{sign}(J_0-1728)\ne0$. Suppose that for some $\delta=\pm1$
$$
                     \frac{r(P)}{r(P_0)}=\delta B
                                   \quad\bmod T^{\times2}.              \tag{2}
$$
We claim that $\epsilon=\delta\epsilon_0$. Also, choosing the appropriate end of the actual real path, the horizontal labels $h,h_0$ satisfy $[h/h_0]\in G^M$.

In fact the sign difference vector for the ratios before taking the norm is given by (3) and (5) of the Sylow comparison. Those identities are purely real and use no condition on the denominator or on the dyadic point. In the notation there, $[h/h_0]=[a^{2k}]$, $u,u_0$ are the two type bits and $e$ is odd. The signature difference after the norm is represented modulo $(1+z)^M$ by the polynomial with order at one equal, up to truncation, to the order of
$$
          (1+z^{2k})(1+z^{e-2k})+
                   z^{e-2k}(1+z^{2b(u-u_0)})
$$
minus one. The two terms have respective orders $1+2^{v_2(2k)}$ and $M$ in unlike types, the latter infinite in equal types. A zero term has order infinity. By (2) the signature is constant, so the order after subtraction is at least $M-1$. This forces $M\mid 2k$ since a finite first order is odd. The signature is now identically zero for like types and identically one for unlike types, proving both claims.

## 4. Applying the local tests

Neither 2 nor 3 is a pole: every pole is $\pm1\bmod p$. If $2\nmid A$, take the reference of discriminant $-7$ or $-28$ according as $J\equiv1$ or $3\bmod4$. As in [the two ordinary disks, §2](R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md), $(-7/p)=-1$ and $R(P)/R(P_0)$ belongs to $1+4\mathcal O$ at all dyadic places. Put $\delta=\pm1$ with $\delta\equiv B\bmod4$. Then $r(P)/(\delta B r(P_0))$ has all finite orders even and belongs to $1+4\mathcal O$ at two. By §2 we have (2). As $\epsilon_0\equiv-J\bmod4$, this gives $\epsilon\equiv-BJ\equiv-A\bmod4$.

For an odd $q\equiv3\bmod4$ split in $T$ at which $P,P_0$ have the same noncuspidal marked reduction, $q\nmid B$, the ratio $r(P)/r(P_0)$ is one modulo all primes over $q$. Here the signed ratios extend as units off the cusps: pull back the twenty-fourth powers to full level and use the unit Fourier leading coefficients and normality, as in [the extension argument at two, §4](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md). The same proof works at every $q\ne p$ since $1-\zeta_p^i$ for $i\ne0$ is a unit there. Set $\delta=(B/q)$, the Legendre symbol. Then $\delta B$ is a square at $q$ and §2 gives (2). In particular
$$
                         \epsilon=\epsilon_0(B/q).                     \tag{3}
$$

When $q=3$ and $3\nmid A$, a local good model is
$$
                y^2=x^3+x^2+C,\qquad j=\frac{4096}{-64C-432C^2}
$$
by Hensel lifting. For $J\equiv1,2\bmod3$ respectively we get $C\equiv2,1$ and Frobenius traces $1,-2$ by counting at $x=0,1,2$. The discriminants are $-11,-8$ respectively. Thus Frobenius is inside the Cartan and determines it uniquely. These discriminants must give nonsplit Cartans. The corresponding CM curves have invariants $-32768,8000$ respectively (A. Bajolet, Y. Bilu, B. Matschke, [*Computing integral points on $X_{\rm ns}^+(p)$*](https://arxiv.org/pdf/1212.0665), 2020 version, Table 1). They have the required residues, and their marked reductions coincide with the actual one since the model of a given $J$ is unique up to twist here and the Cartan is unique. Their real types give $\epsilon_0\equiv-J\bmod3$. Thus (3) gives $\epsilon\equiv-BJ\equiv-A\bmod3$.

Finally, for $p\equiv13\bmod24$ one has $N=2$, $2$ nonsquare and $3$ square modulo $p$. Hence $M=2$ and 3 splits in $T$. This proves the stated simultaneous conclusion. These tests still allow the compatible numerator classes at arbitrarily large heights.
