# Exact additive descent in the noncyclic bad second field

Use $E,p,r,N,H_i,K,F_x,L,n,t,j,B,\tau,T$ and the hypotheses of [the noncyclic multiplicative calculation](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md). Thus $L/K$ has first projective group of dimension three, $t=p^2$, $F_x/K$ is cyclic of degree $p$ and jump $n=p+1$, and the last lower jump of $L/K$ is
$$
                 B=dt+j,\qquad d=n-j,\qquad 3\le j,\quad p d>2n .
$$
We take $p$ sufficiently large, so $3\le d\le p-2$ as well, by the explicit tame weights in §1 of that calculation. Take one simple sibling multiplicity at a time. Write $B_2$ for the space of the additive derivatives at distance two with their canonical descents over $H_2$.

Choose $P_x$ generating each initial line and a common pairing root. On $E_{1,x}=E/\langle P_x\rangle$ choose the point $P'_x$ of one outward line mapping to $P_x$ under the dual. Let $\lambda_x$ denote the second derivative on that leaf, given by the pointed unit at $P'_x$ in the transported frames. Its translates by the $p$ powers of $\tau$ are a basis for that initial subtree. This follows from [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md), §§1–3, with the normalization of [the pointed identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md). These formulas apply before passing to level three, by the scalar descent and independence argument in §1 of [the finite comparison](R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md).

Take leading residues $a_x$ of the initial $P_x$ in a common special coordinate as in [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), §2. Choose $a'_x$ with $(a'_x)^p=a_x$. For $c=(c_x)_x$ over $\mathbf F_p$ define
$$
                       M_k(c)=\sum_x c_x(a'_x)^{2+(p-1)k}.
$$
Scaling all $a'_x$ by a common factor has no effect on the zero conditions.

**Theorem.** The subspace of $B_2$ finite for the $q$-Kummer condition at every place over $p$, on the entire indicated sibling copy, is
$$
                  T^2B_2+\left\{\sum_x c_x T\lambda_x:
                                    M_k(c)=0\quad(k=0\text{ or }2\le k\le d)\right\}.
                                                                            \tag{1}
$$
Its multiplicity is
$$
                      (p-1)p-1+\max(0,2j-n+1).                              \tag{2}
$$

## 1. Valuations and the moving transverse parameter

Put $\xi^{p^2-1}=p$, $\widetilde L=L(\xi)$ and $\widetilde F_x=F_x(\xi)$. Use the valuations $v_L,v_F$ extended from $L,F_x$ respectively without renormalizing at this tame step. In particular $v_L=t v_F$. The tame index is $p-1$, and $\mu_p$ is rational on the enlarged fields. Use the term weight for the order of the coefficient of a differential relative to the logarithmic differential of a uniformizer. We write $O_F(a)$ for terms of order at least $a$ in this valuation, and use the analogous notation for logarithmic weights. Set $\rho=2/(p-1)$.

We spell out why the base enlargement gives an equivalence for both tests here and in the noncyclic multiplicative calculation. By the final paragraph of [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md), the actual first completion including the auxiliary paths has index $n$. Thus passing from the second completion to $L$ after taking a sufficiently large unramified base is unramified. For $q$ the positive breaks are unchanged, and an unramified character is finite. For $h$ a unit depth below the threshold in a prime-to-$p$ grade stays exact over an unramified extension by the same unit filtration, and a nonunit valuation modulo $p$ stays nonzero. The formal models and index computations apply already over the completion, by unramified descent of good reduction and the same derivative orders. Thus the tests can be checked after this enlargement.

The finite additive condition over $L$ is break at most $p^4-1$, by the local $q$ calculation in §3 of the finite comparison. After identifying additive characters with multiplicative classes via the pairing root over $\widetilde L$, this is equivalent for our units to vanishing of the logarithmic differential at all weights below
$$
              D=\frac{p\,v_L(p)}{p-1}-p^4=\frac{2p^4}{p-1}
                         =t(2n+\rho).                                     \tag{3}
$$
Indeed a nonzero multiplicative depth below the ordinary Kummer threshold gives the threshold minus depth as the break, in our normalization. Weight $D$ itself has integer exponent $2p^4$ divisible by $p$ in $\widetilde L$. The test thus follows by removing $p$-th powers, as in §3 of the noncyclic multiplicative calculation. We work with characteristic-$p$ truncated Laurent differentials below the absolute index, allowing a pole by clearing it first. Equation (5) of that calculation also holds at the tame enlargement with these normalized weights, because a tame extension multiplies a uniformizer logarithmic differential by a unit. Thus a weight $a$ over $\widetilde F_x$ goes to $ta+j(t-1)$ over $\widetilde L$ in the range used below.

Fix a reference initial auxiliary path to the common special endpoint, and transport all the displayed data through that path. We use special coordinates as in §§2–3 of rooted independence. At the first quotient choose the special formal coordinate so that the special dual map to the original endpoint has coordinate $Z=s^p$ where $Z$ is the chosen special coordinate downstairs. This is possible by the Frobenius factorization of the purely inseparable map. The law in $s$ is additive through degrees $<p^2$ since the one in $Z$ has this property. Lift the coordinate on the actual first quotient equivariantly for the Teichmüller subgroup of $\mathbf Z_p^\times$, by averaging. Modulo $F_x$-order $p$ the pointed prime-to-$p$ marked quotient is constant in characteristic $p$, since its Hasse valuation is $1/n$ in absolute normalization. We can and do take the coordinate to be the chosen special one to that precision.

Let $s_x$ be the coordinate of $P'_x$ and put
$$
                   z_x=s_x^{p-1},\qquad Y_x=s_x^{1-p^2}=z_x^{-n}.
$$
Here $v_F(s_x)=1/(p-1)$ by the transverse Newton polygon in [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md), §1. The scalar subgroup on the initial frame acts on $P'_x$ by the same scalar, by uniqueness on the chosen line. Thus $z_x,Y_x$ lie in $F_x$. These symbols are new choices for the additive argument.

The dual map has derivative of $F_x$-order $p^2$. Modulo that order it factors through relative Frobenius followed by an isomorphism, as in §3 of [the multiplicative sphere relations](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md). The Frobenius twist of the first quotient is constant to this precision, since the original first quotient is constant modulo order $p$. The target is also constant, and the residual isomorphism uniquely determines the isomorphism by rigidity. Consequently
$$
                             s_x^p= Z_x+O_F(p^2),                            \tag{4}
$$
where $Z_x$ is the transported parameter of $P_x$ on the initial curve. This argument permits the $s$-coordinate to be specified only modulo order $p$ before taking its $p$-th power.

The linearity in (2) of rooted independence now gives, in the common field,
$$
             s_x=a'_x U+(a'_x)^p V+O_F(p),\qquad
             v_F(U)=1/(p-1),\quad v_F(V)\ge p/(p-1).                      \tag{5}
