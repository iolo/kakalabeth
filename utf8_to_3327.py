import sys

CHO = "R-SE=FAQ*T<DW>CZXVG"
JUNG = "K O I ; J P U + H HK HO HL Y N NJ NP NL B M ML L".split()
JONG = [""] + "R - RT S SW SG E F FR FA FQ FT FX FV FG A Q QT T < D W C Z X V G".split()


def utf8_to_3327(text):
    result = []
    korean = False
    for char in text:
        if "가" <= char <= "힣":
            if not korean:
                result.append("\x0b")
                korean = True
            stem, jong = divmod(ord(char) - ord("가"), 28)
            cho, jung = divmod(stem, 21)
            result.append(CHO[cho] + JUNG[jung] + JONG[jong])
        else:
            if korean and char not in " 0123456789":
                result.append("\x01")
                korean = False
            result.append(char)
    if korean:
        result.append("\x01")
    return "".join(result)

def main(argv):
    if len(argv) < 2:
        print("Usage: %s <input> <output>", sys.stderr)
        sys.exit(1)
    with open(argv[1], "r") as input:
        with open(argv[2], "wb") as output:
          for line in input.readlines():
              output.write(utf8_to_3327(line).encode("utf-8"))


if __name__ == "__main__":
    main(sys.argv)
