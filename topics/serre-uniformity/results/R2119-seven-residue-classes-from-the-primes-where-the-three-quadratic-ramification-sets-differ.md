# Seven residue classes from the primes where the three quadratic ramification sets differ

Let $p\ge167$ be a nonsplit-normalizer prime of a non-CM $E/\mathbf Q$. Assume $J=j(E)=t^3\in\mathbf Z$ and that the projective image at four is contained in the normalizer of the nonsplit Cartan, or in place of this containment assume $J=1728z^3(4-3z)$ for some $z\in\mathbf Q$. Write $K$ for the actual Cartan quadratic field. Set
$$
 D=\mathbf Q(\sqrt{J-1728}),\qquad K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)}).
$$
For a field here brackets denote the square class of its radicand. Take the product $V$ of the rational primes $q>3$ at which the three ramification indicators of $D,K_3,K$ are not all equal. No size condition is imposed on the common ramification or on any one discriminant.

**Theorem.** If $V\le100000$, then in fact $V\in\{1,11\}$. Write
$$
   t=4s(4-s^3),\quad x=s+1,\quad
   x^2+2=d w^2,\quad [h]=[K][K_3],
$$
where $s$ comes from the four marking, $d,h$ are positive squarefree integers and $w$ is a positive integer. Put $L=26165522663340060$. In one of the following rows,
$$
 x+w\sqrt d=(u+\sqrt d)\epsilon^n
$$
for an integer $n$ satisfying the indicated condition, and $(D_0/p)=-1$ for its displayed discriminant.

| $d$ | $h$ | $u$ | $\epsilon$ | condition | $D_0$ |
|---:|---:|---:|:---|:---|---:|
| $3$ | $1$ | $1$ | $2+\sqrt3$ | $n\equiv0\bmod L$ | $-3$ |
| $3$ | $1$ | $1$ | $2+\sqrt3$ | $n\equiv1\bmod L$ | $-43$ |
| $3$ | $1$ | $1$ | $2+\sqrt3$ | $n\equiv-1\bmod L$ | $-19$ |
| $3$ | $1$ | $1$ | $2+\sqrt3$ | $n\equiv-2\bmod L$ | $-67$ |
| $3$ | $1$ | $1$ | $2+\sqrt3$ | $n\equiv-3\bmod L$ | $-163$ |
| $6$ | $1$ | $2$ | $5+2\sqrt6$ | $n\equiv0\bmod 4L$ | $-4$ |
| $11$ | $33$ | $3$ | $10+3\sqrt{11}$ | $n\equiv0\bmod 12L$ | $-11$ |

In particular two of the fields coincide. In the sixth row $K=K_3$ and $[D]=2[K]$, whereas in the seventh $K=D$ and $[K_3]=33[K]$. Thus if all three differ, $V>100000$. A finite bound on the Pell exponent is not asserted.

## 1. Which radicands must be tested

By [the four-marking polynomial and its factorizations, §1](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) we have $s\in\mathbf Z$ and, without using the alignment there,
$$
 \begin{aligned}
 t-12&=-4(s-1)^2(x^2+2),\\
 t^2+12t+144&=16(s^2+s+1)^2Q(s),\qquad Q(s)=s^2(s-1)^2-6s+9 .
 \end{aligned}
$$
Consequently $[D][K_3]=[3d]$, $[K_3]=[-3Q(s)]$. Both $K$ and $K_3$ are imaginary, giving $h>0$. The primes in $V$ are precisely those $q>3$ dividing $dh$.

Each $q>3$ dividing $d$ has $(-2/q)=1$, since $q\mid x^2+2$. If $q\mid V$ and $q\nmid d$, then $K_3,D$ have equal ramification indicators and $K$ has the opposite one. Here $K$ cannot be the only ramified field. Indeed $p$ itself is unramified in $K$. At any other such $q$, inertia acting outside the Cartan would have a determinant-one element of trace zero, with square $-I$. Potentially good inertia has faithful reduction on $E[p]$, so this is a geometric automorphism of order four with square $[-1]$. Its action on $E[2]$ is a transposition since a matrix $I+2M$ on $T_2E$ has square $I\bmod 4$. This would ramify $D$. See also [the odd inertia argument](R2119-the-original-1728-numerator-determines-every-rotation-field-without-restricted-quartic-inertia.md). Thus $K_3$ ramifies and $q\mid Q(s)$, which gives $q\equiv 1,19\bmod24$ by §1 of the four-marking polynomial result.

