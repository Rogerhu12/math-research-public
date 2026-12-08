# Ray character conditions over the pure cubic field and one common local restriction on auxiliary two-Selmer groups

Assume the five-field situation and use the notation of [the genuine three-lines calculation](./R2119-the-ramified-character-of-the-actual-three-lines-in-the-five-fields.md) and [its smooth-difference supplement](./R2119-smooth-cube-differences-excluded-by-the-actual-three-line-character.md). Thus $d=11,19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $B>0$ is the true noncube pole parameter, $W=\mathbf Q(t)$ with $t=\sqrt[3]B$ real, $M=\mathbf Q(\zeta_3)$ and $W^g=WM$. Both actual curves $E,A$ are in the same normalized linear CM comparison at an original $p>37$. Let $P$ be the whole product of levels on this single $A$ as in that calculation. At a good $q$ with $16q<P^2$, the integer traces of $E,A$ agree; at a good assigned $q=p_i$ the equality holds by supersingularity. Where the exact common comparison at the gcd $N$ of all pole orders is available, $P$ may be replaced by $N$ in these small-prime tests: an $r\mid N$, $r\ge5$, is good supersingular on both curves, and at $2,3$ the original $p>37$ already equates the good traces. The definition of $B$ is the one in the cited statement.

Let $\chi$ be the sign on the two blocks of the real partition of the four original three-lines. Its conductor is a squarefree ideal $\mathfrak m$ of odd norm, with no infinite component. For $d=11$ this is the degree-two prime of $W$ above $11$. For the other four $d$, $d$ splits completely, and $\mathfrak m$ contains two of its three primes. Write $\mathfrak d_0$ for the remaining prime. The other two factors of $\mathfrak m$ are the linear and ramified primes above $3$, where $W\otimes\mathbf Q_3=\mathbf Q_3\times\mathbf Q_3(\zeta_3)$. Throughout the following tests the *one* choice of $\mathfrak d_0$ must serve simultaneously.

We give an exact finite linear system for the existence of a quadratic character satisfying these necessary ramification and prescribed Frobenius conditions. Every such character cuts out two blocks in an $S_4$ extension with the specified resolvent. This direction produces a candidate number field; realizing it by the particular elliptic curve and by a congruence at an original prime is an additional requirement. We then prove a restriction on all of the two-Selmer groups of an explicit family of rational auxiliary elliptic curves, and give an integral two-parameter exclusion using two rational points of a single auxiliary curve.

## The local signs that enter the system

For a good $q\ne3,d$ with equal integer traces, put $a=a_q(A)\bmod3$. All the entries in a row refer to the same $\chi$.
$$
\begin{array}{c|c|c|c}
q\bmod3&a&\text{splitting in }W&\text{values on the primes above }q\\ \hline
2&0&(1,2)&(+,+)\\
2&\ne0&(1,2)&(-,-)\\
1&0&(1,1,1)&\text{one }+,\ \text{two }-\\
1&\ne0&(1,1,1)\text{ or }(3)&\text{all }+
\end{array}
$$
At a true pole every prime has positive character independently of its size. If the indicated decomposition is impossible for the known $W$, that row is already an obstruction. To check the table, an original Frobenius with negative determinant sign is a transposition for trace zero and a four-cycle for nonzero trace. In the first case it and its powers keep a letter fixed and cannot exchange two blocks. In the second, it exchanges the two blocks of the fixed matching, and its square exchanges the blocks of the two moved matchings. With positive sign, trace zero gives a double transposition; it fixes all three matchings and is central in exactly one stabilizer. Nonzero trace gives a scalar projective element or a three-cycle, which gives respectively three positive primes or one positive prime of residue degree three. These are Frobenius statements on the original four lines. The good prime $q=2$ always has the first row: $2$ is inert in $k$, so $a_2(A)=0$, and the original odd congruence and Hasse equate the traces. We do not form a mod-three Frobenius at $q=3$.

