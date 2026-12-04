# R3 — Four dyadic values and 48 fixed quadratics for the original 219 jet

**Status.** Proved intermediate formulas for the generic degree-$p$ family of #53 R31, $(d,b)=(219,3)$. There is a finite nontrivial example. Infinitely many study primes are not established.

The source is the original [#53 R31](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md), blob `1508915d484a4930fd5d30a20a465c2c6586a446`. Its arithmetic comparison is for sufficiently large **split** study primes; the elementary Kummer-rank statement for arbitrary odd primes below does not enlarge that comparison.

Write $K=\mathbf Q(i)$, choose the reduction $i\mapsto s\bmod Q$ at the designated Gaussian auxiliary prime, and keep all R31 conditions (in particular $Q=1\bmod4p$, $Q$ split in $k_3$ and inert in $k_{219}$, $z\ne\pm1$). All comparisons to the original point operator use R31 within its sufficiently-large-$p$ range.

## 1. The four relevant old arguments

Use Tian, Yuan and Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), Lemma 2.5 and Theorems 2.4, 2.6. [Published text, §2.2](https://web.math.princeton.edu/~shouwu/publications/cn.pdf).

For the Hurwitz order $O$, the eight old dyadic arguments are represented by $1+2u$ for $u\in V=O_2/(\mathbf Z_2+2O_2)$. The two fibres of the norm character are the two trace fibres in $V$. Here trace is reduced trace modulo 2. Put
$$
 V_0=\ker(\operatorname{tr}:V\longrightarrow\mathbf F_2)=\{0,i,j,k\}.
$$
The six-dimensional old representation is the complement of the two norm characters. Its identity functional is evaluation at $u=0$ up to fixed scale. Right multiplication by $D_2^\times$ permutes the eight arguments and permutes their two fibres.

For the standard torus $\sqrt{-3}\mapsto i+j+k$ the primitive invariant is the sum of the three characters of $V$ indexed by $(i-j)/2,(j-k)/2,(k-i)/2$. Their product is 1 and their restrictions to $V_0$ are its three nontrivial characters: apply $f_\delta(1+2u)=(-1)^{\operatorname{tr}(\delta u)}$ at $u=i,j,k$. Hence on each fibre the function takes 3 at one argument, and $-1$ at three. These values and multiplicities survive every translate, including that giving the R31 embedding $J_*=13i+7j+k$. The normalizer fixes this primitive toric vector: the invariant line is unique, and a permutation of the arguments cannot scale the value set $\{3,-1\}$ by any scalar other than 1.

For an embedding labelled by $J^2=-219$, call its unique value-3 argument in $V_0$ its colour $c(J)$. There is an entirely finite computation of this label. A square root $v$ of 73 can be chosen with $v=3\bmod8$, as $73=9\bmod16$. The generator $\omega_J=(-1+J/v)/2$ of the order-three group of roots of unity acts with one fixed point in each fibre. Indeed for the standard torus the generator cyclically permutes $i,j,k$ and fixes 0. Its linear map on $V$ has at most two fixed points, because the restriction to $V_0$ has only one. An order-three action on the other four-element fibre has a fixed point. Conjugacy, with either orientation of the generator, transfers this result to $J$. The fixed point is the value-3 point. Thus $c(J)$ is the unique $t=0,i,j,k$ for which
$$
 (1+2t)\,\frac{-1+3J}{2}\,(1+2t)^{-1}\equiv u\bmod4O_2
       \quad\text{for some }u\in O^\times. \tag{1}
$$
Indeed $3=1/v\bmod8$. The stabilizer of the identity argument is $\Gamma\mathbf Q_2^\times(1+4O_2)$ for the $\Gamma$ of R31. An element of unit norm in it is a Hurwitz unit up to a central unit and $1+4O_2$, by the norm-1/norm-2 description of $\Gamma$. Central units modulo 4 are signs.

## 2. Exactly which quadratics occur

In R31(5)–(6) take $H=g b_C^{-1}$ globally, away from the fixed auxiliary support of the ideal representatives. Then $J_H=HJ_*H^{-1}$ is an integral trace-zero Hurwitz quaternion: at odd places $b_C^{-1}t_C$ is an integral unit and $t_C$ commutes with $J_*$, and all dyadic conjugations preserve the maximal order. Thus $J_H=A i+B j+C'k$ with integer coordinates and squared sum 219. The dyadic vector is $W(H_2)w_{219}$ because $t_{C,2}$ fixes the toric line pointwise. If $J_H=\pm J_{H'}$ the two transports differ by the normalizer already shown to fix the vector.

