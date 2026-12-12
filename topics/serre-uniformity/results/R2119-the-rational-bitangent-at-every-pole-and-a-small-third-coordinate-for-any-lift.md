# A bounded-degree lift of the rational bitangent forces a nontorsion point on the third elliptic factor

Use the exact single-$2p$ spectrum for an actual exceptional prime $p$ of $E/\mathbf Q$ and write $J=j(E)$, $H=h(J)$. Suppose $J$ is nonintegral. Assume $p$ sufficiently large. Take a quartic $C$ with binary form
$$
          rX^2-2sXY+tY^2,\qquad 40\le r\le t,\quad
          2\le s\le r/2,\qquad rt-s^2=2p .
$$
In the notation of [the stable graph theorem](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md) put
$$
       n=d_{12}=(k_{12}-1)/2,\qquad l_i=d_{i3}\ (i=1,2),
       \qquad n>1 .
$$
This last restriction holds if $s\ge4$. The further discarded classes have $s\le3$, hence number $O_\eta(p^\eta)$ by $rt=2p+s^2$.

**Theorem (proved).** The unique rational bitangent is ordinary. Write $U,V$ for its contacts, $D=[U-V]$, $\tau$ for the Torelli twist and $\rho$ for the sign of the permutation of the contacts. Set $\chi=\tau\rho$ and write $\varepsilon$ for the actual Cartan character. Regard $D$ as a rational point on $A^\chi$. On the intermediate product after the two-gluing, use the three coordinates $(P_1,P_2+P_3,P_2-P_3)$ and let $e_0$ be the difference of the last two. Thus
$$
 f'=[p] e_0 (\pi_o^\chi)^{-1}: A^\chi\longrightarrow E^{\chi\varepsilon}
$$
is an integral rational homomorphism since the odd graph is killed by $p$. For every fixed $d$, if $p,r$ are sufficiently large in terms of $d$ and $D$ lifts through $\pi_o^\chi$ over any field of degree at most $d$, then $f'(D)$ is nontorsion. The same implication holds if the lift is taken before the contact twist over the ordered contact field, increasing $d$ by at most a bounded factor. No bound on the number or relative size of the denominator primes occurs.

In particular, a bounded-degree lift gives a nontorsion point on this specific twist, of height $\ll H/p$, after removing the factor $p$ from $f'(D)$. The assertion concerns the case of a lift. It does not assert that $f'(D)$ is nonzero for every unlifted contact.

## 1. The rational line on the metric graph

Use the three vertices $A_0,B_0,C_0$, with the two $A_0B_0$ lengths one, the two $A_0C_0$ lengths $l_1,l_2$, and $B_0C_0$ length $n$, in units of $h/p$ for $h=-v_qJ$ at any true pole $q$. These are the lengths at every such prime. Let $e_0,e_3$ be the two double circuits and $e_1,e_2$ the two facial triangles with sum of the four vectors zero. Let $P$ be the matrix of the pullback polarization after the two-gluing. The unit-scale length pairing on characters in the intermediate torus coordinates has matrix $G=pP^{-1}$. In particular
$$
  (2n+1)(l_1+l_2)+2l_1l_2=\det G=p,\qquad l_1+l_2\equiv1\pmod2.    \tag{1}
$$
The equality follows by expanding in the integral basis $e_0,e_1,e_3$.

