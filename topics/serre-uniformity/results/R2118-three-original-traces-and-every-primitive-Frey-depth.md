# Three Frobenius traces and all exceptional levels of a primitive Frey curve

**状态：已证明。** R2118补充，Astra-serre-272e3495-20261206，2026-12-08 UTC。此定理仅覆盖所列原primitive Frey族，不声称绝对Serre一致性已完成。

Let $a,b$ be coprime rational integers, $D=a^2+b^3\ne0$, and $(D,6)=1$. Consider the non-CM elliptic curve
$$
       E:\ y^2=x^3+3bx-2a,\qquad j(E)=1728b^3/D .
$$
For an exceptional prime $p>37$ let $h_p$ be the greatest depth at which the original image normalizes a lift of its nonsplit Cartan. When $|D|>1$ put $m_p=\min_{q\mid D}v_p(v_q|D|)$. We use signed quadratic twists, and $a_q$ denotes arithmetic Frobenius trace at good reduction.

**Theorem.** An exceptional prime forces $E$ to have good reduction at $5,7,13$. The three traces of the given equation determine one row and one quadratic twist in the following table. The entries in the last column correspond to the successive twist parameters.
   
| Reference curve $A$ | $d$ | $(a_5,a_7,a_{13})(A^{(d)})$ |
|---|---|---|
| $27{\rm a}1:\ y^2+y=x^3-7$ | $1,-1,2,-2$ | $(0,-1,5),(0,1,5),(0,-1,-5),(0,1,-5)$ |
| $288{\rm a}1:\ y^2=x^3+3x$ | $1,2,3,6$ | $(-4,0,-6),(4,0,6),(4,0,-6),(-4,0,6)$ |

For this one curve $A^{(d)}$, simultaneously for **every** exceptional $p>37$,
$$
 h_p=m_p,\qquad E[p^{m_p}]\simeq A^{(d)}[p^{m_p}]
                   \quad\text{over }G_{\mathbf Q}.                    \tag{1}
$$
Every such $p$ is inert in the same field $K$, respectively $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$. There are no exceptional primes for $|D|=1$. When the traces miss the table, or when any test prime divides $D$, every $p>37$ is surjective. The depth and the fixed representative in (1) require no auxiliary integer of exceptional primes.

## The actual local component

Here $c_4=-144b$, $c_6=1728a$, and $\Delta=-1728D$. Every prime $q\mid D$ is at least five, is prime to $b$, and is a multiplicative prime of the displayed model. It has pole order $v_q|D|$. R2 gives $q\ne p$, $q\equiv\pm1\bmod p$, and $p^{h_p}\mid v_q|D|$. In particular $D=c^p$ for a signed integer $c$ and $E$ is good at $p$. At $2,3$ the $j$-invariant is integral and the reduction is potentially good. These facts apply also if $|D|=1$, with the last divisibility assertion empty. At $5,7,13$ a pole is impossible for $p>37$.

Apply Freitas–Naskręcki–Stoll, Lemma 2.3 **and its proof**, to this primitive triple. Fix a permitted quadratic twist $E'=E^{(u)}$, $u\in\{1,-1,2,-2,3,-3,6,-6\}$, having conductor $N_0\operatorname{rad}(|D|)$, where $N_0=2^r3^s$, $r=0,1,5$, $s=1,2,3$. Once chosen this is an actual twist and an actual conductor. For every exceptional prime the finite inertia representation at $2,3$ is faithful under reduction: its order is prime to $p$ and the ranks of the fixed modules of every ramification subgroup are preserved. At the poles the residual inertia is trivial. Thus $N_0$ is also the prime-to-$p$ conductor of $E'[p]$. The chosen twist is still good at $p$. [Freitas–Naskręcki–Stoll, *The generalized Fermat equation with exponents 2, 3, n*, (2.1)–(2.2), Lemma 2.3 and its proof, pp. 5–6](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=5).

