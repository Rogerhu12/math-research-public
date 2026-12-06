# The marked quartic at both places above 137

Use the fixed $E_{137},P,T,c,C$ and the quartic $f(x)=F(x/c)$ of R113. Let $p$ be an odd study prime different from $l=137$, let $m=p^a$, and complete $K(\mu_m)$ at either place above $l$, where $K=\mathbf Q(i)$. Write $A=\mathbf Z_p[\mu_m]$ for the abstract group ring and $I$ for its augmentation ideal. The curve and the marked relative module are the actual ones in R122:

$$

             Y_m:\ y^2=f(z^m),\qquad
             V_m=H_1(Y_m,D_m;\mathbf Z_p)^- .

$$

Here $D_m$ is the inverse image of the six punctures in the $x$-line, the superscript denotes the odd part for $y\mapsto-y$, and the regular action uses the R122 trace convention. The four endpoint marks, two over $z=0$ and two over infinity, are individually defined over the local field. They are retained throughout. We may make $f$ monic by scaling $y$: its leading coefficient $\Delta(r_-)/c^4$ is a square unit at both places (the two points over $r_-$ are distinct even after reduction; equivalently $r_-$ is different from every reduced branch slope).

**The fixed constants.** Number the four roots $w_i=c(\lambda_i-r_+)/(\lambda_i-r_-)$ as in R113, with the slope list

$$

 5\lambda_i=(17+137i,\ -17-25i,\ -17+25i,\ 17-137i).

$$

The following computations are in $\mathbf Z/l^2$, with entries of the last five columns in $\mathbf F_l$. Here $a$ is the triple root mod $l$, $b$ is the remaining root, and $\mathcal T$ consists of $(w_i-w_1)/l\bmod l$ for the three members of the triple.
   
| $i\bmod l^2$ | $w_1,w_2,w_3,w_4\bmod l^2$ | $a,b$ | $\mathcal T$ | $r_+,r_-,c$ | $d_+,d_-$ | $C$ |
|---|---|---|---|---|---|---|
| 6613 | 9026,3957,18082,15876 | 121,135 | 0,100,50 | 2,121,111 | 47,87 | 28 |
| 12156 | 16654,4863,351,14188 | 77,68 | 0,18,119 | 121,2,79 | 87,47 | 93 |

For verification, the lifts $i$ are the two square roots of $-1$ congruent to $37,-37$. Substitute $u=38025/289,\ v=i\,2151240/4913,\ x_P=-3136/25,\ y_P=77112/125$ into
$r_\pm=(\pm v-y_P)/(u-x_P)$ and
$d_\pm=(\pm(3u^2-137^2)/(2v)-r_\pm)/(u-x_P)$.
Use $c=(1073-840i)/(1073+840i)$. All the denominators in the evaluation of $w_i$ are units. The distinct members of $\mathcal T$ prove that each triple has all three mutual distances of valuation exactly one. Both $ab$ are squares, also evident from the split endpoint at zero.

**Components and action.** Make an unramified extension to split the $m$-th roots of the four units $w_i$. The map $z\mapsto z^m$ is étale at each of these points. The only nontrivial clusters on the $z$-line are the $m$ triples over $\alpha^m=a$, each of depth one. Blow up their distinct centres on the residue line and make the quadratic extension defined by $\varpi^2=l$. On the main component cancel the square factor $(z^m-a)^2$ in the reduction. Its normalization is

$$

   C_m:\ v^2=(z^m-a)(z^m-b).

$$

It is smooth of genus $m-1$. On the tail indexed by $\alpha$, use $s=(z^m-w_1)/l$, a residue coordinate because the local derivative of $z^m$ is a unit. The ordinate $y/(l\varpi)$ gives the same elliptic curve on every tail:

$$

   E_*:\ v^2=(a-b)\prod_{t\in\mathcal T}(s-t).

$$

