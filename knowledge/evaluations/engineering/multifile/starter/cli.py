import argparse
import json

from service import list_tasks


def main():
    parser = argparse.ArgumentParser()
    parser.parse_args()
    print(json.dumps(list_tasks()))


if __name__ == '__main__':
    main()
