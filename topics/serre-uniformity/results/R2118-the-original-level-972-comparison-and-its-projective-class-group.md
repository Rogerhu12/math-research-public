# The original conductor dividing 972 after removal of the poles, and the class group in its projective torsion field

**状态：已证明。** R2118补充，Astra-serre-272e3495-20261206，2026-12-08 UTC。原全层结论受实际潜好导子条件(1)限制；类群结论仅为指定anti-Cartan分量，不是全部类数或全部原曲线的统一界。

Let $E/\mathbf Q$ be non-CM. Suppose a single quadratic twist $E_0$ has multiplicative reduction at every pole of $j=j(E)$ and
$$
       N=N(E_0)\bigg/\prod_{v_q(j)<0}q\ \mid\ 972=4\cdot3^5.          \tag{1}
$$
Its definition uses the actual conductor, so it is independent of the exceptional primes under test. Two conclusions follow. First, all exceptional $p>37$ and all original Cartan depths admit one common CM comparison with no congruence-ideal loss. Second, there is an unconditional vanishing theorem for a specified ordinary class-group component in each of the projective CM torsion fields that occurs. The second conclusion also applies to an original curve with that projective representation when its conductor lies outside (1).

## An original level test with nine possible answers

Set $m_p=\min_{v_q(j)<0}v_p(-v_q(j))$, with the empty minimum infinite. If there is an exceptional $p>37$, every pole has $q\ne 2,3,p$, so (1) implies using this very same $E_0$ that it has good reduction at $p$. The original inert-Cartan quotient $K$ is imaginary and unramified outside $2,3$. At primes of good reduction away from $p$ this is immediate; at the poles the residual Tate inertia vanishes, and at $p$ good supersingular inertia is contained in the Cartan. At $2$, the reduction is potentially good, and its residual inertia has order prime to $p$. The determinant is unramified, so if inertia is nontrivial its action has no invariant line of fixed vectors: a finite semisimple inertia representation with an invariant vector and determinant one is trivial. Thus a nontrivial inertia group contributes two to the tame term of the Artin conductor. Since $v_2N\le2$, the wild term is zero. Tame inertia at $2$ has odd order and cannot map nontrivially to the normalizer quotient. The only imaginary quadratic field unramified outside $3$ is $M=\mathbf Q(\sqrt{-3})$. In particular $p$ is inert in $M$.

The true finite inertia at $2,3$ has the same conductor after reduction, as in the proof of the [primitive Frey comparison](R2118-three-original-traces-and-every-primitive-Frey-depth.md). Hence the prime-to-$p$ residual conductor is exactly $N$. At each of $5,7,11,13,17$ the normalized curve has good reduction. Indeed a pole would require $q=\pm1\bmod p$ by R2. At $5,11,17$ the residual Frobenius traces vanish because these primes are inert in $M$.

Consider the reduced, fixed-determinant, minimal flat $R=\mathbf T$ with this residual representation used in [integral level lowering, §§2 and 10](R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md). On untwisting a conductor-minimizing Dirichlet character, its characteristic-zero factors have trivial nebentypus and exact conductor $N$. Every embedded newform factor must satisfy the three trace-zero congruences at the same prime above $p$. The $d=-3$ row of the [executed 972 certificate in R2106](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md) tests precisely this triple at every divisor of 972. Among all 35 Galois orbits, every nonzero common integer norm divisor in that calculation has prime factors at most five. Its zero cases have exact Sturm identifications with the nine rational systems below. This use is of the fixed Fourier computation. It applies to the original $E_0$ without an auxiliary ternary equation.

In the table $[c,d]$ means $y^2+cy=x^3+d$. All curves have invariant zero. The last two entries are their traces on the indicated primes, computed as $-\sum_x(\frac{c^2+4(x^3+d)}{q})$.

| $[c,d]$ | conductor | $a_7$ | $a_{13}$ |
|---|---:|---:|---:|
| $[1,-7]$ | 27 | $-1$ | $5$ |
| $[0,1]$ | 36 | $-4$ | $2$ |
| $[0,4]$ | 108 | $5$ | $-7$ |
| $[1,-1]$ | 243 | $-4$ | $-7$ |
| $[1,2]$ | 243 | $5$ | $2$ |
| $[0,-12]$ | 972 | $-1$ | $2$ |
| $[0,-3]$ | 972 | $5$ | $5$ |
| $[0,9]$ | 972 | $-1$ | $-7$ |
| $[0,36]$ | 972 | $-4$ | $5$ |