The preceding exact local calculation also supplies a small unramified prime-ideal test even at the rational bad $d$. For $d=11$ the unramified linear $d$-prime is positive. For the other four $d$, $\chi(\mathfrak d_0)=-1$. Indeed the nontrivial projective inertia $v$ at $d$ labels $\mathfrak d_0$, and a Frobenius acts semilinearly on the $\mathbf F_9$-plane and is projectively an involution outside $\langle v\rangle$. It is an even permutation for $d=1\bmod3$, hence a different double transposition, which exchanges the two blocks of the matching labelled by $v$. Its value is independent of the Frobenius lift because $v$ is central at that matching. For $d=11$ the Frobenius is a transposition, with the positive value. At three for $d=11$ every prime of $W$ is positive by the ordinary Borel and the block test.

## An exact character test using ordinary class groups and units

Fix $\mathfrak m$ as specified, including a choice of $\mathfrak d_0$ when relevant. Let $T$ be any finite set of prime ideals of $W$ disjoint from $\mathfrak m$. Prescribe a sign $e_{\mathfrak q}$ for each $\mathfrak q\in T$, for instance from the preceding table and the unramified $d$-place. For a three-split trace-zero row try the three allowed sign assignments, keeping each assignment fixed for all simultaneous tests. Define
$$
 V_T=\{\alpha\in W^\times/W^{\times2}:
       v_{\mathfrak q}(\alpha)=0\bmod2\quad(\mathfrak q\notin T)\}.
$$
At $\mathfrak p\mid\mathfrak m$ such an $\alpha$ has even valuation. Write $u_{\mathfrak p}(\alpha)$ for its local unit part after division by an even power of a uniformizer. Its residue squareclass is independent of the choice of uniformizer and representative. There exists a quadratic character of **exact conductor** $\mathfrak m$, trivial at the real place, taking the prescribed values $e_{\mathfrak q}$, if and only if the following equalities hold for a basis of $V_T$:
$$
 \prod_{\mathfrak p\mid\mathfrak m}
       \left(\frac{u_{\mathfrak p}(\alpha)}{\mathfrak p}\right)
 \prod_{\mathfrak q\in T}e_{\mathfrak q}^{\,v_{\mathfrak q}(\alpha)}
                           =+1.                                      \tag{1}
$$
The characters are always nontrivial because $\mathfrak m$ is nonempty.

Here are source and range of the finite calculation. The kernel $V_\varnothing$ in the map taking valuation parities on $T$ has the exact sequence
$$
 1\longrightarrow\mathcal O_W^\times/\mathcal O_W^{\times2}
 \longrightarrow V_\varnothing
 \longrightarrow\operatorname{Cl}(W)[2]\longrightarrow1 ,
$$
by taking the half-divisor of a representative. The image of $V_T$ in $\mathbf F_2^T$ is the kernel of the map sending a vector $(a_{\mathfrak q})$ to $\sum a_{\mathfrak q}[\mathfrak q]$ in $\operatorname{Cl}(W)/2$. Indeed an ideal with that parity vector can be made principal after multiplying by a fractional ideal square exactly under this condition. This both proves finiteness and gives generators of $V_T$ by ordinary ideal arithmetic. In particular the first sequence has a two-dimensional unit term (signature $(1,1)$, roots of unity $\{\pm1\}$). No class-number assumption occurs.

