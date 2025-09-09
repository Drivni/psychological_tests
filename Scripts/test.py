from main import main
import sys
from io import StringIO
import random

def auto_input(values):
    sys.stdin = StringIO('\n'.join(values) + '\n')

answers = [random.choice(["да", "нет"]) for _ in range(16)]
auto_input(answers)

main()
