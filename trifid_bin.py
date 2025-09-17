def binary_value(val: int) -> str:
    """Convert an integer to its binary string representation."""
    if val == 0:
        return "0"
    bin_str = ""
    while val > 0:
        rem = val % 2
        bin_str = chr(ord('0') + rem) + bin_str
        val //= 2
    return bin_str

def trifid(key: str,matrix) -> str:
    """Generate a trifid cipher binary string for the given key."""
    # Initialize 3x3x3 matrix
    trifid_cypher_mat = [[[None for _ in range(3)] for _ in range(3)] for _ in range(3)]

    # Fill matrix with predefined KEY_VALUE
    KEY_VALUE = matrix
    ind = 0
    for k in range(3):
        for i in range(3):
            for j in range(3):
                trifid_cypher_mat[k][i][j] = KEY_VALUE[ind]
                ind += 1

    print(trifid_cypher_mat)
    generated_trifid_cypher = ""

    for c in key:
        found = False
        ind_val = 0
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if trifid_cypher_mat[i][j][k] == c:
                        ind_val = (j + 1) * 100 + (k + 1) * 10 + (i + 1)
                        found = True
                        break
                if found:
                    break
            if found:
                break
        # print(ind_val)
        get_binary = binary_value(ind_val)
        generated_trifid_cypher += get_binary

    return generated_trifid_cypher