from library import render


# This call misses all three overloads in different and interesting ways.
render(
    ["not", "a", "supported", "input"],
    width="magnificently wide",
    color="ultraviolet",
)

# This one starts from a plausible overload, then supplies two incompatible
# keyword arguments so the full diagnostic has plenty of context to explain.
render(
    b"encoded payload",
    encoding=42,
    errors="sometimes",
)
