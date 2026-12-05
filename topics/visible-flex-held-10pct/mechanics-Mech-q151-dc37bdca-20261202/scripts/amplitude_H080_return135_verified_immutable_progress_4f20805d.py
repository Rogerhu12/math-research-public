"""Resume the measured H080 return at 135 degrees without modifying its archived progress record."""
from pathlib import Path

import amplitude_H080_measured_return135_native_parent_4f20805d as previous


def rescue(history, args, docs, result, spec):
    def verify_witness(a, record, model, control, x):
        # The verifier appends the six measured errors to its argument. The
        # archived record remains the exact input for the parent comparison.
        measured = dict(record)
        history.corrector.verify_witness(a, measured, model, control, x)
        if record.get("contract") == spec["stopped"]["node_contract_for_witness"]:
            destination = a.out / "return_face_135"
            destination.mkdir(parents=True, exist_ok=True)
            history.radial.save(destination / "stopped_witness_replay.json", dict(
                contract=record["contract"], x_sha256=record["field"]["x_sha256"],
                verified_six_jet_relative=measured["resume_six_jet_relative"]))

    binding = previous.transport
    checked = binding.proxy(history, corrector=binding.proxy(history.corrector, verify_witness=verify_witness))
    return previous.rescue(checked, args, docs, result, spec)


if __name__ == "__main__":
    previous.transport.bind(previous.main, __file__=str(Path(__file__).resolve()), rescue=rescue)()