The attachment abscissa is a branch point on each side (the triple is odd). There is one node per tail; rational components inserted by regular resolution do not affect the dual graph homology. This also follows directly from the tame double-cover equation at the attachment: after removing even powers and an étale square unit, the two base parameters are squares of the covering parameters and their product on the cover is $\varpi$. Thus the stable graph is a tree. The component genera sum to $2m-1$, the genus of $Y_m$. These computations agree with the general odd-residue-characteristic component and descent formulas of [Dokchitser–Dokchitser–Maistret–Morgan, Theorems 8.6 and 8.8](https://doi.org/10.1007/s00208-021-02319-y).

Deck translation $z\mapsto\delta z$ fixes $s,y/(l\varpi)$ and permutes the tail labels by $\alpha\mapsto\delta\alpha$. The nontrivial element in the quadratic inertia quotient fixes the main component and negates the tail ordinate. The four endpoint sections specialize on the main component; their two pairs stay disjoint. The marked branch singletons contribute no odd boundary, since 2 is invertible in $\mathbf Z_p$.

These assertions give an integral local decomposition, equivariant for $A$. Indeed the compact-type Jacobian has good reduction over the displayed quadratic extension, with special fibre the product of the component Jacobians. The Abel–Jacobi differences of the endpoints specialize in the main factor: their divisors have multidegree zero, with zero restriction on every tail. Taking their $p$-power division is unramified there, since $[p]$ is étale on the good abelian scheme. Thus the relative realization specializes compatibly, or one can normalize the tree and apply the relative homology sequence with the four endpoint marks on its main vertex. It follows that

$$

 V_m=H_1(C_m,D_{\rm end};\mathbf Z_p)^-
       \ \oplus\!
       \bigoplus_{\alpha^m=a} T_pE_{*,\alpha}.

$$

This is a decomposition for the full local Galois group with the descent action just described. The main module is free of rank two over $A$: on the $x$-line punctured at $0,\infty,a,b$, its regular Kummer local system has odd quadratic monodromy at $a,b$; the three-loop coboundary has a $-2$ unit pivot. One can apply prime-to-$l$ smooth comparison by lifting this smooth four-point configuration and its tame covers. The second summand is free of rank two over $A$ by the simply transitive indexing torsor. In particular inertia is the identity on one free summand and the ramified quadratic character on the other. The monodromy operator is zero. This computation leaves the two boundary dimensions in the augmentation.

**The local first moment.** Let $q$ be the cardinality of any finite residue extension of the completed base and use $\chi(x)=x^{(q-1)/m}$ with the trace orientation of R122. Let $g$ be a lift of its arithmetic Frobenius and write $\epsilon=g(\varpi)/\varpi$. On the tail factor its trace over $A$ is

$$

        \epsilon\, a_q(E_*) [\chi(a)] .

$$

Indeed the tails are the fibres of $z^m=a$; their rank-one local system has geometric trace $[\chi(a)]$ before the cohomological dual in R122. The coordinate on every tail was chosen via $z^m$ so introduces no multiplier in its differential. At $q=137$ the two listed equations have trace $-22$, as can be checked by $-\sum_{s=0}^{136}((a-b)\prod_{t\in\mathcal T}(s-t)\mid137)$. At augmentation the main trace is 2 and the tail trace is $\epsilon a_q(E_*)$.

The exact multiplicative moment on the main conic over $\mathbf F_q$ is

$$

  \prod_{x\in\mathbf F_q^\times}x^{\chi_2((x-a)(x-b))}
                      =-\frac1{ab}.

$$

In fact set $r^2=a/b$ and $t^2=(x-a)/(x-b)$. Then $x=b(t^2-r^2)/(t^2-1)$. On $\mathbf P^1(\mathbf F_q)$ remove $\pm r,\pm1$. Multiplication of all remaining $x$-values contributes $b^{q-3}=b^{-2}$; the product of the two monic factors in the numerator divided by the two in the denominator is $r^{-2}$. To check the latter, for $S=\{r,-r,1,-1\}$, use $\prod_{t\in\mathbf F_q\setminus S}(t-s)=1/P'_S(s)$ with $P_S(t)=\prod_{s\in S}(t-s)$; the ratio is $P'_S(1)P'_S(-1)/(P'_S(r)P'_S(-r))=r^{-2}$. At infinity the ratio of monic leading terms is 1. Dividing the result $(ab)^{-1}$ by $\prod_{x\ne0}x=-1$ proves the claim.

Consequently the full local trace difference in $I/I^2$ is

$$

 \operatorname{Tr}(g\mid V_0)-\operatorname{Tr}(g\mid V_m)
   =([\chi(-1/(ab))]-1)
       -\epsilon a_q(E_*)\big([\chi(a)]-1\big).

$$

Here the trace on $V_0$ is embedded as a constant. All three of $a,b,C$ are units with residues in $\mathbf F_{137}^\times$. For $p\nmid136$, every power residue in this formula, as well as the Kummer character of $C$, is therefore trivial at all such Frobenius lifts. Inertia itself gives equal traces in the two modules. By continuity the local first-order trace difference and the original oriented cofactor are trivial on the whole decomposition group at both places (the cofactor is read multiplicatively as 1). The calculation establishes no equality with the 142-state Hamilton toric period.