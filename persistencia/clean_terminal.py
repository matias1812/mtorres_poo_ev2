import sys

def limpiar_terminal():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()