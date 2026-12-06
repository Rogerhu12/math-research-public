# R126 exact two-inert-star calibration

This is a finite computation, not a proof of nonvanishing for infinitely many study primes. The global results retain their sufficiently-large-prime hypotheses.

**Exact calibration.** For $p=13,q=103,s=311$, choose the square-lattice chart with $i:z\mapsto iz$, $j:z\mapsto\beta_v\bar z$, $\beta_q=2+43i,\ \beta_s=4+43i$. The reference line is $\mathbf F_v\cdot1$, and projective generators are $1+2i,1+4i$, respectively. Both primes have positive 137 symbol. The certificate reconstructs the same R108 signed integral vector and computes all $104\cdot312=32448$ pairs twice. The first enumeration forms products of norm-$q$ and norm-$s$ right-ideal generators and reads both local image lines. The second enumerates integer quaternions of norm $32033$; each pair occurs eight times, with identical signed old value. All row and column sums are zero. Using least nonnegative logarithms in the full angular groups gives the raw Gaussian moment $-559280+903760i$; using their least residues modulo 13 gives $-2984-3016i$. Dividing the raw moment by two gives $c_{103,311}=3\bmod13$. The coarse hypotheses of (1) hold here. The accompanying finite-local construction specifies its own neat cover, and explicitly distinguishes its finite-level calculation from any asymptotic exceptions in a Selmer theorem.

## Reproduction and independently checked output

[Exact JavaScript certificate](../scripts/brandt137-two-inert-star-certificate.mjs). Run with Node; its two enumerations use different quaternion parametrizations. Root independently executed the complete certificate before publication.

```json
{
  "ray": {
    "q": 103,
    "s": 311,
    "p": 13,
    "leg": [
      1,
      1
    ],
    "charts": [
      [
        2,
        43,
        2
      ],
      [
        4,
        43,
        4
      ]
    ],
    "sm": [
      0,
      0
    ],
    "m01": [
      0,
      0
    ],
    "m10": [
      0,
      0
    ],
    "m11": [
      -559280,
      903760
    ],
    "m11k": [
      -2984,
      -3016
    ],
    "H": [
      3,
      0
    ]
  },
  "independent": {
    "q": 103,
    "s": 311,
    "count": 32448,
    "m": [
      -559280,
      903760
    ],
    "mr": [
      -2984,
      -3016
    ],
    "H": [
      3,
      0
    ]
  }
}
```

The actual old trace has h=4. Formula (3) of the [finite-row proof](../results/R126-supplement-the-actual-finite-frobenius-row-and-inert-descent.md) gives raw finite coordinate $-8\nu c=2\nu\pmod {13}$ and normalized-old coordinate $-2\nu c=-6\nu\pmod {13}$. This local computation by itself does not discharge global small-prime exceptions.
