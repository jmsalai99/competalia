import sys
if sys.argv[1:] == ["--ayuda"]:
    print("Ayuda local: indica el número de comensales.")
else:
    raise SystemExit("Usa --ayuda")
