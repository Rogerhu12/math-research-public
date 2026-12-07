# A square $c_4$ and a numerator which is a cube away from two and three

Let $E/\mathbf Q$ be non-CM and write $j(E)=m/n$ in lowest terms with $n>0$. If $c_4(E)$ is a rational square and
$$
                  3\mid v_q(m)\qquad\text{for every prime }q\ge5,
$$
then $\bar\rho_{E,p}$ is surjective for every prime $p>37$. Both signs of $m$ and arbitrary denominators are allowed. The exponents at two and three are unrestricted. The condition on $c_4$ is invariant under rational coordinate changes and quadratic twists.

The [previous square-$c_4$ theorem](2026-12-07-the-positive-square-c4-locus-and-the-frey-curve-at-three.md) covers a signed cube numerator at all primes and already settles $p\equiv1\bmod3$. The present extension applies also when the numerator fails to be a cube at either two or three, including at once all [primitive positive-square short equations](2026-12-07-a-square-c4-on-every-primitive-short-equation.md). For the primitive model $A=-3w^2$, every positive valuation of $J$ at $q\ge5$ equals $6v_q(w)$.

## The primitive power equation

Write $J=j(E)$. The identity $[J(J-1728)]=[c_4(E)]$ in $\mathbf Q^\times/\mathbf Q^{\times2}$ gives coprime nonzero signed integers $a,b$, $a+b\ne0$, $a\ne b$, such that
$$
     S=a+b,\qquad t=\frac{a-b}{S},\qquad
     J=\frac{432 S^2}{ab}=\frac{1728}{1-t^2}.
$$
The original curve is a quadratic twist of $E_t:y^2=x^3-3x+2t$. If a prime $p>37$ is exceptional, let $K$ be its actual imaginary quadratic Cartan quotient. The two-division sign has squareclass $[J-1728]=[3ab]$. By the original odd ramification inclusion R1318, a prime $q\ge5$ ramified in $K$ would divide $ab$. But such a prime is a true pole of $J$. On its Tate model the projective inertia is unipotent and is trivial in the prime-to-$p$ projective normalizer. The residual prime itself is unramified in $K$ by the original local theorem. It follows that
$$
                      K=\mathbf Q(\sqrt d),\qquad d\in\{-1,-2,-3,-6\}.
$$
We will test all four fields, allowing $-6$ even though R2097 independently excludes it.

By R2 every pole has order divisible by $p$ and every denominator prime is $\pm1\bmod p$. In particular none of $2,3,5,7,11,13,17,19$ is a pole. Since $(a,b)=(S,ab)=1$, the exponents of all $q\ge5$ in $a,b$ are multiples of $p$. Also $v_2(ab)\le4$ and $v_3(ab)\le3$, since if the relevant prime divides $ab$ it does not divide $S$. The numerator hypothesis is precisely $3\mid v_q(S)$ for $q\ge5$. Therefore the actual signed equality of integers is
$$
                    a=A X^p,\quad b=B Y^p,\quad
                    A X^p+B Y^p=C w^3,\qquad C\mid36,                 \tag{1}
$$
where $A,B,C>0$, $C$ is cube-free, and $A,B$ have support in $\{2,3\}$. Signs reside in $X,Y,w$. The integers $AX,BY,Cw$ are pairwise coprime. The two power coefficients are $p$-th-power-free. A simultaneous sign change and an exchange of the two terms achieve the normalization at three of Bennett, Vatsal and Yazdani (BVY).

For $|XY|>1$, use the true Frey curve
$$
                   F:\quad y^2+3Cw xy+C^2 BY^p y=x^3 .