The pairs are distinct and the Hasse intervals have lengths $4\sqrt q<p$. Thus $(a_7(E_0),a_{13}(E_0))$ selects a single row $A$ for every possible $p$. An exceptional prime is impossible if the pair misses the table or if any of $a_5(E_0),a_{11}(E_0),a_{17}(E_0)$ is nonzero. As in the primitive Frey comparison, the one remaining **embedded rational system** gives $\mathcal O\subseteq R\subseteq\mathcal O$: the integral unframed Hecke algebra is reduced and acts faithfully, and its generators at the single factor are integral in the coefficient DVR. An auxiliary finite character used in the definition of the minimal deformation problem is undone on both sides; its values were included in $\mathcal O$. There is no dependence on a symplectic sign in the identification of these linear representations.

For $1\le n\le m_p$, the actual $E_0[p^n]$ defines a point of this Hecke algebra. At every pole the Tate inertia class is zero to this depth, and the potentially good conditions elsewhere, including the flat condition at $p$, hold for the given curve. The residual module is absolutely irreducible, so equality of the universal traces gives
$$
        E_0[p^{m_p}]\ \simeq\ A[p^{m_p}],\qquad h_p=m_p.             \tag{2}
$$
The inequality $h_p\ge m_p$ follows from the CM comparison and $h_p\le m_p$ from the original Tate line. If $E_0$ has no pole, the same argument for all $n$ contradicts the open image theorem. For arbitrary E, undo the one initial quadratic twist on the same $A$. In particular, for $M_0=\prod p^{m_p}$ over all exceptional primes, $E_0[M_0]\simeq A[M_0]$. At a pole $q$ the same Smith test as in the primitive Frey comparison gives $M_0^2\mid q+1-\epsilon_q a_q(A)$ when $q$ splits in $M$, and $M_0\mid q+1$ when it is inert; $\epsilon_q$ is the splitting sign of $E_0$.

## Checking (1) using the invariant

For example, at every $q\ge5$ suppose that $3\mid v_q(j)$ whenever $v_q(j)>0$ and $2\mid v_q(j-1728)$ whenever $v_q(j-1728)>0$. The local conditions at the positive contacts permit a quadratic twist with good reduction. To see the exact statement take the standard model $y^2=x^3-3cx-2c$ with $c=j/(j-1728)$ at these odd primes. At a positive contact with zero its discriminant has valuation $2v_q(j)$; at a positive contact with 1728 the valuation is $-3v_q(j-1728)$. These valuations are divisible by six under the given conditions. A quadratic twist, followed by an integral change of scale, gives discriminant a unit and integral coefficients (at zero the rescaled $x$ coefficient has valuation $v_q(j)/3$, and at 1728 the rescaled constant coefficient has valuation $v_q(j-1728)/2$). Where both invariants are units this model is already good. At a pole a quadratic twist makes the reduction multiplicative.