Necessity of (1) is the product formula on $\alpha$. At an unramified prime not in $T$ its exponent is even. At the conductor primes the unspecified value on a uniformizer has even exponent and the character of the units is the unique nontrivial quadratic residue symbol. For sufficiency take the vector space of fractional ideals prime to $\mathfrak m$ modulo their squares. On a principal ideal $(z)$ with $v_\mathfrak p(z)=0$ at the conductor prescribe the sign $\prod_{\mathfrak p\mid\mathfrak m}(z/\mathfrak p)$, and on the classes of the prime ideals in $T$ prescribe their $e_{\mathfrak q}$. Relations in this subspace are exactly the products of such a principal ideal with a product of $T$-primes that is an ideal square. Their generators $z$ belong to $V_T$, and (1) gives consistency, including a change of generator by a unit. Conversely a member of $V_T$ can be multiplied by a global square to clear its even valuations at the finitely many conductor primes by weak approximation. Thus the test loses no relations. Extend the functional to the whole ideal vector space. It is trivial on all principal ideals with generator $1\bmod\mathfrak m$, without a real positivity requirement, hence defines a character of the finite ordinary ray class group. For the associated finite Hecke character its restriction to units at each conductor prime is the prescribed quadratic residue symbol: choose global generators with arbitrary unit residues there by the Chinese remainder theorem and apply reciprocity. Exact exponent one at every one of these odd places follows. When (1) is solvable the set of extensions is a torsor for the quadratic characters of $\operatorname{Cl}(W)$ trivial at the classes of $T$. This count and (1) describe just the specified finite local conditions.

## Why each candidate gives an $S_4$ quartic field

For any character in the preceding test, induce its sign from $G_W$ to $G_{\mathbf Q}$ on three cosets. The signed permutation image lies in $\mathbf F_2^3\rtimes S_3$, with natural projection the action on $W$ and splitting field $W^g$. The product of the three sign coordinates is the transfer of the quadratic character to $\mathbf Q$ (one may read the product over cycles of a coset permutation). Under reciprocity it is the character evaluated on diagonally embedded rational ideles. This transferred character is trivial: at $11$ in the first case rational units have square residue in the residue field of degree two, and in the four other cases the two identical quadratic residue factors on rational units at each of $3,d$ cancel. At all remaining finite places the character is unramified, and its real component is trivial. A rational character unramified at every finite place and infinity is trivial by the ordinary class number of $\mathbf Q$. Consequently the induced image is in the even-sum semidirect product $V_4\rtimes S_3\simeq S_4$.

The inertia at $d$ is trivial on $W^g$ but nontrivial on exactly two sign positions. For $d=11$ these are the two conjugate positions from the degree-two prime; unramified quadratic base change preserves its tame quadratic inertia. For the others they are the two ramified linear primes. Hence the actual kernel over $W^g$ contains one nonidentity vector of $V_4$. A three-cycle conjugates it through all three nonzero vectors, so this kernel is all of $V_4$ and the total group is $S_4$. The block picture is literal: label the six signed positions by the two blocks in each of three perfect matchings of four letters. Permuting the letters permutes the matchings and their pairs of blocks, and the product of the block-sign coordinates is trivial (check on one transposition, which fixes both blocks of its fixed matching and contributes two canceling signs on the others). This faithful group of order $24$ identifies $S_4$ with the even signed permutation group. The character of the chosen matching is the input character. This describes candidate quartic fields and their normal closures; it neither constructs an elliptic curve with these three-lines nor forces an original exceptional prime.

## A local restriction on simultaneous auxiliary Selmer groups

Choose any signed nonzero squarefree integer $b$ prime to $d$. Its allowed prime support consists of $2,3$, the true pole primes dividing $B$, and optionally further rational primes at which every prime of $W$ is already known to have positive $\chi$. In particular **all** signed squareclasses supported on $6B$ may be used. Put
$$
                   D_b:\ y^2=x^3+b^3B .
$$
All these auxiliary curves have their three roots naturally labelled by the embeddings of $W$, the root for an embedding $\sigma$ being $-b\,\sigma(t)$. With these common labels the following are necessary:

