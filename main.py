# Part 1. Create a personal project on github and clone it in your machine
# Create a script that have the following spec: one function that take an int (no need to do validation)
# and return a string like: "foo bar foo bar" with as many woord as the int.
# in the script execute the function for the following vallue: 0, 1, 5, 50, (2e^31 -1)

# Part 1


def foo(n: int) -> str:
    return " ".join(["foo bar"] * n)


def foo_in_bar(n: int) -> str:
    if n == 0:
        return ""
    words = ["foo bar"] * (n - 1) + ["foo in bar"]
    return " ".join(words)


def foo_recursive(n: int) -> str:
    if n <= 0:
        return ""
    if n == 1:
        return "foo in bar"
    return "foo bar " + foo(n - 1)


if __name__ == "__main__":
    print("=== Foo Stuff ===")
    print(foo(0))
    print(foo(1))
    print(foo(5))
    print(foo(50))
    # print(foo(1000))  # I don't like your limit testing

    print("\n=== Foo In Bar Shenanigans ===\n")
    print(foo_in_bar(0))
    print(foo_in_bar(1))
    print(foo_in_bar(5))
    print(foo_in_bar(50))

    print("\n=== Foo Back to the Future ===\n")
    print(foo_recursive(0))
    print(foo_recursive(1))
    print(foo_recursive(5))
    print(foo_recursive(50))
