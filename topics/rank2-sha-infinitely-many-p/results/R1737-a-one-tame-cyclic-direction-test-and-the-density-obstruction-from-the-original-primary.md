# R1737 — A test with one tame cyclic direction and a bound on the original exponent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-one-tame-cyclic-direction-test-and-the-density-obstruction-from-the-original-primary.md)。以下保留全部证明正文。

# A one-tame-cyclic-direction test and the density obstruction from the original primary

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $k=\mathbf F_p$ and sufficiently large nonanomalous ordinary $p$ as in [the full relative double derivative](../notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md). Put
$$
 S=\operatorname{Sel}_p(E/\mathbf Q),\quad M=E(\mathbf Q)^\wedge_p,\quad
 T=\Sha(E/\mathbf Q)[p^\infty],\quad
 n=\dim_k T[p],\quad \delta=\operatorname{corank}T .
$$
We identify $M/p$ with its Kummer plane. The integers $n,\delta$ are even. Assume $n>0$. Choose a row $l$ on $S$ nonzero on $M/p$, put $L=\ker l$, and fix $0\ne P\in L\cap(M/p)$. Identify $L/kP=T[p]$ by the natural map.

Fix $b\ge1$. Use just **one** acyclic split cyclic direction at a time, with field $D/F$ of degree $p^b$, rotation $\sigma$ and residual character $\chi$ of row $l$. It may be supported on multiple split primes. Its residual quadratic form on $L$ gives the intrinsic functional
$$
                   \rho_\chi\in T[p]^\vee,\qquad
                   \rho_\chi(\bar v)=C_\chi(P,v),\quad v\in L.        \tag{1}
$$
Use the anticyclotomic layers $F_m$ and the wild generator $\gamma$. Write $L_m=DF_m$, take any $m\ge a+b$, $a\ge0$, and let $V\in E(L_m)$ be an actual point of trace zero to $L_a$. Set
$$
  Z_j(V)=\sum_{u=0}^{p^b-1}\sum_{h=0}^{p^m-1}
           u^j\left\lfloor h/p^a\right\rfloor\,\sigma^u\gamma^h V
                             \quad\text{in }E(L_m)/p^b,\quad j=0,1
$$
with weight one in the tame coordinate for $j=0$. Say that a direction passes at precision $b$ if for some such levels and point,
$$
          Z_0(V)=0,\qquad 0\ne Z_1(V)\in\operatorname{res}(M/p^b).
                                                                    \tag{2}
$$
The rationality condition on the **class** in (2) is essential to this test. It requires congruence to a rational point, not rationality of a chosen representative of the sum.

For a witness write $p^t$ for the exact content of $Z_1$ in $M/p^b$, $0\le t<b$. Define $T_{\ge j}=p^{j-1}T[p^j]\subseteq T[p]$ for $j\ge1$. Then
$$
                \boxed{\qquad \rho_\chi(T_{\ge t+1})=0 .\qquad}      \tag{3}
$$
Every functional in (1) can be prescribed at any fixed depth, with the given row. Consequently the following are equivalent:

* $T$ is finite.
* At some precision $b$, one can find $n-1$ passing cyclic directions whose functionals (1) are independent.
* At some precision $b$, **every** such direction passes.

More precisely if $T$ is finite, every direction passes at each $b>\tfrac12\operatorname{length}T$. If $T$ is infinite, the span of the functionals of all passing directions, allowing even different $b$, has dimension at most $n-\delta$. In particular for $n=2$ it suffices to find one passing direction of nonzero functional. More generally, taking one direction for each functional at any depths, the proportion passing is at most $p^{-\delta}$ in the infinite case. This counts the space of functionals, with no assumption about the prime density of a condition involving actual points.

## Necessity at finite precision

Use the ordinary graph at precision $s$ sufficiently large as in the [high wild point orbit proof](../notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md), with $s>b+\operatorname{length}(T/T_{\rm div})+1$. Its validity and the wild division argument there and in the full double derivative calculation apply to an arbitrary acyclic split $D$. Dividing the vector of $V$ by $\gamma^{p^a}-1$ in the free local coordinate module and projecting away the wild factor gives a vector $y$ in the tame kernel at precision $b$. The weighted wild sum with no tame sum is its negative restriction. In the tame variable $X=(\sigma-\sigma^{-1})/2$ take the truncation through degree three. It is valid at precision $b$ since the coefficients of degrees one through three of $(1+X)^{p^b}-1$ are zero there for $p>3$, also after a change with unit tangent.

The condition $Z_0=0$ gives $y(0)=0$, since the norm inserts the augmented vector in an injective copy of the original module. The coefficient of degree one of $y$ is the original vector $x$ for $Z_1$, up to a common sign by the moment identity. This uses restriction injectivity over these fields. In particular it has only positive coordinates, which are $p^t R$ for a primitive rational Kummer vector $R$ at precision $b$. Use a constant basis as in the [integral moment calculation](../notes/2026-12-10-the-first-integral-split-moment-and-the-divisible-original-selmer-module-at-arbitrary-precision.md), so the tame matrix has the expansion
$$
          \mathcal A(X)=
               \begin{pmatrix}
                   A+X^2 Q+\cdots & X\ell+\cdots\\
                   -X\ell^{\rm t}+\cdots&0
               \end{pmatrix}.
