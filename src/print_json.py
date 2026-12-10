import json
from typing import Any


def print_json(
    data: Any, indent: int = 2, ensure_ascii: bool = False, sort_keys: bool = False
) -> None:
    """
    打印 JSON，支持以下输入：
      - str: 尝试解析为 JSON 后格式化打印；解析失败则原样打印字符串
      - dict / list / tuple / int / float / bool / None: 直接 json.dumps 格式化打印
      - 其他对象: 尝试 json.dumps，失败则回退到 repr/str
    """
    # 1. 字符串：先尝试当 JSON 解析
    if isinstance(data, str):
        stripped = data.strip()
        # 快速判断：只有看起来像 JSON 的才尝试解析，避免无谓开销
        if stripped and stripped[0] in "{[":
            try:
                data = json.loads(stripped)
                print(
                    json.dumps(
                        data,
                        indent=indent,
                        ensure_ascii=ensure_ascii,
                        sort_keys=sort_keys,
                    )
                )
                return
            except json.JSONDecodeError:
                # 不是合法 JSON，按普通字符串打印
                print(data)
                return
        else:
            print(data)
            return

    # 2. 非字符串：直接 json.dumps
    try:
        print(
            json.dumps(
                data,
                indent=indent,
                ensure_ascii=ensure_ascii,
                sort_keys=sort_keys,
                default=str,
            )
        )  # default=str 兜底非序列化对象
    except (TypeError, ValueError):
        # 极端情况回退
        print(repr(data))