* For $d=11$, the localization of $\operatorname{Sel}_2(D_b/\mathbf Q)$ at $11$ is zero for **each** allowed $b$. In particular every rational point reduces to $2D_b(\mathbf F_{11})$.
* For $d=19,43,67,163$, define $S_b^0$ to be the kernel of localization of $\operatorname{Sel}_2(D_b/\mathbf Q)$ at $3$. At $d$, the linear span of the images of **all** $S_b^0$ over the allowed $b$ has dimension at most one in the common two-dimensional norm-square space of unramified local classes. More precisely it is contained in the line whose coordinate at the same $\mathfrak d_0$ is trivial. Thus two individual Selmer classes, even on different twists, giving distinct nonzero directions exclude the original comparison. A pair of rational points giving them is sufficient.

For details, the exact sequence of the three roots identifies $D_b[2]$ with the kernel of the product on the three signs $\operatorname{Res}_{W/\mathbf Q}\mu_2\to\mu_2$. Its splitting by the diagonal gives
$$ H^1(\mathbf Q,D_b[2])\simeq
       \ker(W^\times/W^{\times2}\longrightarrow
                       \mathbf Q^\times/\mathbf Q^{\times2})
$$
by Shapiro and Kummer; the same holds in every completion with the product of the local fields. The usual $x-\theta$ descent sends a point with nonzero coordinates at the roots to $x+b t$, and the Selmer group requires membership in the actual Kummer image at each place. The formula follows from $\operatorname{div}(x-\theta)=2(T_\theta)-2(O)$ and the Weil pairing, with derivative value at a root; The general local Kummer definition and the Selmer exact sequence are in [Stoll, Descent on elliptic curves, §1](https://arxiv.org/abs/math/0611694); the split sign sequence and the particular degree-two formula used here have been derived above, without imposing an odd descent degree. We use the full Selmer group, so a global rational point representing each class is not required.

At any odd $q\nmid3bB$ the auxiliary equation has good reduction and its roots form an étale algebra over $\mathbf Z_q$. On a local point all valuations of its representing square class are even. For an integral abscissa this follows because distinct roots have distinct residues over the unramified splitting algebra and the product is a square; for a nonintegral abscissa its valuation is even and dominates each factor. At a root one has the same conclusion from the derivative, or by local continuity of the Kummer map. In particular this holds at $d$, where $d\nmid bB$. At unramified $\chi$-places with such even valuations the local character is $+1$. At primes over $2$, true poles, and the further allowed primes outside $3$, the character is identically $+1$. For $d=11$ this also holds over $3$; for the other fields a class in $S_b^0$ is locally a square throughout $W\otimes\mathbf Q_3$, so its contribution at three is $+1$. The real character is trivial.

Apply global reciprocity for $\chi$ to a representative of the Selmer class. At $d$ it has unit squareclasses, and their product norm is a square. For $11$ the degree-two residue must be a square because it gives the sole remaining factor, so also the linear residue is a square by the norm. Unit squareclasses at an odd place are detected by the residue field. The entire localization is therefore zero. At the other four $d$ the residue characters at the two ramified primes multiply to $+1$; the norm-square condition then forces the remaining coordinate itself to be positive. The unit squareclasses with square product in three copies of $\mathbf Q_d^\times$ form a plane over $\mathbf F_2$ and the one specified coordinate cuts a line. This works with a common coordinate for all twists precisely because the quadratic character and its $d$-ramification come from the same original three-lines. Injectivity of local Kummer and invertibility of two on the formal group at these odd good primes give the reduction interpretation for rational points.

## An integral family using two different local directions

Here is one pair of integer parameters, without a smoothness condition on differences of cubes. Put
$$
 X_1=4u,\quad X_2=4v,\quad H=16(v^3-u^3),\quad
 B=(1-H)^2-X_1^3 .
$$
For $b=1$ the two rational points on $D_1:y^2=x^3+B$ are
$$
              (X_1,1-H),\qquad (X_2,-1-H).
$$
Indeed the ordinate-square difference is $4H=X_2^3-X_1^3$. Require $3\mid u,v$, $B>0$ and $B$ a noncube. The points are both divisible by two over $\mathbf Q_3$. We have $B=1\bmod27$ and there is a local unit $w=\sqrt B$ with $w=1\bmod3$. The smooth reductions of the two points agree with the respective reductions of $(0,w),(0,-w)$, of order three. Subtracting these points lands in the formal group, on which doubling is invertible over $\mathbf Q_3$. The auxiliary equation is minimal at three since its discriminant has valuation three. Its displayed reductions are nonsingular by the nonzero derivative with respect to $y$. This proves the required strict local condition.

For each row impose the indicated residues of $X_1,X_2\bmod d$. The cube roots $r$ and the signs are listed in the order shown. At a point with ordinate nonzero the sign vector is $((X_i+r)/d)_r$; for $11$ the single displayed sign is the linear component. All values in the table are in $\mathbf F_d$.
$$
\begin{array}{c|c|c|c|c|c|c}
d&B&(r)&(X_1,Y_1)&(X_2,Y_2)&((X_1+r)/d)&((X_2+r)/d)\\ \hline
11&1&(1)&(9,9)&(5,7)&-&-\\
19&8&(2,3,14)&(15,18)&(1,16)&+--&-+-\\
43&2&(20,32,34)&(42,1)&(7,42)&-+-&--+\\
67&3&(18,53,63)&(65,53)&(27,51)&+--&--+\\
163&1&(1,58,104)&(147,44)&(21,42)&--+&+--
\end{array}
$$
For an additional direct residue check, the two tuples $X_i+r$ before taking symbols are respectively $(10),(6)$ at $11$; $(17,18,10),(3,4,15)$ at $19$; $(19,31,33),(27,39,41)$ at $43$; $(16,51,61),(45,13,23)$ at $67$; and $(148,42,88),(22,79,125)$ at $163$. These certificates can be checked by cubing the roots, evaluating the equation, and raising each nonzero $X_i+r$ to $(d-1)/2$. The ordinates in each row differ by $-2$, so the displayed formula recovers them from the two abscissas. For the four split cases the two indicated nonzero directions are distinct. No choice of $\mathfrak d_0$ admits both. For $11$ already the linear nonsquare contradicts trivial localization. Thus no such integer $B$ can be the normalized parameter of the corresponding original five-field comparison.

This family contains infinitely many distinct pure cubic fields of excluded parameters, with every prime factor of $B$ arbitrarily large. To see this, fix $Y>0$ and require $u,v$ divisible by $3$ and by all primes at most $Y$ different from $d$. Impose the chosen row at $d$, where four is invertible and $B$ is a unit. At any further prescribed finite set of primes different from $d$ one can also impose $u=v=0$ modulo each, giving $B=1$ there. Choose a new prime $r>\max(Y,163)$ outside this set and impose
$$
                 4u=4v=1+r\bmod r^2 .
$$
Then $H=0\bmod r^2$ and $B=1-(1+r)^3=-3r\bmod r^2$. The Chinese remainder theorem leaves $u$ arbitrarily negative; hence $B>0$ and $v_r(B)=1$, proving the noncube condition and ramification of $W$ at $r$ by the local Eisenstein polynomial. At every prohibited small prime the value is a unit. Repeating with $r$ outside the ramification sets of all previously produced fields gives new fields. This establishes nonvacuity for integer parameter records and does not posit an elliptic curve realizing their excluded original data.


## Verification record

The immutable source is Git blob `50416369106dcdb0a043d63da1e2dae96bd2064f`. Root and height independently read the complete proof. Root also checked each listed root, both curve equations, the parameter recovery, and every Legendre symbol directly in the five finite fields. The two nonzero directions in each split row have no common positive coordinate; the two linear signs in the 11-row are negative. The exact ray-character criterion constructs an $S_4$ field only. The local Selmer obstruction and the parameter exclusions require the actual character attached to the original elliptic curve as stated.