Each of the 96 ordered signed triples with squared sum 219 occurs once. For injectivity across ideal classes, equality of the two oriented quaternions implies $\eta=H_2^{-1}H_1\in k_{219}^\times(\mathbf Q)$, where the subscripts here label the *two transports*. For every odd place $t_{C_2,v}^{-1}\eta t_{C_1,v}\in k_{219,v}^\times\cap O_v^\times=O_{k_{219},v}^\times$, by the choice of generators and optimality. Since 2 is inert in $k_{219}$ its unique prime there is principal; hence the two ordinary ideal classes coincide. For each fixed class the group $\Gamma$ acts faithfully by proper signed permutations of the coordinates (the Hurwitz units and $1+i$ preserve the coordinate axes and the group has order 24). Each triple here has trivial oriented stabilizer: even when two absolute coordinates coincide, their interchange with signs preserving a triple has determinant $-1$. The four reduced positive binary forms of discriminant $-219$ are $(1,1,55),(3,3,19),(5,1,11),(5,-1,11)$ by the reduced-form inequalities. Thus there are $4\cdot24=96$ inputs. The only nondecreasing triples of absolute coordinates are $(1,7,13),(5,5,13),(7,7,11)$, as one verifies by taking the smallest from 0 through 8 and the middle up to $\sqrt{(219-A^2)/2}$. They give $48+24+24=96$ outputs.

Use the 48 unoriented representatives $\mathcal J$ with $A>0$. Their quadratics in R31's matrix convention are exactly
$$
 F_J(X,Y)=-(B+C'i)X^2-2AiXY-(B-C'i)Y^2. \tag{2}
$$
Indeed this is $\det((X,Y);(X,Y)J)$. Taking $H$ out of the two rows proves agreement with $F_{g,C}$, with no transport-dependent scalar. Passing from $J$ to $-J$ multiplies by $-1$, of zero discrete logarithm modulo odd $p$.

For $h\in V_0$ set
$$
 R_h=\prod_{J\in\mathcal J}F_J^{4{\bf1}_{c(J)=h}-1}. \tag{3}
$$
The old vector vanishes at every dyadic argument by R31 §4. At $h$ it gives $\sum_J(4{\bf1}_{c(J)=h}-1)=0$. Every colour occurs twelve times; (3) is homogeneous of degree zero and $\prod_h R_h=1$.

## 3. The true row partition and complete product

Each norm-$Q$ right ideal has a unique generator
$$
 \beta=a+bi+cj+ek,\qquad a=1\bmod4,\quad b,c,e=0\bmod2. \tag{4}
