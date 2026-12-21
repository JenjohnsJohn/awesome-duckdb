import csv
from io import StringIO


def codes(raw):
    return [row["code"] for row in csv.DictReader(StringIO(raw))]


if __name__ == "__main__":
    assert codes("code\n001\n1\n") == ["001","1"]
    assert codes('code\n"a,b"\n') == ["a,b"]
    assert codes("code\n") == []
    print("All examples passed")
