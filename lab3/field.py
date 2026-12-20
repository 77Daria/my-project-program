def field(items, *args):
    assert len(args) > 0, "Необходимо передать хотя бы один аргумент (ключ)"

    if len(args) == 1:
        key = args[0]
        for item in items:
            val = item.get(key)
            if val is not None:
                yield val
    else:
        for item in items:
            result_dict = {}
            for key in args:
                val = item.get(key)
                if val is not None:
                    result_dict[key] = val
            if result_dict:
                yield result_dict