$$
Among the $8(Q+1)$ integer four-square representations of $Q$ (Jacobi's formula), each has one odd coordinate because $Q=1\bmod4$. Right multiplication by the eight integral signed basis units selects exactly one (4). The other sixteen Hurwitz units take an integer quaternion with one odd coordinate to a strictly half-integral one. These $Q+1$ inequivalent generators exhaust the $Q+1$ right ideals. Let $x_\beta$ be the left kernel of its reduction in R31's matrix realization. The inverse dyadic argument of $\beta$ is represented by the same element of $V$ as $\beta$ because $(1+2u)^{-1}=1-2u\bmod4$. It belongs to $V_0$, with label
$$
 h(\beta)=(b/2,c/2,e/2)\in\mathbf F_2^3/\langle(1,1,1)\rangle=V_0. \tag{5}
$$
Here $i+j+k=0$ in $V$. The right-hand side of R31(8a) is, up to its fixed old scale and its nonzero factor $2c_Q/(24 B_0)$, precisely
$$
 \operatorname{ind}_Q(\mathcal B_Q),\qquad
 \mathcal B_Q=\prod_{\beta} R_{h(\beta)}(x_\beta)\in\mathbf F_Q^\times.
 \tag{6}
$$
Inertness in $k_{219}$ gives no zeros or poles at the projective rational rows.

The exact cardinalities of the four parts are
$$
 n_0=(Q+1+3a_Q)/4,\qquad n_h=(Q+1-a_Q)/4\quad(h\ne0), \tag{7}
$$
where $a_Q$ is the usual coefficient of $E_1$. The unnormalized sum over the $Q+1$ neighbours acts on every old vector by $Q^{1/2}(\alpha+\beta)=a_Q$ in normalized Satake conventions. Each nontrivial character of $V_0$ is the restriction of an old basis character taking value 1 at zero. Apply the Hecke sum to these characters at zero and then invert the Fourier transform on $V_0$.

## 4. Independence and nonzero terms on each actual part

Over $K$ all $F_J$ are irreducible, with discriminant $-4\cdot219$. None of the 48 forms are proportional. Their pairs of geometric roots are disjoint by irreducibility and remain so after excluding a fixed finite set of auxiliary primes using resultants. For every odd $p$ the four functions have rank 3 modulo geometric $p$th powers in $K(X)$, with only the all-ones relation; the same holds in the good auxiliary residue fields. At each root of colour $c$, the valuation of $\prod_hR_h^{b_h}$ is $4b_c-\sum b_h$. As all four colours occur, divisibility of the valuations by $p$ forces all $b_h$ equal modulo $p$.

For fixed $p$ and all sufficiently large allowed $Q$, the triple of indices of any three of these functions takes every value in $\mathbf F_p^3$, each on $(Q+1)/p^3+O(\sqrt Q)$ rows. Indeed for every nontrivial character of the triple the Kummer sheaf is geometrically nonconstant, tame, on the complement of at most 96 geometric points. The Weil bound for multiplicative character sums ([André Weil, *On Some Exponential Sums*, Proc. Nat. Acad. Sci. U.S.A. 34 (1948), 204–207](https://doi.org/10.1073/pnas.34.5.204)) gives an error bounded by $100\sqrt Q$ there; no deleted point is rational. Character orthogonality gives the asserted bound. In particular on each actual part $h$ at least $(1/4-1/p)(Q+1)-O(\sqrt Q)$ summands $\operatorname{ind}_Q R_h(x)$ are nonzero, by (7), Hasse, and counting the zeros of this coordinate over the entire line. There is still no proof that their sum in (6) is nonzero for infinitely many study primes.

## 5. A nontrivial complete product

For $p=89$, $Q=1069$ and $s=249$, the counts in the order $0,i,j,k$ are $(248,274,274,274)$. The complete unoriented product is $720\bmod1069$, and $720^{12}=974\bmod1069$. The congruences can be checked using $1069=13^2+30^2$, $(3/1069)=1$, $(219/1069)=-1$ and primary Gaussian trace $-26\ne\pm2\bmod89$. This is a finite example of (6); no unspecified exceptional bound in R31 is used to make a statement about this particular usual primary group.

The following elementary Python code reproduces the example.

```python
from itertools import product
from collections import Counter
from math import isqrt

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

flags=[(1,0,0,0),(1,2,0,0),(1,0,2,0),(1,0,0,2)]
units=list(product((-1,1),repeat=4))+[
    tuple(2*sgn*int(i==j) for i in range(4))
    for sgn in (-1,1) for j in range(4)]

def colour(J):
    matches=[]
    for h,t in enumerate(flags):
        tbar=(t[0], *(-a for a in t[1:]))
        w=mul(mul(t,(-1,*(3*a for a in J))),tbar)
        n=sum(a*a for a in t)
        if any(tuple((a-n*b)%8 for a,b in zip(w,u)) in ((0,)*4,(4,)*4)
               for u in units):
            matches.append(h)
    assert len(matches)==1
    return matches[0]

marks=[(J,colour(J)) for J in product(range(-14,15),repeat=3)
       if J[0]>0 and sum(a*a for a in J)==219]
assert Counter(h for J,h in marks)==dict.fromkeys(range(4),12)

def product_at(q,s):
    assert (s*s+1)%q==0
    out,marked_product={},1
    for a in range(-isqrt(q),isqrt(q)+1):
        if a%4!=1:
            continue
        lim=isqrt(q-a*a)
        evens=range(-2*(lim//2),lim+1,2)
        for b,c in product(evens,repeat=2):
            n=q-a*a-b*b-c*c
            if n<0 or isqrt(n)**2!=n:
                continue
            for e in {isqrt(n),-isqrt(n)}:
                m,t=(a+b*s)%q,(c-e*s)%q
                if m:
                    u,v=-t*pow(m,-1,q)%q,1
                elif t:
                    u,v=1,0
                elif (c+e*s)%q:
                    u,v=(a-b*s)*pow((c+e*s)%q,-1,q)%q,1
                else:
                    u,v=1,0
                assert (u,v) not in out
                parity=(b//2,c//2,e//2)
                h=next(h for h,t in enumerate(flags) if
                       tuple((x-y//2)%2 for x,y in zip(parity,t[1:]))
                       in ((0,0,0),(1,1,1)))
                out[u,v]=h
                for (A,B,C),mark in marks:
                    F=(-(B+C*s)*u*u-2*A*s*u*v-(B-C*s)*v*v)%q
                    marked_product=marked_product*pow(F,4*(mark==h)-1,q)%q
    assert len(out)==q+1
    return [Counter(out.values())[h] for h in range(4)],marked_product

counts,B=product_at(1069,249)
assert (counts,B,pow(B,12,1069))==([248,274,274,274],720,974)
```