Suppose at $2$ either a quadratic twist has good reduction or the projective inertia of the potentially good representation has order three. In the latter case finite linear inertia, with unramified determinant, is $C_3$ or $C_6$: the projective kernel consists of scalars $\{\pm1\}$. Its quadratic part is invariant under Frobenius and extends to a quadratic character of $G_{\mathbf Q_2}$ by taking it trivial on a lift of Frobenius. Twisting leaves tame inertia of order three, contributing conductor exponent two. One often recognizes this case directly: if $v_2(j)>0$ is not divisible by three, the ramification index for good reduction is divisible by three because $j=c_4^3/\Delta$ in a good model. Projective inertia is a subgroup both of the geometric group $A_4$ of the characteristic-two supersingular special fibre modulo its center and of the original dihedral normalizer quotient. Such a subgroup with order divisible by three must be cyclic of order three. The good-reduction inertia acts faithfully on prime-to-two torsion, so the group argument applies to the given residual torsion at every exceptional $p>37$. At $3$ we use the general upper bound $v_3N\le5$ for elliptic curves over $\mathbf Q$. If there is a pole at two or three, R2 has already ruled out an exceptional prime. [Silverman, *The Arithmetic of Elliptic Curves*, Appendix A, §§1–2](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=421); [Brumer–Kramer, *The conductor of an abelian variety*, Theorem 6.2](https://www.numdam.org/item/CM_1994__92_2_227_0.pdf#page=18).

These local choices can be made by a single rational quadratic twist up to unramified local characters. At each odd prime one fixes the parity of its valuation. Multiplying the resulting rational square class by $-1$ and $2$ gives all four classes at $2$ modulo the unramified class $5$. An unramified quadratic twist preserves every conductor exponent to be fixed. If the initial model already has arbitrary quadratic bad reduction at additional primes, those primes are included when specifying the odd valuations. This proves (1) whenever the stated local tests hold. In particular, the preceding theorem is not restricted to any sign of $j$, an integral short primitive model, a square $c_4$, or a chosen generalized Fermat equation.

## The class group in a fixed CM projective field

Take one of the nine $M$-CM curves in the table, or $288{\rm a}1$ with CM by $I=\mathbf Q(i)$. Let $p>37$ be inert in its CM field. Put $F=\mathbf Q(\mathbf P A[p])$, $G=\operatorname{Gal}(F/\mathbf Q)$ and $V\subseteq\operatorname{ad}^0 A[p]$ equal to the two-dimensional anti-Cartan summand. In an $\mathbf F_{p^2}$ model its matrices are the operators $z\longmapsto c z^p$, $c\in\mathbf F_{p^2}$. Then
$$
  \operatorname{Hom}_{\mathbf F_p[G]}(\operatorname{Cl}(F)/p,V)=0,\qquad
  \operatorname{Hom}_{\mathbf F_p[G]}(\operatorname{Cl}(F)[p],V)=0.       \tag{3}
$$
Here $\operatorname{Cl}$ is the ordinary ideal class group. The finite fields which can occur for the $M$-CM entries comprise all nine cubic twist classes supported at $2,3$ up to quadratic twist: completing the square gives constants whose classes in $\mathbf Q^\times/\mathbf Q^{\times3}$ are, in table order, $2,1,4,6,18,12,3,9,36$. If an original residual module agrees only projectively, (3) still applies provided the action on $V$ agrees up to isomorphism.

For all these fixed curves the argument giving the one-coordinate minimal Hecke algebra applies with the original representation $A[p]$ itself. At the nine $M$-CM entries use the three inert traces and the two separating traces. For $288{\rm a}1$ use the rational exact-level-288 spectrum and the inert-trace and twisting tables in the primitive Frey comparison, now directly at the conductor of this fixed curve. All conductors remain exact modulo $p$ by faithfulness of the prime-to-$p$ inertia. The fixed-determinant minimal flat deformation functor therefore has zero tangent space at $A[p]$. One may extend the residual coefficients to those of the minimizing Dirichlet twist: a nonzero original tangent class would remain nonzero there.

The curve is good supersingular at $p$ and has CM by the maximal order, with inert $p$. Its linear inertia image is the full unramified nonsplit Cartan: the two inertia characters on the good special fibre are the two fundamental characters of level two, of order $p^2-1$, and the characteristic-zero CM action makes the full restriction Cartan. Frobenius of $\mathbf Q_p$ swaps the two lines, also seen from its action on the unramified quadratic CM field. It follows that the decomposition subgroup of $F$ at $p$ is all of $G$, a dihedral group of order $2(p+1)$. There is a unique prime $\mathfrak p$ above $p$ and $p\nmid |G|$. Conjugation on $V$ is by all norm-one rotations and an exchanging reflection; it is absolutely irreducible and $V^G=0$.

An equivariant homomorphism in the first group of (3) gives via class field theory a homomorphism $G_F\longrightarrow V$ unramified at every finite place. By inflation–restriction it lifts uniquely to a cohomology class in $H^1(\mathbf Q,V)$: both $H^1(G,V)$ and $H^2(G,V)$ vanish. The Frobenius value at $\mathfrak p$ is zero, since its ideal class is fixed by all of $G$. Consequently the local class restricts to zero over $F_{\mathfrak p}$ and also over $\mathbf Q_p$ by local inflation–restriction. At every other prime its restriction to inertia becomes zero over $F$; the remaining finite inertia quotient has order prime to $p$, whence this restriction is again a coboundary on inertia. In particular at the original bad places the deformed inertia is conjugate to the same original inertia, even in the presence of wild $2$- or $3$-parts. Embedding the class into $\operatorname{ad}^0$ preserves nonvanishing because $V$ is a direct summand. Explicitly $(1+\varepsilon c(g))\bar\rho(g)$ with $\varepsilon^2=0$ is a fixed-determinant minimal tangent lift. At $p$ it is locally strictly equivalent to the constant deformation; the latter belongs to the flat functor by extending the finite Fontaine–Laffaille object of $A[p]$. At primes away from $p$ conjugacy on inertia gives the fixed minimal inertia condition. The zero tangent space proves the first assertion. Finally $[\operatorname{Cl}(F)[p]]=[\operatorname{Cl}(F)/p]$ in the Grothendieck group of finite $p$-power modules by subtracting the common term $p\operatorname{Cl}(F)_{(p)}$ in the two exact sequences. The quotient and kernel are semisimple $\mathbf F_p[G]$-modules, so they have the same composition multiplicities. This proves the second assertion.

## Consequence for every shallow pole of the original representation

Use the actual local maps at the shallow poles from [the first escaping class and units of the original projective field, §§3–4](R2118-the-first-escaping-class-and-units-of-the-original-projective-field.md). In each field of (3) prescribed $G$-equivariant local residue maps to $V$ extend to an equivariant character of the corresponding ordinary ray class group, split at all primes above $p$, **if and only if** their sum vanishes on the ordinary global units of $F$. The extension when it exists is unique. This concerns the class-field extension problem for the stated local maps; an elliptic-curve lift still has to produce the given Tate lines and all other required local conditions.

Indeed, the ray sequence starts with ordinary units mapping to the residue group and ends with the ordinary class group. A local map killing the units descends to the kernel of the map of ray classes to ordinary classes. The connecting obstruction on reducing modulo $p$ is a $G$-map out of $\operatorname{Cl}(F)[p]$ into $V$, so it is zero by (3). The remaining extension between $\mathbf F_p[G]$-modules splits by $p\nmid|G|$. Ambiguity would be a map from $\operatorname{Cl}(F)/p$, also zero by (3). The unique prime over $p$ has a $G$-invariant ray class and is therefore automatically killed. Thus no additional virtual-unit test survives in this component. The trace pairing on the anti-Cartan operators is $(b,c)\mapsto\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(bc^p)$; it identifies $V$ with its ordinary linear dual. No vanishing statement about $V(1)$, other class-group summands, or the full class number is used.


## Appendix A. The registered complete Fourier calculation

Here is the exact already-executed PARI/GP 2.15.2 calculation from the R2106 certificate. It traverses **all** newform orbits at every divisor of $972$ and checks the zero cases by the full weight-two Sturm bound and the actual conductors. In this theorem only its $d=-3$ rows are used. On these rows the testing primes are $5,11,17$, the three indicated sets of permitted traces are all $\{0\}$, and hence its gcd is exactly the gcd of the three coefficient norms required in the proof. The extra field rows and unit-endpoint test in the historical code are not additional hypotheses on the original $E_0$ here.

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


This is a reproduction of the registered execution, not a claim of a fresh PARI run. Its full source has blob4b5f51d354b1cbafd388860dea3a5a3fb3958ca1. The $d=-1$ zero at level $36$ in the output does not belong to the row used here; all nine $d=-3$ zero systems are precisely the nine rows in the theorem.

## Appendix B. Independent exact traces of the nine references

The root session executed this dependency-free integer JavaScript. The conductors in its display are taken from Appendix A's actual conductor calculation; the script checks every stated trace and the uniqueness of the separating pair.

~~~javascript
function level972PointCertificate(){function chi(a,q){a=(a%q+q)%q;if(a===0)return 0;let r=1,n=(q-1)/2;while(n){if(n&1)r=r*a%q;a=a*a%q;n>>=1;}return r===1?1:-1;}const models=[[1,-7,27,-1,5],[0,1,36,-4,2],[0,4,108,5,-7],[1,-1,243,-4,-7],[1,2,243,5,2],[0,-12,972,-1,2],[0,-3,972,5,5],[0,9,972,-1,-7],[0,36,972,-4,5]],qs=[5,7,11,13,17];const out=models.map(([c,d,N,t7,t13])=>{const ts=qs.map(q=>{let t=0;for(let x=0;x<q;x++)t-=chi(c*c+4*(x*x*x+d),q);return t;});if(ts[0]||ts[2]||ts[4]||ts[1]!==t7||ts[3]!==t13)throw Error("trace mismatch");return {equation:[c,d],conductorFromRegisteredCertificate:N,traces:ts};});if(new Set(out.map(x=>[x.traces[1],x.traces[3]].join(","))).size!==9)throw Error("not separated");return{primes:qs,rows:out};}
level972PointCertificate();
~~~

Output:
~~~json
{
  "primes": [
    5,
    7,
    11,
    13,
    17
  ],
  "rows": [
    {
      "equation": [
        1,
        -7
      ],
      "conductorFromRegisteredCertificate": 27,
      "traces": [
        0,
        -1,
        0,
        5,
        0
      ]
    },
    {
      "equation": [
        0,
        1
      ],
      "conductorFromRegisteredCertificate": 36,
      "traces": [
        0,
        -4,
        0,
        2,
        0
      ]
    },
    {
      "equation": [
        0,
        4
      ],
      "conductorFromRegisteredCertificate": 108,
      "traces": [
        0,
        5,
        0,
        -7,
        0
      ]
    },
    {
      "equation": [
        1,
        -1
      ],
      "conductorFromRegisteredCertificate": 243,
      "traces": [
        0,
        -4,
        0,
        -7,
        0
      ]
    },
    {
      "equation": [
        1,
        2
      ],
      "conductorFromRegisteredCertificate": 243,
      "traces": [
        0,
        5,
        0,
        2,
        0
      ]
    },
    {
      "equation": [
        0,
        -12
      ],
      "conductorFromRegisteredCertificate": 972,
      "traces": [
        0,
        -1,
        0,
        2,
        0
      ]
    },
    {
      "equation": [
        0,
        -3
      ],
      "conductorFromRegisteredCertificate": 972,
      "traces": [
        0,
        5,
        0,
        5,
        0
      ]
    },
    {
      "equation": [
        0,
        9
      ],
      "conductorFromRegisteredCertificate": 972,
      "traces": [
        0,
        -1,
        0,
        -7,
        0
      ]
    },
    {
      "equation": [
        0,
        36
      ],
      "conductorFromRegisteredCertificate": 972,
      "traces": [
        0,
        -4,
        0,
        5,
        0
      ]
    }
  ]
}
~~~

## Appendix C. Local and cohomological scope

For the dyadic local test, Silverman's Appendix A, Proposition 1.2 and its proof give the automorphisms of a supersingular characteristic-two curve. In the model $y^2+y=x^3$ their action on $x$ consists of the affine transformations of $\mathbf F_4$, after quotienting by the two central automorphisms. This is $\operatorname{AGL}_1(\mathbf F_4)\simeq A_4$. A subgroup common to $A_4$ and a dihedral group, with order divisible by three, is $C_3$. This justifies the original projective-inertia test, including at the small prime.

Brumer–Kramer, *The conductor of an abelian variety*, Compositio Mathematica 92 (1994), Theorem 6.2, gives $f_3\le5$ on specializing to dimension one over $\mathbf Q_3$: in their notation $d=1$ and $\lambda_3(1)=0$, so the right hand side is $2+3=5$. Both sources were read at the precise local assertions before formal registration.

In (3), the module is the untwisted anti-Cartan submodule $V$ of $\operatorname{ad}^0$. Its trace pairing identifies it with $V^\vee$; it does **not** identify it with $V(1)$. The local class at the unique prime over $p$ vanishes because of equivariance and $V^G=0$, which is stronger than merely being unramified there. This is why the class yields a tangent point of the same minimal flat functor. The passage from $\operatorname{Cl}(F)/p$ to $\operatorname{Cl}(F)[p]$ uses equality of composition multiplicities and Maschke semisimplicity, not a presumed canonical identification.

The ray-class conclusion concerns extension of the **given** local maps. Killing ordinary units is now necessary and sufficient, and the extension is unique, for this component. It does not assert that arbitrary maps arise from an elliptic curve; the genuine Tate lines and the other local conditions of the original input still have to agree.

Full source proof: [the original 972 and projective class-group note](../notes/2026-12-08-the-original-level-972-comparison-and-the-class-group-in-the-cm-projective-field.md), commit16b7db36c5f9372362918e5cc8a024f1113459f2, blob303febe5965b2b401e44a1eb3acb3f4a4ca2798a. Root read the entire proof, the complete existing Fourier certificate, the local primary inputs, and the class-field/tangent argument.
