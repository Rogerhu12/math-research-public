"""Continue the recorded H150 h=0.2 mm fixed-gap, free-end L2 parent."""
from pathlib import Path

import contact_resume_4f20805d as resume


if __name__ == "__main__":
    resume.MANIFEST = Path(__file__).resolve().parents[1] / "parameters/contact_resume_h020_parent_4f20805d.json"
    raise SystemExit(resume.main())
