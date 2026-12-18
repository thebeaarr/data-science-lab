import os


def ft_tqdm(lst: range) -> None:
    """Progress bar generator, a copy of tqdm using yield"""
    try:
        columns = os.get_terminal_size().columns
    except OSError:
        columns = 80

    total = len(lst)
    for i, elem in enumerate(lst):
        done = i + 1
        percent = int(done / total * 100)
        prefix = f"{percent:>3}%|["
        suffix = f"]| {done}/{total}"
        bar_width = max(columns - len(prefix) - len(suffix) - 1, 1)
        filled = int(done / total * (bar_width - 1))
        bar = "=" * filled + ">"
        print(f"\r{prefix}{bar:<{bar_width}}{suffix}", end="", flush=True)
        yield elem
