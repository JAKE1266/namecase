"""支持 ``python -m namecase`` 直接运行。"""

import sys

from namecase.cli import main

if __name__ == "__main__":
    sys.exit(main())
