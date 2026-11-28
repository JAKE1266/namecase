"""namecase —— 零依赖的命名风格转换器(纯函数)。

::

    from namecase import convert, convert_all

    convert_all("user_profile_id")
    # {"snake": "user_profile_id", "camel": "userProfileId", ...}
"""

from namecase.core.convert import convert, convert_all, split_words

__version__ = "1.0.0"

__all__ = ["convert", "convert_all", "split_words", "__version__"]