$$
Here $A,Q$ are alternating and the omitted terms have the indicated even or odd parity. On reduction, $\ell^{\rm t}$ is $l$ up to an overall nonzero factor, and $Q$ on $L$ gives $C_\chi$ up to a common nonzero factor. Write the positive and negative parts of $y$ as $X x+X^2 x_2+X^3 x_3+\cdots$ and $X^2 z_2+\cdots$. The indicated equations of orders two and three give
$$
              \ell^{\rm t}x=0,\qquad
                         A x_3+Q x+\ell z_2=0\quad\bmod p^b.        \tag{4}
$$
In particular $R\bmod p$ belongs to $k^\times P$.

Let $\bar v\in T_{\ge t+1}$. Its lift to $L$ has a representative $v$ in the positive kernel of $A$ at precision $t+1$ with $\ell^{\rm t}v=0$ there. Indeed the image of $\operatorname{Sel}_{p^{t+1}}$ in $S$ maps onto $T_{\ge t+1}$ by Kummer and contains the full point plane. First lift the desired vector of $L$, then correct with a rational vector whose value under $\ell^{\rm t}$ is a unit; the correction can be taken zero modulo $p$. Multiplying any lift of $v$ to precision $b$ by $p^{b-t-1}$ now gives a vector killed by $A$ and $\ell^{\rm t}$ modulo $p^b$. Pair it with the second equation of (4). The result is
$$
                        p^{b-1}v^{\rm t}Q R=0\bmod p^b .
$$
This is precisely (3). In particular the obstruction survives cancellation of the full content of the rational vector regardless of the contents of $x_2,x_3$.

## Attainment when the original group is finite

Suppose $\delta=0$ and $b>w=\tfrac12\operatorname{length}T$. Use the high wild nonvanishing theorem for the chosen $D$, with $a$ at least its threshold and $m\ge a+b$. The Pfaffian argument for the high wild point orbit, through the construction of the actual relative point, works without any codimension hypothesis on $D$. In detail, the finite-level vector of submaximal Pfaffians wedges to zero with every kernel vector. Limiting reductions in the compact module therefore have zero projection on character factors of multiplicity greater than one. All factors of wild order greater than $p^a$ are occupied by points. Multiplication by $\gamma^{p^a}-1$ leaves a completed relative point by saturation. It may be replaced by an integral relative point modulo $p^b$.

In the wild division computation for this point one may take the full unmultiplied Pfaffian vector before projecting. Thus $y$ at the tame level is the signed Pfaffian vector itself at each sufficiently large precision along the stabilized subsequence. Its constant is zero by the three independent point classes over $F$. Its degree-one coefficient in the positive coordinates is, up to a unit,
$$
                            p^w\,\mathcal J(\ell|_M)
$$
in the two free positive coordinates, where $\mathcal J$ sends a row on the rank-two plane to its perpendicular column using a volume form. Indeed the constant positive block has the alternating pairs $p^{a_i}J_2$, $\sum a_i=w$, and the two rational zero coordinates. To reach degree one in a submaximal Pfaffian one must use all nonzero pairs and one linear entry of the last column. The negative coordinate has degree at least two. The two free coordinates here give exactly the rational Kummer plane at precision $b$ by taking $s$ sufficiently large. Since $l|_{M/p}$ is nonzero, the content is exactly $t=w$. This proves (2) for every chosen direction without requiring any regularity of its quadratic form.

## Prescribing the tests

For clarity, the surjectivity needed here concerns a quadratic **value** at a single direction. With the prescribed depth take fresh split prime characters as in the [deep first and mixed prescriptions](../notes/2026-12-10-simultaneous-primitive-split-traces-at-all-depths-with-one-common-exceptional-set-of-slopes.md). Start with one direction of row $l$, and vary it by characters of row zero. On this linear space the alternating quadratic map restricted to $L$ has every nonzero scalar combination of infinite polarization rank. Indeed for any nonzero character of row zero the mixed differential on the full $S$ can be varied through all alternating forms by fresher directions of row zero. Restriction to $L$ is onto, so every nonzero vector has nonzero pairing with some vector under each nonzero scalar combination. The same assertion holds after applying the surjection from alternating forms on $L$ to functionals on $L/kP$ by evaluation at $P$.

Choose a finite subspace where all nonzero scalar combinations on this last target have polarization rank greater than $2n$. This is possible by taking the sum of finitely many subspaces witnessing each bound. On translating by the starting direction the quadratic parts are unchanged. The complete additive character sums of all the nonconstant scalar combinations have absolute value at most $p^{\dim U-R/2}$ on this finite subspace $U$ with minimum rank $R$, by squaring and using orthogonality away from the radical. Fourier inversion gives a positive count for every target since $(p^n-1)p^{-R/2}<1$. Lift the nonzero coordinates to units at depth $b$ to obtain the desired cyclic fields. One may use disjoint supports for the successive choices.

Finally all passing functionals annihilate $T_{\rm div}[p]$ by (3), proving the dimension and proportion bounds. As $\delta$ is even, $n-1$ independent passing functionals force $\delta=0$. The other implications follow by attainment and prescription. More quantitatively, $n-1$ independent witnesses with maximum content $t_0$ force $T_{\ge t_0+1}=0$, since this group has even dimension by the alternating finite pairing and even divisible corank. Thus $p^{t_0}$ kills the **entire usual original primary**. The same argument with any number of witnesses bounds each even dimension $\dim T_{\ge j}$ by the codimension of the span of the functionals of witnesses with $t<j$.