$$
Indeed solve the two equations on an initial basis, and take $p$-th powers using (4) and the initial linearity. For the second valuation note that $Z_x=a_x\xi+O(\xi^p)$: the permitted exponents are $1\bmod(p-1)$ by the scalar action. All residue coefficients in these comparisons are lifted from the unramified base. Their $p$-th-power congruences are used strictly below $v_F(p)=pn$.

The special auxiliary variations of rooted independence change $s_x$ to $s_x+b s_x^p$ modulo $F_x$-order $p$, with $b$ ranging over $\mathbf F_{p^2}$. In fact the dual squares commute, so the relative map on the first special quotient is given by the corresponding Frobenius change of coefficients. In (5) this replaces $V$ by $V+bU^p$, since $V^p$ has order greater than $p$. These variations are used to prove necessity. For sufficiency (5) holds separately for every initial auxiliary path, with its own common coordinates and with all $a'_x$ scaled by a common factor.

## 2. Differentials of the normalized inverse powers

We prove
$$
         TY_x=A+O_F(p),\qquad
         \operatorname{wt}_L dY_x=-B,\qquad
         \operatorname{wt}_L(dY_x-dY_y)\ge pt-B,                            \tag{6}
$$
where $A$ is a common nonzero residue lift on each fixed auxiliary path.

In the first quotient $\tau P'_x$ differs from $P'_x$ by a nonzero multiple of the transported reverse point. Its parameter $q_x$ lies in $K(\xi)$ and has $F_x$-order $p^2/(p-1)$. The special additive law through degrees $<p^2$ and the constant model modulo order $p$ imply
$$
                         \tau s_x-s_x=q_x(1+O_F(p)).
