"""Reference solution: errors and exceptions."""


class ConfigError(ValueError):
    """Raised for any problem in a config file."""


def parse_value(raw: str):
    text = raw.strip()
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        pass
    if text.lower() == "true":
        return True
    if text.lower() == "false":
        return False
    return text


def parse_line(line: str) -> tuple[str, object]:
    key, sep, raw_value = line.partition("=")
    key = key.strip()
    if not sep:
        raise ConfigError(f"missing '=' in {line!r}")
    if not key:
        raise ConfigError(f"empty key in {line!r}")
    return key, parse_value(raw_value)


def load_config(lines: list[str]) -> dict:
    config: dict = {}
    for line_no, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        try:
            key, value = parse_line(line)
        except ConfigError as err:
            raise ConfigError(f"line {line_no}: {err}") from err
        if key in config:
            raise ConfigError(f"line {line_no}: duplicate key {key!r}")
        config[key] = value
    return config
