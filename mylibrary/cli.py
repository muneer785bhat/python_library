import sys
import argparse
from .math_utils import add, subtract, divide,multiply
from .string_utils import reverse
from .calculator import Calculator


def main():
    parser = argparse.ArgumentParser(
        prog="mylibrary",
        description="MyLibrary CLI - Math and String Utilities"
    )

    subparsers = parser.add_subparsers(dest="command")

    # add
    add_parser = subparsers.add_parser("add", help="Add two numbers")
    add_parser.add_argument("a", type=float)
    add_parser.add_argument("b", type=float)

    # subtract
    sub_parser = subparsers.add_parser("subtract", help="Subtract two numbers")
    sub_parser.add_argument("a", type=float)
    sub_parser.add_argument("b", type=float)

    # divide
    div_parser = subparsers.add_parser("divide", help="Divide two numbers")
    div_parser.add_argument("a", type=float)
    div_parser.add_argument("b", type=float)

    # multiply
    mul_parser = subparsers.add_parser("multiply", help="Multiply two numbers")
    mul_parser.add_argument("a", type=float)
    mul_parser.add_argument("b", type=float)

    # reverse
    rev_parser = subparsers.add_parser("reverse", help="Reverse a string")
    rev_parser.add_argument("text", type=str)

    args = parser.parse_args()

    if args.command == "add":
        print(add(args.a, args.b))

    elif args.command == "subtract":
        print(subtract(args.a, args.b))

    elif args.command == "divide":
        print(divide(args.a, args.b))

    elif args.command == "multiply":
        print(multiply(args.a, args.b))

    elif args.command == "reverse":
        print(reverse(args.text))

    else:
        parser.print_help()