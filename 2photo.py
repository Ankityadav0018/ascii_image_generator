"""
LPU Project 1: ASCII Art - Iron Man (Optimized If-Else Loop)

"""

rows = 85
cols = 100

r = 0
while r < rows:
    line = ""
    c = 0
    while c < cols:
        if r == 0:
            if c < 4:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '='
            elif c < 11:
                ch = '+'
            elif c < 12:
                ch = '='
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 56:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 67:
                ch = '%'
            elif c < 72:
                ch = '@'
            elif c < 76:
                ch = '%'
            elif c < 79:
                ch = '#'
            elif c < 85:
                ch = '%'
            elif c < 86:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '#'
            elif c < 92:
                ch = '%'
            else:
                ch = '@'
        elif r == 1:
            if c < 5:
                ch = '%'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 13:
                ch = '='
            elif c < 14:
                ch = '+'
            elif c < 19:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 41:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 73:
                ch = '@'
            elif c < 86:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 92:
                ch = '%'
            else:
                ch = '@'
        elif r == 2:
            if c < 6:
                ch = '%'
            elif c < 10:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '-'
            elif c < 15:
                ch = '='
            elif c < 20:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 59:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 93:
                ch = '%'
            else:
                ch = '@'
        elif r == 3:
            if c < 1:
                ch = '@'
            elif c < 7:
                ch = '%'
            elif c < 12:
                ch = '#'
            elif c < 14:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 21:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 34:
                ch = '%'
            elif c < 43:
                ch = '@'
            elif c < 51:
                ch = '%'
            elif c < 52:
                ch = '#'
            elif c < 54:
                ch = '%'
            elif c < 62:
                ch = '#'
            elif c < 67:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 83:
                ch = '%'
            elif c < 87:
                ch = '@'
            elif c < 90:
                ch = '%'
            elif c < 91:
                ch = '#'
            elif c < 94:
                ch = '%'
            else:
                ch = '@'
        elif r == 4:
            if c < 1:
                ch = '@'
            elif c < 7:
                ch = '%'
            elif c < 13:
                ch = '#'
            elif c < 15:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 17:
                ch = '+'
            elif c < 22:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 36:
                ch = '@'
            elif c < 39:
                ch = '%'
            elif c < 40:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 43:
                ch = '+'
            elif c < 44:
                ch = '='
            elif c < 45:
                ch = '+'
            elif c < 50:
                ch = '*'
            elif c < 55:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 67:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 84:
                ch = '%'
            elif c < 88:
                ch = '@'
            elif c < 94:
                ch = '%'
            else:
                ch = '@'
        elif r == 5:
            if c < 2:
                ch = '@'
            elif c < 9:
                ch = '%'
            elif c < 14:
                ch = '#'
            elif c < 18:
                ch = '+'
            elif c < 23:
                ch = '#'
            elif c < 28:
                ch = '%'
            elif c < 29:
                ch = '*'
            elif c < 31:
                ch = '%'
            elif c < 36:
                ch = '@'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '+'
            elif c < 39:
                ch = '='
            elif c < 40:
                ch = '-'
            elif c < 41:
                ch = '='
            elif c < 45:
                ch = '+'
            elif c < 57:
                ch = '*'
            elif c < 59:
                ch = '#'
            elif c < 61:
                ch = '*'
            elif c < 63:
                ch = '+'
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '%'
            elif c < 71:
                ch = '@'
            elif c < 73:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 86:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 95:
                ch = '%'
            else:
                ch = '@'
        elif r == 6:
            if c < 3:
                ch = '@'
            elif c < 11:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 19:
                ch = '+'
            elif c < 24:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 34:
                ch = '%'
            elif c < 35:
                ch = '@'
            elif c < 36:
                ch = '*'
            elif c < 40:
                ch = '+'
            elif c < 42:
                ch = '*'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 53:
                ch = '#'
            elif c < 55:
                ch = '%'
            elif c < 58:
                ch = '#'
            elif c < 60:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 62:
                ch = '*'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '+'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '*'
            elif c < 69:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 95:
                ch = '%'
            else:
                ch = '@'
        elif r == 7:
            if c < 1:
                ch = '%'
            elif c < 4:
                ch = '@'
            elif c < 12:
                ch = '%'
            elif c < 16:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 20:
                ch = '+'
            elif c < 25:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 34:
                ch = '@'
            elif c < 35:
                ch = '%'
            elif c < 37:
                ch = '+'
            elif c < 39:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 44:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 55:
                ch = '@'
            elif c < 61:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '+'
            elif c < 69:
                ch = '*'
            elif c < 70:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 75:
                ch = '%'
            elif c < 81:
                ch = '@'
            elif c < 85:
                ch = '%'
            elif c < 86:
                ch = '#'
            elif c < 88:
                ch = '%'
            elif c < 90:
                ch = '@'
            elif c < 96:
                ch = '%'
            else:
                ch = '@'
        elif r == 8:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '@'
            elif c < 13:
                ch = '%'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 25:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 34:
                ch = '#'
            elif c < 36:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 61:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 69:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 75:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 83:
                ch = '@'
            elif c < 85:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 89:
                ch = '%'
            elif c < 90:
                ch = '@'
            elif c < 93:
                ch = '%'
            else:
                ch = '@'
        elif r == 9:
            if c < 13:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 26:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '#'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 67:
                ch = '*'
            elif c < 69:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 73:
                ch = '+'
            elif c < 76:
                ch = '%'
            elif c < 77:
                ch = '#'
            elif c < 83:
                ch = '@'
            elif c < 86:
                ch = '%'
            elif c < 89:
                ch = '#'
            elif c < 93:
                ch = '%'
            else:
                ch = '@'
        elif r == 10:
            if c < 2:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 13:
                ch = '%'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '='
            elif c < 35:
                ch = '*'
            elif c < 38:
                ch = '%'
            elif c < 64:
                ch = '@'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '-'
            elif c < 74:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 86:
                ch = '%'
            elif c < 91:
                ch = '#'
            elif c < 95:
                ch = '%'
            else:
                ch = '@'
        elif r == 11:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 23:
                ch = '+'
            elif c < 24:
                ch = '*'
            elif c < 30:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 42:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 52:
                ch = '*'
            elif c < 55:
                ch = '#'
            elif c < 57:
                ch = '*'
            elif c < 62:
                ch = '#'
            elif c < 68:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '-'
            elif c < 74:
                ch = '+'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '#'
            elif c < 80:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 92:
                ch = '#'
            elif c < 95:
                ch = '%'
            else:
                ch = '@'
        elif r == 12:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 10:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 22:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 38:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 42:
                ch = '*'
            elif c < 49:
                ch = '+'
            elif c < 53:
                ch = '='
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '#'
            elif c < 68:
                ch = '@'
            elif c < 69:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 86:
                ch = '%'
            elif c < 89:
                ch = '#'
            elif c < 90:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 92:
                ch = '#'
            elif c < 95:
                ch = '%'
            else:
                ch = '@'
        elif r == 13:
            if c < 1:
                ch = '%'
            elif c < 2:
                ch = '#'
            elif c < 5:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 9:
                ch = '%'
            elif c < 12:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '*'
            elif c < 26:
                ch = '+'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 39:
                ch = '%'
            elif c < 40:
                ch = '*'
            elif c < 41:
                ch = '-'
            elif c < 43:
                ch = '='
            elif c < 48:
                ch = '+'
            elif c < 58:
                ch = '='
            elif c < 62:
                ch = '+'
            elif c < 64:
                ch = '='
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '#'
            elif c < 70:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 72:
                ch = '+'
            elif c < 74:
                ch = '='
            elif c < 75:
                ch = '#'
            elif c < 87:
                ch = '%'
            elif c < 89:
                ch = '#'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '#'
            elif c < 96:
                ch = '%'
            else:
                ch = '@'
        elif r == 14:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 6:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 8:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '%'
            elif c < 11:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 27:
                ch = '+'
            elif c < 31:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 38:
                ch = '@'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '='
            elif c < 41:
                ch = '.'
            elif c < 42:
                ch = '-'
            elif c < 47:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '+'
            elif c < 67:
                ch = '#'
            elif c < 70:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 74:
                ch = '+'
            elif c < 75:
                ch = '*'
            elif c < 76:
                ch = '#'
            elif c < 90:
                ch = '%'
            elif c < 93:
                ch = '#'
            elif c < 96:
                ch = '%'
            else:
                ch = '@'
        elif r == 15:
            if c < 3:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 7:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = '#'
            elif c < 18:
                ch = '%'
            elif c < 25:
                ch = '#'
            elif c < 26:
                ch = '*'
            elif c < 27:
                ch = '+'
            elif c < 29:
                ch = '*'
            elif c < 31:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 40:
                ch = '-'
            elif c < 41:
                ch = ':'
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '*'
            elif c < 47:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 66:
                ch = '='
            elif c < 67:
                ch = '*'
            elif c < 68:
                ch = '%'
            elif c < 70:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 73:
                ch = '*'
            elif c < 74:
                ch = '+'
            elif c < 75:
                ch = '*'
            elif c < 78:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 94:
                ch = '#'
            elif c < 96:
                ch = '%'
            else:
                ch = '@'
        elif r == 16:
            if c < 3:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '+'
            elif c < 11:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 17:
                ch = '#'
            elif c < 19:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 28:
                ch = '*'
            elif c < 29:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 31:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 35:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '+'
            elif c < 41:
                ch = '-'
            elif c < 42:
                ch = '='
            elif c < 46:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '*'
            elif c < 68:
                ch = '#'
            elif c < 71:
                ch = '%'
            elif c < 74:
                ch = '*'
            elif c < 75:
                ch = '#'
            elif c < 76:
                ch = '*'
            elif c < 79:
                ch = '#'
            elif c < 93:
                ch = '%'
            elif c < 94:
                ch = '#'
            elif c < 97:
                ch = '%'
            else:
                ch = '@'
        elif r == 17:
            if c < 4:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 9:
                ch = '%'
            elif c < 10:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 12:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 27:
                ch = '#'
            elif c < 29:
                ch = '*'
            elif c < 30:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 35:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '='
            elif c < 41:
                ch = '-'
            elif c < 42:
                ch = '='
            elif c < 46:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = '='
            elif c < 65:
                ch = '-'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '*'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '*'
            elif c < 78:
                ch = '#'
            elif c < 98:
                ch = '%'
            else:
                ch = '@'
        elif r == 18:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 5:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 10:
                ch = '%'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '*'
            elif c < 31:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '-'
            elif c < 41:
                ch = ':'
            elif c < 42:
                ch = '='
            elif c < 47:
                ch = '+'
            elif c < 50:
                ch = '='
            elif c < 51:
                ch = '-'
            elif c < 66:
                ch = '='
            elif c < 68:
                ch = '-'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '='
            elif c < 73:
                ch = '*'
            elif c < 74:
                ch = '%'
            elif c < 79:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 93:
                ch = '@'
            elif c < 99:
                ch = '%'
            else:
                ch = '@'
        elif r == 19:
            if c < 3:
                ch = '#'
            elif c < 6:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '#'
            elif c < 11:
                ch = '%'
            elif c < 12:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '*'
            elif c < 32:
                ch = '+'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 37:
                ch = '='
            elif c < 40:
                ch = ':'
            elif c < 41:
                ch = '-'
            elif c < 42:
                ch = '*'
            elif c < 44:
                ch = '#'
            elif c < 46:
                ch = '*'
            elif c < 49:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = '='
            elif c < 65:
                ch = '-'
            elif c < 68:
                ch = ':'
            elif c < 69:
                ch = '+'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '='
            elif c < 73:
                ch = '+'
            elif c < 76:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 94:
                ch = '@'
            else:
                ch = '%'
        elif r == 20:
            if c < 4:
                ch = '#'
            elif c < 7:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 28:
                ch = '#'
            elif c < 31:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '='
            elif c < 39:
                ch = ':'
            elif c < 40:
                ch = '='
            elif c < 41:
                ch = '+'
            elif c < 42:
                ch = '#'
            elif c < 44:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 49:
                ch = '%'
            elif c < 50:
                ch = '#'
            elif c < 51:
                ch = '*'
            elif c < 52:
                ch = '+'
            elif c < 53:
                ch = '='
            elif c < 54:
                ch = '+'
            elif c < 56:
                ch = '*'
            elif c < 59:
                ch = '#'
            elif c < 62:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '='
            elif c < 68:
                ch = '.'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '+'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '='
            elif c < 73:
                ch = '+'
            elif c < 78:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '%'
            elif c < 85:
                ch = '#'
            elif c < 90:
                ch = '%'
            elif c < 96:
                ch = '@'
            else:
                ch = '%'
        elif r == 21:
            if c < 1:
                ch = '*'
            elif c < 7:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 14:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 28:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '*'
            elif c < 37:
                ch = '='
            elif c < 38:
                ch = ':'
            elif c < 39:
                ch = '+'
            elif c < 41:
                ch = '*'
            elif c < 43:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 47:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 51:
                ch = '*'
            elif c < 52:
                ch = '+'
            elif c < 53:
                ch = '='
            elif c < 54:
                ch = '+'
            elif c < 55:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 62:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 68:
                ch = '.'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '+'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '#'
            elif c < 78:
                ch = '%'
            elif c < 83:
                ch = '#'
            elif c < 85:
                ch = '%'
            elif c < 86:
                ch = '#'
            elif c < 90:
                ch = '%'
            elif c < 97:
                ch = '@'
            else:
                ch = '%'
        elif r == 22:
            if c < 2:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '+'
            elif c < 38:
                ch = '-'
            elif c < 39:
                ch = '+'
            elif c < 40:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 46:
                ch = '*'
            elif c < 48:
                ch = '+'
            elif c < 49:
                ch = '='
            elif c < 50:
                ch = '*'
            elif c < 51:
                ch = '+'
            elif c < 53:
                ch = '='
            elif c < 54:
                ch = '+'
            elif c < 55:
                ch = '*'
            elif c < 56:
                ch = '+'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 61:
                ch = '%'
            elif c < 62:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '.'
            elif c < 68:
                ch = ':'
            elif c < 71:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 73:
                ch = '#'
            elif c < 78:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 86:
                ch = '%'
            elif c < 87:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 98:
                ch = '@'
            else:
                ch = '%'
        elif r == 23:
            if c < 1:
                ch = '+'
            elif c < 3:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '='
            elif c < 37:
                ch = ':'
            elif c < 38:
                ch = '='
            elif c < 42:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 49:
                ch = '+'
            elif c < 50:
                ch = '*'
            elif c < 51:
                ch = '+'
            elif c < 52:
                ch = '-'
            elif c < 53:
                ch = '='
            elif c < 55:
                ch = '+'
            elif c < 56:
                ch = '='
            elif c < 59:
                ch = '+'
            elif c < 61:
                ch = '*'
            elif c < 62:
                ch = '+'
            elif c < 64:
                ch = '-'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '.'
            elif c < 68:
                ch = ':'
            elif c < 69:
                ch = '+'
            elif c < 70:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 78:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 85:
                ch = '#'
            elif c < 87:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 99:
                ch = '@'
            else:
                ch = '%'
        elif r == 24:
            if c < 1:
                ch = '-'
            elif c < 2:
                ch = '+'
            elif c < 4:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 25:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '='
            elif c < 37:
                ch = '-'
            elif c < 46:
                ch = '+'
            elif c < 47:
                ch = '='
            elif c < 49:
                ch = '+'
            elif c < 50:
                ch = '*'
            elif c < 51:
                ch = '+'
            elif c < 55:
                ch = '='
            elif c < 62:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '.'
            elif c < 68:
                ch = ':'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 87:
                ch = '#'
            elif c < 92:
                ch = '%'
            else:
                ch = '@'
        elif r == 25:
            if c < 1:
                ch = '-'
            elif c < 2:
                ch = ':'
            elif c < 3:
                ch = '='
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 25:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '-'
            elif c < 38:
                ch = '+'
            elif c < 40:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 47:
                ch = '='
            elif c < 48:
                ch = '+'
            elif c < 49:
                ch = '*'
            elif c < 50:
                ch = '+'
            elif c < 55:
                ch = '='
            elif c < 56:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = ':'
            elif c < 68:
                ch = '.'
            elif c < 69:
                ch = '-'
            elif c < 70:
                ch = '+'
            elif c < 71:
                ch = '='
            elif c < 85:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 99:
                ch = '@'
            else:
                ch = '%'
        elif r == 26:
            if c < 1:
                ch = '+'
            elif c < 2:
                ch = '-'
            elif c < 3:
                ch = ':'
            elif c < 4:
                ch = '='
            elif c < 5:
                ch = '+'
            elif c < 7:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '+'
            elif c < 37:
                ch = '-'
            elif c < 38:
                ch = '+'
            elif c < 41:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 46:
                ch = '='
            elif c < 48:
                ch = '+'
            elif c < 49:
                ch = '='
            elif c < 50:
                ch = '+'
            elif c < 55:
                ch = '='
            elif c < 56:
                ch = '+'
            elif c < 61:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 68:
                ch = '.'
            elif c < 69:
                ch = '-'
            elif c < 70:
                ch = '='
            elif c < 71:
                ch = '+'
            elif c < 88:
                ch = '#'
            elif c < 93:
                ch = '%'
            elif c < 97:
                ch = '@'
            else:
                ch = '%'
        elif r == 27:
            if c < 2:
                ch = '*'
            elif c < 5:
                ch = '-'
            elif c < 6:
                ch = '='
            elif c < 8:
                ch = '+'
            elif c < 25:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '='
            elif c < 37:
                ch = '-'
            elif c < 38:
                ch = '='
            elif c < 42:
                ch = '*'
            elif c < 44:
                ch = '+'
            elif c < 45:
                ch = '='
            elif c < 46:
                ch = '+'
            elif c < 47:
                ch = '*'
            elif c < 48:
                ch = '='
            elif c < 50:
                ch = '+'
            elif c < 52:
                ch = '='
            elif c < 53:
                ch = '+'
            elif c < 54:
                ch = '='
            elif c < 55:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = ':'
            elif c < 68:
                ch = '.'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '+'
            elif c < 89:
                ch = '#'
            elif c < 90:
                ch = '%'
            elif c < 92:
                ch = '@'
            elif c < 94:
                ch = '%'
            else:
                ch = '@'
        elif r == 28:
            if c < 3:
                ch = '*'
            elif c < 4:
                ch = '='
            elif c < 6:
                ch = '-'
            elif c < 7:
                ch = '='
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '='
            elif c < 37:
                ch = '-'
            elif c < 38:
                ch = '='
            elif c < 39:
                ch = '+'
            elif c < 43:
                ch = '*'
            elif c < 46:
                ch = '+'
            elif c < 47:
                ch = '*'
            elif c < 48:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 55:
                ch = '#'
            elif c < 56:
                ch = '+'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = ':'
            elif c < 67:
                ch = '.'
            elif c < 68:
                ch = '='
            elif c < 69:
                ch = '*'
            elif c < 76:
                ch = '#'
            elif c < 78:
                ch = '*'
            elif c < 87:
                ch = '#'
            elif c < 98:
                ch = '%'
            else:
                ch = '@'
        elif r == 29:
            if c < 4:
                ch = '*'
            elif c < 5:
                ch = '='
            elif c < 7:
                ch = '-'
            elif c < 8:
                ch = '='
            elif c < 10:
                ch = '+'
            elif c < 16:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 24:
                ch = '*'
            elif c < 25:
                ch = '#'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '+'
            elif c < 36:
                ch = '='
            elif c < 38:
                ch = '-'
            elif c < 39:
                ch = '='
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '*'
            elif c < 44:
                ch = '+'
            elif c < 45:
                ch = '*'
            elif c < 47:
                ch = '+'
            elif c < 48:
                ch = '*'
            elif c < 49:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 54:
                ch = '#'
            elif c < 56:
                ch = '+'
            elif c < 57:
                ch = '='
            elif c < 59:
                ch = '+'
            elif c < 61:
                ch = '='
            elif c < 63:
                ch = '-'
            elif c < 65:
                ch = '='
            elif c < 67:
                ch = ':'
            elif c < 68:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 79:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 89:
                ch = '%'
            elif c < 90:
                ch = '#'
            elif c < 94:
                ch = '%'
            elif c < 96:
                ch = '#'
            else:
                ch = '%'
        elif r == 30:
            if c < 2:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 8:
                ch = '-'
            elif c < 9:
                ch = '='
            elif c < 11:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '='
            elif c < 36:
                ch = '*'
            elif c < 40:
                ch = '='
            elif c < 42:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 54:
                ch = '%'
            elif c < 55:
                ch = '#'
            elif c < 57:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 62:
                ch = '='
            elif c < 64:
                ch = '-'
            elif c < 65:
                ch = ':'
            elif c < 66:
                ch = '.'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 78:
                ch = '#'
            elif c < 80:
                ch = '*'
            elif c < 87:
                ch = '#'
            elif c < 95:
                ch = '%'
            elif c < 97:
                ch = '#'
            else:
                ch = '%'
        elif r == 31:
            if c < 1:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 9:
                ch = '-'
            elif c < 10:
                ch = '='
            elif c < 12:
                ch = '+'
            elif c < 16:
                ch = '*'
            elif c < 18:
                ch = '+'
            elif c < 24:
                ch = '*'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 35:
                ch = '='
            elif c < 36:
                ch = '*'
            elif c < 38:
                ch = '+'
            elif c < 41:
                ch = '='
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 52:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 60:
                ch = '*'
            elif c < 62:
                ch = '='
            elif c < 63:
                ch = '-'
            elif c < 64:
                ch = ':'
            elif c < 65:
                ch = '.'
            elif c < 66:
                ch = ':'
            elif c < 70:
                ch = '*'
            elif c < 78:
                ch = '#'
            elif c < 81:
                ch = '*'
            elif c < 89:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '#'
            else:
                ch = '%'
        elif r == 32:
            if c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 10:
                ch = '-'
            elif c < 11:
                ch = '='
            elif c < 12:
                ch = '+'
            elif c < 13:
                ch = '='
            elif c < 17:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 21:
                ch = '*'
            elif c < 23:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 31:
                ch = '+'
            elif c < 38:
                ch = '*'
            elif c < 41:
                ch = '+'
            elif c < 42:
                ch = '*'
            elif c < 44:
                ch = '#'
            elif c < 46:
                ch = '*'
            elif c < 53:
                ch = '#'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 61:
                ch = '='
            elif c < 62:
                ch = '-'
            elif c < 63:
                ch = ':'
            elif c < 64:
                ch = '.'
            elif c < 65:
                ch = ':'
            elif c < 66:
                ch = '='
            elif c < 74:
                ch = '*'
            elif c < 79:
                ch = '#'
            elif c < 81:
                ch = '+'
            elif c < 82:
                ch = '*'
            elif c < 90:
                ch = '#'
            elif c < 97:
                ch = '%'
            elif c < 99:
                ch = '#'
            else:
                ch = '%'
        elif r == 33:
            if c < 8:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = '='
            elif c < 11:
                ch = '-'
            elif c < 12:
                ch = '='
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 15:
                ch = '+'
            elif c < 17:
                ch = '*'
            elif c < 26:
                ch = '+'
            elif c < 27:
                ch = '='
            elif c < 28:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 32:
                ch = '%'
            elif c < 34:
                ch = '#'
            elif c < 36:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 48:
                ch = '*'
            elif c < 53:
                ch = '#'
            elif c < 55:
                ch = '*'
            elif c < 56:
                ch = '+'
            elif c < 58:
                ch = '='
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '-'
            elif c < 63:
                ch = ':'
            elif c < 64:
                ch = '-'
            elif c < 67:
                ch = '+'
            elif c < 74:
                ch = '*'
            elif c < 80:
                ch = '#'
            elif c < 83:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 92:
                ch = '#'
            elif c < 99:
                ch = '%'
            else:
                ch = '#'
        elif r == 34:
            if c < 10:
                ch = '*'
            elif c < 12:
                ch = '='
            elif c < 14:
                ch = '+'
            elif c < 15:
                ch = '='
            elif c < 16:
                ch = '+'
            elif c < 18:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 24:
                ch = '-'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '+'
            elif c < 27:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 34:
                ch = '#'
            elif c < 36:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 46:
                ch = '*'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 50:
                ch = '@'
            elif c < 51:
                ch = '%'
            elif c < 53:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 55:
                ch = '#'
            elif c < 56:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '-'
            elif c < 63:
                ch = ':'
            elif c < 64:
                ch = '='
            elif c < 67:
                ch = '*'
            elif c < 70:
                ch = '+'
            elif c < 76:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 84:
                ch = '+'
            elif c < 92:
                ch = '#'
            else:
                ch = '%'
        elif r == 35:
            if c < 2:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 13:
                ch = '='
            elif c < 14:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 21:
                ch = '='
            elif c < 23:
                ch = '+'
            elif c < 24:
                ch = '*'
            elif c < 25:
                ch = '#'
            elif c < 27:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '+'
            elif c < 39:
                ch = '#'
            elif c < 42:
                ch = '%'
            elif c < 44:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 53:
                ch = '%'
            elif c < 55:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 63:
                ch = '-'
            elif c < 64:
                ch = '+'
            elif c < 66:
                ch = '#'
            elif c < 71:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 73:
                ch = '#'
            elif c < 77:
                ch = '*'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '*'
            elif c < 92:
                ch = '#'
            else:
                ch = '%'
        elif r == 36:
            if c < 11:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 15:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 17:
                ch = '-'
            elif c < 19:
                ch = '='
            elif c < 20:
                ch = '+'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '%'
            elif c < 23:
                ch = '@'
            elif c < 27:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 32:
                ch = '@'
            elif c < 33:
                ch = '%'
            elif c < 36:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 43:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 50:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 53:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 59:
                ch = '#'
            elif c < 60:
                ch = '*'
            elif c < 62:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = '#'
            elif c < 66:
                ch = '%'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '+'
            elif c < 72:
                ch = '='
            elif c < 73:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 78:
                ch = '*'
            elif c < 83:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '*'
            elif c < 94:
                ch = '#'
            else:
                ch = '%'
        elif r == 37:
            if c < 1:
                ch = '*'
            elif c < 2:
                ch = '#'
            elif c < 8:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 13:
                ch = '='
            elif c < 15:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 23:
                ch = '@'
            elif c < 25:
                ch = '%'
            elif c < 29:
                ch = '#'
            elif c < 31:
                ch = '@'
            elif c < 34:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 40:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 59:
                ch = '#'
            elif c < 60:
                ch = '+'
            elif c < 61:
                ch = '-'
            elif c < 62:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '-'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '*'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '-'
            elif c < 71:
                ch = '='
            elif c < 73:
                ch = '-'
            elif c < 74:
                ch = '+'
            elif c < 76:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 79:
                ch = '*'
            elif c < 84:
                ch = '#'
            elif c < 85:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '='
            elif c < 88:
                ch = '*'
            elif c < 97:
                ch = '#'
            else:
                ch = '%'
        elif r == 38:
            if c < 1:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 25:
                ch = '#'
            elif c < 31:
                ch = '*'
            elif c < 35:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 42:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 59:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '+'
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = ':'
            elif c < 68:
                ch = '='
            elif c < 69:
                ch = '-'
            elif c < 70:
                ch = ':'
            elif c < 71:
                ch = '-'
            elif c < 72:
                ch = '='
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = ':'
            elif c < 76:
                ch = '-'
            elif c < 77:
                ch = '+'
            elif c < 80:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '-'
            elif c < 89:
                ch = '+'
            else:
                ch = '#'
        elif r == 39:
            if c < 1:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 13:
                ch = '+'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '='
            elif c < 27:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '#'
            elif c < 62:
                ch = '*'
            elif c < 66:
                ch = '='
            elif c < 67:
                ch = '-'
            elif c < 68:
                ch = ':'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '-'
            elif c < 71:
                ch = ':'
            elif c < 72:
                ch = '-'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '-'
            elif c < 76:
                ch = '='
            elif c < 78:
                ch = '-'
            elif c < 79:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 87:
                ch = '#'
            elif c < 88:
                ch = '*'
            elif c < 89:
                ch = '='
            elif c < 90:
                ch = '*'
            else:
                ch = '#'
        elif r == 40:
            if c < 2:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '-'
            elif c < 19:
                ch = '='
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 23:
                ch = '+'
            elif c < 24:
                ch = '-'
            elif c < 26:
                ch = ':'
            elif c < 27:
                ch = '='
            elif c < 28:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '*'
            elif c < 43:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 55:
                ch = '@'
            elif c < 56:
                ch = '%'
            elif c < 58:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 61:
                ch = '#'
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 65:
                ch = '*'
            elif c < 67:
                ch = '+'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '*'
            elif c < 71:
                ch = '-'
            elif c < 72:
                ch = '.'
            elif c < 74:
                ch = '-'
            elif c < 76:
                ch = ':'
            elif c < 78:
                ch = '-'
            elif c < 80:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 91:
                ch = '*'
            else:
                ch = '#'
        elif r == 41:
            if c < 3:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 18:
                ch = '-'
            elif c < 20:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 24:
                ch = '*'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '-'
            elif c < 27:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 44:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 55:
                ch = '%'
            elif c < 56:
                ch = '#'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '%'
            elif c < 61:
                ch = '@'
            elif c < 62:
                ch = '*'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 68:
                ch = '+'
            elif c < 70:
                ch = '='
            elif c < 71:
                ch = '+'
            elif c < 74:
                ch = '-'
            elif c < 77:
                ch = '='
            elif c < 80:
                ch = '-'
            elif c < 84:
                ch = ':'
            elif c < 85:
                ch = '-'
            elif c < 86:
                ch = '='
            elif c < 88:
                ch = '-'
            elif c < 89:
                ch = '+'
            elif c < 92:
                ch = '*'
            else:
                ch = '#'
        elif r == 42:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 12:
                ch = '='
            elif c < 16:
                ch = '-'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '*'
            elif c < 21:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 43:
                ch = '#'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 55:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 61:
                ch = '%'
            elif c < 62:
                ch = '@'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 69:
                ch = '+'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '-'
            elif c < 78:
                ch = '='
            elif c < 79:
                ch = '-'
            elif c < 80:
                ch = ':'
            elif c < 84:
                ch = '.'
            elif c < 85:
                ch = ':'
            elif c < 86:
                ch = '-'
            elif c < 88:
                ch = ':'
            elif c < 92:
                ch = '-'
            elif c < 93:
                ch = '='
            elif c < 94:
                ch = '+'
            elif c < 95:
                ch = '*'
            else:
                ch = '#'
        elif r == 43:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 15:
                ch = '-'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 30:
                ch = '%'
            elif c < 31:
                ch = '@'
            elif c < 33:
                ch = '%'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 56:
                ch = '#'
            elif c < 57:
                ch = '+'
            elif c < 64:
                ch = '-'
            elif c < 80:
                ch = '+'
            elif c < 81:
                ch = '='
            elif c < 83:
                ch = '-'
            elif c < 85:
                ch = ':'
            elif c < 86:
                ch = '-'
            elif c < 87:
                ch = ':'
            elif c < 89:
                ch = '.'
            elif c < 90:
                ch = '-'
            elif c < 93:
                ch = '='
            elif c < 95:
                ch = ':'
            elif c < 96:
                ch = '-'
            elif c < 97:
                ch = '+'
            else:
                ch = '#'
        elif r == 44:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 14:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 22:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 31:
                ch = '#'
            elif c < 34:
                ch = '%'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '*'
            elif c < 50:
                ch = '#'
            elif c < 52:
                ch = '*'
            elif c < 54:
                ch = '+'
            elif c < 55:
                ch = '='
            elif c < 56:
                ch = '-'
            elif c < 58:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 62:
                ch = '-'
            elif c < 63:
                ch = ':'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '+'
            elif c < 75:
                ch = '='
            elif c < 84:
                ch = '+'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = '-'
            elif c < 91:
                ch = ':'
            elif c < 92:
                ch = '-'
            elif c < 93:
                ch = '#'
            elif c < 94:
                ch = '+'
            elif c < 96:
                ch = '-'
            elif c < 98:
                ch = ':'
            elif c < 99:
                ch = '='
            else:
                ch = '*'
        elif r == 45:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 16:
                ch = '*'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '%'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 24:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 47:
                ch = '*'
            elif c < 48:
                ch = '+'
            elif c < 53:
                ch = '-'
            elif c < 56:
                ch = '='
            elif c < 57:
                ch = '-'
            elif c < 58:
                ch = '+'
            elif c < 62:
                ch = '='
            elif c < 63:
                ch = '-'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '*'
            elif c < 67:
                ch = ':'
            elif c < 72:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 79:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 83:
                ch = '+'
            elif c < 85:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 88:
                ch = '-'
            elif c < 91:
                ch = '+'
            elif c < 93:
                ch = '='
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '+'
            elif c < 98:
                ch = '-'
            else:
                ch = ':'
        elif r == 46:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 5:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 17:
                ch = '@'
            elif c < 18:
                ch = '%'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 21:
                ch = '@'
            elif c < 32:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 40:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 47:
                ch = '*'
            elif c < 48:
                ch = '='
            elif c < 49:
                ch = '-'
            elif c < 52:
                ch = '.'
            elif c < 53:
                ch = ':'
            elif c < 55:
                ch = '-'
            elif c < 58:
                ch = '='
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '-'
            elif c < 61:
                ch = ':'
            elif c < 64:
                ch = '-'
            elif c < 65:
                ch = '*'
            elif c < 66:
                ch = '+'
            elif c < 67:
                ch = '.'
            elif c < 69:
                ch = ':'
            elif c < 71:
                ch = '-'
            elif c < 74:
                ch = '='
            elif c < 78:
                ch = '+'
            elif c < 79:
                ch = '*'
            elif c < 82:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '='
            elif c < 90:
                ch = '-'
            elif c < 95:
                ch = '+'
            elif c < 96:
                ch = '='
            elif c < 97:
                ch = '+'
            else:
                ch = '='
        elif r == 47:
            if c < 2:
                ch = '*'
            elif c < 4:
                ch = '#'
            elif c < 6:
                ch = '%'
            elif c < 14:
                ch = '@'
            elif c < 16:
                ch = '%'
            elif c < 17:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '%'
            elif c < 22:
                ch = '@'
            elif c < 23:
                ch = '%'
            elif c < 31:
                ch = '@'
            elif c < 35:
                ch = '%'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '*'
            elif c < 41:
                ch = '+'
            elif c < 42:
                ch = '*'
            elif c < 44:
                ch = '+'
            elif c < 47:
                ch = '='
            elif c < 50:
                ch = '+'
            elif c < 51:
                ch = '='
            elif c < 52:
                ch = ':'
            elif c < 54:
                ch = '.'
            elif c < 55:
                ch = ':'
            elif c < 57:
                ch = '-'
            elif c < 60:
                ch = '='
            elif c < 62:
                ch = ':'
            elif c < 65:
                ch = '-'
            elif c < 66:
                ch = '#'
            elif c < 67:
                ch = '+'
            elif c < 70:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 85:
                ch = '+'
            elif c < 87:
                ch = '='
            elif c < 89:
                ch = '-'
            elif c < 91:
                ch = ':'
            elif c < 92:
                ch = '-'
            elif c < 93:
                ch = '+'
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '#'
            elif c < 96:
                ch = '='
            elif c < 98:
                ch = '+'
            else:
                ch = '='
        elif r == 48:
            if c < 1:
                ch = '%'
            elif c < 2:
                ch = '#'
            elif c < 4:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 11:
                ch = '%'
            elif c < 12:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 33:
                ch = '@'
            elif c < 36:
                ch = '%'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 42:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 46:
                ch = '+'
            elif c < 47:
                ch = '='
            elif c < 51:
                ch = '-'
            elif c < 53:
                ch = '='
            elif c < 54:
                ch = '-'
            elif c < 55:
                ch = ':'
            elif c < 56:
                ch = '.'
            elif c < 57:
                ch = ':'
            elif c < 58:
                ch = '-'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '-'
            elif c < 64:
                ch = ':'
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '*'
            elif c < 68:
                ch = '+'
            elif c < 72:
                ch = '-'
            elif c < 74:
                ch = '='
            elif c < 79:
                ch = '+'
            elif c < 81:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 88:
                ch = '='
            elif c < 90:
                ch = '-'
            elif c < 93:
                ch = ':'
            elif c < 94:
                ch = '-'
            elif c < 96:
                ch = '#'
            elif c < 97:
                ch = '='
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '+'
            else:
                ch = '='
        elif r == 49:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 17:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 36:
                ch = '%'
            elif c < 41:
                ch = '#'
            elif c < 47:
                ch = '*'
            elif c < 49:
                ch = '+'
            elif c < 50:
                ch = '='
            elif c < 53:
                ch = ':'
            elif c < 54:
                ch = '-'
            elif c < 55:
                ch = '='
            elif c < 60:
                ch = '-'
            elif c < 61:
                ch = '='
            elif c < 67:
                ch = '-'
            elif c < 68:
                ch = '+'
            elif c < 73:
                ch = '-'
            elif c < 74:
                ch = '='
            elif c < 76:
                ch = '+'
            elif c < 81:
                ch = '='
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '='
            elif c < 92:
                ch = '-'
            elif c < 93:
                ch = ':'
            elif c < 94:
                ch = '.'
            elif c < 95:
                ch = '-'
            elif c < 96:
                ch = '%'
            elif c < 97:
                ch = '*'
            elif c < 98:
                ch = '+'
            elif c < 99:
                ch = '#'
            else:
                ch = '+'
        elif r == 50:
            if c < 4:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 39:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 51:
                ch = '+'
            elif c < 52:
                ch = '='
            elif c < 53:
                ch = '-'
            elif c < 55:
                ch = '='
            elif c < 57:
                ch = '-'
            elif c < 60:
                ch = '.'
            elif c < 68:
                ch = ':'
            elif c < 72:
                ch = '.'
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 80:
                ch = '='
            elif c < 84:
                ch = '+'
            elif c < 88:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '='
            elif c < 94:
                ch = '-'
            elif c < 95:
                ch = ':'
            elif c < 96:
                ch = '='
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '+'
            elif c < 99:
                ch = '*'
            else:
                ch = '#'
        elif r == 51:
            if c < 2:
                ch = '@'
            elif c < 3:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 12:
                ch = '='
            elif c < 14:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 52:
                ch = '*'
            elif c < 53:
                ch = '='
            elif c < 54:
                ch = '-'
            elif c < 57:
                ch = '+'
            elif c < 58:
                ch = '-'
            elif c < 73:
                ch = '.'
            elif c < 75:
                ch = ':'
            elif c < 78:
                ch = '='
            elif c < 81:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 92:
                ch = '+'
            elif c < 94:
                ch = '='
            elif c < 95:
                ch = '-'
            elif c < 96:
                ch = ':'
            elif c < 97:
                ch = '+'
            elif c < 99:
                ch = '*'
            else:
                ch = '%'
        elif r == 52:
            if c < 2:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 12:
                ch = '='
            elif c < 14:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 35:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 52:
                ch = '#'
            elif c < 53:
                ch = '*'
            elif c < 55:
                ch = '-'
            elif c < 56:
                ch = '+'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 60:
                ch = ':'
            elif c < 73:
                ch = '.'
            elif c < 75:
                ch = ':'
            elif c < 77:
                ch = '='
            elif c < 80:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 94:
                ch = '+'
            elif c < 96:
                ch = '='
            elif c < 97:
                ch = '-'
            elif c < 98:
                ch = '#'
            elif c < 99:
                ch = '*'
            else:
                ch = '#'
        elif r == 53:
            if c < 2:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 14:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '%'
            elif c < 36:
                ch = '@'
            elif c < 42:
                ch = '%'
            elif c < 53:
                ch = '#'
            elif c < 54:
                ch = '*'
            elif c < 55:
                ch = '='
            elif c < 56:
                ch = '-'
            elif c < 57:
                ch = '+'
            elif c < 58:
                ch = '*'
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = ':'
            elif c < 73:
                ch = '.'
            elif c < 74:
                ch = ':'
            elif c < 75:
                ch = '-'
            elif c < 77:
                ch = '='
            elif c < 80:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 96:
                ch = '+'
            elif c < 97:
                ch = '-'
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '#'
            else:
                ch = '%'
        elif r == 54:
            if c < 1:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 14:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 55:
                ch = '#'
            elif c < 56:
                ch = '+'
            elif c < 57:
                ch = '-'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 61:
                ch = '='
            elif c < 62:
                ch = ':'
            elif c < 73:
                ch = '.'
            elif c < 74:
                ch = '-'
            elif c < 76:
                ch = '='
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '*'
            elif c < 96:
                ch = '+'
            elif c < 97:
                ch = '='
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '%'
            else:
                ch = '@'
        elif r == 55:
            if c < 2:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 13:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 39:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 56:
                ch = '#'
            elif c < 57:
                ch = '+'
            elif c < 58:
                ch = '='
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '='
            elif c < 63:
                ch = ':'
            elif c < 72:
                ch = '.'
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 77:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 92:
                ch = '+'
            elif c < 93:
                ch = '='
            elif c < 97:
                ch = '+'
            elif c < 98:
                ch = '#'
            else:
                ch = '@'
        elif r == 56:
            if c < 2:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 59:
                ch = '='
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = ':'
            elif c < 72:
                ch = '.'
            elif c < 73:
                ch = '-'
            elif c < 74:
                ch = '='
            elif c < 76:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 87:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 96:
                ch = '+'
            elif c < 97:
                ch = '#'
            elif c < 98:
                ch = '%'
            else:
                ch = '@'
        elif r == 57:
            if c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 41:
                ch = '@'
            elif c < 48:
                ch = '%'
            elif c < 58:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '-'
            elif c < 71:
                ch = '.'
            elif c < 72:
                ch = ':'
            elif c < 73:
                ch = '-'
            elif c < 75:
                ch = '+'
            elif c < 86:
                ch = '*'
            elif c < 87:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 96:
                ch = '+'
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '#'
            else:
                ch = '%'
        elif r == 58:
            if c < 1:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 17:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 48:
                ch = '%'
            elif c < 59:
                ch = '#'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 65:
                ch = '*'
            elif c < 66:
                ch = '='
            elif c < 67:
                ch = '-'
            elif c < 71:
                ch = ':'
            elif c < 72:
                ch = '-'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '+'
            elif c < 96:
                ch = '*'
            else:
                ch = '#'
        elif r == 59:
            if c < 3:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 61:
                ch = '*'
            elif c < 62:
                ch = '+'
            elif c < 66:
                ch = '#'
            elif c < 93:
                ch = '*'
            elif c < 95:
                ch = '+'
            elif c < 96:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 99:
                ch = '*'
            else:
                ch = '+'
        elif r == 60:
            if c < 1:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 16:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 51:
                ch = '%'
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = '*'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '#'
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '%'
            elif c < 96:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '#'
            else:
                ch = '+'
        elif r == 61:
            if c < 3:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 15:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '+'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 36:
                ch = '@'
            elif c < 37:
                ch = '%'
            elif c < 48:
                ch = '@'
            elif c < 56:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 75:
                ch = '#'
            elif c < 77:
                ch = '*'
            elif c < 79:
                ch = '#'
            elif c < 91:
                ch = '*'
            elif c < 92:
                ch = '+'
            elif c < 93:
                ch = '*'
            elif c < 94:
                ch = '#'
            elif c < 96:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 99:
                ch = '*'
            else:
                ch = '+'
        elif r == 62:
            if c < 6:
                ch = '*'
            elif c < 7:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 9:
                ch = '@'
            elif c < 10:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 16:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 26:
                ch = '@'
            elif c < 27:
                ch = '%'
            elif c < 35:
                ch = '@'
            elif c < 38:
                ch = '%'
            elif c < 50:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '*'
            elif c < 80:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '#'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '*'
            elif c < 93:
                ch = '#'
            elif c < 96:
                ch = '@'
            elif c < 97:
                ch = '#'
            elif c < 99:
                ch = '*'
            else:
                ch = '+'
        elif r == 63:
            if c < 9:
                ch = '*'
            elif c < 10:
                ch = '%'
            elif c < 12:
                ch = '@'
            elif c < 13:
                ch = '%'
            elif c < 14:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 41:
                ch = '%'
            elif c < 51:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '*'
            elif c < 93:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 97:
                ch = '#'
            elif c < 99:
                ch = '*'
            else:
                ch = '+'
        elif r == 64:
            if c < 4:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 11:
                ch = '*'
            elif c < 12:
                ch = '#'
            elif c < 19:
                ch = '@'
            elif c < 22:
                ch = '%'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 38:
                ch = '%'
            elif c < 41:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 67:
                ch = '*'
            elif c < 88:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '*'
            elif c < 95:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '#'
            else:
                ch = '*'
        elif r == 65:
            if c < 5:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 21:
                ch = '@'
            elif c < 22:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 27:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 41:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 66:
                ch = '%'
            elif c < 86:
                ch = '#'
            elif c < 88:
                ch = '*'
            elif c < 91:
                ch = '='
            elif c < 92:
                ch = '*'
            elif c < 94:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '#'
            else:
                ch = '*'
        elif r == 66:
            if c < 3:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 22:
                ch = '@'
            elif c < 23:
                ch = '%'
            elif c < 27:
                ch = '#'
            elif c < 28:
                ch = '%'
            elif c < 30:
                ch = '@'
            elif c < 31:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 46:
                ch = '%'
            elif c < 48:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '*'
            elif c < 84:
                ch = '#'
            elif c < 86:
                ch = '*'
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '-'
            elif c < 90:
                ch = '='
            elif c < 91:
                ch = '-'
            elif c < 92:
                ch = '*'
            elif c < 95:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 99:
                ch = '#'
            else:
                ch = '*'
        elif r == 67:
            if c < 3:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 10:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 16:
                ch = '@'
            elif c < 18:
                ch = '%'
            elif c < 22:
                ch = '@'
            elif c < 26:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 43:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 84:
                ch = '+'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 89:
                ch = '='
            elif c < 90:
                ch = '-'
            elif c < 91:
                ch = '='
            elif c < 92:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 96:
                ch = '%'
            else:
                ch = '#'
        elif r == 68:
            if c < 2:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 11:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 23:
                ch = '@'
            elif c < 26:
                ch = '%'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 46:
                ch = '%'
            elif c < 48:
                ch = '@'
            elif c < 49:
                ch = '%'
            elif c < 52:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 84:
                ch = '-'
            elif c < 85:
                ch = '+'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '-'
            elif c < 91:
                ch = '+'
            elif c < 96:
                ch = '@'
            elif c < 97:
                ch = '%'
            else:
                ch = '#'
        elif r == 69:
            if c < 5:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 17:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 25:
                ch = '@'
            elif c < 27:
                ch = '%'
            elif c < 30:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 49:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 68:
                ch = '@'
            elif c < 72:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '-'
            elif c < 91:
                ch = '*'
            elif c < 96:
                ch = '@'
            elif c < 98:
                ch = '%'
            else:
                ch = '#'
        elif r == 70:
            if c < 3:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 13:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 20:
                ch = '@'
            elif c < 21:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '%'
            elif c < 26:
                ch = '@'
            elif c < 28:
                ch = '%'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 31:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 51:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 73:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 84:
                ch = '='
            elif c < 85:
                ch = '+'
            elif c < 87:
                ch = '='
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '='
            elif c < 91:
                ch = '#'
            elif c < 96:
                ch = '@'
            elif c < 98:
                ch = '%'
            else:
                ch = '#'
        elif r == 71:
            if c < 1:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 22:
                ch = '@'
            elif c < 25:
                ch = '%'
            elif c < 26:
                ch = '@'
            elif c < 37:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 48:
                ch = '%'
            elif c < 52:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 68:
                ch = '@'
            elif c < 74:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 87:
                ch = '='
            elif c < 88:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 99:
                ch = '%'
            else:
                ch = '#'
        elif r == 72:
            if c < 1:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 24:
                ch = '@'
            elif c < 25:
                ch = '%'
            elif c < 28:
                ch = '@'
            elif c < 30:
                ch = '%'
            elif c < 35:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 46:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 68:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '#'
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '#'
            elif c < 99:
                ch = '%'
            else:
                ch = '#'
        elif r == 73:
            if c < 1:
                ch = '+'
            elif c < 11:
                ch = '*'
            elif c < 12:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 24:
                ch = '@'
            elif c < 25:
                ch = '%'
            elif c < 29:
                ch = '@'
            elif c < 31:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 46:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 84:
                ch = '+'
            elif c < 85:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 88:
                ch = '*'
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '#'
            else:
                ch = '%'
        elif r == 74:
            if c < 9:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 25:
                ch = '@'
            elif c < 28:
                ch = '%'
            elif c < 30:
                ch = '@'
            elif c < 32:
                ch = '%'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '#'
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '#'
            else:
                ch = '%'
        elif r == 75:
            if c < 1:
                ch = '#'
            elif c < 8:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 27:
                ch = '@'
            elif c < 28:
                ch = '%'
            elif c < 31:
                ch = '@'
            elif c < 33:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 64:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 83:
                ch = '+'
            elif c < 85:
                ch = '*'
            elif c < 86:
                ch = '='
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '#'
            else:
                ch = '%'
        elif r == 76:
            if c < 8:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 16:
                ch = '@'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '+'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 31:
                ch = '@'
            elif c < 33:
                ch = '%'
            elif c < 40:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 49:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 69:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '*'
            elif c < 82:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '*'
            elif c < 89:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 93:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 99:
                ch = '#'
            else:
                ch = '%'
        elif r == 77:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 15:
                ch = '@'
            elif c < 16:
                ch = '%'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 27:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 34:
                ch = '%'
            elif c < 41:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 51:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '*'
            elif c < 89:
                ch = '#'
            elif c < 93:
                ch = '%'
            else:
                ch = '#'
        elif r == 78:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '+'
            elif c < 4:
                ch = '-'
            elif c < 6:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 16:
                ch = '*'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 21:
                ch = '+'
            elif c < 23:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 34:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 53:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 66:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '*'
            elif c < 89:
                ch = '#'
            elif c < 93:
                ch = '%'
            else:
                ch = '#'
        elif r == 79:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 4:
                ch = '='
            elif c < 5:
                ch = '-'
            elif c < 8:
                ch = '+'
            elif c < 11:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 34:
                ch = '@'
            elif c < 35:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 43:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 64:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '*'
            elif c < 89:
                ch = '#'
            elif c < 94:
                ch = '%'
            else:
                ch = '#'
        elif r == 80:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 7:
                ch = '='
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 22:
                ch = '-'
            elif c < 23:
                ch = '*'
            elif c < 25:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 35:
                ch = '@'
            elif c < 36:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 45:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 62:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 76:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '#'
            elif c < 95:
                ch = '%'
            else:
                ch = '#'
        elif r == 81:
            if c < 5:
                ch = '#'
            elif c < 8:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 23:
                ch = '+'
            elif c < 24:
                ch = '#'
            elif c < 27:
                ch = '@'
            elif c < 29:
                ch = '%'
            elif c < 30:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 37:
                ch = '%'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '#'
            elif c < 95:
                ch = '%'
            elif c < 97:
                ch = '#'
            elif c < 98:
                ch = '*'
            else:
                ch = '#'
        elif r == 82:
            if c < 5:
                ch = '*'
            elif c < 7:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 19:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 30:
                ch = '@'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 36:
                ch = '@'
            elif c < 41:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 71:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 90:
                ch = '#'
            elif c < 95:
                ch = '%'
            elif c < 98:
                ch = '#'
            else:
                ch = '*'
        elif r == 83:
            if c < 7:
                ch = '='
            elif c < 8:
                ch = '-'
            elif c < 9:
                ch = '='
            elif c < 10:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 24:
                ch = '@'
            elif c < 27:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 35:
                ch = '%'
            elif c < 38:
                ch = '@'
            elif c < 42:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 47:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 52:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 91:
                ch = '#'
            elif c < 95:
                ch = '%'
            elif c < 99:
                ch = '#'
            else:
                ch = '+'
        elif r == 84:
            if c < 3:
                ch = ':'
            elif c < 4:
                ch = '-'
            elif c < 5:
                ch = ':'
            elif c < 6:
                ch = '-'
            elif c < 9:
                ch = ':'
            elif c < 10:
                ch = '='
            elif c < 12:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 17:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 27:
                ch = '%'
            elif c < 35:
                ch = '@'
            elif c < 36:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 50:
                ch = '#'
            elif c < 70:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 86:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 95:
                ch = '%'
            elif c < 99:
                ch = '#'
            else:
                ch = '*'
        else:
            ch = " "
        line = line + ch
        c = c + 1
    print(line)
    r = r + 1

print()
print("IRON MAN - Robert Downey Jr.")