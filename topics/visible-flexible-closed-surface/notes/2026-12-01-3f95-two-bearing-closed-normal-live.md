# Closed bearing-rim normal solves and literal pull receipts

The complete six-chart field is observed at all listed grid points. Reconstruct the literal two collar traces with the trace exporter, then run the two-bearing-rims normal solver. Arrays stay temporary.

```json
{
  "run": "46753877294",
  "source_head": "a99a4d4d6446720c337ba96449f8fe5907d453fc",
  "status": "running the nested complete physical normal equations",
  "pulls": [
    {
      "utc": "2026-12-01 21:53:52 UTC",
      "runner": "46753877294",
      "private": "e5f34717c0072a8ab9e8283b0c7e780609119315",
      "public": "ed41f7b562629ff6819edf79ee365cf726645ef4",
      "README_blobs": [
        "7995ed481ede27c17bd5bc67b80604612403a328",
        "0fcd0958b4c11d310601a8add083087d6c038b90",
        "ed9da425aff9f33396e31bb43abfdf086c20f3f7"
      ]
    },
    {
      "utc": "2026-12-01 21:54:03 UTC",
      "runner": "46753877294",
      "private": "035ef7f2c0734933be3102443390bfe6c158238e",
      "public": "9dec8af13805ed7318cadc2ddd44f326b3ed5720",
      "README_blobs": [
        "7995ed481ede27c17bd5bc67b80604612403a328",
        "0fcd0958b4c11d310601a8add083087d6c038b90",
        "ed9da425aff9f33396e31bb43abfdf086c20f3f7"
      ]
    },
    {
      "utc": "2026-12-01 21:55:02 UTC",
      "runner": "46753877294",
      "private": "97e762c78ebac03f06fd06fff7f4049a22546ff7",
      "public": "35389db73dd278f204b57b553476cb80251db8cd",
      "README_blobs": [
        "7995ed481ede27c17bd5bc67b80604612403a328",
        "0fcd0958b4c11d310601a8add083087d6c038b90",
        "ed9da425aff9f33396e31bb43abfdf086c20f3f7"
      ]
    }
  ],
  "completed_layers": {
    "actual-collar-inputs": {
      "result": {
        "shape": [
          66,
          17,
          3,
          3,
          207
        ],
        "ids": [
          "ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6",
          "cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f"
        ],
        "metric": "b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db",
        "registered": true,
        "model": {
          "beta": -0.38830296935414105,
          "bar": 7.385802011469546,
          "shooting": -6.25888230132432e-15
        },
        "seam": {
          "component_acceleration": 6.376679067486508e-14,
          "dv": 2.119019505503209e-15,
          "du": 2.0146985452322812e-16
        }
      }
    },
    "initial-physical-diameter": {
      "result": {
        "collars": [
          "ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6",
          "cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f"
        ],
        "scope": "unfitted closed two-rim power-transfer parent at the initial time",
        "D": {
          "numerator": "19233743671600365135999820280901298",
          "denominator": "5192296858534827628530496329220096",
          "upper_decimal_1e12": "3704284287981"
        },
        "return_norm": {
          "numerator": "9616871835800182567999910140450649",
          "denominator": "5192296858534827628530496329220096",
          "upper_decimal_1e12": "1852142143991"
        },
        "wing_norm": {
          "numerator": "9207025498744259592088441104311232",
          "denominator": "5192296858534827628530496329220096",
          "upper_decimal_1e12": "1773208610677"
        },
        "endpoint_differences": [
          {
            "numerator": "28442487431896827728692509230909",
            "denominator": "5192296858534827628530496329220096",
            "upper_decimal_1e12": "5477823824"
          },
          {
            "numerator": "65683625269421379974001139725489",
            "denominator": "5192296858534827628530496329220096",
            "upper_decimal_1e12": "12650206077"
          },
          {
            "numerator": "650745500375159644470775802016062",
            "denominator": "5192296858534827628530496329220096",
            "upper_decimal_1e12": "125329024535"
          }
        ],
        "glue": {
          "numerator": "52962922974622094257541139740733",
          "denominator": "5192296858534827628530496329220096",
          "upper_decimal_1e12": "10200287930"
        },
        "panels": 2048
      }
    }
  },
  "coverage_scope": "numerical observations of all six charts and independent times, with both bounded wings held",
  "closed_surface_completed": false
}
```