It follows that $V$ is squarefree with prime factors $1,3\bmod8$. The possible $d$ run over divisors of $6V$. For each such choice the part of $V$ prime to $d$ has only prime factors $1,19\bmod24$. All of them divide $h$, and the other possible factors of $h$ are among $2,3$ and the primes of $V$ dividing $d$.

## 2. One recurrence for each possible $d$

The value $d=1$ is impossible by the difference of two squares. For $d=2$ the solutions of $x^2-dw^2=-2$, $w>0$, are given by $\sqrt2(3+2\sqrt2)^n$ since $x$ is even and the quotient by $\sqrt2$ is a positive integral norm-one unit in $\mathbf Z[\sqrt2]$.

For any other $d$, if the equation is soluble choose the smallest positive $u$ with $u^2-dv^2=-2$, $v>0$, and put $\alpha=u+v\sqrt d$. Then the least norm-one unit $>1$ of $\mathbf Z[\sqrt d]$ is
$$
             \epsilon=\alpha^2/2=(u^2+1)+uv\sqrt d .
$$
Indeed, a smaller such unit $\eta$ would give an integral element $\alpha/\eta$ of norm $-2$ strictly between $2/\alpha$ and $\alpha$. The absolute value of its rational coordinate would be $<u$, and zero is impossible. Every positive element of norm $-2$ has quotient by $\alpha$ in $\mathbf Z[\sqrt d]$, by multiplying by $-\bar\alpha/2$. For odd $d$ both coordinates of each solution are odd, and for even $d$ the first coordinates are even. The quotient is a positive norm-one unit, hence a power of $\epsilon$ by reduction to $[1,\epsilon)$. Thus the first coordinates are exactly
$$
 x_{-1}=-u,\quad x_0=u,\qquad x_{n+1}=2(u^2+1)x_n-x_{n-1}
$$
for all integral $n$. For $d=2$ use $x_{-1}=-4,\ x_0=0$ and coefficient $6$.

To compute the least positive unit $A+B\sqrt d>1$ use the first continued-fraction convergent $A/B$ of $\sqrt d$ with $A^2-dB^2=1$. For completeness, every such solution satisfies $|B\sqrt d-A|<1/(2B)$, so it is a convergent. Indeed for successive convergents $P_i/Q_i,P_{i+1}/Q_{i+1}$ with $Q_i\le B<Q_{i+1}$, a different fraction has $|B\sqrt d-A|\ge|Q_i\sqrt d-P_i|$. To see this, expand $(A,B)$ in the two consecutive unimodular columns. The two coefficients must have opposite signs by the denominator inequalities, and the errors of the columns alternate in sign. Thus $1\le|BP_i-AQ_i|\le(B+Q_i)|B\sqrt d-A|<1$, a contradiction. These column identities follow directly by the continued-fraction recurrence and the positive complete quotient. Denominators increase apart from the possible initial repetition of one, where the numerator increases. In the computation we need only retain $d>2$ for which $A-1=u^2$ and $u\mid B$, by the formula for $\epsilon$.

## 3. Finite test and the two additional witnesses

For every prime $5\le q<6000$ apply the same trace test as in [the aligned Pell calculation, §2](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md), now with character $(-3hQ(s)/q)$. If its value is $-1$, the true field is inert there, and the degree-one trace has to vanish by $2\sqrt q<p$. At $q=p$ use supersingularity directly. The two elliptic residues are included. At $j=0$ and $q\equiv1\bmod3$, or $j=1728$ and $q\equiv1\bmod4$, every good residue model has nonzero trace, by the ordinary criterion. Equivalently in the character sum the coefficient of $X^{q-1}$ in $(X^3+b)^{(q-1)/2}$ or $(X^3+aX)^{(q-1)/2}$ is a nonzero binomial term. The good residue model can be taken after totally ramified extension as in [the small nonpole test, §2](R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md).