$$
Indeed every nonlinear term contains the variable of the added point, and terms of total degree at least $p^2$ have extra order at least $n$ after removing it. The quotient $q_x/s_x^{p^2}$ is constant modulo $F_x$-order $p$. To see this, $q_x$ is in the scalar Teichmüller character of $K(\xi)/K$, so the orders in its expansion are separated by $p$ in $v_F$. The parameter $s_x$ is a uniformizer of $\widetilde F_x$, so the next relative term after taking the $p^2$-th power has $F_x$-order at least $p$ as well. The leading orders agree, and taking leading monomials in a common uniformizer of $\widetilde F_x$ also requires control of the change of uniformizer for $q_x$.

For that last point, write $q_x$ as a unit from the unramified base times $\xi^{p}$ modulo relative order $p$, since $v_F(\xi)=p/(p-1)$. Both $\xi$ and $s_x^p$ have order $p/(p-1)$. Their quotient is a unit of $F_x$, by the scalar character. Hence $(\xi/s_x^p)^p$ is constant modulo order $p$. This verifies the claimed precision in the common coordinate. Expanding $Y_x=s_x^{1-p^2}$ now gives $TY_x=A_x+O_F(p)$ with $A_x$ a nonzero unramified constant.

By (5) all $Y_x$ have common leading coefficient in $L$, since $(a'_x)^{p^2-1}$ is independent of $x$. Apply the negative-exponent argument of §2 of the noncyclic multiplicative calculation to $Y_x/A_x-Y_y/A_y$. Here we have lower bound $pt$ for the order of the $T$-difference in place of $nt$. This suffices since $pt>B$. Thus no negative prime-to-$p$ exponent occurs. All group differences are integral since the action on $F_x$ is through powers of $\tau$. Applying the plane argument there shows the coefficient at $-nt$ vanishes. Consequently all $A_x$ have the same residue, and taking identical lifts proves the first formula of (6). The same exponent calculation gives the rest of (6): terms of exponent divisible by $p$ contribute to $T$ at orders above $nt$, and a prime-to-$p$ exponent $a$ contributes at $a+B$. This gives first such exponent $-B$ in $Y_x$ and none below $pt-B$ in a difference.

In a fixed calculation we may therefore replace every $dY_x$ by one common differential $\Omega$ of weight $-B$, with relative error of weight at least $pt$. The same argument applies separately to each auxiliary variation, for which the common differential may change. All uses of these Laurent expansions are valid after clearing the pole $nt$ and staying below weight $v_L(p)-nt$.

## 3. The two tests on the first two powers of T

Put $K_k=2+(p-1)k$. The differential of the pointed unit for $\lambda_x$, in the scalar frame, has the form
$$
                        \sum_{k\ge0} f_k s_x^{K_k}\,ds_x/s_x                 \tag{7}
$$
in weights below $p$ over $\widetilde F_x$. This is (3) of rooted independence applied to the common first special quotient, since the curve with its last lines is constant to that precision. The coefficients are the same for all $x$ on a fixed path. For the path tests with varying $b$ one may hold the special endpoint and last pair fixed so $f_0\ne0,\ f_2=f_0^p$ by the same argument. The required pair exists by the logarithmic moment test, and avoiding the two reverse edges is included in the path construction. On varying $b$ in (7) use the actual new parameter specified after (5). The scalar converting the pairing to $C$ is common since all initial paths have the same degree.

Each application of $T$ to a logarithmic differential on $\widetilde F_x$ increases its normalized weight by at least $n$, by the cyclic break. More precisely $TY_x=A+O_F(p)$ gives
$$
            \tau s_x=s_x\left(1+A z_x^n+O_F(n+p)\right)
$$
in the characteristic-$p$ truncation, by extracting the $(1-p^2)$-th root. The term of weight $\rho+k$ in (7) thus acquires coefficient $A(1-k)$ at weight $\rho+k+n$, with error at weight at least $\rho+k+n+p$. All terms of initial weight at least $p$ are harmless after one $T$, by the transfer of weights to $L$ and $j\ge3$. After two applications all terms are harmless by (3), since even the initial minimum $\rho$ becomes at least $\rho+2n$ over $\widetilde F_x$. This proves $q$-finiteness on $T^2B_2$.

First eliminate undifferenced terms. Consider an arbitrary combination with coefficients $c_x$ on $\lambda_x$ and any remaining terms in $TB_2$. Use only the weights up to
$$
                    t(\rho+n/2+1)+j(t-1).
$$
This is below (3) and below every contribution of $TB_2$. As $ds_x/s_x=dY_x/Y_x$ in characteristic $p$, (7) becomes $\sum f_k s_x^{p^2+1+(p-1)k}dY_x$. Replace $dY_x$ by $\Omega$ via (6), and $s_x^{p^2}$ by $(a'_x)^{p^2}U^{p^2}$ using (5), to the required relative precision. Removing common nonzero factors leaves
$$
                       \sum_{x,k} c_x f_k a'_x
                              (a'_x U+(a'_x)^p V)^{1+(p-1)k}.             \tag{8}
$$
We used $(a'_x)^{p^2}/a'_x$ constant across $x$. In this expression taking $i$ copies of $V$ costs at least $i$ further units of $v_F$ and produces exactly $M_{k+i}(c)$ after summation. The base weight before this increase is $\rho+k$ over $\widetilde F_x$, or $t(\rho+k)+j(t-1)$ after the common factors in $L$.

The successive tests force $M_0,M_1,\ldots,M_{n/2+1}$ to vanish. Indeed for the first nonzero moment $M_h$ only $k+i=h$ can contribute at its initial possible weight. Use $V+bU^p$ in (8). At $h=0$ the coefficient contains $f_0$. At $h=1$ its slope in $b$ is nonzero by $f_0$. For $h\ge2$ the $k=0$ term has degree one in the parameter and the $k=1$ term is a $p$-th power, so neither can contribute. The highest degree $h-2$ in $b$ comes from $k=2$ with nonzero coefficient proportional to $f_2{2p-1\choose h-2}M_h$. All degrees are smaller than $p^2$, giving a detecting input. By Frobenius, vanishing of $M_h$ gives vanishing of $M_{2-h}$ with indices modulo $n$, because $(a'_x)^{p^2-1}$ is constant. This supplies every index, and Vandermonde gives $c_x=0$ for all $x$.

It remains to test $\sum c_x T\lambda_x$. Its low differential is
$$
                    A\sum_{x,k} c_x(1-k)f_k
                                     s_x^{2p^2+(p-1)k}dY_x .
$$
Indeed the extra $z_x^n$ comes from applying $T$ to (7), and one more from converting $ds_x/s_x$ to $dY_x$. Replacing the latter and the $2p^2$-th powers as before leaves, up to common factors,
$$
                  \sum_{x,k} c_x(1-k) f_k (a'_x)^2
                                     (a'_x U+(a'_x)^p V)^{(p-1)k}.        \tag{9}
$$
Its full starting weight including the removed factors is $D-B$. Thus exactly the indices $h=k+i\le d$ can contribute, since $dt<B<(d+1)t$. The $k=0$ term gives only $M_0$ and $k=1$ is killed. Hence all the conditions in (1) suffice, on any path. Conversely the first nonzero required moment is detected by $f_0$ for $h=0$ and for $2\le h\le d$ by the highest power $b^{h-2}$ with coefficient proportional to
$$
                            -f_2{2p-2\choose h-2} M_h(c).
$$
The binomial coefficient is nonzero since $d\le p-2$. The error $O_F(p)$ in (5) is harmless in (8) and (9), since the required relative precisions are at most $n/2+1$ and $d+j/t$, both less than $p-1/(p-1)$. This proves the local characterization.

## 4. Transport and dimension

The conditions do not depend on the choice of second leaves since changing a lift changes $T\lambda_x$ by $T^2B_2$. The global residual normalizer preserves all the zero conditions: on the leading parameters its action is multiplication or multiplication composed with Frobenius. Rescaling an initial generator by $a$ scales the derivative by $a^2$ and each moment coefficient by the same power. Transport of the pairing adds a single common inverse determinant factor, as in [the adjoint calculation](R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md), §1. Conjugation preserves the axis and changes $T$ only by a nonzero scalar modulo $T^2$. The auxiliary group permutes the full set of sibling inputs. Thus the local characterization is valid simultaneously at all the required places.

The Frobenius pairing of moment indices is $h\leftrightarrow 2-h\bmod n$. After imposing the indices $0,2,\dots,d$ and their partners, the remaining indices are $1$ and the interval $d+1,\ldots,n+1-d$ when nonempty. These count the remaining dimension over $\mathbf F_p$: after scaling the common leading residues into $\mathbf F_{p^2}$ the moment matrix is a Vandermonde matrix times an invertible diagonal, and paired rows give the conjugate scalar equations. The remaining dimension is therefore $1+\max(0,n+1-2d)$. Adding $(p-2)n$ for $T^2B_2$ gives (2).
