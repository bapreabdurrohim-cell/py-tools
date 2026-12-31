import argparse
import json
import platform
import sys


def collect_information(name=None, age=None, address=None):
    name = name if name is not None else input("enter your name: ").strip()
    if age is None:
        age = input("enter your age: ").strip()

    try:
        age = int(age)
    except (TypeError, ValueError):
        raise ValueError("age must be a valid integer")

    if age < 0:
        raise ValueError("age must be zero or greater")

    address = (
        address if address is not None else input("enter your address: ").strip()
    )
    return {"name": name, "age": age, "address": address}


def os_details():
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "python_version": platform.python_version(),
    }


def build_result(personal, include_os=True):
    result = {"personal": personal}
    if include_os:
        result["os"] = os_details()
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description="Collect and display personal information")
    parser.add_argument("--name", help="Person's name")
    parser.add_argument("--age", type=int, help="Person's age")
    parser.add_argument("--address", help="Person's address")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--no-os", action="store_true", help="Exclude OS details from JSON")
    args = parser.parse_args(argv)

    try:
        personal = collect_information(args.name, args.age, args.address)
    except ValueError as error:
        parser.error(str(error))

    result = build_result(personal, include_os=not args.no_os)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("=============== ")
        print("    welcome      ")
        print("=============== ")
        print("made by rafe")
        print("________________")
        print(f"your name is {personal['name']}")
        print(f"your age is {personal['age']}")
        print(f"your address is {personal['address']}")
        print("________________")
        print("OS details:")
        for key, value in result["os"].items():
            print(f"{key}: {value}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
