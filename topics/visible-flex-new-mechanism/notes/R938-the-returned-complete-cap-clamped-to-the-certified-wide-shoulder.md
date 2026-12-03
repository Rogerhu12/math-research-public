# The returned complete cap clamped to the full certified wide shoulder

**Status: numerical evidence; the closed-family completion standards are not met.**

The repaired experiment [47062752065](https://github.com/Rogerhu12/math-research-public/actions/runs/47062752065), job 144102036696, completed both new fits and all three held layouts. The two original fits, all twelve original moment-position readings, and the original physical PDE were not repeated. The first attempt's pre-fit input-schema error is recorded separately.

## One position and its actual values

The exact same protected finite position uses the fine single-moment definition `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3` through material depth `.326517005228893`. Its sampled Gram maximum is `2.9341684171273473e-7`; the existing continuous proof bounds this same position's whole-annulus Gram error by `7.711594597450042e-7`. Its sampled curvature maximum is `3.2624412354143457`. These bounds are not assertions about the new cap or an exact limiting isometric solution.

The old exterior is frozen as one Cartesian trigonometric position. Three clamped physical boundary traces and free Cartesian functions define the new exterior. The same position generates all six derivatives. The first new fit starts at common-metric error `.6257165102204482` and curvature `7.393628234416396`. Its accepted half-step lowers these to `.44184022645232945` and `5.224016346514054`. The second accepted half-step gives `.2295338820332664` and `4.471180764095806` on its own layout. Each fit used twelve function evaluations. These are improvements of this new candidate, not a resolution convergence study.

| Held radial/angular/phase layout | Common fixed-metric operator error | Full phase error relative to the candidate's own initial metric | Maximum principal-curvature magnitude |
|---|---:|---:|---:|
| 58 / 480 / 48 | 0.2295338820332664 | 0.5333500145412218 | 4.471180764095806 |
| 100 / 768 / 96 | 0.2358380103263535 | 0.5494338109496506 | 4.471180764095806 |
| 150 / 960 / 192 | 0.2375664617016186 | 0.5485911125270603 | 4.471180764095806 |

The common metric uses a fixed set of 48 angular labels for its clock and circumference fields; changing held layouts does not redefine it. The finest common-metric peak is at `t=.47609402310296245`, `u=pi`, with signed normalized entries `[.23756646170161866, 1.437908507427817e-10, -.041051626532801255]`. The curvature peak is consistently at `t=.344517005228893`, `u=3pi/2`, only `.018` past the protected rim. The sampled diameter lower bound is `2.944688076450931`, so the sampled product `k D_sample/10=1.3166232683689683` already fails the necessary curvature/thickness gate. The finite pair quotients `.25559506076819277`, `.25408820970903323`, `.2559224543650617` are tests of selected pairs, not reach lower bounds. The preserved waist half-chord `.9351687987471361` is not a diameter upper bound.

## Actual seam and derivative limitations

The finest seam differences in `[X,X_t,X_u,X_tt,X_tu,X_uu]` are `[2.3525204118543076e-15,1.4433066119497423e-15,1.8572888277135635e-8,2.7751010315346386e-14,3.527332566426655e-8,2.6951907235692157e-5]`. The exact trace correction in the clamped-position theorem supplies the mathematical C2 seam, but its continuous angular tails have not yet been bounded. Finite seam samples alone do not supply that certificate.

Five-position finite differences check radial and angular derivative consistency. The coarse 480-angle check has a mixed-derivative discrepancy `.018484966692060588`; the two finer layouts reduce this to `1.0753970466491043e-7` and `2.8223742650528267e-8`. The independent radial second-derivative difference remains `4.221205411015381e-5` at its fixed radial step. These checks describe finite discretization effects and do not certify all derivatives between samples.

## Reproduction and persisted inputs

Script: `scripts/r938_clamp_the_certified_wide_shoulder_to_a_free_Cartesian_cap_with_a_common_clock.py`, SHA-256 `3a039403bf461d8eb02e062547868c5a4c7c38512ce53e138f212a1d2da58190`.
Configuration: `computations/run-clamped-full-wide-shoulder-and-free-Cartesian-caps-20261203.json`, SHA-256 `6b58716ba7695113fb5ae5cfcb997f8443a6f93633b210d624186328677c8b01`.
Trigger commit: `a6590aef64280085974f2d6c75219dd2b5160e5a`.
Summary: `40325` bytes, SHA-256 `27bd12afba5fab54872f962041ea9e8f9564fc93b8a83536658d90db903002e9`.
Artifact: `15698565278`, `11659164` bytes, ZIP SHA-256 `aba182ff436e1341d6faf8c95b4aec076567b297cec3a6fc4d371c5878f42e20`.
The frozen new parameter file is `frozen-new-whole.npz`, `5895` bytes, SHA-256 `8bf5d50bfcc8b64ee660d814d68e37fa4b8ee55795d27946c3ac228facffa8aa`. Future shape changes start here, not by repeating these fits.

The actual external subprocess time `24474170601 ns` contains the internal time `23560436602 ns`; they must not be added. Large arrays stay in the temporary Actions artifact and are reproducible from the committed sources and hashed parents.

## Next mathematical operation

Use the saved six derivatives to separate the radial and circumferential contributions to the real low-axis curvature peak and the remote high-axis metric peak. Add clamped local Cartesian Hermite variations, keeping the true prefix, and solve constrained minimax corrections of these actual quantities. The whole normal-tube four-polynomial test can be evaluated on the same physical six derivatives. An exact whole cap, continuum seam bounds, convergence at fixed metric, complete embedding/reach, and a genuine shape-changing family remain open.

## Actual returned small receipt

```json
{
  "outer_actual_subprocess_ns": 24474170601,
  "run": "47062752065",
  "commit": "a6590aef64280085974f2d6c75219dd2b5160e5a",
  "source_sha256": "3a039403bf461d8eb02e062547868c5a4c7c38512ce53e138f212a1d2da58190",
  "config_sha256": "6b58716ba7695113fb5ae5cfcb997f8443a6f93633b210d624186328677c8b01",
  "returncode": 0,
  "status": "completed the fixed-prefix Cartesian whole-map experiment",
  "error": null,
  "summary_bytes": 40325,
  "summary_sha256": "27bd12afba5fab54872f962041ea9e8f9564fc93b8a83536658d90db903002e9",
  "contained_ns": 23560436602,
  "old_PDE": 0,
  "old_fits": 0,
  "old_moment_rereads": 0,
  "protected": {
    "definition": {
      "name": "moment-time-1-physical_shape_moment.npz",
      "bytes": 921728,
      "sha256": "6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3"
    },
    "whole_prefix": {
      "name": "moment-common-labels-1-physical_shape_moment.npz",
      "bytes": 5963968,
      "sha256": "dbe476c1bf0f1afbab3584aec52cd23bdaa7a9e5b0de4c5515eeee81d8ad742a"
    },
    "complete_terminal": {
      "name": "moment-physical-1-physical_shape_moment-74.npz",
      "bytes": 885545,
      "sha256": "51782e55bfea9ce80c28aa4812b4aef551711f6494995655a407338bb02d6beb"
    },
    "old_whole": {
      "name": "whole-wide-position-2.npz",
      "bytes": 3463214,
      "sha256": "e4abd6643bb6abdb1947edfdd7ee315c61100f710ae0973202f7cde76a63a2ed"
    },
    "restored": {
      "name": "one-wide-waist-candidate.npz",
      "bytes": 3531,
      "sha256": "b69ebc1838ae1625e5b3363d910aa21c7faeb7f3d6bd1bad9f23f830fbf44c6c"
    },
    "end": 0.326517005228893,
    "old_flat_B": 0.30912791102249393,
    "material_input_identity": {
      "signed_shape": [
        2
      ],
      "original_shape": [
        31
      ],
      "signed_T_peak_binary64": [
        "0x1.531007a02fb8ep-2",
        "0x1.f21e6c9e71a4dp-1"
      ],
      "full_input_T_peak_binary64": [
        "0x1.531007a02fb8ep-2",
        "0x1.f21e6c9e71a4dp-1"
      ],
      "unshortened_old_state_controls_match": true
    },
    "frozen_exterior_angular_order": 3840
  },
  "prefix_metric": 2.9341684171273473e-7,
  "prefix_k": 3.2624412354143457,
  "stages": [
    {
      "layout": [
        25,
        480,
        48
      ],
      "initial": {
        "common_metric": 0.6257165102204482,
        "free_peak": [
          0.5829347501558692,
          3.0106929596902186
        ],
        "free_signed": [
          0.5108799046746837,
          -0.28092733303716205,
          -0.06152225021053137
        ],
        "k": 7.393628234416396,
        "free_curvature_peak": [
          0.518830313924125,
          3.5342917352885173
        ],
        "prefix_k": 3.2624412354143457,
        "D_sample": 2.9092621871437023,
        "diameter_plan": 3,
        "k_D_over_10": 2.1510003048185675,
        "normal_radius": 0.19006646424326207,
        "radius_over_D": 0.0653315005719262,
        "normal_pair": [
          444,
          468
        ],
        "duplicate": false,
        "minimum_area": 0.893108967919918,
        "clock_span": [
          0.9499144730692638,
          1.449030859451786
        ],
        "pole": [
          0,
          0,
          1.0029696073070598
        ],
        "pole_shape": [
          -0.8383560098646422,
          -0.7228269223355029
        ],
        "waist_half_chord": 0.9351687987471361
      },
      "accepted_index": 1,
      "nfev": 12,
      "cost": 29.463254110255658,
      "stored": {
        "name": "accepted-0.npz",
        "bytes": 3958,
        "sha256": "c93b50db42a8893e450ddddbebce08e965b07c4d35603251b52d6b1a3e59f925"
      },
      "raw_proposal": {
        "name": "proposal-0.npz",
        "bytes": 3691,
        "sha256": "0c906a36805a53431131abf97e8d2eacb13c85d53870d00edba6027894ec4b7a"
      },
      "parameter_change": 0.05176395976541735
    },
    {
      "layout": [
        39,
        768,
        96
      ],
      "initial": {
        "common_metric": 0.4418402264523293,
        "free_peak": [
          0.48651700522889296,
          3.272492347489368
        ],
        "free_signed": [
          0.3772094774003367,
          0.17062108275062227,
          -0.008588622137614577
        ],
        "k": 5.196014097084785,
        "free_curvature_peak": [
          0.526517005228893,
          3.5342917352885173
        ],
        "prefix_k": 3.2624412354143457,
        "D_sample": 2.9035735625587433,
        "diameter_plan": 3,
        "k_D_over_10": 1.508700916297792,
        "normal_radius": 0.23309577489504013,
        "radius_over_D": 0.08027892866252266,
        "normal_pair": [
          414,
          390
        ],
        "duplicate": false,
        "minimum_area": 0.8603906621564819,
        "clock_span": [
          0.9207599267739752,
          1.4090535726972258
        ],
        "pole": [
          0,
          0,
          1.0037864140305266
        ],
        "pole_shape": [
          -0.8381100775297887,
          -0.7233382668658948
        ],
        "waist_half_chord": 0.9351687987471361
      },
      "accepted_index": 1,
      "nfev": 12,
      "cost": 13.371145742869816,
      "stored": {
        "name": "accepted-1.npz",
        "bytes": 3944,
        "sha256": "077b48361e8d347d02e6c194c5de99f8f78c0409b893d399bee51c44e16878be"
      },
      "raw_proposal": {
        "name": "proposal-1.npz",
        "bytes": 3683,
        "sha256": "3c132b8512f2d21ec1f4531216671b1eeb27e57f4d0279d27fffd6254eedd71d"
      },
      "parameter_change": 0.16294245611283917
    }
  ],
  "accepted": [
    {
      "common_metric": 0.44184022645232945,
      "free_peak": [
        0.48651700522889296,
        3.2724923474893677
      ],
      "free_signed": [
        0.3772094774003367,
        0.1706210827506222,
        -0.008588622137614355
      ],
      "k": 5.224016346514054,
      "free_curvature_peak": [
        0.518830313924125,
        3.5342917352885173
      ],
      "prefix_k": 3.2624412354143457,
      "D_sample": 2.9035735625587433,
      "diameter_plan": 3,
      "k_D_over_10": 1.5168315754112922,
      "normal_radius": 0.2387910151547358,
      "radius_over_D": 0.08224038758098616,
      "normal_pair": [
        462,
        438
      ],
      "duplicate": false,
      "minimum_area": 0.8694618580899787,
      "clock_span": [
        0.929008643044813,
        1.4195832855844277
      ],
      "pole": [
        0,
        0,
        1.0037864140305266
      ],
      "pole_shape": [
        -0.8381100775297887,
        -0.7233382668658948
      ],
      "waist_half_chord": 0.9351687987471361
    },
    {
      "common_metric": 0.2295338820332664,
      "free_peak": [
        0.48651700522889296,
        3.141592653589793
      ],
      "free_signed": [
        0.2295338820332664,
        1.304276664135371e-10,
        -0.047687608398109926
      ],
      "k": 4.471180764095806,
      "free_curvature_peak": [
        0.344517005228893,
        4.71238898038469
      ],
      "prefix_k": 3.2624412354143457,
      "D_sample": 2.944699963089406,
      "diameter_plan": 3,
      "k_D_over_10": 1.316628583099898,
      "normal_radius": 0.2663089243994746,
      "radius_over_D": 0.0904366922734223,
      "normal_pair": [
        414,
        390
      ],
      "duplicate": false,
      "minimum_area": 0.8954828984954201,
      "clock_span": [
        0.962879979371149,
        1.6798019788835477
      ],
      "pole": [
        0,
        0,
        1.0074983825548014
      ],
      "pole_shape": [
        -0.836743046541562,
        -0.7261644539882383
      ],
      "waist_half_chord": 0.9351687987471361
    }
  ],
  "frozen": {
    "name": "frozen-new-whole.npz",
    "bytes": 5895,
    "sha256": "8bf5d50bfcc8b64ee660d814d68e37fa4b8ee55795d27946c3ac228facffa8aa"
  },
  "held": [
    {
      "layout": [
        58,
        480,
        48
      ],
      "whole": {
        "common_metric": 0.2295338820332664,
        "free_peak": [
          0.48651700522889296,
          3.1415926535897927
        ],
        "free_signed": [
          0.2295338820332664,
          1.3042786089955366e-10,
          -0.047687608398109926
        ],
        "k": 4.471180764095806,
        "free_curvature_peak": [
          0.344517005228893,
          4.71238898038469
        ],
        "prefix_k": 3.2624412354143457,
        "D_sample": 2.944688076450931,
        "diameter_plan": 3,
        "k_D_over_10": 1.3166232683689683,
        "normal_radius": 0.25559506076819277,
        "radius_over_D": 0.08679868771576217,
        "normal_pair": [
          828,
          876
        ],
        "duplicate": false,
        "minimum_area": 0.8980082435202843,
        "clock_span": [
          0.9628799793711491,
          1.6798019788835477
        ],
        "pole": [
          0,
          0,
          1.0074983825548014
        ],
        "pole_shape": [
          -0.836743046541562,
          -0.7261644539882383
        ],
        "waist_half_chord": 0.9351687987471361
      },
      "map": {
        "name": "held-exterior-0.npz",
        "bytes": 347436,
        "sha256": "b963bd89f721861f07e881582cce7959f1707284ac56722b65c41010aa202c14"
      },
      "seam": [
        2.2671395712616936e-15,
        1.4433066119497423e-15,
        1.8572888277135635e-8,
        2.7751010315346386e-14,
        3.3662401312006e-8,
        0.000026951907235692157
      ],
      "true_phase": 0.5333500145412218,
      "independent": {
        "radial_step": 0.00003,
        "angular_step": 0.01308996938995747,
        "stations": [
          0.348517005228893,
          0.526517005228893,
          0.556517005228893,
          1.7491279110224942,
          1.9141279110224942
        ],
        "dXt": 5.526382264628018e-11,
        "dXtt": 0.00004221205411015381,
        "dXu": 0.00003939238643444302,
        "dXtu": 0.018484966692060588,
        "dXuu": 0.001743015231082411,
        "centered_angular_derivative_errors": [
          0.002698015279954484,
          0.16481649910891769
        ],
        "radial_check": "five Cartesian position layouts; both angular derivatives and mixed derivative checked"
      }
    },
    {
      "layout": [
        100,
        768,
        96
      ],
      "whole": {
        "common_metric": 0.2358380103263535,
        "free_peak": [
          0.47075198675031704,
          3.141592653589793
        ],
        "free_signed": [
          0.23583801032635354,
          1.4730393767394126e-10,
          -0.03733725734467941
        ],
        "k": 4.471180764095806,
        "free_curvature_peak": [
          0.344517005228893,
          4.71238898038469
        ],
        "prefix_k": 3.2624412354143457,
        "D_sample": 2.944688076450931,
        "diameter_plan": 3,
        "k_D_over_10": 1.3166232683689683,
        "normal_radius": 0.25408820970903323,
        "radius_over_D": 0.08628696931977652,
        "normal_pair": [
          895,
          943
        ],
        "duplicate": false,
        "minimum_area": 0.8954828984954201,
        "clock_span": [
          0.962879979371149,
          1.6798019788835477
        ],
        "pole": [
          0,
          0,
          1.0074983825548014
        ],
        "pole_shape": [
          -0.836743046541562,
          -0.7261644539882383
        ],
        "waist_half_chord": 0.9351687987471361
      },
      "map": {
        "name": "held-exterior-1.npz",
        "bytes": 1063197,
        "sha256": "c073dd067dc552b6a8615789478dbe94fc30ffa3f77efa6cc047a5181830e16a"
      },
      "seam": [
        2.3525204118543076e-15,
        1.4433066119497423e-15,
        1.8572888277135635e-8,
        1.099818459659339e-14,
        3.366239959666162e-8,
        0.000026951907235692157
      ],
      "true_phase": 0.5494338109496506,
      "independent": {
        "radial_step": 0.00003,
        "angular_step": 0.008181230868723419,
        "stations": [
          0.348517005228893,
          0.526517005228893,
          0.556517005228893,
          1.7491279110224942,
          1.9141279110224942
        ],
        "dXt": 6.09320747315756e-11,
        "dXtt": 0.00004221205411015381,
        "dXu": 4.6134233162363576e-8,
        "dXtu": 1.0753970466491043e-7,
        "dXuu": 0.000004905690024352538,
        "centered_angular_derivative_errors": [
          0.0005457644979750799,
          0.031874542518615274
        ],
        "radial_check": "five Cartesian position layouts; both angular derivatives and mixed derivative checked"
      }
    },
    {
      "layout": [
        150,
        960,
        192
      ],
      "whole": {
        "common_metric": 0.2375664617016186,
        "free_peak": [
          0.47609402310296245,
          3.1415926535897927
        ],
        "free_signed": [
          0.23756646170161866,
          1.437908507427817e-10,
          -0.041051626532801255
        ],
        "k": 4.471180764095806,
        "free_curvature_peak": [
          0.344517005228893,
          4.71238898038469
        ],
        "prefix_k": 3.2624412354143457,
        "D_sample": 2.944688076450931,
        "diameter_plan": 3,
        "k_D_over_10": 1.3166232683689683,
        "normal_radius": 0.2559224543650617,
        "radius_over_D": 0.08690986879449412,
        "normal_pair": [
          828,
          780
        ],
        "duplicate": false,
        "minimum_area": 0.8937028653761819,
        "clock_span": [
          0.9628720638473873,
          1.6798019788835477
        ],
        "pole": [
          0,
          0,
          1.0074983825548014
        ],
        "pole_shape": [
          -0.836743046541562,
          -0.7261644539882383
        ],
        "waist_half_chord": 0.9351687987471361
      },
      "map": {
        "name": "held-exterior-2.npz",
        "bytes": 3033792,
        "sha256": "ca07713141ac17ded6caab77c85b4836eea82cb163b298f3982f0a833c5160cf"
      },
      "seam": [
        2.3525204118543076e-15,
        1.4433066119497423e-15,
        1.8572888277135635e-8,
        2.7751010315346386e-14,
        3.527332566426655e-8,
        0.000026951907235692157
      ],
      "true_phase": 0.5485911125270603,
      "independent": {
        "radial_step": 0.00003,
        "angular_step": 0.006544984694978735,
        "stations": [
          0.348517005228893,
          0.526517005228893,
          0.556517005228893,
          1.7491279110224942,
          1.9141279110224942
        ],
        "dXt": 5.535696595270646e-11,
        "dXtt": 0.00004221205411015381,
        "dXu": 1.27876445728054e-8,
        "dXtu": 2.8223742650528267e-8,
        "dXuu": 0.0000017351007115475382,
        "centered_angular_derivative_errors": [
          0.00022257685403589007,
          0.013835482724835795
        ],
        "radial_check": "five Cartesian position layouts; both angular derivatives and mixed derivative checked"
      }
    }
  ]
}
```