Use the good-at-$p$ minimal, fixed-cyclotomic-determinant $R=\mathbf T$ of the [integral level-lowering note, §§2,8,10](R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md). For $1\le n\le m_p$, or for all $n$ if $|D|=1$, the actual module $E'[p^n]$ is a point of this same minimal unframed functor. Indeed at a pole the Tate inertia extension class is a multiple of its pole order, and vanishes modulo $p^n$; good reduction supplies the flat condition at $p$. The other local conditions are those of the actual characteristic-zero representation of $E'$. The residual image need only be contained in the normalizer. Its projective rotations give absolute irreducibility even on $G_{\mathbf Q(\zeta_p)}$ as in the cited note.

We determine **all** factors of the reduced characteristic-zero localized Hecke algebra. The newspace calculation in the proof of FNS Lemma 2.3 ranges over the nine exact levels above. The newspace vanishes at $3,6,9,18$. At $27,54,96,288$ the numbers of rational newforms are respectively $1,2,2,5$, exhausting the four newspaces. At $864$ there are twelve rational orbits and two quadratic orbits with coefficient field $\mathbf Q(\sqrt{13})$. FNS compute inertia at $3$ for the latter orbits using the local Weil representation: the image is $S_3$, including after reduction at any $p>37$. It cannot be the inertia of $E'[p]$ because an elliptic curve over $\mathbf Q_3$ with finite inertia of order six has cyclic inertia. This excludes every embedding of both orbits. At the rational orbits, FNS identify **each** elliptic curve of the relevant conductor up to a prime-to-$p$ isogeny and a quadratic twist supported at $2,3$ with one of their seven displayed curves. Thus the argument restricts the complete localized spectrum; existence of a single residual lift would not establish this assertion. The characteristic-zero orbit degrees can also be checked directly with PARI/GP by running the following at the nine integers. [Newspace of weight two, level 864 and trivial character](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/864/2/a/)