$$
By BVY Corollary 3.3 and Lemma 3.4 its mod-$p$ representation arises from a newform of weight two and trivial character at an exact new level $N\mid972=4\cdot3^5$. At two the exponent is at most one when a power coefficient is even, at most two when $C$ is even, and these cases cannot occur together. At three the exponent is at most five. The residual prime divides none of $ABC$, so no factor of $p$ is restored in the level. The two exceptional low-exponent solutions of BVY Lemma 3.4 have exponents five and seven. [BVY, §§2–4](https://doi.org/10.1112/S0010437X04000983)

## Six fixed auxiliary primes

Use $q=5,7,11,13,17,19$ only when $q$ is inert in the actual $K$. Since $q$ is not a pole, $q\nmid ab$. For $q\nmid S$, the reduction of $t$ is finite and distinct from $\pm1$. The model $E_t$ is good, and its Frobenius trace is zero modulo $p$ because the Frobenius lies outside the Cartan. Twisting changes only its sign. Hasse gives exact zero since $2\sqrt{19}<p$. The auxiliary model is good at $q$ as well. Scaling by $Cw$ gives the true curve
$$
                   G_t:\quad y^2+3xy+\frac{1+t}{2}y=x^3
$$
or the same expression with $-t$. Here $BY^p/(Cw^3)$ is one of $(1+t)/2,(1-t)/2$. The trace-zero condition for $E_t$ is unchanged by $t\mapsto-t$, since $E_t,E_{-t}$ are quadratic twists. Thus it suffices to take the union over all the indicated finite reductions of $t$.

For $q\mid S$ we have $n_0=-v_q(t)>0$. Over the totally ramified extension with $s^6=q$, the original $E_t$ acquires the good equation with coefficients $-3s^{4n_0},2tq^{n_0}$. Its special fibre over $\mathbf F_q$ has $j=0$. A degree-one Frobenius of this field is still outside the Cartan, so the integer trace is zero and $q\equiv2\bmod3$. In the auxiliary equation $Cw$ is divisible by $q$ and $C^2 BY^p$ is a unit, giving good reduction with $j=0$ and hence trace zero at such a $q$. This accounts for $t=\infty$ as well.

The exact list of possible $a_q(F)$, in the displayed order of the six primes when inert, is
$$
                           \{0\},\{-4\},\{0\},\{-4\},\{0\},\{8\}.
$$
For each newform orbit $f$ at every divisor $N$ of $972$, write $s_q$ for the displayed singleton. An exceptional $p$ must divide
$$
                       g(f,d)=\gcd_{(d/q)=-1}
                          \left|\operatorname{Norm}(a_q(f)-s_q)\right|.
$$
The norm is taken from the coefficient field of the form. Using the norm from the subfield generated by the coefficient has the same prime divisors. In particular this test applies to all embeddings of nonrational systems.

The exact computation below covers $35$ Galois orbits. All nonzero gcds belong to $\{3,6,9,12,15,18,72,81\}$. At every zero gcd the form is exactly the modular form of one of the nine $j=0$ elliptic curves in the certificate. Their conductors and complete coefficient agreement through the weight-two Sturm bound of each actual level are checked in the code. Each has CM by $\mathbf Q(\sqrt{-3})$. BVY Proposition 4.3 applies to the original primitive solution of (1) with $|XY|>1$. Its first possibility requires two to split in that CM field, whereas two is inert. Its second possibility requires $p=5,7,13$. Hence all zero-gcd cases are excluded too. [BVY, Proposition 4.3](https://doi.org/10.1112/S0010437X04000983)

## Unit boundary

If $|XY|=1$, neither $a$ nor $b$ has any prime factor outside six and $|ab|\mid432$. By simultaneous negation and exchange, choose $a>0$ with $|b|<a$. Equality in absolute value would give a CM invariant or a forbidden zero. Removing the two- and three-parts of $S$ must leave a cube. This gives exactly
$$
 (2,-1),(2,1),(3,-2),(3,-1),(3,1),(4,-3),(4,-1),(8,1),(9,-8),(9,-1).
$$
The original $E_t$ trace tests at the same six primes leave none for any of the four fields. This test uses only $E_t$ and its $t=\infty$ good reduction, without applying level lowering to a unit solution.

## Exact certificate

The following PARI/GP 2.15.2 code was executed on the fixed spaces. The six auxiliary finite fields are independent of the residual prime. The nine integer coefficient tuples for the Sturm checks can also be found in [Cremona's elliptic-curve data](https://github.com/JohnCremona/ecdata). In the output each zero entry records $d,N$, the PARI orbit index at $N$, and the witness index in the list of CM models.

```gp
Q=[5,7,11,13,17,19]; fields=[-1,-2,-3,-6];
trE(q,t)= -sum(x=0,q-1,kronecker(x^3-3*x+2*t,q));
trF(q,t)= -sum(x=0,q-1,kronecker((3*x+lift(Mod(1+t,q)/2))^2+4*x^3,q));
realnorm(u)=if(type(u)=="t_POLMOD",abs(norm(u)),abs(u));
{
tests=vector(#Q); 
for(j=1,#Q,
  q=Q[j]; V=List();
  if(q%3==2,listput(V,0));
  for(t=0,q-1, if(t!=1 && t!=q-1 && trE(q,t)==0,listput(V,trF(q,t))));
  tests[j]=Set(Vec(V))
);
print("tests=",tests);
D=divisors(972); W=Set([]); zero=List(); count=0;
cm=[[0,0,1,0,-7],[0,0,0,0,1],[0,0,0,0,4],[0,0,1,0,-1],[0,0,1,0,2],[0,0,0,0,-12],[0,0,0,0,-3],[0,0,0,0,9],[0,0,0,0,36]];
E=vector(#cm,h,ellinit(cm[h])); levels=vector(#cm,h,ellglobalred(E[h])[1]);
if(vecmax(vector(#E,h,abs(E[h].j)))!=0,error("CM table"));
for(z=1,#D,
  N=D[z]; basis=mfeigenbasis(mfinit([N,2],0));
  for(i=1,#basis,
    f=basis[i]; count++; coeff=mfcoefs(f,19);
    for(k=1,#fields,
      g=0;
      for(j=1,#Q,
        q=Q[j]; if(kronecker(fields[k],q)!=-1,next);
        t=coeff[q+1]; P=prod(v=1,#tests[j],t-tests[j][v]);
        g=gcd(g,realnorm(P))
      );
      if(g==0,
        found=0; bound=mfsturm(mfinit([N,2],0)); V=mfcoefs(f,bound);
        for(h=1,#E,if(levels[h]==N && Vec(V)[2..#V]==ellan(E[h],bound),found=h));
        if(!found,error("unidentified zero"));
        listput(zero,[fields[k],N,i,found]),
        W=setunion(W,[g])
      )
    )
  )
);
print("orbits=",count,"; nonzero gcds=",W,"; zeros=",Vec(zero));
U=List(); survivors=List();
for(a=1,432,for(b=-a+1,a-1,
  if(!b || gcd(a,b)!=1 || 432%abs(a*b),next);
  S=a+b; c=S/2^valuation(S,2)/3^valuation(S,3);
  if(!ispower(c,3),next);
  listput(U,[a,b]);
  for(k=1,#fields,
    ok=1;
    for(j=1,#Q,q=Q[j];if(kronecker(fields[k],q)!=-1,next);
      if(S%q==0,if(q%3==1,ok=0),
        if(trE(q,lift(Mod(a-b,q)/S))!=0,ok=0))
    );
    if(ok,listput(survivors,[a,b,fields[k]]))
  )
));
print("unit pairs=",Vec(U),"; survivors=",Vec(survivors));
}
```

The computation returned the following integers.

```text
tests=[[0], [-4], [0], [-4], [0], [8]]
orbits=35; nonzero gcds=[3, 6, 9, 12, 15, 18, 72, 81]; zeros=[[-3, 27, 1, 1], [-1, 36, 1, 2], [-3, 36, 1, 2], [-3, 108, 1, 3], [-3, 243, 1, 5], [-3, 243, 2, 4], [-3, 972, 1, 7], [-3, 972, 2, 9], [-3, 972, 3, 6], [-3, 972, 4, 8]]
unit pairs=[[2, -1], [2, 1], [3, -2], [3, -1], [3, 1], [4, -3], [4, -1], [8, 1], [9, -8], [9, -1]]; survivors=[]
```

## The other contact and all integral invariants

The same surjectivity conclusion holds if
$$
              3\mid v_q(m-1728n)\qquad(q\ge5),
$$
with arbitrary reduced denominator. It also holds for every integral $J$ on this square-$c_4$ locus, without any cube condition. Indeed the two reduced contact numerators outside six have the prime exponents of $(a+b)^2$ and $(a-b)^2$, respectively. For the second contact apply BVY to the true equation $a+(-b)=Cw^3$. The field $K$, the original curve $E_t$, the modulus $972$ and the coprimality proof above all remain applicable. For $q\ge5$, $q\le37$ is always smaller than $p-1$, so $q\nmid ab$.

For $t$ finite and nonzero at a test prime distinct from $\pm1$ in the residue field, the auxiliary ratio is now $(a+b)/(a-b)=1/t$. The two possible coefficients of the normalized auxiliary equation are $(1\pm1/t)/2$. The union over both signs follows by replacing $t$ with $-t$ inside the original trace-zero condition. For $q\mid a+b$ we have $t=\infty$ and the same original degree-one Frobenius computation forces $q\equiv2\bmod3$. In this case $a-b$ is a unit and the auxiliary good curve reduces to $G_0$. For $q\mid a-b$, the original $t=0$ curve has $j=1728$ and must be supersingular at an inert test prime. The Frey curve has good reduction $y^2+D y=x^3$, where $D$ is its nonzero $a_3$ coefficient. Including all $D\in\mathbf F_q^\times$ accommodates both term orderings and rational changes of coordinates. These reductions give the lists in the calculation below. For a list $T_q$, the appropriate norm is the norm of $\prod_{s\in T_q}(a_q(f)-s)$. The same Sturm and BVY CM checks exclude every orbit.

The integral case admits a separate finite proof using only the original curve. Since $(a+b,ab)=1$, the condition $J\in\mathbf Z$ is precisely $|ab|\mid432$. This yields $62$ parameters after exchange and simultaneous sign, including both signs of $J$ and excluding the CM endpoints $a=\pm b$. For every one of these parameters and every candidate $K$, one of the ten fixed test primes violates the original trace-zero condition, including its $t=\infty$ version when needed. This also treats $|XY|=1$ in either BVY equation. All $q\ge5$ in the test are fixed and Hasse's bound is $2\sqrt{37}<p$.

The following second independent PARI/GP 2.15.2 computation includes the integral check with no cube filter. The physical parameters, squareclasses and normalization are shared with the first computation.

```gp
Q=[5,7,11,13,17,19,23,29,31,37]; fields=[-1,-2,-3,-6];
trE(q,t)= -sum(x=0,q-1,kronecker(x^3-3*x+2*t,q));
trF(q,t)= -sum(x=0,q-1,kronecker((3*x+lift(Mod(1+t,q)/2))^2+4*x^3,q));
realnorm(u)=if(type(u)=="t_POLMOD",abs(norm(u)),abs(u));
{
tests=vector(#Q); 
for(j=1,#Q,
  q=Q[j]; V=List();
  if(q%3==2,listput(V,trF(q,0)));
  for(t=0,q-1, if(t!=1 && t!=q-1 && trE(q,t)==0,if(t,listput(V,trF(q,lift(Mod(t,q)^-1))),for(b=1,q-1,listput(V,-sum(x=0,q-1,kronecker(b^2+4*x^3,q)))))));
  tests[j]=Set(Vec(V))
);
print("tests=",tests);
D=divisors(972); W=Set([]); zero=List(); count=0;
cm=[[0,0,1,0,-7],[0,0,0,0,1],[0,0,0,0,4],[0,0,1,0,-1],[0,0,1,0,2],[0,0,0,0,-12],[0,0,0,0,-3],[0,0,0,0,9],[0,0,0,0,36]];
E=vector(#cm,h,ellinit(cm[h])); levels=vector(#cm,h,ellglobalred(E[h])[1]);
if(vecmax(vector(#E,h,abs(E[h].j)))!=0,error("CM table"));
for(z=1,#D,
  N=D[z]; basis=mfeigenbasis(mfinit([N,2],0));
  for(i=1,#basis,
    f=basis[i]; count++; coeff=mfcoefs(f,37);
    for(k=1,#fields,
      g=0;
      for(j=1,#Q,
        q=Q[j]; if(kronecker(fields[k],q)!=-1,next);
        t=coeff[q+1]; P=prod(v=1,#tests[j],t-tests[j][v]);
        g=gcd(g,realnorm(P))
      );
      if(g==0,
        found=0; bound=mfsturm(mfinit([N,2],0)); V=mfcoefs(f,bound);
        for(h=1,#E,if(levels[h]==N && Vec(V)[2..#V]==ellan(E[h],bound),found=h));
        if(!found,error("unidentified zero"));
        listput(zero,[fields[k],N,i,found]),
        W=setunion(W,[g])
      )
    )
  )
);
print("orbits=",count,"; nonzero gcds=",W,"; zeros=",Vec(zero));
U=List(); survivors=List();
for(a=1,432,for(b=-a+1,a-1,
  if(!b || gcd(a,b)!=1 || 432%abs(a*b),next);
  S=a+b;
  listput(U,[a,b]);
  for(k=1,#fields,
    ok=1;
    for(j=1,#Q,q=Q[j];if(kronecker(fields[k],q)!=-1,next);
      if(S%q==0,if(q%3==1,ok=0),
        if(trE(q,lift(Mod(a-b,q)/S))!=0,ok=0))
    );
    if(ok,listput(survivors,[a,b,fields[k]]))
  )
));
print("all integral parameters=",#U,"; survivors=",Vec(survivors));
if(#U!=62 || #survivors,error("integral check"));
}
```

The actual output was

```text
tests=[[0], [-4, -1, 5], [0], [-4], [0], [-7, -1, 8], [0], [-6, 0, 6], [-7, -4, 11], [-10]]
orbits=35; nonzero gcds=[3, 6, 9, 12, 18, 72, 108]; zeros=[[-1, 27, 1, 1], [-3, 27, 1, 1], [-1, 36, 1, 2], [-3, 36, 1, 2], [-1, 108, 1, 3], [-3, 108, 1, 3], [-1, 243, 1, 5], [-3, 243, 1, 5], [-1, 243, 2, 4], [-3, 243, 2, 4], [-1, 972, 1, 7], [-3, 972, 1, 7], [-1, 972, 2, 9], [-3, 972, 2, 9], [-1, 972, 3, 6], [-3, 972, 3, 6], [-1, 972, 4, 8], [-3, 972, 4, 8]]
all integral parameters=62; survivors=[]
```

## The original two-torsion on the first auxiliary curve

For the curve $G_t$ above there is a $G_{\mathbf Q}$-equivariant isomorphism $E_t[2]\simeq G_t[2]$ at every nondegenerate rational parameter, before imposing a prime or a power equation. If $z$ is an $x$-coordinate of a nonzero point of $E_t[2]$, set $x_z=-(z+1)^2/4$. Using $2(1+t)=(2-z)(z+1)^2$ gives
$$
 (3x_z+(1+t)/2)^2+4x_z^3=0,\qquad
 z=2+\frac{1+t}{2x_z}.
$$
Both maps are rational and $x_z\ne0$ since $t\ne-1$. They identify the two sets of three distinct nonzero two-torsion points. Any such identification, extended by zero, is linear over $\mathbf F_2$ and preserves the Weil pairing. Rational quadratic twisting leaves two-torsion unchanged, so the formula includes the opposite term ordering using $z\mapsto-z$. The complementary calculation uses $G_{1/t}$ and the separately proved original trace conditions at $t$. No identification of $E_t[2]$ with $G_{1/t}[2]$ was used.
