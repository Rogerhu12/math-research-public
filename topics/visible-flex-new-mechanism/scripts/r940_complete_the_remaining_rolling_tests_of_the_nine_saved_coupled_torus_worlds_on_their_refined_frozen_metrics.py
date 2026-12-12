"""Resume the nine saved physical coefficient arrays and check their remaining rolling tests."""
import os
from restored_refined_shape_driver import main
if __name__=='__main__':
    os.environ['BOUR_COUPLED_CHECKPOINT']='nine_saved_refined_shape_coefficients.json'
    main()