The complete verification is below. Each period is computed using an invertible recurrence modulo $q$. Only periods dividing the current modulus are used. The helper $H$ in the code is the Euler symbol of $h$ modulo $q$; places at which it vanishes are skipped. The argument $s=-1$ of the period routine encodes the separate case $d=2$.

```python
from math import prod,isqrt
from functools import cache,lru_cache
from array import array

def factors(v):
    F=[]
    for q in range(2,isqrt(v)+1):
        if v%q==0:
            v//=q
            if v%q==0:return None
            F.append(q)
    if v>1:F.append(v)
    return F

def choices(F):
    A=[1,2,3,6]
    for q in F:
        A += [a*q for a in A]
    return A

@cache
def initial(d):
    if d==2:return 0
    r,m,c=0,1,isqrt(d)
    A,a,B,b=1,0,0,1
    while True:
        A,a,B,b=c*A+a,A,c*B+b,B
        if A*A-d*B*B==1:break
        r=m*c-r
        m=(d-r*r)//m
        c=(isqrt(d)+r)//m
    s=isqrt(A-1)
    if s*s==A-1 and B%s==0:return s
    return None

@lru_cache(25000)
def period(q,s):
    a,x,y=((2*s*s+2)%q,-s%q,s) if s>=0 else (6,-4%q,0)
    start=x,y
    R=array("H")
    while True:
        R.append((y-1)%q)
        x,y=y,(a*y-x)%q
        if (x,y)==start:return R

@cache
def fails(q,s,h):
    j=pow(4*s*(4-s**3),3,q)
    k=-3*(s*s*(s-1)**2-6*s+9)
    if pow(k,(q-1)//2,q)*h%q!=q-1:return False
    if j==0:return q%3==1
    if (j-1728)%q==0:return q%4==1
    z=j*pow(j-1728,-1,q)%q
    return sum(pow((x**3-3*z*x-2*z)%q,(q-1)//2,q)
               for x in range(q))%q!=0

P=[q for q in range(5,6000) if factors(q)==[q]]
steps=[(12,100),(5,200),(7,300),(6,400),(11,500),(13,800),
       (2,1100),(17,1400),(19,1800),(23,2300),
       (29,4000),(31,4000),(37,5000),(41,5000),(43,6000)]

def check(u,h):
    S,m=[0],1
    for l,B in steps:
        S=[t+i*m for i in range(l) for t in S]
        m*=l
        for q in P:
            if q>B:break
            R=period(q,u%q if u else -1)
            if m%len(R):continue
            H=pow(h,(q-1)//2,q)
            if H:S=[t for t in S if not fails(q,R[t%len(R)],H)]
            if not S:return []
    return S

n=0
for v in range(1,100001,2):
    if v%3==0:continue
    F=factors(v)
    if F is None or any(q%8 not in (1,3) for q in F):continue
    for d in choices(F):
        if d==1:continue
        T=[q for q in F if d%q]
        if any(q%24 not in (1,19) for q in T):continue
        u=initial(d)
        if u is None:continue
        for a in choices([q for q in F if d%q==0]):
            h=a*prod(T)
            S=check(u,h)
            n+=1
            if S:print(d,h,u,len(S),S if d!=3 else 'aligned')
print(n)
```

There are 273416 tests of pairs. Suppressing the already treated exponent residues for $d=3$, the nonempty cases at modulus $12L$ are

$$
\begin{array}{c|c|c|c|l}
 d&h&u&\#S&S\\ \hline
 3&1&1&19&\text{aligned}\\
 6&1&2&3&0,104662090653360240,209324181306720480\\
 11&33&3&1&0
\end{array}
$$

For $(d,h)=(3,1)$ use the aligned Pell result, since the square classes are equal. In the last two cases the recurrence modulo five has period four, with coefficient zero, so $s$ is respectively $1,2\bmod5$. For $s=1$ the good residue invariant is $1728$, and the models $y^2=x^3+ax$ over $\mathbf F_5$ have traces $\pm2,\pm4$ by direct count. The discriminants all have class $-1$. For $s=2$ the invariant is $2\bmod5$, and the model in the test has trace $-3$ and discriminant $-11$. In both cases these nonzero traces force the Frobenius into the Cartan. Since the discriminants are nonzero modulo $p$, they must be nonsquares, proving the two new rows.