We give the tropical theta calculation to identify the rational line. Use [Jensen–Len, *Tropicalization of theta characteristics, double covers, and Prym varieties* (2018), §§2–4](https://www.ms.uky.edu/~dhje223/Published_Papers/Jensen_Len_Selecta_accepted_version.pdf). The kernel $W$ of specialization on Jacobian two-torsion is the toric $\mu_2^3$ in the intermediate cube, since the odd quotient has no toric kernel. The unique noneffective tropical theta characteristic $L_0$ has only even lifts, and every lift $N_0$ has quadratic refinement zero on $W$. For any theta characteristic $N$, its quadratic refinement restricted to $W$ is therefore the Weil pairing of $N-N_0$ against $W$.

More explicitly write $w\in\mathbf F_2^3$ for a toric sign vector, and write $b\in\mathbf F_2^3$ for the valuation vector of an intermediate two-torsion representative of $N-N_0$, in units of $h/2$ modulo $h$. The odd isogeny identifies two-torsion. Thus the Weil linear form on $w$ is $w^tPb\bmod2$ by pullback to the intermediate product. Its specialization is the half-period indexed by $c=Pb\bmod2$ since the old period $Q^b$ corresponds to $Pb$, where $Q$ is the Tate parameter. In the metric graph, this class is $L_c-L_0$ for the cycle $c$ in Zharkov's construction. Indeed $2(L_c-L_0)$ is the divisor of the difference of distance functions to the cycle and to a basepoint. Its integral gradient chain reduces modulo two to $c$, since the slope parity changes exactly on that cycle. Subtract this chain, with boundary sign chosen consistently, from twice an integral path chain of boundary $L_c-L_0$. The result is a cycle congruent to $c$ modulo two. Gradients project to zero under harmonic projection, proving the half-period description.

For the rational theta characteristic the linear form is $w^tPw\bmod2$. To see this, use the binary description of [the rational bitangent theorem, §§1–2](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md). In a multiplicity basis in which $P\bmod2$ is the identity, the rational refinement is the orthogonal sum of three copies of the unique odd elliptic refinement. Each takes value one on the nonzero toric two-torsion point. Transforming back gives the formula. Hence $c$ is the characteristic vector of the graph pairing modulo two. Indeed $w^tc=w^tPw$ for every $w$, and substituting $w=Gx$ gives
$$
                x^tGc=x^tGx\pmod2
$$
since $PG=pI$. Now $e_0^2=2$, $e_0\cdot e_1=-1$, $e_0\cdot e_3=0$, $e_3^2=l_1+l_2$ and $e_1^2=1+l_1+n$, $e_3\cdot e_1=-l_1$. Using (1) gives
$$
                     c=e_3+(1+n)e_0\pmod2 .                       \tag{2}
$$

The distance-to-cycle construction gives the following representatives. We will show that the actual contacts retract to them, ordering the contacts locally.

* For even $n$, $U$ retracts to $A_0$, and $V$ to the midpoint of $B_0C_0$.
* For odd $n>1$, $U$ retracts to $B_0$, and $V$ to the point of $B_0C_0$ at distance $(n-1)/2$ from $B_0$.

For the first case orient both double circuits cyclically and direct the remaining edge toward its midpoint. For the second case orient the $A_0C_0$ circuit cyclically and the two $A_0B_0$ edges from $A_0$ to $B_0$, directing the $B_0C_0$ edge toward the equality point of the two distances from the circuit. The divisor has coefficient indegree minus one at each vertex after subdivision.

For even $n$ this representative is unique. A nonconstant piecewise linear function with integral slopes taking it to a second effective representative by adding its divisor (sum of outgoing slopes) would have maximum boundary only at the two chips, with at most one outgoing decreasing direction at either. Removing the two chips leaves two components each incident twice to $A_0$. If just one of these were included in the maximum locus, its closure would contain $A_0$ with two outgoing decreasing directions to the other. Including both would force constancy, and isolated chip maxima have at least two outgoing directions.

For odd $n$ there is a possible motion. Removing $B_0$ and the indicated point $V_0$ on $B_0C_0$ leaves the open segment $B_0V_0$ and a main component. By the same maximum argument a nontrivial motion must have the main component in the maximum locus. Indeed the other choice has two outgoing decreasing directions from $B_0$, along the two $A_0B_0$ edges. So the moving function is constant on the main component and at the two endpoints of the segment, with one unit of slope into the segment at each endpoint. In this case both chips retract strictly inside the open segment. We exclude this possibility using the differential of the bitangent.

Write $\omega$ for that differential, with divisor $2U+2V$. On each open annulus define $F$ to be the Gauss valuation of $\omega/(dz/z)$ in an annular parameter $z$, with the scale $v(Q)=p$. The endpoint values are the orders of the section in the relative dualizing sheaf along the components (with this scaling). The two ends are compatible because $dz/z=-dw/w$ for $zw=t$. On the graph, with outgoing slope convention,
$$
                   \operatorname{div}F=K_\Gamma-2\operatorname{ret}(U+V).
$$
Here is a verification in the only case needed, when both chips lie on the open segment. The slope drops at interior points by the number of zeros retracting there, counted with multiplicity, by the annular Newton polygon. At a vertex, scale the differential to order zero on its component. Its reduction is a meromorphic differential on the rational component. The outgoing slope at a node is one plus the order of this differential in the corresponding branch parameter, by the Laurent expansion in the relative dualizing generator. No smooth point is a zero on the component since any such zero would lift to zeros of the generic differential there. The sum of outgoing slopes is therefore the valency minus two. These local calculations prove the identity.

The distance to the $A_0C_0$ circuit has this same divisor for the displayed representative $B_0+V_0$. Thus $F$ differs from that distance, up to an additive constant, by minus twice the moving function. In particular $F$ is constant on the $A_0C_0$ circuit, has slope one from $A_0$ to $B_0$ on both parallel edges, and has slope three from $B_0$ into the segment. Normalize it to zero on $A_0,C_0$. The leading differential on $A_0$ then has simple poles at the two $A_0C_0$ attachments and is regular and nonzero at both $A_0B_0$ attachments. The leading differential on $B_0$, at level one, has double poles at the two $A_0B_0$ attachments and a double zero at the $B_0C_0$ attachment.

We use the tree and the normalized $e_0$ coordinate of §2 below. Let $x,y$ denote the analytic coordinates on $A_0,B_0$ lifting the indicated reductions. The branches on the two $A_0B_0$ annuli differ by periods, and we put
$$
                        t_0=x/y,\qquad t_\infty=y/x
$$
on the annulus with attachment $x=0$ and on the one with $x=\infty$, respectively. Both are constant of valuation one. More precisely, $x,1/y$ are node parameters with product $t_0$ at the first node, and $1/x,y$ are node parameters with product $t_\infty$ at the other. To see this, each displayed parameter is bounded by one towards the opposite vertex, so belongs to the formal node ring. The two reductions are local coordinates on their respective branches, each zero on the opposite branch. This gives an isomorphism of the completed node rings, by the isomorphism modulo the uniformizer and flatness. For that integrality assertion use the formal open on the two components omitting all nodes except the one in question. The node parameters obtained by the two continuations are bounded there: along the edge this follows from the slopes, and on the opposite component it follows by multiplying the reciprocal of the other branch by the transition constant, with the remaining punctures removed. A bounded analytic function on a formal affine chart with reduced special fibre is integral on the chart. Indeed in its affinoid algebra one may first write the function as an integral numerator divided by a power of the uniformizer. After removing all common uniformizer factors, a nonzero reduction of the numerator has norm one at a point specializing to its nonvanishing locus, ruling out any remaining denominator. These arguments apply after a finite extension splitting the stable model and the branches.

On $A_0$ the leading differential is a nonzero scalar multiple of
$$
                         \frac{dx}{x-1}-\frac{dx}{x-\xi}.
$$
Its constant coefficients at the two attachments in coordinates $x$ and $1/x$ are $(1-\xi)/\xi$ and $\xi-1$. Transfer across the two nodes using $x=t_0 y$ and $1/x=t_\infty/y$ respectively. After division by $t_0$ the leading differential on $B_0$ therefore has constant term proportional to $(1-\xi)/\xi$ in the coefficient of $dy$ at $y=\infty$ and double-pole coefficient proportional to $-(\xi-1)\overline{t_\infty/t_0}$ at $y=0$, with the same proportionality constant. This transport follows directly by expanding in $dz/z=-dw/w$ at a node with $zw=t$. The regular constant coefficient in $dz$ contributes $-t$ times that coefficient in $dw/w^2$ at the other branch, and further positive powers contribute only at higher valuation. A double zero at $y=1$ forces the differential to be a multiple of $(y-1)^2dy/y^2$. Comparing the two coefficients gives
$$
                            1=\xi\,\overline{t_\infty/t_0}.       \tag{2a}
$$

This is impossible. Let $L_0',L_\infty'$ be the oriented loops going from $A_0$ to $B_0$ along the respective parallel edges and returning by the common tree. Their difference is $e_0$ with the orientation given by the slope at $x=0$. Their period factors for $e_0$ are $t_0$ and $1/t_\infty$. Exactly one of these loops is a facial triangle $\pm e_i$, $i=1$ or $2$, using the chosen $A_0C_0$ edge. The sum of the two loops is therefore $\pm(2e_i+e_0)$, since their pairings with $e_0$ are $1,-1$. Thus $t_\infty/t_0=\mathcal Q(e_0,2e_i+e_0)^{\pm1}$. By the stable graph period formula the right side of (2a) is the reduction of $\zeta_p^{(\pm y_3\pm2y_i)/\gamma}$, where $v_j=(x_j,y_j)$ are the original binary vectors. Every $v_3\pm2v_i$ is nonzero and has binary norm at most $9(r+t)<p$ for sufficiently large $p$, by $r+t\le2p/r+5r/4$, $r\ge40$ and $r\ll\sqrt p$. Its norm is congruent modulo $p$ to $a(y_3\pm2y_i)^2$ in the original form, so the exponent is nonzero modulo $p$. Reduction preserves order $p$. This rules out the motion.

We have proved the displayed retractions and ordinariness in both cases. The distinct retractions are separately Galois fixed locally, so $\rho$ is trivial at every true pole.

The tropical order of $2D$ is divisible by $p$. For details, write $R_B=1/2$, $R_C=l_1l_2/(l_1+l_2)$ for the parallel resistances from $A_0$. When $n$ is even the double path is represented under harmonic projection by the integral chain of boundary $2A_0-B_0-C_0$ travelling along one edge of each double pair. The complementary gradient flow has current of absolute value
$$
        \frac{|R_B-R_C|}{n+R_B+R_C}
                    =\frac{|l_1+l_2-2l_1l_2|}{p}
$$
on the $B_0C_0$ edge. This follows by equating the voltage drops in the triangle. It lies strictly between zero and one, since equality $R_B=R_C$ would require $l_1=l_2=1$, contrary to (1). For odd $n$ the path along $B_0C_0$ gives $(n-1)/n$ times that full edge under harmonic integration. The projection of that full edge onto cycles has coefficient $n/(n+R_B+R_C)$ on the edge, by subtracting the unit electrical current between its endpoints. Thus the absolute projected coefficient for $2D$ is
$$
                  \frac{n-1}{n+R_B+R_C}
                         =\frac{2(n-1)(l_1+l_2)}{p},
$$
again strictly between zero and one. These projections compute the tropical Abel–Jacobi class modulo integral cycles. A coefficient with denominator $p$ proves the claim.

## 2. A canonical divisor determines the vertical unit

We now choose a torus representative $R$ of $2D$ at this prime. Let $Z$ be the divisor of a regular differential specializing to a dualizing differential with nonzero residues on every branch of every node. Such a choice is possible after a finite local extension. On the rational components a dualizing differential is specified by assigning residues which sum to zero on each component and are opposite at each node. The allowed residue systems are the cycle flows on the graph. No edge is a bridge, so over the algebraic closure one can avoid the finite union of zero-coordinate hyperplanes. Lift the section of the dualizing sheaf by cohomology and base change on the proper stable family, using that the dimension of global dualizing differentials is the genus on both fibres. The special section is nonzero on each component and nonvanishing at nodes as a dualizing section. Its zeros lift counted with multiplicity, by flatness of the horizontal zero divisor. Thus $Z$ specializes to two smooth points counted with multiplicity on $A_0$ and one each on $B_0,C_0$. We use the identity
$$
                             2D=[Z-4V].                            \tag{3}
$$

Take the tree consisting of the first $A_0C_0$ edge and $C_0B_0$, including their vertices, and extend a little into the other incident edges without making a loop. Lift Abel–Jacobi on its inverse image to the uniformizing torus, and use the resulting values on $Z-4V$ to define $R$. This is legitimate since the domain retracts onto a tree. By [Baker–Rabinoff, *The skeleton of the Jacobian, the Jacobian of the skeleton, and lifting meromorphic functions from tropical to algebraic curves* (2013 preprint), §3.3 and Proposition 6.1](https://arxiv.org/pdf/1308.3864), the valuation vector is given by integrating cycles on the tree. Along it $e_0$ has zero slope. Normalize the lifted $e_0$ function by a common scalar so that its reduction on $C_0$ is one. Then its reductions have the following explicit coordinates.

* On $A_0$ let $x$ be the reduced function. It is a degree-one coordinate with zero and pole at the two $A_0B_0$ attachments, labelled $0,\infty$ in that order. Its values at the two $A_0C_0$ attachments are $1,\xi$.
* On $B_0$ the reduced function $y$ is also degree one. The two corresponding $A_0B_0$ attachments in the same order have values $\infty,0$ because the outgoing slopes are opposite at opposite ends. At the $B_0C_0$ attachment its value is one. The value at $V$ reduces to one as well.

Here we used the slope formula for local analytic units and constancy of residues along a zero-slope annulus as detailed in [the simultaneous contact argument, §2](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md). Equivalently, a zero-slope unit on the interior has dominant constant Laurent term. Its reduction agrees with the value at each endpoint attachment, by subtracting that constant term and taking the outgoing slope. This normalizes $x$ and $y$ compatibly on the whole tree. The period and cross-ratio computation in §§2–3 of the stable graph theorem gives
$$
             \xi=\overline{\mathcal Q(e_0,e_3)}^{\pm1},
                              \qquad \operatorname{ord}(\xi)=p.   \tag{4}
$$

Write $a,b,c,d$ for the residues of the reduced differential on $A_0$ at $0,\infty,1,\xi$. All are nonzero. With denominator $x(x-1)(x-\xi)$, its numerator has degree two, leading coefficient $-b$ and constant term $a\xi$. The product of the $x$-values of its two zeros is $-a\xi/b$. On $B_0$ the residues at $0,\infty,1$ are $-b,-a,a+b$. With denominator $y(y-1)$, its linear numerator has leading coefficient $a$ and constant term $b$. Its single zero has $y$-value $-b/a$. The factors cancel, giving
$$
               \operatorname{val} e_0(R)=0,\qquad
                            \overline{e_0(R)}=\xi .               \tag{5}
$$
In particular this result does not depend on the choice of the differential or on an unknown contact coordinate.

## 3. If the third projection is torsion, the binary valuations have boundedly many patterns

Assume a lift $Y$ of $D$ through $\pi_o^\chi$ of the stated degree exists. Put $z=[2](\pi_2^\chi)^{-1}Y$ on the original product, so that $\pi^\chi z=2D$ and $z_3=e_0(Y)$, with $f'(D)=p z_3$. Work over a field $F$ containing the lift, the twisting fields and the contacts, of degree bounded in terms of $d$. For each pole choose either local order of $U,V$ as in §1, negating $z$ and $Y$ when necessary. If $f'(D)$ is torsion, then $z_3$ is torsion. Choose a fixed positive integer $M=M(d)$ killing all torsion points on elliptic curves over such fields by L. Merel, *Bornes pour la torsion des courbes elliptiques sur les corps de nombres* (1996), Théorème principal. Thus $[M]z_3=0$.

In the intermediate Tate cube a torus representative $S$ of $[M]\pi_2^\chi z$ can be chosen with its last two entries identical, so $e_0(S)=1$. By (3) it differs from $R^M$ by a period,
$$
                        S=R^M\pi_f,\qquad f=(x,l,m) .
$$
Write $y=l+m$, $z_f=l-m$. The stable graph formulas give $\operatorname{val} e_0(\pi_f)=(h/p)z_f$, whence $z_f=0$ by (5). Furthermore, by symmetry of the multiplicative period pairing and the explicit $\pi_{e_0}$ in that calculation,
$$
                  e_0(\pi_f)=f(\pi_{e_0})=\zeta_p^{y/\gamma}.
$$
Here $\gamma\ne0$ is the lower left entry of the graph operator in the local Tate basis. If $v_3=(x_3,y_3)$ in the original binary coordinates, then $\mathcal Q(e_0,e_3)=\zeta_p^{y_3/\gamma}$. Equations (4)–(5) and $e_0(S)=1$ therefore give
$$
                            y\equiv\pm M y_3\pmod p.              \tag{6}
$$
The unknown local $\gamma$ has cancelled.

It follows that $P^{-1}f\equiv\pm M P^{-1}e_3\bmod\mathbf Z^3$ with the sign of (6). Indeed if $g=f\mp M e_3$, its $z_g$ is zero and its $y$-coordinate is divisible by $p$. The binary form in the stable graph theorem is $B(X,Y)=2pcX^2-4pbXY+aY^2$, so the integral pairing $G=pP^{-1}$ against $g$ vanishes modulo $p$ on every character, by polarization of $(B+z_g^2)/2$. Thus $P^{-1}g$ is integral.

The other term $\operatorname{val}(R)/h$ also lies in a set of bounded cardinality independent of $q$. Indeed for a character $u$ write $u_{AC},u_{CB}$ for its signed coefficients oriented along the chosen tree from $A_0$ to $C_0$ to $B_0$. In units of $h/p$ the valuation of $u(R)$ is
$$
      -2 l_1 u_{AC}+ (n-4\,\operatorname{dist}(C_0,V))u_{CB}
       =-2l_1 u_{AC}-
        \begin{cases}n u_{CB}& n\text{ even},\\
                     (n+2)u_{CB}& n\text{ odd}.
        \end{cases}                                              \tag{7}
$$
Here $\operatorname{dist}$ uses the unit-scale retraction. The formula integrates from $A_0$ in (3). The basis of circuits $e_0,e_1,e_3$ is fixed by the binary form, and each of their signed edge coefficients belongs to $\{0,1,-1\}$. Hence even allowing all compatible choices of orientations and edges there are at most an absolute number of possibilities for (7) on this basis. Converting to torus coordinates uses a fixed invertible matrix for this curve.

Combining (6)–(7),
$$
              \frac{\operatorname{val}(S)}h
                    \equiv M\frac{\operatorname{val}(R)}h
                                   \pm M P^{-1}e_3\pmod{\mathbf Z^3}.
$$
The first two entries on the left are the normalized Tate valuations of $[M]z_1,[M]z_2$ in the original binary coordinates. Passing to the reduced binary coordinates is a fixed unimodular change for this curve. Thus at all finite poles and all places of $F$ over them the normalized Tate valuations of each of these two new elliptic points run through only a bounded number of values. Their signs may change with the Tate and contact identifications, which at most doubles the cardinality. The values themselves may depend on the curve and on $p$.

## 4. The height contradiction

At least one of the two reduced coordinates of $[M]z$ is nontorsion. Otherwise all coordinates of $z$ would be torsion and $[M]2D=0$, impossible by §1 for $p>M$. Denote such a reduced coordinate by $X$. The contact upper comparison and the binary polarization inequality of [the simultaneous contact argument, §1](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md) give
$$
                           \widehat h(X)\ll_d H/r.
$$
We spell out why a bounded number of normalized valuations suffices. At all places $w$ of $F$ use weights $d_w=[F_w:\mathbf Q_v]/[F:\mathbf Q]$. The sum of the local weights $d_w\log^+|J|_w$ equals $H$. On the finite poles group these weights according to the normalized Tate valuation of $X$, and give each archimedean place a separate group with its normalized imaginary coordinate. Thus there are $O_d(1)$ groups. Some common coordinate $x\in\mathbf R/\mathbf Z$ has weight $\gg_d H$. Given an integer $R_0\ge1$, take $1\le m_0\le20R_0$ with $\|m_0x\|\le1/(20R_0)$. Then $B_2(jm_0x)$ is bounded below by a positive constant for $1\le j\le R_0$. In the other groups the Fejér average of $B_2$ with weights $1-j/(R_0+1)$ is bounded below by $-B_2(0)/2$ for the unnormalized sum. The local inequalities of §1 cited there, applied to $jm_0X$, now give
$$
              R_0 H\ll_d R_0^5H/r+H+R_0 .
$$
The implied constants are independent of $R_0$. Taking $R_0$ of order $r^{1/5}$ gives a contradiction for sufficiently large $r,p$, since $H\gg p$ at a true pole. This proves the theorem. The bound $\widehat h(z_3)\ll H/p$ follows directly from the third coefficient $2p$ of the pullback polarization.

## 5. The rational consequence for pole mass

In fact the small point on the third elliptic factor can be taken over $\mathbf Q$. If a lift exists over a field of degree $d'\le d$ and $p>d$, take its trace under the odd isogeny. This gives a rational lift of $d'D$. Also $pD$ has a rational lift because $p$ kills the kernel. Bézout gives a rational lift of $D$, and §4 applied to it gives the nontorsion rational $z_3\in E^{\chi\varepsilon}(\mathbf Q)$ with height $\ll H/p$.

At every true pole $\tau$ equals the Tate splitting sign by the stable graph theorem and $\rho$ is locally trivial by §1. Thus at a pole inert in $K$ the rational point $z_3$ is on a nonsplit multiplicative twist. Its normalized Tate valuation equals its own negative, because the descent action inverts the uniformizing coordinate. The point $[2]z_3$ therefore has normalized valuation zero at all such primes. Apply the Fejér argument of [the simultaneous contact theorem, §1](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md) with the height parameter $p$ in place of $r$, to this single nontorsion point. It gives
$$
 \sum_{\substack{v_qJ<0\\q\ {\rm inert\ in}\ K}}
                 (-v_qJ)\log q\ll H p^{-1/3},\qquad
 \sup_{v}\log^+ |J|_v\ll H p^{-1/5}.
$$
Here $v$ ranges over the rational places including infinity, with $|q|_q=q^{-1}$. The harmless constants in the averaging estimates are absorbed by $H\gg p$. This leaves open concentration on many split poles.