~~~gp
levels = [3,6,9,18,27,54,96,288,864];
for(i=1,#levels, N=levels[i]; S=mfinit([N,2],0); print([N,vecsort(apply(poldegree,mffields(S))) ]))
~~~

## Identifying the single embedded system

The quadratic quotient of the original residual normalizer is imaginary and unramified outside $2,3$. At the multiplicative primes this follows from divisibility of the pole orders, and at $p$ from good supersingular reduction and the Cartan inertia description. Thus its square class is among $-1,-2,-3,-6$. An inert good prime has zero residual trace. The following certificate uses only the five fixed non-CM curves. In each entry the rational prime is inert in the column's field and the trace has absolute value strictly between zero and $p$.

| FNS representative | $-1$ | $-2$ | $-3$ | $-6$ |
|---|---|---|---|---|
| 54a1 | $(7,-1)$ | $(5,3)$ | $(5,3)$ | $(13,-4)$ |
| 96a1 | $(7,-4)$ | $(5,2)$ | $(5,2)$ | $(13,-2)$ |
| 864a1 | $(7,-3)$ | $(5,-1)$ | $(5,-1)$ | $(17,4)$ |
| 864b1 | $(7,-3)$ | $(5,2)$ | $(5,2)$ | $(13,-3)$ |
| 864c1 | $(7,1)$ | $(5,-2)$ | $(5,-2)$ | $(13,1)$ |

A quadratic twist supported at $2,3$ can only change the sign in this table. The traces are obtained by summing the quadratic character of $(a_1x+a_3)^2+4(x^3+a_2x^2+a_4x+a_6)$ with a minus sign, using the equations on the same page of FNS. For each characteristic-zero candidate for $E'$ undo the common twist $u$ to compare with $E$. All possible parameters are still in the same eight square classes. The two remaining CM representatives have the unmodified traces $(0,-1,5)$ and $(-4,0,-6)$. Twisting gives the table at the start: in the first row parameters differing by the character of $\mathbf Q(\sqrt{-3})$ are the same normalized Hecke system, and in the second the same holds for $\mathbf Q(i)$. This follows from the induced CM representation, or from its vanishing at inert primes and quadratic self-twist. At the three test primes the residual agreement is an exact trace equality, since $4\sqrt{13}<37$. The eight vectors are different. Their two CM fields are inert at the actual $p$: a split CM prime gives the split normalizer, and a projective subgroup with the original nonsplit rotations of order greater than two cannot lie in both normalizers with these axes. For the inert CM prime, the projective rotation subgroup is characteristic, so its quotient has the CM field.

Fix the residual representation and the coefficient DVR $\mathcal O$ in the minimal theorem for $E'$. Strong multiplicity one identifies all representatives of the one admissible rational normalized Hecke system. The minimal unframed algebra is the faithful reduced Hecke algebra on the exact-level new eigensystems, generated by the traces away from $pN_0$. After splitting the coefficients its characteristic-zero embedding has just this **one rational coordinate**. The choice of basis of a lattice or a local presentation adds no coordinate. The $\mathcal O$-flatness injects the ring into its generic fibre; each eigenvalue lies in $\mathcal O$ and the constants $\mathcal O$ belong to the ring. Hence
$$
                \mathcal O\ \subseteq\ R=\mathbf T\ \subseteq\ \mathcal O.
$$
This excludes both any torsion nilpotent contribution and any ramified order over the coefficient DVR. Evaluation on $E'[p^n]$ has the same traces as this CM point at every group element. Residual absolute irreducibility gives an isomorphism over $\mathbf Z/p^n$ (equivalently apply the integral trace-pairing argument before extension of coefficients). Untwisting gives (1) up to $m_p$. The CM curve normalizes its unramified quadratic Cartan at all levels, so $h_p\ge m_p$ and R2 gives the opposite inequality. If $m_p=\infty$ this contradicts the open image theorem for the non-CM $E$. This also proves the asserted integral endpoint.

## All poles, and the three finite residue spaces

Put $M=\prod_{p>37\ {\rm exceptional}} p^{m_p}$ in the nonintegral case, with empty product one. The isomorphisms assemble by the Chinese remainder theorem. At any pole $q$ let $\epsilon_q$ be the original multiplicative splitting sign. If $q$ splits in the identified $K$, the Cartan preserves the primitive Tate line and acts there by a rational scalar; an element of the unramified quadratic algebra preserving such a line must be scalar. Frobenius is therefore $\epsilon_q$ on the whole module at each exceptional prime, since $q=1\bmod p^{h_p}$ at this split pole. If $q$ is inert, the CM trace is zero and the original Tate relation gives $q=-1\bmod p^{h_p}$. In particular
$$
 \begin{cases}
 M^2\mid q+1-\epsilon_q a_q(A^{(d)}) & (q\text{ split in }K),\\
 M\mid q+1 & (q\text{ inert in }K).
 \end{cases}
$$
No auxiliary prime was chosen from the unknown set of exceptional primes.

For the finite residue calculation take all pairs modulo $q$ other than $(0,0)$, for $q=5,7,13$. Singular reductions already preclude every exceptional prime here. Among good pairs the counts for the first CM row, using absolute value for the two nonzero entries, are $4,8,16$; those for the second row are $2,6,18$. They follow by summing $-\sum_x(\frac{x^3+3bx-2a}{q})$ for all pairs with $a^2+b^3\ne0\bmod q$. Exactly $4\cdot 8\cdot16+2\cdot6\cdot18=728$ out of $(5^2-1)(7^2-1)(13^2-1)=193536$ CRT pairs pass. Conditional on good reduction at all three primes the denominator is $20\cdot42\cdot156=131040$, so precisely $179/180$ of those classes force surjectivity at every $p>37$. These are proportions of specified finite residue spaces. For instance the class $(a,b)=(8,15)\bmod455$ has good reduction and traces $(0,1,-4)$; its first two entries pass the Eisenstein row, and the third rules it out. Primitivity and $(D,6)=1$ remain requirements on the original integral pair.

The surviving congruence classes retain the full comparison (1). This criterion neither assumes a classification of all primitive solutions of signature $(2,3,p)$ nor settles all remaining points on their nonsplit twists. R1766's marked result for seven other class-number-one fields has a different list of CM fields. The third trace and the local rank-one Hecke algebra here select an actual linear comparison at every depth on these two fields.


## Exact finite certificate

For avoidance of a curve-label ambiguity, the coefficient vectors in the code below are in the order $[a_1,a_2,a_3,a_4,a_6]$ for
$y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$.
They are the explicit representatives displayed after Lemma 2.3 in the cited FNS paper. The calculation tests only these fixed auxiliary curves and the three fixed residue spaces. It is not a scan of the original exceptional primes.

The following dependency-free JavaScript was executed by the root session. It uses integer arithmetic only; every intermediate integer here is exactly represented. The point count counts the roots of the quadratic equation in $y$, so it includes the non-short Weierstrass representatives. A failed identity throws.

~~~javascript
function finiteFNSCertificate(){
 const mod=(a,p)=>(a%p+p)%p;function chi(a,p){a=mod(a,p);if(a===0)return 0;let z=1,b=a,n=(p-1)/2;while(n){if(n&1)z=z*b%p;b=b*b%p;n=Math.floor(n/2);}return z===1?1:-1;}
 function trace(A,q){const[a1,a2,a3,a4,a6]=A;let t=0;for(let x=0;x<q;x++)t-=chi((a1*x+a3)**2+4*(x**3+a2*x*x+a4*x+a6),q);return t;}
 const models={"54a1":[1,-1,0,12,8],"96a1":[0,1,0,-2,0],"864a1":[0,0,0,-3,6],"864b1":[0,0,0,-24,48],"864c1":[0,0,0,24,-16]};
 const witnesses={"54a1":[[7,-1],[5,3],[5,3],[13,-4]],"96a1":[[7,-4],[5,2],[5,2],[13,-2]],"864a1":[[7,-3],[5,-1],[5,-1],[17,4]],"864b1":[[7,-3],[5,2],[5,2],[13,-3]],"864c1":[[7,1],[5,-2],[5,-2],[13,1]]},fields=[-1,-2,-3,-6];
 for(const[n,ws]of Object.entries(witnesses))ws.forEach(([q,t],j)=>{if(chi(fields[j],q)!==-1||trace(models[n],q)!==t||t===0||Math.abs(t)>=37)throw Error("witness "+n);});
 const refs=[{name:"27a1",A:[0,0,1,0,-7],ds:[1,-1,2,-2],expected:[[0,-1,5],[0,1,5],[0,-1,-5],[0,1,-5]]},{name:"288a1",A:[0,0,0,3,0],ds:[1,2,3,6],expected:[[-4,0,-6],[4,0,6],[4,0,-6],[-4,0,6]]}];
 const vectors=refs.map(r=>{const v=r.ds.map(d=>[5,7,13].map(q=>chi(d,q)*trace(r.A,q)));if(JSON.stringify(v)!==JSON.stringify(r.expected))throw Error("CM vectors");return {name:r.name,twists:r.ds,vectors:v};});
 const good=[],cmM=[],cmI=[],primes=[5,7,13];for(let i=0;i<primes.length;i++){const q=primes[i];let g=0,m=0,z=0;for(let a=0;a<q;a++)for(let b=0;b<q;b++){if(mod(a*a+b*b*b,q)===0)continue;g++;const t=trace([0,0,0,3*b,-2*a],q);if(Math.abs(t)===[0,1,5][i])m++;if(Math.abs(t)===[4,0,6][i])z++;}good.push(g);cmM.push(m);cmI.push(z);}
 const prod=v=>v.reduce((a,b)=>a*b,1),passed=prod(cmM)+prod(cmI),total=prod(primes.map(q=>q*q-1)),goodTotal=prod(good);
 if(JSON.stringify(good)!=="[20,42,156]"||JSON.stringify(cmM)!=="[4,8,16]"||JSON.stringify(cmI)!=="[2,6,18]"||passed!==728||total!==193536||goodTotal!==180*passed)throw Error("counts");
 const example=[5,7,13].map(q=>trace([0,0,0,45,-16],q));if(JSON.stringify(example)!=="[0,1,-4]")throw Error("example");
 return {allTwentyWitnessesVerified:true,models,vectors,good,cmM,cmI,passed,total,goodTotal,example};
}
finiteFNSCertificate();
~~~

It returns:
~~~json
{
  "allTwentyWitnessesVerified": true,
  "models": {
    "54a1": [
      1,
      -1,
      0,
      12,
      8
    ],
    "96a1": [
      0,
      1,
      0,
      -2,
      0
    ],
    "864a1": [
      0,
      0,
      0,
      -3,
      6
    ],
    "864b1": [
      0,
      0,
      0,
      -24,
      48
    ],
    "864c1": [
      0,
      0,
      0,
      24,
      -16
    ]
  },
  "vectors": [
    {
      "name": "27a1",
      "twists": [
        1,
        -1,
        2,
        -2
      ],
      "vectors": [
        [
          0,
          -1,
          5
        ],
        [
          0,
          1,
          5
        ],
        [
          0,
          -1,
          -5
        ],
        [
          0,
          1,
          -5
        ]
      ]
    },
    {
      "name": "288a1",
      "twists": [
        1,
        2,
        3,
        6
      ],
      "vectors": [
        [
          -4,
          0,
          -6
        ],
        [
          4,
          0,
          6
        ],
        [
          4,
          0,
          -6
        ],
        [
          -4,
          0,
          6
        ]
      ]
    }
  ],
  "good": [
    20,
    42,
    156
  ],
  "cmM": [
    4,
    8,
    16
  ],
  "cmI": [
    2,
    6,
    18
  ],
  "passed": 728,
  "total": 193536,
  "goodTotal": 131040,
  "example": [
    0,
    1,
    -4
  ]
}
~~~

The PARI/GP newspace snippet in the proof is supplied for reproduction. The complete newform classification and the exclusion of both nonrational local types are taken from the published proof of FNS Lemma 2.3; no new PARI execution is asserted here. The unconditional Lemma 2.3 is the input, not a later theorem about exponent 11 with additional hypotheses.

## Dependencies and exact scope

The integral minimal deformation theorem, actual local conditions, absolute irreducibility on the cyclotomic subgroup, and the integral trace comparison are those proved in
[R2118, §§2,8–10](R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md).
Here the full spectrum has been restricted to a single rational embedded system before concluding $R=\mathcal O$. Existence of one CM lift alone would not permit this conclusion.

The split-pole divisibility is for the same fixed reference curve selected by the three actual traces, with the original multiplicative splitting sign. At a pole the original primitive Tate line is part of the isomorphism of full modules; it is not replaced by equality of semisimplified residual traces.

Reference: Nuno Freitas, Bartosz Naskręcki and Michael Stoll, *The generalized Fermat equation with exponents 2, 3, n*, Compositio Mathematica 156 (2020), Lemma 2.3 and its proof. The explicit models and all exact levels used here occur there. [Author version](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf).

Full source: [the primitive Frey note](../notes/2026-12-08-three-frobenius-traces-and-all-levels-of-the-primitive-square-plus-cube-frey-curve.md), commit f81d0ef1a450e248f8f08d0ab4e156dda5545cb0, blob9257fd3498a0258085cf6303bb7ac5871837da10; read in full by the root session before formal registration.
