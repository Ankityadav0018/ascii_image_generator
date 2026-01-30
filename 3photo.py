"""
LPU Project 1: ASCII Art - Iron Man (Full If-Else Loop)

"""

rows = 153
cols = 180

r = 0
while r < rows:
    line = ""
    c = 0
    while c < cols:
        if r == 0:
            if c < 6:
                ch = '%'
            elif c < 14:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 16:
                ch = '+'
            elif c < 17:
                ch = '-'
            elif c < 18:
                ch = '='
            elif c < 20:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 24:
                ch = '*'
            elif c < 25:
                ch = '#'
            elif c < 26:
                ch = '*'
            elif c < 28:
                ch = '+'
            elif c < 29:
                ch = '*'
            elif c < 32:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 71:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '@'
            elif c < 101:
                ch = '%'
            elif c < 107:
                ch = '#'
            elif c < 121:
                ch = '%'
            elif c < 126:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 130:
                ch = '@'
            elif c < 135:
                ch = '%'
            elif c < 143:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 157:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 176:
                ch = '@'
            elif c < 178:
                ch = '%'
            else:
                ch = '@'
        elif r == 1:
            if c < 7:
                ch = '%'
            elif c < 16:
                ch = '#'
            elif c < 17:
                ch = '+'
            elif c < 18:
                ch = '-'
            elif c < 19:
                ch = '='
            elif c < 21:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 24:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 30:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 74:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 102:
                ch = '%'
            elif c < 108:
                ch = '#'
            elif c < 120:
                ch = '%'
            elif c < 131:
                ch = '@'
            elif c < 137:
                ch = '%'
            elif c < 139:
                ch = '#'
            elif c < 141:
                ch = '%'
            elif c < 142:
                ch = '#'
            elif c < 146:
                ch = '%'
            elif c < 149:
                ch = '@'
            elif c < 150:
                ch = '%'
            elif c < 151:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 156:
                ch = '*'
            elif c < 157:
                ch = '#'
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 166:
                ch = '%'
            else:
                ch = '@'
        elif r == 2:
            if c < 9:
                ch = '%'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '-'
            elif c < 20:
                ch = '='
            elif c < 21:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 24:
                ch = '-'
            elif c < 25:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 74:
                ch = '@'
            elif c < 103:
                ch = '%'
            elif c < 108:
                ch = '#'
            elif c < 118:
                ch = '%'
            elif c < 131:
                ch = '@'
            elif c < 138:
                ch = '%'
            elif c < 140:
                ch = '#'
            elif c < 141:
                ch = '%'
            elif c < 143:
                ch = '#'
            elif c < 150:
                ch = '%'
            elif c < 152:
                ch = '#'
            elif c < 155:
                ch = '%'
            elif c < 159:
                ch = '#'
            elif c < 166:
                ch = '%'
            else:
                ch = '@'
        elif r == 3:
            if c < 11:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 21:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 26:
                ch = '+'
            elif c < 35:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 74:
                ch = '@'
            elif c < 104:
                ch = '%'
            elif c < 110:
                ch = '#'
            elif c < 117:
                ch = '%'
            elif c < 134:
                ch = '@'
            elif c < 140:
                ch = '%'
            elif c < 141:
                ch = '#'
            elif c < 143:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 148:
                ch = '%'
            elif c < 149:
                ch = '#'
            elif c < 166:
                ch = '%'
            else:
                ch = '@'
        elif r == 4:
            if c < 12:
                ch = '%'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 22:
                ch = '='
            elif c < 23:
                ch = '+'
            elif c < 24:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 26:
                ch = ':'
            elif c < 27:
                ch = '+'
            elif c < 35:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 106:
                ch = '%'
            elif c < 107:
                ch = '#'
            elif c < 109:
                ch = '*'
            elif c < 111:
                ch = '#'
            elif c < 116:
                ch = '%'
            elif c < 135:
                ch = '@'
            elif c < 141:
                ch = '%'
            elif c < 142:
                ch = '#'
            elif c < 143:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 156:
                ch = '%'
            elif c < 157:
                ch = '@'
            elif c < 167:
                ch = '%'
            else:
                ch = '@'
        elif r == 5:
            if c < 2:
                ch = '@'
            elif c < 7:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 11:
                ch = '%'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '='
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '-'
            elif c < 27:
                ch = ':'
            elif c < 28:
                ch = '+'
            elif c < 37:
                ch = '#'
            elif c < 55:
                ch = '%'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 62:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '@'
            elif c < 107:
                ch = '%'
            elif c < 111:
                ch = '#'
            elif c < 117:
                ch = '%'
            elif c < 118:
                ch = '@'
            elif c < 120:
                ch = '%'
            elif c < 136:
                ch = '@'
            elif c < 142:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 148:
                ch = '%'
            elif c < 152:
                ch = '@'
            elif c < 153:
                ch = '%'
            elif c < 154:
                ch = '@'
            elif c < 155:
                ch = '%'
            elif c < 156:
                ch = '@'
            elif c < 168:
                ch = '%'
            else:
                ch = '@'
        elif r == 6:
            if c < 2:
                ch = '@'
            elif c < 7:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 13:
                ch = '%'
            elif c < 22:
                ch = '#'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 26:
                ch = '+'
            elif c < 28:
                ch = '-'
            elif c < 29:
                ch = '+'
            elif c < 38:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 61:
                ch = '@'
            elif c < 62:
                ch = '%'
            elif c < 78:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 93:
                ch = '#'
            elif c < 97:
                ch = '%'
            elif c < 99:
                ch = '#'
            elif c < 100:
                ch = '%'
            elif c < 103:
                ch = '#'
            elif c < 108:
                ch = '%'
            elif c < 113:
                ch = '#'
            elif c < 120:
                ch = '%'
            elif c < 135:
                ch = '@'
            elif c < 142:
                ch = '%'
            elif c < 147:
                ch = '#'
            elif c < 149:
                ch = '%'
            elif c < 152:
                ch = '@'
            elif c < 153:
                ch = '%'
            elif c < 157:
                ch = '@'
            elif c < 162:
                ch = '%'
            elif c < 166:
                ch = '#'
            elif c < 169:
                ch = '%'
            else:
                ch = '@'
        elif r == 7:
            if c < 2:
                ch = '@'
            elif c < 12:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '*'
            elif c < 27:
                ch = '+'
            elif c < 28:
                ch = '='
            elif c < 29:
                ch = '-'
            elif c < 30:
                ch = '+'
            elif c < 39:
                ch = '#'
            elif c < 53:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 68:
                ch = '%'
            elif c < 70:
                ch = '@'
            elif c < 72:
                ch = '%'
            elif c < 73:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '*'
            elif c < 80:
                ch = '+'
            elif c < 88:
                ch = '#'
            elif c < 91:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 97:
                ch = '*'
            elif c < 101:
                ch = '+'
            elif c < 102:
                ch = '*'
            elif c < 104:
                ch = '+'
            elif c < 105:
                ch = '*'
            elif c < 106:
                ch = '+'
            elif c < 107:
                ch = '*'
            elif c < 110:
                ch = '#'
            elif c < 112:
                ch = '*'
            elif c < 114:
                ch = '#'
            elif c < 119:
                ch = '%'
            elif c < 120:
                ch = '@'
            elif c < 122:
                ch = '%'
            elif c < 136:
                ch = '@'
            elif c < 143:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 145:
                ch = '*'
            elif c < 148:
                ch = '#'
            elif c < 150:
                ch = '%'
            elif c < 159:
                ch = '@'
            elif c < 162:
                ch = '%'
            elif c < 164:
                ch = '#'
            elif c < 169:
                ch = '%'
            else:
                ch = '@'
        elif r == 8:
            if c < 3:
                ch = '@'
            elif c < 14:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '+'
            elif c < 26:
                ch = '='
            elif c < 27:
                ch = '*'
            elif c < 28:
                ch = '+'
            elif c < 30:
                ch = '='
            elif c < 31:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 55:
                ch = '%'
            elif c < 64:
                ch = '@'
            elif c < 66:
                ch = '%'
            elif c < 68:
                ch = '#'
            elif c < 69:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 72:
                ch = '+'
            elif c < 75:
                ch = '#'
            elif c < 76:
                ch = '+'
            elif c < 77:
                ch = '='
            elif c < 79:
                ch = '-'
            elif c < 82:
                ch = '+'
            elif c < 84:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '='
            elif c < 89:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 94:
                ch = '+'
            elif c < 96:
                ch = '='
            elif c < 98:
                ch = '+'
            elif c < 103:
                ch = '*'
            elif c < 105:
                ch = '#'
            elif c < 106:
                ch = '*'
            elif c < 107:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 115:
                ch = '*'
            elif c < 116:
                ch = '#'
            elif c < 120:
                ch = '%'
            elif c < 138:
                ch = '@'
            elif c < 143:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 145:
                ch = '%'
            elif c < 149:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 158:
                ch = '@'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 9:
            if c < 4:
                ch = '@'
            elif c < 16:
                ch = '%'
            elif c < 25:
                ch = '#'
            elif c < 27:
                ch = '+'
            elif c < 28:
                ch = '*'
            elif c < 30:
                ch = '+'
            elif c < 31:
                ch = '='
            elif c < 32:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 52:
                ch = '#'
            elif c < 55:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 66:
                ch = '#'
            elif c < 69:
                ch = '+'
            elif c < 70:
                ch = '='
            elif c < 72:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 77:
                ch = '+'
            elif c < 78:
                ch = '='
            elif c < 79:
                ch = '+'
            elif c < 80:
                ch = '='
            elif c < 82:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 93:
                ch = '#'
            elif c < 110:
                ch = '*'
            elif c < 112:
                ch = '+'
            elif c < 115:
                ch = '*'
            elif c < 116:
                ch = '+'
            elif c < 118:
                ch = '*'
            elif c < 120:
                ch = '#'
            elif c < 122:
                ch = '%'
            elif c < 128:
                ch = '@'
            elif c < 130:
                ch = '%'
            elif c < 139:
                ch = '@'
            elif c < 146:
                ch = '%'
            elif c < 148:
                ch = '#'
            elif c < 149:
                ch = '%'
            elif c < 150:
                ch = '#'
            elif c < 154:
                ch = '%'
            elif c < 159:
                ch = '@'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 10:
            if c < 5:
                ch = '@'
            elif c < 17:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 27:
                ch = '*'
            elif c < 28:
                ch = '='
            elif c < 29:
                ch = '*'
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '='
            elif c < 33:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 51:
                ch = '*'
            elif c < 52:
                ch = '+'
            elif c < 53:
                ch = '%'
            elif c < 54:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 67:
                ch = '+'
            elif c < 71:
                ch = '='
            elif c < 72:
                ch = '-'
            elif c < 73:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 78:
                ch = '*'
            elif c < 79:
                ch = '#'
            elif c < 81:
                ch = '*'
            elif c < 83:
                ch = '#'
            elif c < 86:
                ch = '*'
            elif c < 93:
                ch = '#'
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '#'
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 102:
                ch = '*'
            elif c < 110:
                ch = '#'
            elif c < 111:
                ch = '*'
            elif c < 114:
                ch = '+'
            elif c < 116:
                ch = '#'
            elif c < 117:
                ch = '*'
            elif c < 119:
                ch = '+'
            elif c < 121:
                ch = '*'
            elif c < 122:
                ch = '#'
            elif c < 124:
                ch = '%'
            elif c < 129:
                ch = '@'
            elif c < 131:
                ch = '%'
            elif c < 139:
                ch = '@'
            elif c < 147:
                ch = '%'
            elif c < 149:
                ch = '#'
            elif c < 156:
                ch = '%'
            elif c < 160:
                ch = '@'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 11:
            if c < 5:
                ch = '@'
            elif c < 19:
                ch = '%'
            elif c < 27:
                ch = '#'
            elif c < 28:
                ch = '*'
            elif c < 29:
                ch = '='
            elif c < 30:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 43:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 61:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '='
            elif c < 74:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 96:
                ch = '#'
            elif c < 99:
                ch = '%'
            elif c < 104:
                ch = '#'
            elif c < 107:
                ch = '%'
            elif c < 108:
                ch = '#'
            elif c < 110:
                ch = '*'
            elif c < 111:
                ch = '#'
            elif c < 113:
                ch = '+'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '%'
            elif c < 118:
                ch = '*'
            elif c < 120:
                ch = '='
            elif c < 121:
                ch = '+'
            elif c < 122:
                ch = '*'
            elif c < 123:
                ch = '#'
            elif c < 131:
                ch = '%'
            elif c < 132:
                ch = '#'
            elif c < 139:
                ch = '@'
            elif c < 148:
                ch = '%'
            elif c < 150:
                ch = '#'
            elif c < 158:
                ch = '%'
            elif c < 160:
                ch = '@'
            elif c < 167:
                ch = '%'
            elif c < 168:
                ch = '#'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 12:
            if c < 6:
                ch = '@'
            elif c < 20:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '*'
            elif c < 30:
                ch = '='
            elif c < 31:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 44:
                ch = '#'
            elif c < 57:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 61:
                ch = '%'
            elif c < 62:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '='
            elif c < 68:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 73:
                ch = '#'
            elif c < 74:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 100:
                ch = '%'
            elif c < 102:
                ch = '#'
            elif c < 103:
                ch = '%'
            elif c < 104:
                ch = '#'
            elif c < 108:
                ch = '%'
            elif c < 111:
                ch = '#'
            elif c < 114:
                ch = '*'
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '#'
            elif c < 118:
                ch = '*'
            elif c < 119:
                ch = '='
            elif c < 120:
                ch = '-'
            elif c < 122:
                ch = '+'
            elif c < 123:
                ch = '*'
            elif c < 124:
                ch = '#'
            elif c < 132:
                ch = '%'
            elif c < 133:
                ch = '#'
            elif c < 134:
                ch = '%'
            elif c < 143:
                ch = '@'
            elif c < 149:
                ch = '%'
            elif c < 150:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 161:
                ch = '%'
            elif c < 163:
                ch = '@'
            elif c < 164:
                ch = '%'
            elif c < 166:
                ch = '#'
            elif c < 173:
                ch = '%'
            else:
                ch = '@'
        elif r == 13:
            if c < 1:
                ch = '%'
            elif c < 3:
                ch = '@'
            elif c < 4:
                ch = '%'
            elif c < 7:
                ch = '@'
            elif c < 22:
                ch = '%'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '*'
            elif c < 31:
                ch = '='
            elif c < 36:
                ch = '+'
            elif c < 45:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 62:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 64:
                ch = '*'
            elif c < 66:
                ch = '='
            elif c < 67:
                ch = '+'
            elif c < 70:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 78:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 83:
                ch = '#'
            elif c < 95:
                ch = '%'
            elif c < 96:
                ch = '@'
            elif c < 98:
                ch = '%'
            elif c < 99:
                ch = '@'
            elif c < 105:
                ch = '%'
            elif c < 106:
                ch = '@'
            elif c < 111:
                ch = '%'
            elif c < 115:
                ch = '#'
            elif c < 116:
                ch = '*'
            elif c < 117:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 120:
                ch = '='
            elif c < 123:
                ch = '+'
            elif c < 124:
                ch = '#'
            elif c < 126:
                ch = '%'
            elif c < 129:
                ch = '#'
            elif c < 133:
                ch = '%'
            elif c < 134:
                ch = '#'
            elif c < 135:
                ch = '%'
            elif c < 145:
                ch = '@'
            elif c < 150:
                ch = '%'
            elif c < 152:
                ch = '#'
            elif c < 154:
                ch = '%'
            elif c < 155:
                ch = '#'
            elif c < 156:
                ch = '%'
            elif c < 157:
                ch = '@'
            elif c < 158:
                ch = '%'
            elif c < 162:
                ch = '@'
            elif c < 172:
                ch = '%'
            else:
                ch = '@'
        elif r == 14:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '@'
            elif c < 4:
                ch = '%'
            elif c < 7:
                ch = '@'
            elif c < 23:
                ch = '%'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 37:
                ch = '+'
            elif c < 45:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 62:
                ch = '%'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '='
            elif c < 66:
                ch = '+'
            elif c < 69:
                ch = '*'
            elif c < 71:
                ch = '#'
            elif c < 75:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 84:
                ch = '%'
            elif c < 88:
                ch = '@'
            elif c < 90:
                ch = '%'
            elif c < 93:
                ch = '@'
            elif c < 95:
                ch = '%'
            elif c < 100:
                ch = '@'
            elif c < 101:
                ch = '%'
            elif c < 107:
                ch = '@'
            elif c < 108:
                ch = '%'
            elif c < 109:
                ch = '@'
            elif c < 111:
                ch = '%'
            elif c < 112:
                ch = '#'
            elif c < 113:
                ch = '%'
            elif c < 115:
                ch = '#'
            elif c < 116:
                ch = '*'
            elif c < 117:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 122:
                ch = '+'
            elif c < 123:
                ch = '='
            elif c < 127:
                ch = '*'
            elif c < 128:
                ch = '+'
            elif c < 129:
                ch = '*'
            elif c < 130:
                ch = '#'
            elif c < 134:
                ch = '%'
            elif c < 135:
                ch = '#'
            elif c < 136:
                ch = '%'
            elif c < 148:
                ch = '@'
            elif c < 151:
                ch = '%'
            elif c < 153:
                ch = '#'
            elif c < 155:
                ch = '%'
            elif c < 157:
                ch = '#'
            elif c < 159:
                ch = '%'
            elif c < 162:
                ch = '@'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 15:
            if c < 1:
                ch = '%'
            elif c < 2:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 38:
                ch = '+'
            elif c < 45:
                ch = '#'
            elif c < 60:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 62:
                ch = '+'
            elif c < 63:
                ch = '='
            elif c < 64:
                ch = '+'
            elif c < 66:
                ch = '*'
            elif c < 70:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 74:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 111:
                ch = '@'
            elif c < 113:
                ch = '%'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '+'
            elif c < 120:
                ch = '='
            elif c < 126:
                ch = '+'
            elif c < 127:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '#'
            elif c < 135:
                ch = '%'
            elif c < 136:
                ch = '*'
            elif c < 137:
                ch = '%'
            elif c < 149:
                ch = '@'
            elif c < 152:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 156:
                ch = '%'
            elif c < 158:
                ch = '#'
            elif c < 161:
                ch = '%'
            elif c < 162:
                ch = '@'
            elif c < 167:
                ch = '%'
            else:
                ch = '@'
        elif r == 16:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 33:
                ch = '#'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 39:
                ch = '+'
            elif c < 44:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 60:
                ch = '*'
            elif c < 62:
                ch = '+'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '#'
            elif c < 68:
                ch = '%'
            elif c < 69:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 111:
                ch = '@'
            elif c < 113:
                ch = '%'
            elif c < 114:
                ch = '@'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '+'
            elif c < 120:
                ch = '='
            elif c < 123:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '='
            elif c < 131:
                ch = '#'
            elif c < 136:
                ch = '%'
            elif c < 137:
                ch = '*'
            elif c < 138:
                ch = '#'
            elif c < 148:
                ch = '@'
            elif c < 154:
                ch = '%'
            elif c < 155:
                ch = '#'
            elif c < 156:
                ch = '%'
            elif c < 159:
                ch = '#'
            elif c < 162:
                ch = '%'
            elif c < 163:
                ch = '@'
            elif c < 167:
                ch = '%'
            else:
                ch = '@'
        elif r == 17:
            if c < 3:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 24:
                ch = '%'
            elif c < 34:
                ch = '#'
            elif c < 37:
                ch = '+'
            elif c < 38:
                ch = '='
            elif c < 40:
                ch = '+'
            elif c < 47:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 59:
                ch = '#'
            elif c < 61:
                ch = '='
            elif c < 62:
                ch = '*'
            elif c < 65:
                ch = '#'
            elif c < 69:
                ch = '%'
            elif c < 114:
                ch = '@'
            elif c < 115:
                ch = '#'
            elif c < 116:
                ch = '*'
            elif c < 117:
                ch = '%'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 120:
                ch = '+'
            elif c < 125:
                ch = '#'
            elif c < 127:
                ch = '*'
            elif c < 128:
                ch = '#'
            elif c < 129:
                ch = '*'
            elif c < 131:
                ch = '='
            elif c < 132:
                ch = '#'
            elif c < 137:
                ch = '%'
            elif c < 138:
                ch = '*'
            elif c < 139:
                ch = '#'
            elif c < 149:
                ch = '@'
            elif c < 154:
                ch = '%'
            elif c < 160:
                ch = '#'
            elif c < 167:
                ch = '%'
            elif c < 168:
                ch = '@'
            elif c < 170:
                ch = '%'
            else:
                ch = '@'
        elif r == 18:
            if c < 4:
                ch = '%'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 35:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '='
            elif c < 41:
                ch = '*'
            elif c < 48:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 60:
                ch = '='
            elif c < 62:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 69:
                ch = '%'
            elif c < 115:
                ch = '@'
            elif c < 116:
                ch = '*'
            elif c < 117:
                ch = '#'
            elif c < 118:
                ch = '%'
            elif c < 119:
                ch = '#'
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = '#'
            elif c < 122:
                ch = '%'
            elif c < 126:
                ch = '#'
            elif c < 129:
                ch = '*'
            elif c < 130:
                ch = '='
            elif c < 131:
                ch = ':'
            elif c < 132:
                ch = '+'
            elif c < 138:
                ch = '%'
            elif c < 139:
                ch = '*'
            elif c < 140:
                ch = '#'
            elif c < 148:
                ch = '@'
            elif c < 155:
                ch = '%'
            elif c < 164:
                ch = '#'
            elif c < 170:
                ch = '%'
            else:
                ch = '@'
        elif r == 19:
            if c < 4:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 24:
                ch = '%'
            elif c < 36:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '+'
            elif c < 40:
                ch = '='
            elif c < 42:
                ch = '*'
            elif c < 50:
                ch = '#'
            elif c < 57:
                ch = '%'
            elif c < 58:
                ch = '*'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 90:
                ch = '@'
            elif c < 92:
                ch = '%'
            elif c < 115:
                ch = '@'
            elif c < 116:
                ch = '%'
            elif c < 117:
                ch = '*'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '%'
            elif c < 121:
                ch = '#'
            elif c < 122:
                ch = '%'
            elif c < 127:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = ':'
            elif c < 132:
                ch = '-'
            elif c < 133:
                ch = '#'
            elif c < 139:
                ch = '%'
            elif c < 140:
                ch = '#'
            elif c < 141:
                ch = '*'
            elif c < 142:
                ch = '%'
            elif c < 147:
                ch = '@'
            elif c < 156:
                ch = '%'
            elif c < 157:
                ch = '#'
            elif c < 158:
                ch = '*'
            elif c < 164:
                ch = '#'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 20:
            if c < 3:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 8:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 14:
                ch = '#'
            elif c < 26:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 40:
                ch = '*'
            elif c < 41:
                ch = '='
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '*'
            elif c < 52:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '%'
            elif c < 73:
                ch = '@'
            elif c < 76:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 94:
                ch = '*'
            elif c < 96:
                ch = '#'
            elif c < 98:
                ch = '%'
            elif c < 100:
                ch = '#'
            elif c < 102:
                ch = '*'
            elif c < 105:
                ch = '#'
            elif c < 106:
                ch = '%'
            elif c < 109:
                ch = '#'
            elif c < 114:
                ch = '%'
            elif c < 116:
                ch = '@'
            elif c < 117:
                ch = '%'
            elif c < 118:
                ch = '#'
            elif c < 124:
                ch = '%'
            elif c < 125:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '='
            elif c < 132:
                ch = ':'
            elif c < 133:
                ch = '*'
            elif c < 140:
                ch = '%'
            elif c < 141:
                ch = '#'
            elif c < 142:
                ch = '*'
            elif c < 143:
                ch = '%'
            elif c < 147:
                ch = '@'
            elif c < 157:
                ch = '%'
            elif c < 158:
                ch = '#'
            elif c < 159:
                ch = '*'
            elif c < 164:
                ch = '#'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 21:
            if c < 4:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 13:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 28:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 42:
                ch = '='
            elif c < 43:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '-'
            elif c < 61:
                ch = '+'
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 64:
                ch = '#'
            elif c < 66:
                ch = '%'
            elif c < 69:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 71:
                ch = '@'
            elif c < 72:
                ch = '%'
            elif c < 74:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 97:
                ch = '+'
            elif c < 99:
                ch = '*'
            elif c < 104:
                ch = '+'
            elif c < 113:
                ch = '*'
            elif c < 115:
                ch = '#'
            elif c < 119:
                ch = '%'
            elif c < 122:
                ch = '@'
            elif c < 124:
                ch = '%'
            elif c < 125:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 131:
                ch = '='
            elif c < 132:
                ch = '-'
            elif c < 133:
                ch = '='
            elif c < 134:
                ch = '#'
            elif c < 141:
                ch = '%'
            elif c < 142:
                ch = '#'
            elif c < 143:
                ch = '*'
            elif c < 144:
                ch = '%'
            elif c < 147:
                ch = '@'
            elif c < 156:
                ch = '%'
            elif c < 159:
                ch = '#'
            elif c < 161:
                ch = '*'
            elif c < 165:
                ch = '#'
            elif c < 171:
                ch = '%'
            else:
                ch = '@'
        elif r == 22:
            if c < 3:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 10:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 40:
                ch = '#'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '='
            elif c < 44:
                ch = '+'
            elif c < 45:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 59:
                ch = '='
            elif c < 60:
                ch = '+'
            elif c < 61:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 66:
                ch = '%'
            elif c < 68:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 75:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 92:
                ch = '='
            elif c < 94:
                ch = '+'
            elif c < 95:
                ch = '='
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '*'
            elif c < 117:
                ch = '#'
            elif c < 118:
                ch = '%'
            elif c < 122:
                ch = '@'
            elif c < 123:
                ch = '%'
            elif c < 124:
                ch = '@'
            elif c < 125:
                ch = '%'
            elif c < 126:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 131:
                ch = '='
            elif c < 133:
                ch = '-'
            elif c < 134:
                ch = '*'
            elif c < 143:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 146:
                ch = '%'
            elif c < 148:
                ch = '@'
            elif c < 156:
                ch = '%'
            elif c < 160:
                ch = '#'
            elif c < 162:
                ch = '='
            elif c < 163:
                ch = '*'
            elif c < 166:
                ch = '#'
            elif c < 172:
                ch = '%'
            else:
                ch = '@'
        elif r == 23:
            if c < 1:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 9:
                ch = '%'
            elif c < 11:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 40:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '*'
            elif c < 44:
                ch = '-'
            elif c < 45:
                ch = '+'
            elif c < 46:
                ch = '*'
            elif c < 56:
                ch = '#'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '='
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '*'
            elif c < 87:
                ch = '+'
            elif c < 101:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 116:
                ch = '+'
            elif c < 117:
                ch = '*'
            elif c < 118:
                ch = '#'
            elif c < 123:
                ch = '@'
            elif c < 126:
                ch = '%'
            elif c < 127:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '='
            elif c < 130:
                ch = '+'
            elif c < 132:
                ch = '='
            elif c < 133:
                ch = ':'
            elif c < 134:
                ch = '+'
            elif c < 156:
                ch = '%'
            elif c < 160:
                ch = '#'
            elif c < 161:
                ch = '*'
            elif c < 163:
                ch = '='
            elif c < 166:
                ch = '#'
            elif c < 172:
                ch = '%'
            else:
                ch = '@'
        elif r == 24:
            if c < 2:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 10:
                ch = '%'
            elif c < 12:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '='
            elif c < 47:
                ch = '+'
            elif c < 48:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 59:
                ch = '+'
            elif c < 61:
                ch = '*'
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '='
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 77:
                ch = '='
            elif c < 79:
                ch = '+'
            elif c < 80:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 112:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 116:
                ch = '+'
            elif c < 118:
                ch = '*'
            elif c < 119:
                ch = '#'
            elif c < 126:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '='
            elif c < 132:
                ch = '+'
            elif c < 133:
                ch = '='
            elif c < 134:
                ch = '+'
            elif c < 135:
                ch = '%'
            elif c < 137:
                ch = '#'
            elif c < 158:
                ch = '%'
            elif c < 162:
                ch = '#'
            elif c < 164:
                ch = '+'
            elif c < 167:
                ch = '#'
            elif c < 173:
                ch = '%'
            else:
                ch = '@'
        elif r == 25:
            if c < 3:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 11:
                ch = '%'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 43:
                ch = '#'
            elif c < 44:
                ch = '+'
            elif c < 45:
                ch = '*'
            elif c < 47:
                ch = '='
            elif c < 48:
                ch = '+'
            elif c < 49:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 69:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 72:
                ch = '-'
            elif c < 74:
                ch = ':'
            elif c < 75:
                ch = '-'
            elif c < 76:
                ch = '='
            elif c < 84:
                ch = '+'
            elif c < 106:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 118:
                ch = '+'
            elif c < 119:
                ch = '*'
            elif c < 121:
                ch = '%'
            elif c < 127:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 129:
                ch = '#'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '='
            elif c < 132:
                ch = '+'
            elif c < 133:
                ch = '='
            elif c < 134:
                ch = '+'
            elif c < 137:
                ch = '#'
            elif c < 158:
                ch = '%'
            elif c < 163:
                ch = '#'
            elif c < 165:
                ch = '*'
            elif c < 167:
                ch = '#'
            elif c < 173:
                ch = '%'
            else:
                ch = '@'
        elif r == 26:
            if c < 4:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 13:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 20:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 44:
                ch = '#'
            elif c < 46:
                ch = '*'
            elif c < 48:
                ch = '+'
            elif c < 50:
                ch = '*'
            elif c < 56:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 68:
                ch = '@'
            elif c < 69:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '+'
            elif c < 72:
                ch = ':'
            elif c < 73:
                ch = '.'
            elif c < 74:
                ch = ':'
            elif c < 75:
                ch = '='
            elif c < 84:
                ch = '+'
            elif c < 107:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 119:
                ch = '+'
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = '#'
            elif c < 122:
                ch = '%'
            elif c < 126:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 129:
                ch = '#'
            elif c < 130:
                ch = '*'
            elif c < 134:
                ch = '+'
            elif c < 138:
                ch = '#'
            elif c < 161:
                ch = '%'
            elif c < 165:
                ch = '#'
            elif c < 166:
                ch = '*'
            elif c < 167:
                ch = '#'
            elif c < 172:
                ch = '%'
            else:
                ch = '@'
        elif r == 27:
            if c < 3:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 5:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 13:
                ch = '%'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '='
            elif c < 16:
                ch = '*'
            elif c < 18:
                ch = '%'
            elif c < 19:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 45:
                ch = '#'
            elif c < 47:
                ch = '*'
            elif c < 49:
                ch = '+'
            elif c < 51:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 61:
                ch = '*'
            elif c < 62:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 68:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 71:
                ch = '='
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 84:
                ch = '+'
            elif c < 106:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = '+'
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = '#'
            elif c < 123:
                ch = '%'
            elif c < 126:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 130:
                ch = '#'
            elif c < 131:
                ch = '*'
            elif c < 134:
                ch = '+'
            elif c < 135:
                ch = '*'
            elif c < 136:
                ch = '#'
            elif c < 137:
                ch = '%'
            elif c < 140:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 170:
                ch = '#'
            elif c < 174:
                ch = '%'
            else:
                ch = '@'
        elif r == 28:
            if c < 4:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '%'
            elif c < 9:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 15:
                ch = '*'
            elif c < 16:
                ch = '='
            elif c < 17:
                ch = '*'
            elif c < 19:
                ch = '%'
            elif c < 20:
                ch = '#'
            elif c < 34:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 48:
                ch = '*'
            elif c < 50:
                ch = '+'
            elif c < 52:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 68:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 70:
                ch = '+'
            elif c < 71:
                ch = '='
            elif c < 72:
                ch = '-'
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 76:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 83:
                ch = '+'
            elif c < 106:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = '='
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = '#'
            elif c < 123:
                ch = '%'
            elif c < 126:
                ch = '@'
            elif c < 127:
                ch = '%'
            elif c < 128:
                ch = '#'
            elif c < 132:
                ch = '*'
            elif c < 133:
                ch = '+'
            elif c < 136:
                ch = '*'
            elif c < 141:
                ch = '#'
            elif c < 166:
                ch = '%'
            elif c < 170:
                ch = '#'
            elif c < 173:
                ch = '%'
            else:
                ch = '@'
        elif r == 29:
            if c < 6:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 10:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 16:
                ch = '*'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '*'
            elif c < 34:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 50:
                ch = '*'
            elif c < 51:
                ch = '+'
            elif c < 53:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 67:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 70:
                ch = '+'
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 84:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 106:
                ch = '+'
            elif c < 108:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = '='
            elif c < 120:
                ch = '+'
            elif c < 121:
                ch = '*'
            elif c < 122:
                ch = '#'
            elif c < 126:
                ch = '%'
            elif c < 127:
                ch = '@'
            elif c < 128:
                ch = '#'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '*'
            elif c < 131:
                ch = '+'
            elif c < 133:
                ch = '*'
            elif c < 135:
                ch = '#'
            elif c < 137:
                ch = '*'
            elif c < 138:
                ch = '#'
            elif c < 139:
                ch = '%'
            elif c < 142:
                ch = '#'
            elif c < 168:
                ch = '%'
            elif c < 170:
                ch = '#'
            elif c < 174:
                ch = '%'
            else:
                ch = '@'
        elif r == 30:
            if c < 6:
                ch = '%'
            elif c < 11:
                ch = '#'
            elif c < 16:
                ch = '%'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '*'
            elif c < 29:
                ch = '%'
            elif c < 33:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 51:
                ch = '*'
            elif c < 52:
                ch = '+'
            elif c < 54:
                ch = '*'
            elif c < 56:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 60:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 68:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 70:
                ch = '+'
            elif c < 71:
                ch = '='
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 83:
                ch = '+'
            elif c < 107:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = '='
            elif c < 120:
                ch = '+'
            elif c < 121:
                ch = '*'
            elif c < 124:
                ch = '#'
            elif c < 127:
                ch = '%'
            elif c < 128:
                ch = '#'
            elif c < 129:
                ch = '+'
            elif c < 131:
                ch = '*'
            elif c < 132:
                ch = '+'
            elif c < 133:
                ch = '*'
            elif c < 137:
                ch = '#'
            elif c < 138:
                ch = '*'
            elif c < 139:
                ch = '#'
            elif c < 140:
                ch = '%'
            elif c < 142:
                ch = '#'
            elif c < 169:
                ch = '%'
            elif c < 170:
                ch = '#'
            elif c < 172:
                ch = '%'
            elif c < 173:
                ch = '#'
            elif c < 175:
                ch = '%'
            else:
                ch = '@'
        elif r == 31:
            if c < 8:
                ch = '%'
            elif c < 10:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 13:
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
            elif c < 28:
                ch = '%'
            elif c < 49:
                ch = '#'
            elif c < 52:
                ch = '*'
            elif c < 54:
                ch = '+'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '#'
            elif c < 62:
                ch = '%'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '*'
            elif c < 69:
                ch = '='
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 82:
                ch = '+'
            elif c < 108:
                ch = '='
            elif c < 114:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 117:
                ch = '-'
            elif c < 120:
                ch = '='
            elif c < 121:
                ch = '+'
            elif c < 122:
                ch = '*'
            elif c < 128:
                ch = '#'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '*'
            elif c < 132:
                ch = '+'
            elif c < 138:
                ch = '#'
            elif c < 139:
                ch = '*'
            elif c < 140:
                ch = '#'
            elif c < 142:
                ch = '%'
            elif c < 143:
                ch = '#'
            elif c < 170:
                ch = '%'
            elif c < 171:
                ch = '#'
            elif c < 173:
                ch = '%'
            elif c < 174:
                ch = '#'
            elif c < 175:
                ch = '%'
            else:
                ch = '@'
        elif r == 32:
            if c < 1:
                ch = '#'
            elif c < 4:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 18:
                ch = '%'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '+'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 28:
                ch = '%'
            elif c < 50:
                ch = '#'
            elif c < 53:
                ch = '*'
            elif c < 55:
                ch = '+'
            elif c < 57:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '#'
            elif c < 62:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 67:
                ch = '*'
            elif c < 68:
                ch = '='
            elif c < 69:
                ch = '-'
            elif c < 72:
                ch = ':'
            elif c < 75:
                ch = '-'
            elif c < 76:
                ch = '='
            elif c < 83:
                ch = '+'
            elif c < 120:
                ch = '='
            elif c < 121:
                ch = '-'
            elif c < 122:
                ch = '='
            elif c < 125:
                ch = '*'
            elif c < 127:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 131:
                ch = '+'
            elif c < 132:
                ch = '#'
            elif c < 133:
                ch = '%'
            elif c < 139:
                ch = '#'
            elif c < 140:
                ch = '*'
            elif c < 141:
                ch = '#'
            elif c < 142:
                ch = '%'
            elif c < 143:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 168:
                ch = '@'
            elif c < 172:
                ch = '%'
            elif c < 173:
                ch = '#'
            elif c < 176:
                ch = '%'
            else:
                ch = '@'
        elif r == 33:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 9:
                ch = '%'
            elif c < 12:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 19:
                ch = '%'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '+'
            elif c < 22:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 26:
                ch = '%'
            elif c < 27:
                ch = '#'
            elif c < 28:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 54:
                ch = '*'
            elif c < 56:
                ch = '+'
            elif c < 59:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '='
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 76:
                ch = '='
            elif c < 85:
                ch = '+'
            elif c < 90:
                ch = '='
            elif c < 92:
                ch = '-'
            elif c < 94:
                ch = '='
            elif c < 95:
                ch = '-'
            elif c < 98:
                ch = '='
            elif c < 99:
                ch = '-'
            elif c < 115:
                ch = '='
            elif c < 116:
                ch = '-'
            elif c < 118:
                ch = '='
            elif c < 122:
                ch = '-'
            elif c < 123:
                ch = '+'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '-'
            elif c < 131:
                ch = '*'
            elif c < 134:
                ch = '%'
            elif c < 142:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 168:
                ch = '@'
            elif c < 178:
                ch = '%'
            else:
                ch = '@'
        elif r == 34:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 10:
                ch = '%'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '+'
            elif c < 15:
                ch = '*'
            elif c < 20:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 52:
                ch = '#'
            elif c < 53:
                ch = '*'
            elif c < 54:
                ch = '+'
            elif c < 55:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 60:
                ch = '+'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 66:
                ch = '*'
            elif c < 73:
                ch = ':'
            elif c < 74:
                ch = '-'
            elif c < 75:
                ch = '='
            elif c < 78:
                ch = '+'
            elif c < 79:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 94:
                ch = '='
            elif c < 95:
                ch = '-'
            elif c < 107:
                ch = '='
            elif c < 112:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 119:
                ch = '-'
            elif c < 122:
                ch = ':'
            elif c < 123:
                ch = '='
            elif c < 127:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '-'
            elif c < 131:
                ch = '*'
            elif c < 133:
                ch = '%'
            elif c < 134:
                ch = '#'
            elif c < 136:
                ch = '%'
            elif c < 143:
                ch = '#'
            elif c < 164:
                ch = '%'
            elif c < 170:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 174:
                ch = '#'
            elif c < 179:
                ch = '%'
            else:
                ch = '@'
        elif r == 35:
            if c < 6:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 13:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '+'
            elif c < 18:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 22:
                ch = '#'
            elif c < 24:
                ch = '*'
            elif c < 52:
                ch = '#'
            elif c < 54:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 62:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 66:
                ch = '+'
            elif c < 72:
                ch = ':'
            elif c < 73:
                ch = '-'
            elif c < 74:
                ch = '+'
            elif c < 75:
                ch = '*'
            elif c < 76:
                ch = '#'
            elif c < 80:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 95:
                ch = '='
            elif c < 96:
                ch = '+'
            elif c < 106:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 117:
                ch = '-'
            elif c < 120:
                ch = ':'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = '-'
            elif c < 125:
                ch = '+'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '-'
            elif c < 131:
                ch = '+'
            elif c < 138:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 150:
                ch = '%'
            elif c < 152:
                ch = '#'
            elif c < 164:
                ch = '%'
            elif c < 171:
                ch = '@'
            elif c < 177:
                ch = '%'
            elif c < 178:
                ch = '#'
            else:
                ch = '%'
        elif r == 36:
            if c < 7:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 55:
                ch = '*'
            elif c < 58:
                ch = '+'
            elif c < 59:
                ch = '='
            elif c < 60:
                ch = '+'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '='
            elif c < 68:
                ch = '-'
            elif c < 70:
                ch = ':'
            elif c < 71:
                ch = '-'
            elif c < 72:
                ch = '='
            elif c < 73:
                ch = '+'
            elif c < 74:
                ch = '*'
            elif c < 77:
                ch = '%'
            elif c < 85:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 89:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 95:
                ch = '='
            elif c < 100:
                ch = '+'
            elif c < 107:
                ch = '*'
            elif c < 113:
                ch = '#'
            elif c < 114:
                ch = '*'
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 117:
                ch = '-'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = ':'
            elif c < 126:
                ch = '+'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '-'
            elif c < 131:
                ch = '+'
            elif c < 140:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 149:
                ch = '%'
            elif c < 151:
                ch = '#'
            elif c < 152:
                ch = '*'
            elif c < 153:
                ch = '#'
            elif c < 164:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 178:
                ch = '%'
            elif c < 179:
                ch = '#'
            else:
                ch = '%'
        elif r == 37:
            if c < 7:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '%'
            elif c < 15:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 25:
                ch = '#'
            elif c < 26:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 56:
                ch = '*'
            elif c < 57:
                ch = '+'
            elif c < 58:
                ch = '*'
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '='
            elif c < 68:
                ch = '-'
            elif c < 69:
                ch = ':'
            elif c < 70:
                ch = '-'
            elif c < 71:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 88:
                ch = '@'
            elif c < 90:
                ch = '%'
            elif c < 91:
                ch = '#'
            elif c < 92:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 95:
                ch = '='
            elif c < 96:
                ch = '+'
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '#'
            elif c < 101:
                ch = '%'
            elif c < 110:
                ch = '@'
            elif c < 113:
                ch = '%'
            elif c < 114:
                ch = '#'
            elif c < 115:
                ch = '*'
            elif c < 116:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = ':'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = ':'
            elif c < 126:
                ch = '+'
            elif c < 127:
                ch = '#'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '-'
            elif c < 131:
                ch = '#'
            elif c < 141:
                ch = '%'
            elif c < 147:
                ch = '#'
            elif c < 152:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 162:
                ch = '%'
            elif c < 173:
                ch = '@'
            else:
                ch = '%'
        elif r == 38:
            if c < 1:
                ch = '*'
            elif c < 2:
                ch = '#'
            elif c < 3:
                ch = '%'
            elif c < 12:
                ch = '#'
            elif c < 15:
                ch = '%'
            elif c < 16:
                ch = '*'
            elif c < 25:
                ch = '#'
            elif c < 27:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 57:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 61:
                ch = '='
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '*'
            elif c < 66:
                ch = '='
            elif c < 68:
                ch = ':'
            elif c < 69:
                ch = '-'
            elif c < 70:
                ch = '+'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '*'
            elif c < 73:
                ch = '+'
            elif c < 74:
                ch = '#'
            elif c < 75:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 84:
                ch = '%'
            elif c < 85:
                ch = '@'
            elif c < 90:
                ch = '%'
            elif c < 91:
                ch = '#'
            elif c < 92:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 95:
                ch = '='
            elif c < 97:
                ch = '+'
            elif c < 98:
                ch = '#'
            elif c < 99:
                ch = '%'
            elif c < 100:
                ch = '@'
            elif c < 101:
                ch = '%'
            elif c < 108:
                ch = '@'
            elif c < 110:
                ch = '%'
            elif c < 112:
                ch = '#'
            elif c < 113:
                ch = '*'
            elif c < 114:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 117:
                ch = '+'
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = '-'
            elif c < 126:
                ch = '+'
            elif c < 128:
                ch = '*'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '#'
            elif c < 141:
                ch = '%'
            elif c < 148:
                ch = '#'
            elif c < 151:
                ch = '%'
            elif c < 152:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 155:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 174:
                ch = '@'
            else:
                ch = '%'
        elif r == 39:
            if c < 2:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 28:
                ch = '*'
            elif c < 48:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '='
            elif c < 68:
                ch = ':'
            elif c < 69:
                ch = '='
            elif c < 71:
                ch = '*'
            elif c < 73:
                ch = '#'
            elif c < 76:
                ch = '%'
            elif c < 78:
                ch = '*'
            elif c < 80:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 83:
                ch = '#'
            elif c < 84:
                ch = '+'
            elif c < 85:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '#'
            elif c < 91:
                ch = '*'
            elif c < 93:
                ch = '+'
            elif c < 96:
                ch = '='
            elif c < 97:
                ch = '+'
            elif c < 102:
                ch = '#'
            elif c < 104:
                ch = '%'
            elif c < 105:
                ch = '#'
            elif c < 107:
                ch = '@'
            elif c < 108:
                ch = '%'
            elif c < 110:
                ch = '@'
            elif c < 111:
                ch = '%'
            elif c < 112:
                ch = '#'
            elif c < 113:
                ch = '%'
            elif c < 114:
                ch = '*'
            elif c < 115:
                ch = '='
            elif c < 116:
                ch = ':'
            elif c < 117:
                ch = '+'
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = '-'
            elif c < 126:
                ch = '+'
            elif c < 128:
                ch = '*'
            elif c < 129:
                ch = '#'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '#'
            elif c < 140:
                ch = '%'
            elif c < 150:
                ch = '#'
            elif c < 151:
                ch = '%'
            elif c < 152:
                ch = '#'
            elif c < 154:
                ch = '%'
            elif c < 156:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 175:
                ch = '@'
            else:
                ch = '%'
        elif r == 40:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '*'
            elif c < 47:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = ':'
            elif c < 68:
                ch = '-'
            elif c < 69:
                ch = '='
            elif c < 71:
                ch = '*'
            elif c < 73:
                ch = '#'
            elif c < 75:
                ch = '*'
            elif c < 78:
                ch = '+'
            elif c < 79:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 83:
                ch = '+'
            elif c < 84:
                ch = '='
            elif c < 87:
                ch = '+'
            elif c < 89:
                ch = '='
            elif c < 91:
                ch = '*'
            elif c < 92:
                ch = '+'
            elif c < 93:
                ch = '='
            elif c < 95:
                ch = '-'
            elif c < 96:
                ch = '='
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '+'
            elif c < 100:
                ch = '='
            elif c < 101:
                ch = '+'
            elif c < 103:
                ch = '*'
            elif c < 104:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 106:
                ch = '#'
            elif c < 108:
                ch = '%'
            elif c < 109:
                ch = '@'
            elif c < 110:
                ch = '%'
            elif c < 111:
                ch = '+'
            elif c < 112:
                ch = '='
            elif c < 114:
                ch = '#'
            elif c < 115:
                ch = '*'
            elif c < 116:
                ch = '-'
            elif c < 117:
                ch = '+'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = ':'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = ':'
            elif c < 123:
                ch = '='
            elif c < 126:
                ch = '+'
            elif c < 127:
                ch = '-'
            elif c < 128:
                ch = '+'
            elif c < 129:
                ch = '#'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '#'
            elif c < 140:
                ch = '%'
            elif c < 151:
                ch = '#'
            elif c < 155:
                ch = '%'
            elif c < 157:
                ch = '#'
            elif c < 164:
                ch = '%'
            elif c < 176:
                ch = '@'
            else:
                ch = '%'
        elif r == 41:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 32:
                ch = '#'
            elif c < 34:
                ch = '*'
            elif c < 47:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '='
            elif c < 66:
                ch = ':'
            elif c < 67:
                ch = '-'
            elif c < 68:
                ch = '='
            elif c < 69:
                ch = '+'
            elif c < 73:
                ch = '*'
            elif c < 74:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 83:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 86:
                ch = '+'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '+'
            elif c < 91:
                ch = '*'
            elif c < 92:
                ch = '='
            elif c < 94:
                ch = '-'
            elif c < 96:
                ch = '='
            elif c < 97:
                ch = '+'
            elif c < 98:
                ch = '*'
            elif c < 101:
                ch = '='
            elif c < 106:
                ch = '+'
            elif c < 109:
                ch = '*'
            elif c < 112:
                ch = '+'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = '-'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = ':'
            elif c < 123:
                ch = '='
            elif c < 127:
                ch = '+'
            elif c < 128:
                ch = '='
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '*'
            elif c < 131:
                ch = '%'
            elif c < 135:
                ch = '#'
            elif c < 136:
                ch = '%'
            elif c < 137:
                ch = '#'
            elif c < 142:
                ch = '%'
            elif c < 155:
                ch = '#'
            elif c < 156:
                ch = '%'
            elif c < 158:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 177:
                ch = '@'
            else:
                ch = '%'
        elif r == 42:
            if c < 1:
                ch = '='
            elif c < 2:
                ch = '+'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 6:
                ch = '*'
            elif c < 30:
                ch = '#'
            elif c < 31:
                ch = '*'
            elif c < 33:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '*'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '-'
            elif c < 66:
                ch = ':'
            elif c < 67:
                ch = '-'
            elif c < 68:
                ch = '='
            elif c < 76:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 89:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '='
            elif c < 94:
                ch = '-'
            elif c < 96:
                ch = '='
            elif c < 107:
                ch = '+'
            elif c < 110:
                ch = '*'
            elif c < 111:
                ch = '+'
            elif c < 112:
                ch = '='
            elif c < 115:
                ch = '-'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = ':'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = ':'
            elif c < 123:
                ch = '-'
            elif c < 125:
                ch = '+'
            elif c < 127:
                ch = '*'
            elif c < 129:
                ch = '='
            elif c < 130:
                ch = '*'
            elif c < 132:
                ch = '%'
            elif c < 141:
                ch = '#'
            elif c < 142:
                ch = '%'
            elif c < 153:
                ch = '#'
            elif c < 158:
                ch = '%'
            elif c < 159:
                ch = '#'
            elif c < 166:
                ch = '%'
            elif c < 178:
                ch = '@'
            else:
                ch = '%'
        elif r == 43:
            if c < 1:
                ch = '-'
            elif c < 2:
                ch = '='
            elif c < 3:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 7:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 36:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '+'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '+'
            elif c < 65:
                ch = '-'
            elif c < 66:
                ch = ':'
            elif c < 67:
                ch = '='
            elif c < 88:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 98:
                ch = '='
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '*'
            elif c < 111:
                ch = '+'
            elif c < 113:
                ch = '='
            elif c < 115:
                ch = '-'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = '-'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = ':'
            elif c < 123:
                ch = '-'
            elif c < 124:
                ch = '+'
            elif c < 126:
                ch = '*'
            elif c < 127:
                ch = '+'
            elif c < 128:
                ch = '='
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = '*'
            elif c < 133:
                ch = '#'
            elif c < 134:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 155:
                ch = '%'
            elif c < 157:
                ch = '#'
            elif c < 159:
                ch = '%'
            elif c < 161:
                ch = '#'
            elif c < 165:
                ch = '%'
            else:
                ch = '@'
        elif r == 44:
            if c < 1:
                ch = ':'
            elif c < 2:
                ch = '-'
            elif c < 3:
                ch = '='
            elif c < 4:
                ch = '+'
            elif c < 6:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 37:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '='
            elif c < 61:
                ch = '+'
            elif c < 63:
                ch = '#'
            elif c < 64:
                ch = '+'
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '='
            elif c < 69:
                ch = '+'
            elif c < 70:
                ch = '*'
            elif c < 82:
                ch = '+'
            elif c < 85:
                ch = '='
            elif c < 88:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 99:
                ch = '='
            elif c < 101:
                ch = '+'
            elif c < 103:
                ch = '='
            elif c < 112:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 116:
                ch = '+'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = '-'
            elif c < 121:
                ch = '.'
            elif c < 123:
                ch = ':'
            elif c < 125:
                ch = '+'
            elif c < 126:
                ch = '*'
            elif c < 127:
                ch = '+'
            elif c < 128:
                ch = '='
            elif c < 129:
                ch = '*'
            elif c < 130:
                ch = '#'
            elif c < 131:
                ch = '*'
            elif c < 133:
                ch = '#'
            elif c < 134:
                ch = '%'
            elif c < 153:
                ch = '#'
            elif c < 154:
                ch = '*'
            elif c < 157:
                ch = '#'
            elif c < 160:
                ch = '%'
            elif c < 161:
                ch = '#'
            elif c < 165:
                ch = '%'
            else:
                ch = '@'
        elif r == 45:
            if c < 2:
                ch = ':'
            elif c < 3:
                ch = '-'
            elif c < 5:
                ch = '='
            elif c < 6:
                ch = '+'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 80:
                ch = '+'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 99:
                ch = '='
            elif c < 101:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 113:
                ch = '+'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 119:
                ch = ':'
            elif c < 123:
                ch = '.'
            elif c < 124:
                ch = '-'
            elif c < 125:
                ch = '+'
            elif c < 126:
                ch = '*'
            elif c < 127:
                ch = '+'
            elif c < 128:
                ch = '='
            elif c < 154:
                ch = '#'
            elif c < 156:
                ch = '+'
            elif c < 158:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 178:
                ch = '@'
            else:
                ch = '%'
        elif r == 46:
            if c < 1:
                ch = '+'
            elif c < 2:
                ch = ':'
            elif c < 3:
                ch = '.'
            elif c < 4:
                ch = ':'
            elif c < 6:
                ch = '='
            elif c < 7:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 60:
                ch = '*'
            elif c < 62:
                ch = '+'
            elif c < 63:
                ch = '*'
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 77:
                ch = '+'
            elif c < 79:
                ch = '='
            elif c < 80:
                ch = '+'
            elif c < 84:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 87:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 94:
                ch = '='
            elif c < 95:
                ch = '+'
            elif c < 99:
                ch = '='
            elif c < 100:
                ch = '+'
            elif c < 107:
                ch = '='
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 117:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 123:
                ch = '.'
            elif c < 124:
                ch = '-'
            elif c < 125:
                ch = '#'
            elif c < 127:
                ch = '-'
            elif c < 128:
                ch = '+'
            elif c < 133:
                ch = '#'
            elif c < 134:
                ch = '*'
            elif c < 155:
                ch = '#'
            elif c < 156:
                ch = '+'
            elif c < 157:
                ch = '*'
            elif c < 166:
                ch = '%'
            elif c < 176:
                ch = '@'
            else:
                ch = '%'
        elif r == 47:
            if c < 1:
                ch = '*'
            elif c < 2:
                ch = '='
            elif c < 3:
                ch = ':'
            elif c < 4:
                ch = '.'
            elif c < 5:
                ch = ':'
            elif c < 8:
                ch = '='
            elif c < 11:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 61:
                ch = '*'
            elif c < 63:
                ch = '+'
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '+'
            elif c < 73:
                ch = '*'
            elif c < 77:
                ch = '+'
            elif c < 84:
                ch = '='
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '*'
            elif c < 87:
                ch = '+'
            elif c < 88:
                ch = '-'
            elif c < 90:
                ch = '+'
            elif c < 94:
                ch = '='
            elif c < 95:
                ch = '+'
            elif c < 99:
                ch = '='
            elif c < 100:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 114:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 123:
                ch = '.'
            elif c < 124:
                ch = '='
            elif c < 125:
                ch = '+'
            elif c < 127:
                ch = '-'
            elif c < 128:
                ch = '*'
            elif c < 152:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 158:
                ch = '#'
            elif c < 167:
                ch = '%'
            elif c < 175:
                ch = '@'
            else:
                ch = '%'
        elif r == 48:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 4:
                ch = '-'
            elif c < 5:
                ch = '.'
            elif c < 6:
                ch = ':'
            elif c < 9:
                ch = '='
            elif c < 11:
                ch = '+'
            elif c < 13:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '+'
            elif c < 64:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 67:
                ch = '='
            elif c < 68:
                ch = '+'
            elif c < 75:
                ch = '*'
            elif c < 79:
                ch = '+'
            elif c < 83:
                ch = '='
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '-'
            elif c < 87:
                ch = ':'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '+'
            elif c < 95:
                ch = '='
            elif c < 100:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 114:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 123:
                ch = '.'
            elif c < 124:
                ch = '='
            elif c < 125:
                ch = '+'
            elif c < 126:
                ch = '='
            elif c < 127:
                ch = '+'
            elif c < 152:
                ch = '#'
            elif c < 153:
                ch = '%'
            elif c < 154:
                ch = '#'
            elif c < 155:
                ch = '%'
            elif c < 159:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 165:
                ch = '@'
            elif c < 168:
                ch = '%'
            elif c < 175:
                ch = '@'
            elif c < 177:
                ch = '%'
            else:
                ch = '@'
        elif r == 49:
            if c < 2:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '-'
            elif c < 6:
                ch = ':'
            elif c < 7:
                ch = '-'
            elif c < 8:
                ch = '='
            elif c < 10:
                ch = '-'
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 15:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '+'
            elif c < 66:
                ch = '-'
            elif c < 68:
                ch = '='
            elif c < 69:
                ch = '+'
            elif c < 76:
                ch = '*'
            elif c < 79:
                ch = '+'
            elif c < 81:
                ch = '='
            elif c < 83:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = ':'
            elif c < 87:
                ch = '-'
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 94:
                ch = '='
            elif c < 96:
                ch = '+'
            elif c < 97:
                ch = '-'
            elif c < 100:
                ch = '='
            elif c < 101:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = '-'
            elif c < 124:
                ch = '+'
            elif c < 125:
                ch = '='
            elif c < 126:
                ch = '+'
            elif c < 159:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 165:
                ch = '@'
            elif c < 170:
                ch = '%'
            else:
                ch = '@'
        elif r == 50:
            if c < 4:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 6:
                ch = '='
            elif c < 7:
                ch = ':'
            elif c < 8:
                ch = '-'
            elif c < 9:
                ch = '='
            elif c < 10:
                ch = '-'
            elif c < 11:
                ch = ':'
            elif c < 12:
                ch = '='
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 15:
                ch = '+'
            elif c < 46:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '+'
            elif c < 66:
                ch = '-'
            elif c < 69:
                ch = '='
            elif c < 70:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 79:
                ch = '+'
            elif c < 80:
                ch = '='
            elif c < 83:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 86:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '+'
            elif c < 97:
                ch = '='
            elif c < 99:
                ch = '*'
            elif c < 101:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = ':'
            elif c < 124:
                ch = '+'
            elif c < 125:
                ch = '*'
            elif c < 137:
                ch = '#'
            elif c < 139:
                ch = '*'
            elif c < 157:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 166:
                ch = '@'
            elif c < 174:
                ch = '%'
            else:
                ch = '@'
        elif r == 51:
            if c < 6:
                ch = '*'
            elif c < 7:
                ch = '='
            elif c < 8:
                ch = ':'
            elif c < 9:
                ch = '-'
            elif c < 10:
                ch = '='
            elif c < 12:
                ch = '-'
            elif c < 14:
                ch = '+'
            elif c < 16:
                ch = '*'
            elif c < 40:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '='
            elif c < 66:
                ch = '-'
            elif c < 69:
                ch = '='
            elif c < 71:
                ch = '+'
            elif c < 73:
                ch = '*'
            elif c < 75:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 80:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 83:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 92:
                ch = '%'
            elif c < 95:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '@'
            elif c < 99:
                ch = '%'
            elif c < 100:
                ch = '#'
            elif c < 101:
                ch = '+'
            elif c < 102:
                ch = '='
            elif c < 104:
                ch = '+'
            elif c < 112:
                ch = '='
            elif c < 113:
                ch = '-'
            elif c < 116:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = '+'
            elif c < 137:
                ch = '#'
            elif c < 138:
                ch = '*'
            elif c < 139:
                ch = '+'
            elif c < 140:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 176:
                ch = '%'
            elif c < 179:
                ch = '@'
            else:
                ch = '%'
        elif r == 52:
            if c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = ':'
            elif c < 10:
                ch = '-'
            elif c < 12:
                ch = '='
            elif c < 13:
                ch = '-'
            elif c < 16:
                ch = '+'
            elif c < 18:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 26:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 42:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 65:
                ch = '='
            elif c < 68:
                ch = '-'
            elif c < 70:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 84:
                ch = '+'
            elif c < 85:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 89:
                ch = '%'
            elif c < 93:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 97:
                ch = '#'
            elif c < 99:
                ch = '*'
            elif c < 100:
                ch = '+'
            elif c < 103:
                ch = '='
            elif c < 105:
                ch = '+'
            elif c < 111:
                ch = '='
            elif c < 113:
                ch = '-'
            elif c < 116:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 120:
                ch = '.'
            elif c < 121:
                ch = ':'
            elif c < 122:
                ch = '*'
            elif c < 138:
                ch = '#'
            elif c < 141:
                ch = '*'
            elif c < 155:
                ch = '#'
            elif c < 160:
                ch = '%'
            elif c < 163:
                ch = '#'
            else:
                ch = '%'
        elif r == 53:
            if c < 8:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = ':'
            elif c < 11:
                ch = '-'
            elif c < 12:
                ch = '='
            elif c < 13:
                ch = '-'
            elif c < 14:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 38:
                ch = '*'
            elif c < 40:
                ch = '#'
            elif c < 62:
                ch = '*'
            elif c < 63:
                ch = '='
            elif c < 65:
                ch = '+'
            elif c < 68:
                ch = '-'
            elif c < 71:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 80:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '*'
            elif c < 92:
                ch = '#'
            elif c < 93:
                ch = '%'
            elif c < 96:
                ch = '#'
            elif c < 97:
                ch = '*'
            elif c < 101:
                ch = '+'
            elif c < 103:
                ch = '='
            elif c < 107:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 112:
                ch = '-'
            elif c < 116:
                ch = '='
            elif c < 117:
                ch = '-'
            elif c < 118:
                ch = ':'
            elif c < 120:
                ch = '.'
            elif c < 121:
                ch = '='
            elif c < 122:
                ch = '#'
            elif c < 123:
                ch = '*'
            elif c < 140:
                ch = '#'
            elif c < 142:
                ch = '*'
            elif c < 155:
                ch = '#'
            elif c < 170:
                ch = '%'
            elif c < 172:
                ch = '#'
            else:
                ch = '%'
        elif r == 54:
            if c < 3:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 13:
                ch = '-'
            elif c < 15:
                ch = '='
            elif c < 17:
                ch = '+'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 26:
                ch = '*'
            elif c < 28:
                ch = '+'
            elif c < 39:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 61:
                ch = '*'
            elif c < 62:
                ch = '+'
            elif c < 63:
                ch = '-'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '='
            elif c < 67:
                ch = '-'
            elif c < 71:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 81:
                ch = '*'
            elif c < 85:
                ch = '#'
            elif c < 86:
                ch = '%'
            elif c < 87:
                ch = '@'
            elif c < 90:
                ch = '%'
            elif c < 91:
                ch = '#'
            elif c < 93:
                ch = '%'
            elif c < 94:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 100:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = '+'
            elif c < 114:
                ch = '-'
            elif c < 115:
                ch = '='
            elif c < 116:
                ch = '-'
            elif c < 118:
                ch = ':'
            elif c < 119:
                ch = '.'
            elif c < 120:
                ch = ':'
            elif c < 124:
                ch = '*'
            elif c < 141:
                ch = '#'
            elif c < 142:
                ch = '*'
            elif c < 143:
                ch = '+'
            elif c < 155:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 174:
                ch = '#'
            else:
                ch = '%'
        elif r == 55:
            if c < 3:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 14:
                ch = '-'
            elif c < 16:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 19:
                ch = '='
            elif c < 20:
                ch = '+'
            elif c < 28:
                ch = '*'
            elif c < 32:
                ch = '+'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 44:
                ch = '='
            elif c < 46:
                ch = '+'
            elif c < 55:
                ch = '*'
            elif c < 59:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '+'
            elif c < 63:
                ch = '-'
            elif c < 64:
                ch = '#'
            elif c < 66:
                ch = '+'
            elif c < 74:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 80:
                ch = '#'
            elif c < 85:
                ch = '%'
            elif c < 88:
                ch = '@'
            elif c < 89:
                ch = '%'
            elif c < 90:
                ch = '@'
            elif c < 99:
                ch = '%'
            elif c < 102:
                ch = '#'
            elif c < 106:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 112:
                ch = '='
            elif c < 115:
                ch = '-'
            elif c < 116:
                ch = ':'
            elif c < 117:
                ch = '.'
            elif c < 118:
                ch = ':'
            elif c < 119:
                ch = '.'
            elif c < 120:
                ch = '='
            elif c < 124:
                ch = '*'
            elif c < 140:
                ch = '#'
            elif c < 144:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 172:
                ch = '%'
            elif c < 175:
                ch = '#'
            else:
                ch = '%'
        elif r == 56:
            if c < 3:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 15:
                ch = '-'
            elif c < 17:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 32:
                ch = '+'
            elif c < 39:
                ch = '*'
            elif c < 40:
                ch = '+'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 45:
                ch = '='
            elif c < 47:
                ch = '+'
            elif c < 54:
                ch = '*'
            elif c < 60:
                ch = '+'
            elif c < 61:
                ch = '-'
            elif c < 63:
                ch = '='
            elif c < 65:
                ch = '*'
            elif c < 67:
                ch = '+'
            elif c < 70:
                ch = '='
            elif c < 71:
                ch = '-'
            elif c < 74:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 76:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 82:
                ch = '%'
            elif c < 85:
                ch = '#'
            elif c < 88:
                ch = '%'
            elif c < 90:
                ch = '#'
            elif c < 91:
                ch = '*'
            elif c < 92:
                ch = '#'
            elif c < 93:
                ch = '%'
            elif c < 95:
                ch = '#'
            elif c < 100:
                ch = '%'
            elif c < 102:
                ch = '@'
            elif c < 105:
                ch = '%'
            elif c < 106:
                ch = '#'
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 112:
                ch = '='
            elif c < 113:
                ch = '-'
            elif c < 115:
                ch = ':'
            elif c < 116:
                ch = '.'
            elif c < 117:
                ch = ':'
            elif c < 118:
                ch = '.'
            elif c < 119:
                ch = '-'
            elif c < 123:
                ch = '*'
            elif c < 124:
                ch = '#'
            elif c < 125:
                ch = '*'
            elif c < 141:
                ch = '#'
            elif c < 145:
                ch = '*'
            elif c < 160:
                ch = '#'
            elif c < 174:
                ch = '%'
            elif c < 176:
                ch = '#'
            else:
                ch = '%'
        elif r == 57:
            if c < 12:
                ch = '*'
            elif c < 13:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 17:
                ch = '-'
            elif c < 18:
                ch = '='
            elif c < 20:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 31:
                ch = '*'
            elif c < 32:
                ch = '+'
            elif c < 38:
                ch = '*'
            elif c < 40:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '+'
            elif c < 46:
                ch = '='
            elif c < 48:
                ch = '+'
            elif c < 52:
                ch = '*'
            elif c < 56:
                ch = '+'
            elif c < 61:
                ch = '='
            elif c < 63:
                ch = '+'
            elif c < 67:
                ch = '*'
            elif c < 69:
                ch = '+'
            elif c < 74:
                ch = '='
            elif c < 75:
                ch = '+'
            elif c < 76:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 89:
                ch = '%'
            elif c < 101:
                ch = '#'
            elif c < 102:
                ch = '%'
            elif c < 105:
                ch = '@'
            elif c < 106:
                ch = '%'
            elif c < 107:
                ch = '#'
            elif c < 108:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 111:
                ch = '-'
            elif c < 112:
                ch = '='
            elif c < 113:
                ch = '-'
            elif c < 115:
                ch = '.'
            elif c < 116:
                ch = ':'
            elif c < 118:
                ch = '.'
            elif c < 119:
                ch = '+'
            elif c < 131:
                ch = '*'
            elif c < 142:
                ch = '#'
            elif c < 143:
                ch = '+'
            elif c < 146:
                ch = '*'
            elif c < 161:
                ch = '#'
            elif c < 166:
                ch = '%'
            elif c < 167:
                ch = '#'
            elif c < 174:
                ch = '%'
            elif c < 177:
                ch = '#'
            else:
                ch = '%'
        elif r == 58:
            if c < 13:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 15:
                ch = '='
            elif c < 18:
                ch = '-'
            elif c < 19:
                ch = '='
            elif c < 21:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 31:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 39:
                ch = '+'
            elif c < 41:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 46:
                ch = '*'
            elif c < 49:
                ch = '+'
            elif c < 51:
                ch = '*'
            elif c < 53:
                ch = '+'
            elif c < 56:
                ch = '='
            elif c < 57:
                ch = '+'
            elif c < 60:
                ch = '*'
            elif c < 61:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 73:
                ch = '='
            elif c < 74:
                ch = '+'
            elif c < 76:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '#'
            elif c < 86:
                ch = '*'
            elif c < 90:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 97:
                ch = '#'
            elif c < 98:
                ch = '*'
            elif c < 101:
                ch = '#'
            elif c < 102:
                ch = '*'
            elif c < 105:
                ch = '#'
            elif c < 107:
                ch = '%'
            elif c < 108:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 112:
                ch = '-'
            elif c < 113:
                ch = ':'
            elif c < 115:
                ch = '.'
            elif c < 116:
                ch = ':'
            elif c < 117:
                ch = '.'
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = '+'
            elif c < 132:
                ch = '*'
            elif c < 142:
                ch = '#'
            elif c < 143:
                ch = '*'
            elif c < 144:
                ch = '='
            elif c < 145:
                ch = '+'
            elif c < 146:
                ch = '*'
            elif c < 147:
                ch = '+'
            elif c < 148:
                ch = '*'
            elif c < 162:
                ch = '#'
            elif c < 175:
                ch = '%'
            elif c < 178:
                ch = '#'
            else:
                ch = '%'
        elif r == 59:
            if c < 14:
                ch = '*'
            elif c < 15:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 19:
                ch = '-'
            elif c < 20:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 24:
                ch = '='
            elif c < 25:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 36:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 46:
                ch = '*'
            elif c < 48:
                ch = '+'
            elif c < 50:
                ch = '='
            elif c < 51:
                ch = '+'
            elif c < 53:
                ch = '='
            elif c < 54:
                ch = '+'
            elif c < 55:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 62:
                ch = '#'
            elif c < 67:
                ch = '*'
            elif c < 69:
                ch = '#'
            elif c < 75:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 105:
                ch = '+'
            elif c < 106:
                ch = '*'
            elif c < 107:
                ch = '#'
            elif c < 108:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 112:
                ch = '-'
            elif c < 113:
                ch = '.'
            elif c < 115:
                ch = ':'
            elif c < 116:
                ch = '-'
            elif c < 118:
                ch = '='
            elif c < 120:
                ch = '+'
            elif c < 129:
                ch = '*'
            elif c < 130:
                ch = '#'
            elif c < 133:
                ch = '*'
            elif c < 143:
                ch = '#'
            elif c < 144:
                ch = '*'
            elif c < 145:
                ch = '='
            elif c < 147:
                ch = '+'
            elif c < 148:
                ch = '='
            elif c < 149:
                ch = '*'
            elif c < 165:
                ch = '#'
            elif c < 177:
                ch = '%'
            elif c < 179:
                ch = '#'
            else:
                ch = '%'
        elif r == 60:
            if c < 16:
                ch = '*'
            elif c < 17:
                ch = '+'
            elif c < 20:
                ch = '-'
            elif c < 21:
                ch = '='
            elif c < 23:
                ch = '+'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '+'
            elif c < 31:
                ch = '*'
            elif c < 36:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 46:
                ch = '+'
            elif c < 47:
                ch = '='
            elif c < 48:
                ch = '-'
            elif c < 49:
                ch = '='
            elif c < 50:
                ch = '+'
            elif c < 52:
                ch = '*'
            elif c < 54:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '*'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 96:
                ch = '#'
            elif c < 99:
                ch = '*'
            elif c < 101:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 106:
                ch = '+'
            elif c < 108:
                ch = '*'
            elif c < 110:
                ch = '+'
            elif c < 111:
                ch = '='
            elif c < 112:
                ch = '-'
            elif c < 113:
                ch = ':'
            elif c < 114:
                ch = '-'
            elif c < 115:
                ch = ':'
            elif c < 116:
                ch = '*'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '+'
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = '+'
            elif c < 122:
                ch = '*'
            elif c < 124:
                ch = '+'
            elif c < 134:
                ch = '*'
            elif c < 144:
                ch = '#'
            elif c < 145:
                ch = '*'
            elif c < 146:
                ch = '='
            elif c < 148:
                ch = '+'
            elif c < 149:
                ch = '='
            elif c < 150:
                ch = '*'
            elif c < 165:
                ch = '#'
            elif c < 178:
                ch = '%'
            else:
                ch = '#'
        elif r == 61:
            if c < 17:
                ch = '*'
            elif c < 18:
                ch = '+'
            elif c < 19:
                ch = '-'
            elif c < 22:
                ch = '='
            elif c < 24:
                ch = '+'
            elif c < 26:
                ch = '='
            elif c < 28:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 42:
                ch = '+'
            elif c < 44:
                ch = '='
            elif c < 46:
                ch = '-'
            elif c < 47:
                ch = '='
            elif c < 48:
                ch = '+'
            elif c < 53:
                ch = '#'
            elif c < 54:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 63:
                ch = '+'
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '#'
            elif c < 68:
                ch = '*'
            elif c < 69:
                ch = '#'
            elif c < 71:
                ch = '%'
            elif c < 73:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 79:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 83:
                ch = '*'
            elif c < 85:
                ch = '#'
            elif c < 87:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 94:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 99:
                ch = '#'
            elif c < 100:
                ch = '*'
            elif c < 101:
                ch = '+'
            elif c < 104:
                ch = '='
            elif c < 106:
                ch = '+'
            elif c < 108:
                ch = '*'
            elif c < 110:
                ch = '+'
            elif c < 112:
                ch = '-'
            elif c < 113:
                ch = ':'
            elif c < 115:
                ch = '-'
            elif c < 116:
                ch = '#'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '+'
            elif c < 120:
                ch = '*'
            elif c < 122:
                ch = '+'
            elif c < 123:
                ch = '*'
            elif c < 125:
                ch = '+'
            elif c < 136:
                ch = '*'
            elif c < 146:
                ch = '#'
            elif c < 150:
                ch = '+'
            elif c < 151:
                ch = '*'
            elif c < 165:
                ch = '#'
            else:
                ch = '%'
        elif r == 62:
            if c < 18:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '-'
            elif c < 23:
                ch = '='
            elif c < 25:
                ch = '+'
            elif c < 27:
                ch = '='
            elif c < 29:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 39:
                ch = '+'
            elif c < 41:
                ch = '='
            elif c < 44:
                ch = '-'
            elif c < 45:
                ch = '+'
            elif c < 46:
                ch = '*'
            elif c < 48:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 52:
                ch = '#'
            elif c < 53:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 62:
                ch = '*'
            elif c < 64:
                ch = '='
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '*'
            elif c < 68:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 70:
                ch = '#'
            elif c < 73:
                ch = '%'
            elif c < 75:
                ch = '#'
            elif c < 83:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 88:
                ch = '%'
            elif c < 91:
                ch = '@'
            elif c < 92:
                ch = '%'
            elif c < 97:
                ch = '@'
            elif c < 98:
                ch = '%'
            elif c < 99:
                ch = '#'
            elif c < 101:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '*'
            elif c < 110:
                ch = '+'
            elif c < 111:
                ch = '-'
            elif c < 112:
                ch = ':'
            elif c < 114:
                ch = '-'
            elif c < 118:
                ch = '*'
            elif c < 119:
                ch = '+'
            elif c < 122:
                ch = '*'
            elif c < 123:
                ch = '+'
            elif c < 124:
                ch = '*'
            elif c < 126:
                ch = '+'
            elif c < 127:
                ch = '*'
            elif c < 128:
                ch = '#'
            elif c < 137:
                ch = '*'
            elif c < 147:
                ch = '#'
            elif c < 151:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 166:
                ch = '#'
            else:
                ch = '%'
        elif r == 63:
            if c < 3:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '+'
            elif c < 21:
                ch = '-'
            elif c < 24:
                ch = '='
            elif c < 26:
                ch = '+'
            elif c < 27:
                ch = '='
            elif c < 28:
                ch = '-'
            elif c < 29:
                ch = '='
            elif c < 37:
                ch = '+'
            elif c < 40:
                ch = '='
            elif c < 41:
                ch = '-'
            elif c < 42:
                ch = '='
            elif c < 43:
                ch = '+'
            elif c < 44:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 64:
                ch = '='
            elif c < 65:
                ch = '-'
            elif c < 66:
                ch = '+'
            elif c < 69:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 71:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 78:
                ch = '#'
            elif c < 88:
                ch = '*'
            elif c < 89:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 92:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 97:
                ch = '#'
            elif c < 100:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 111:
                ch = '-'
            elif c < 112:
                ch = ':'
            elif c < 113:
                ch = '='
            elif c < 114:
                ch = '-'
            elif c < 116:
                ch = '*'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 120:
                ch = '='
            elif c < 121:
                ch = '+'
            elif c < 123:
                ch = '*'
            elif c < 126:
                ch = '+'
            elif c < 127:
                ch = '='
            elif c < 138:
                ch = '*'
            elif c < 148:
                ch = '#'
            elif c < 149:
                ch = '*'
            elif c < 151:
                ch = '+'
            elif c < 152:
                ch = '='
            elif c < 153:
                ch = '*'
            elif c < 166:
                ch = '#'
            else:
                ch = '%'
        elif r == 64:
            if c < 4:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 22:
                ch = '-'
            elif c < 25:
                ch = '='
            elif c < 27:
                ch = '+'
            elif c < 28:
                ch = '='
            elif c < 29:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '='
            elif c < 37:
                ch = '-'
            elif c < 38:
                ch = '='
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 44:
                ch = '%'
            elif c < 45:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 49:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 58:
                ch = '@'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '+'
            elif c < 66:
                ch = '='
            elif c < 67:
                ch = '*'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 85:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 95:
                ch = '#'
            elif c < 96:
                ch = '*'
            elif c < 105:
                ch = '+'
            elif c < 107:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 111:
                ch = '-'
            elif c < 112:
                ch = '='
            elif c < 113:
                ch = ':'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '*'
            elif c < 117:
                ch = '%'
            elif c < 119:
                ch = '#'
            elif c < 120:
                ch = '*'
            elif c < 122:
                ch = '='
            elif c < 123:
                ch = '+'
            elif c < 124:
                ch = '*'
            elif c < 127:
                ch = '+'
            elif c < 128:
                ch = '-'
            elif c < 141:
                ch = '*'
            elif c < 145:
                ch = '#'
            elif c < 146:
                ch = '*'
            elif c < 149:
                ch = '#'
            elif c < 151:
                ch = '*'
            elif c < 152:
                ch = '+'
            elif c < 153:
                ch = '='
            elif c < 154:
                ch = '*'
            elif c < 166:
                ch = '#'
            else:
                ch = '%'
        elif r == 65:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 4:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '-'
            elif c < 25:
                ch = '='
            elif c < 28:
                ch = '+'
            elif c < 29:
                ch = '='
            elif c < 30:
                ch = '-'
            elif c < 32:
                ch = '='
            elif c < 35:
                ch = '-'
            elif c < 36:
                ch = '='
            elif c < 37:
                ch = '+'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 44:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 49:
                ch = '%'
            elif c < 50:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 58:
                ch = '@'
            elif c < 59:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 67:
                ch = '+'
            elif c < 70:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 94:
                ch = '#'
            elif c < 106:
                ch = '*'
            elif c < 107:
                ch = '#'
            elif c < 108:
                ch = '*'
            elif c < 109:
                ch = '='
            elif c < 111:
                ch = '-'
            elif c < 112:
                ch = '+'
            elif c < 113:
                ch = '-'
            elif c < 114:
                ch = '#'
            elif c < 118:
                ch = '%'
            elif c < 121:
                ch = '#'
            elif c < 122:
                ch = '='
            elif c < 123:
                ch = ':'
            elif c < 124:
                ch = '='
            elif c < 125:
                ch = '+'
            elif c < 126:
                ch = '='
            elif c < 128:
                ch = '+'
            elif c < 129:
                ch = '='
            elif c < 141:
                ch = '*'
            elif c < 150:
                ch = '#'
            elif c < 151:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 154:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 169:
                ch = '#'
            else:
                ch = '%'
        elif r == 66:
            if c < 1:
                ch = '*'
            elif c < 4:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 23:
                ch = '+'
            elif c < 25:
                ch = '-'
            elif c < 29:
                ch = '='
            elif c < 30:
                ch = '-'
            elif c < 31:
                ch = ':'
            elif c < 32:
                ch = '-'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 42:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 50:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 67:
                ch = '*'
            elif c < 68:
                ch = '+'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 78:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 89:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 95:
                ch = '#'
            elif c < 97:
                ch = '%'
            elif c < 99:
                ch = '#'
            elif c < 104:
                ch = '*'
            elif c < 105:
                ch = '#'
            elif c < 106:
                ch = '%'
            elif c < 107:
                ch = '#'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = '-'
            elif c < 112:
                ch = '='
            elif c < 114:
                ch = '*'
            elif c < 117:
                ch = '#'
            elif c < 119:
                ch = '%'
            elif c < 122:
                ch = '#'
            elif c < 123:
                ch = '+'
            elif c < 124:
                ch = ':'
            elif c < 126:
                ch = '='
            elif c < 127:
                ch = '-'
            elif c < 130:
                ch = '='
            elif c < 134:
                ch = '*'
            elif c < 137:
                ch = '#'
            elif c < 141:
                ch = '*'
            elif c < 151:
                ch = '#'
            elif c < 153:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '+'
            elif c < 173:
                ch = '#'
            else:
                ch = '%'
        elif r == 67:
            if c < 1:
                ch = '*'
            elif c < 5:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 17:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 24:
                ch = '-'
            elif c < 25:
                ch = ':'
            elif c < 27:
                ch = '-'
            elif c < 28:
                ch = '='
            elif c < 29:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 48:
                ch = '*'
            elif c < 49:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 53:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 67:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 72:
                ch = '#'
            elif c < 73:
                ch = '%'
            elif c < 81:
                ch = '@'
            elif c < 94:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 98:
                ch = '%'
            elif c < 100:
                ch = '#'
            elif c < 101:
                ch = '*'
            elif c < 102:
                ch = '#'
            elif c < 105:
                ch = '%'
            elif c < 106:
                ch = '#'
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = '-'
            elif c < 111:
                ch = '='
            elif c < 112:
                ch = '#'
            elif c < 113:
                ch = '*'
            elif c < 115:
                ch = '-'
            elif c < 116:
                ch = '='
            elif c < 117:
                ch = '+'
            elif c < 118:
                ch = '*'
            elif c < 120:
                ch = '#'
            elif c < 123:
                ch = '*'
            elif c < 124:
                ch = '+'
            elif c < 125:
                ch = '-'
            elif c < 126:
                ch = '='
            elif c < 127:
                ch = '+'
            elif c < 128:
                ch = '-'
            elif c < 131:
                ch = ':'
            elif c < 132:
                ch = '='
            elif c < 142:
                ch = '*'
            elif c < 152:
                ch = '#'
            elif c < 154:
                ch = '*'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '-'
            elif c < 157:
                ch = '='
            elif c < 158:
                ch = '*'
            elif c < 174:
                ch = '#'
            else:
                ch = '%'
        elif r == 68:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '*'
            elif c < 3:
                ch = '#'
            elif c < 11:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 26:
                ch = '='
            elif c < 29:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 50:
                ch = '#'
            elif c < 52:
                ch = '*'
            elif c < 54:
                ch = '#'
            elif c < 61:
                ch = '%'
            elif c < 64:
                ch = '#'
            elif c < 66:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 75:
                ch = '%'
            elif c < 90:
                ch = '@'
            elif c < 93:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 101:
                ch = '%'
            elif c < 103:
                ch = '@'
            elif c < 105:
                ch = '%'
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = '-'
            elif c < 111:
                ch = '#'
            elif c < 112:
                ch = '%'
            elif c < 113:
                ch = '+'
            elif c < 115:
                ch = '-'
            elif c < 118:
                ch = ':'
            elif c < 119:
                ch = '-'
            elif c < 121:
                ch = '+'
            elif c < 122:
                ch = '*'
            elif c < 125:
                ch = '='
            elif c < 126:
                ch = '-'
            elif c < 127:
                ch = ':'
            elif c < 129:
                ch = '+'
            elif c < 130:
                ch = ':'
            elif c < 132:
                ch = '.'
            elif c < 133:
                ch = ':'
            elif c < 134:
                ch = '-'
            elif c < 135:
                ch = '='
            elif c < 136:
                ch = '+'
            elif c < 144:
                ch = '*'
            elif c < 154:
                ch = '#'
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 158:
                ch = '-'
            elif c < 159:
                ch = '*'
            elif c < 178:
                ch = '#'
            else:
                ch = '%'
        elif r == 69:
            if c < 2:
                ch = '*'
            elif c < 5:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 12:
                ch = '='
            elif c < 14:
                ch = '+'
            elif c < 17:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 31:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 39:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 45:
                ch = '#'
            elif c < 50:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 53:
                ch = '*'
            elif c < 55:
                ch = '+'
            elif c < 56:
                ch = '*'
            elif c < 62:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 75:
                ch = '%'
            elif c < 102:
                ch = '@'
            elif c < 103:
                ch = '%'
            elif c < 104:
                ch = '#'
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = '*'
            elif c < 111:
                ch = '%'
            elif c < 112:
                ch = '#'
            elif c < 113:
                ch = '='
            elif c < 116:
                ch = '-'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = ':'
            elif c < 121:
                ch = '.'
            elif c < 122:
                ch = '-'
            elif c < 123:
                ch = '+'
            elif c < 124:
                ch = ':'
            elif c < 125:
                ch = '.'
            elif c < 126:
                ch = '-'
            elif c < 127:
                ch = '='
            elif c < 128:
                ch = ':'
            elif c < 129:
                ch = '='
            elif c < 130:
                ch = '*'
            elif c < 131:
                ch = '+'
            elif c < 132:
                ch = '='
            elif c < 133:
                ch = '-'
            elif c < 134:
                ch = ':'
            elif c < 135:
                ch = '.'
            elif c < 136:
                ch = ':'
            elif c < 137:
                ch = '-'
            elif c < 138:
                ch = '+'
            elif c < 144:
                ch = '*'
            elif c < 154:
                ch = '#'
            elif c < 156:
                ch = '*'
            elif c < 157:
                ch = '+'
            elif c < 159:
                ch = '-'
            elif c < 160:
                ch = '*'
            else:
                ch = '#'
        elif r == 70:
            if c < 3:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 7:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 12:
                ch = '*'
            elif c < 15:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 23:
                ch = '+'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '+'
            elif c < 46:
                ch = '*'
            elif c < 51:
                ch = '+'
            elif c < 54:
                ch = '*'
            elif c < 55:
                ch = '+'
            elif c < 56:
                ch = '='
            elif c < 57:
                ch = '*'
            elif c < 59:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 71:
                ch = '#'
            elif c < 72:
                ch = '*'
            elif c < 75:
                ch = '#'
            elif c < 76:
                ch = '%'
            elif c < 100:
                ch = '@'
            elif c < 102:
                ch = '%'
            elif c < 104:
                ch = '#'
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 112:
                ch = '*'
            elif c < 113:
                ch = '='
            elif c < 114:
                ch = '-'
            elif c < 119:
                ch = '='
            elif c < 120:
                ch = ':'
            elif c < 122:
                ch = '.'
            elif c < 123:
                ch = '-'
            elif c < 124:
                ch = '+'
            elif c < 125:
                ch = ':'
            elif c < 126:
                ch = '.'
            elif c < 127:
                ch = ':'
            elif c < 128:
                ch = '='
            elif c < 129:
                ch = '-'
            elif c < 130:
                ch = '='
            elif c < 131:
                ch = '-'
            elif c < 132:
                ch = '='
            elif c < 133:
                ch = '+'
            elif c < 134:
                ch = '*'
            elif c < 135:
                ch = '='
            elif c < 136:
                ch = '-'
            elif c < 138:
                ch = ':'
            elif c < 139:
                ch = '-'
            elif c < 140:
                ch = '='
            elif c < 143:
                ch = '*'
            elif c < 155:
                ch = '#'
            elif c < 157:
                ch = '*'
            elif c < 158:
                ch = '+'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '-'
            elif c < 161:
                ch = '*'
            else:
                ch = '#'
        elif r == 71:
            if c < 1:
                ch = '='
            elif c < 2:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 12:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '+'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '+'
            elif c < 47:
                ch = '='
            elif c < 49:
                ch = '+'
            elif c < 56:
                ch = '*'
            elif c < 57:
                ch = '+'
            elif c < 58:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 100:
                ch = '@'
            elif c < 102:
                ch = '%'
            elif c < 103:
                ch = '#'
            elif c < 106:
                ch = '*'
            elif c < 107:
                ch = '#'
            elif c < 108:
                ch = '%'
            elif c < 109:
                ch = '#'
            elif c < 110:
                ch = '+'
            elif c < 111:
                ch = '#'
            elif c < 112:
                ch = '*'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '+'
            elif c < 118:
                ch = '='
            elif c < 119:
                ch = '+'
            elif c < 120:
                ch = '='
            elif c < 121:
                ch = '-'
            elif c < 123:
                ch = ':'
            elif c < 125:
                ch = '+'
            elif c < 126:
                ch = ':'
            elif c < 128:
                ch = '.'
            elif c < 129:
                ch = '-'
            elif c < 130:
                ch = '+'
            elif c < 131:
                ch = '='
            elif c < 133:
                ch = '.'
            elif c < 134:
                ch = ':'
            elif c < 135:
                ch = '='
            elif c < 137:
                ch = '+'
            elif c < 138:
                ch = '='
            elif c < 141:
                ch = '-'
            elif c < 142:
                ch = '='
            elif c < 143:
                ch = '+'
            elif c < 144:
                ch = '*'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 159:
                ch = '*'
            elif c < 161:
                ch = '='
            elif c < 162:
                ch = '*'
            else:
                ch = '#'
        elif r == 72:
            if c < 5:
                ch = '*'
            elif c < 10:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 34:
                ch = '='
            elif c < 35:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '@'
            elif c < 40:
                ch = '#'
            elif c < 41:
                ch = '+'
            elif c < 42:
                ch = '='
            elif c < 45:
                ch = ':'
            elif c < 47:
                ch = '-'
            elif c < 48:
                ch = '+'
            elif c < 49:
                ch = '*'
            elif c < 57:
                ch = '#'
            elif c < 58:
                ch = '*'
            elif c < 64:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 77:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 99:
                ch = '@'
            elif c < 101:
                ch = '%'
            elif c < 102:
                ch = '#'
            elif c < 103:
                ch = '*'
            elif c < 104:
                ch = '#'
            elif c < 105:
                ch = '*'
            elif c < 106:
                ch = '%'
            elif c < 108:
                ch = '@'
            elif c < 109:
                ch = '%'
            elif c < 110:
                ch = '-'
            elif c < 111:
                ch = '*'
            elif c < 112:
                ch = '%'
            elif c < 113:
                ch = '*'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '*'
            elif c < 121:
                ch = '+'
            elif c < 122:
                ch = '='
            elif c < 124:
                ch = '-'
            elif c < 126:
                ch = '*'
            elif c < 127:
                ch = '-'
            elif c < 130:
                ch = '.'
            elif c < 132:
                ch = '='
            elif c < 136:
                ch = '.'
            elif c < 137:
                ch = ':'
            elif c < 138:
                ch = '-'
            elif c < 142:
                ch = '='
            elif c < 144:
                ch = '-'
            elif c < 145:
                ch = '='
            elif c < 146:
                ch = '+'
            elif c < 155:
                ch = '*'
            elif c < 157:
                ch = '#'
            elif c < 160:
                ch = '*'
            elif c < 162:
                ch = '+'
            elif c < 163:
                ch = '*'
            else:
                ch = '#'
        elif r == 73:
            if c < 2:
                ch = '*'
            elif c < 4:
                ch = '#'
            elif c < 6:
                ch = '%'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '-'
            elif c < 34:
                ch = '='
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '+'
            elif c < 38:
                ch = '='
            elif c < 39:
                ch = '+'
            elif c < 41:
                ch = '*'
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '-'
            elif c < 44:
                ch = ':'
            elif c < 46:
                ch = '.'
            elif c < 47:
                ch = ':'
            elif c < 48:
                ch = '-'
            elif c < 49:
                ch = '+'
            elif c < 50:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 54:
                ch = '*'
            elif c < 58:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 67:
                ch = '#'
            elif c < 69:
                ch = '%'
            elif c < 73:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '#'
            elif c < 80:
                ch = '%'
            elif c < 98:
                ch = '@'
            elif c < 100:
                ch = '%'
            elif c < 102:
                ch = '#'
            elif c < 103:
                ch = '*'
            elif c < 104:
                ch = '@'
            elif c < 105:
                ch = '%'
            elif c < 109:
                ch = '@'
            elif c < 110:
                ch = '*'
            elif c < 111:
                ch = '='
            elif c < 112:
                ch = '@'
            elif c < 113:
                ch = '%'
            elif c < 115:
                ch = '*'
            elif c < 117:
                ch = '#'
            elif c < 118:
                ch = '*'
            elif c < 123:
                ch = '+'
            elif c < 124:
                ch = '='
            elif c < 125:
                ch = '+'
            elif c < 127:
                ch = '*'
            elif c < 128:
                ch = '='
            elif c < 129:
                ch = ':'
            elif c < 131:
                ch = '.'
            elif c < 133:
                ch = '='
            elif c < 134:
                ch = ':'
            elif c < 140:
                ch = '-'
            elif c < 141:
                ch = '='
            elif c < 145:
                ch = '+'
            elif c < 149:
                ch = '='
            elif c < 154:
                ch = '-'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '+'
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 162:
                ch = '*'
            elif c < 163:
                ch = '+'
            elif c < 164:
                ch = '*'
            else:
                ch = '#'
        elif r == 74:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 16:
                ch = '+'
            elif c < 28:
                ch = '='
            elif c < 33:
                ch = '-'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 39:
                ch = '='
            elif c < 40:
                ch = '-'
            elif c < 42:
                ch = '*'
            elif c < 44:
                ch = '+'
            elif c < 45:
                ch = '='
            elif c < 46:
                ch = ':'
            elif c < 47:
                ch = '-'
            elif c < 48:
                ch = '='
            elif c < 49:
                ch = '+'
            elif c < 50:
                ch = '*'
            elif c < 55:
                ch = '+'
            elif c < 58:
                ch = '*'
            elif c < 59:
                ch = '#'
            elif c < 60:
                ch = '*'
            elif c < 79:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 98:
                ch = '@'
            elif c < 99:
                ch = '%'
            elif c < 101:
                ch = '#'
            elif c < 102:
                ch = '*'
            elif c < 103:
                ch = '+'
            elif c < 109:
                ch = '@'
            elif c < 110:
                ch = '%'
            elif c < 111:
                ch = '='
            elif c < 112:
                ch = '+'
            elif c < 113:
                ch = '%'
            elif c < 114:
                ch = '#'
            elif c < 115:
                ch = '+'
            elif c < 117:
                ch = '%'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 123:
                ch = '+'
            elif c < 126:
                ch = '='
            elif c < 128:
                ch = '+'
            elif c < 129:
                ch = '='
            elif c < 132:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 136:
                ch = '+'
            elif c < 144:
                ch = '='
            elif c < 148:
                ch = '-'
            elif c < 149:
                ch = ':'
            elif c < 152:
                ch = '-'
            elif c < 153:
                ch = '='
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 158:
                ch = '-'
            elif c < 159:
                ch = '+'
            elif c < 165:
                ch = '*'
            else:
                ch = '#'
        elif r == 75:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 32:
                ch = '-'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '+'
            elif c < 40:
                ch = '='
            elif c < 42:
                ch = '#'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 46:
                ch = '+'
            elif c < 48:
                ch = '*'
            elif c < 55:
                ch = '#'
            elif c < 59:
                ch = '*'
            elif c < 60:
                ch = '#'
            elif c < 61:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 84:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 101:
                ch = '%'
            elif c < 102:
                ch = '#'
            elif c < 103:
                ch = '*'
            elif c < 104:
                ch = '#'
            elif c < 106:
                ch = '%'
            elif c < 109:
                ch = '@'
            elif c < 110:
                ch = '#'
            elif c < 111:
                ch = '%'
            elif c < 112:
                ch = '#'
            elif c < 113:
                ch = '+'
            elif c < 114:
                ch = '%'
            elif c < 117:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 122:
                ch = '+'
            elif c < 128:
                ch = '='
            elif c < 139:
                ch = '-'
            elif c < 141:
                ch = ':'
            elif c < 151:
                ch = '.'
            elif c < 153:
                ch = ':'
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 158:
                ch = '-'
            elif c < 159:
                ch = ':'
            elif c < 161:
                ch = '-'
            elif c < 163:
                ch = '='
            elif c < 164:
                ch = '+'
            elif c < 166:
                ch = '*'
            else:
                ch = '#'
        elif r == 76:
            if c < 4:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 19:
                ch = '='
            elif c < 20:
                ch = '-'
            elif c < 21:
                ch = '='
            elif c < 29:
                ch = '-'
            elif c < 32:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '+'
            elif c < 37:
                ch = '='
            elif c < 39:
                ch = '+'
            elif c < 40:
                ch = '*'
            elif c < 41:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 43:
                ch = '#'
            elif c < 44:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 51:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 61:
                ch = '#'
            elif c < 63:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 79:
                ch = '*'
            elif c < 82:
                ch = '#'
            elif c < 88:
                ch = '%'
            elif c < 97:
                ch = '@'
            elif c < 110:
                ch = '%'
            elif c < 112:
                ch = '@'
            elif c < 114:
                ch = '*'
            elif c < 115:
                ch = '%'
            elif c < 117:
                ch = '*'
            elif c < 122:
                ch = '+'
            elif c < 130:
                ch = '='
            elif c < 132:
                ch = '-'
            elif c < 140:
                ch = '='
            elif c < 142:
                ch = '-'
            elif c < 144:
                ch = ':'
            elif c < 151:
                ch = '.'
            elif c < 152:
                ch = '-'
            elif c < 153:
                ch = ':'
            elif c < 154:
                ch = '='
            elif c < 155:
                ch = ':'
            elif c < 157:
                ch = '.'
            elif c < 159:
                ch = ':'
            elif c < 160:
                ch = '='
            elif c < 161:
                ch = '-'
            elif c < 166:
                ch = ':'
            elif c < 167:
                ch = '='
            elif c < 168:
                ch = '+'
            elif c < 170:
                ch = '*'
            else:
                ch = '#'
        elif r == 77:
            if c < 3:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 28:
                ch = '-'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '+'
            elif c < 38:
                ch = '='
            elif c < 41:
                ch = '*'
            elif c < 42:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 59:
                ch = '%'
            elif c < 62:
                ch = '#'
            elif c < 64:
                ch = '*'
            elif c < 78:
                ch = '#'
            elif c < 80:
                ch = '*'
            elif c < 84:
                ch = '#'
            elif c < 89:
                ch = '%'
            elif c < 93:
                ch = '@'
            elif c < 94:
                ch = '%'
            elif c < 95:
                ch = '#'
            elif c < 97:
                ch = '%'
            elif c < 99:
                ch = '@'
            elif c < 100:
                ch = '#'
            elif c < 105:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 112:
                ch = '*'
            elif c < 113:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 117:
                ch = '*'
            elif c < 120:
                ch = '+'
            elif c < 121:
                ch = '*'
            elif c < 131:
                ch = '+'
            elif c < 134:
                ch = '='
            elif c < 141:
                ch = '+'
            elif c < 143:
                ch = '='
            elif c < 145:
                ch = '-'
            elif c < 147:
                ch = ':'
            elif c < 151:
                ch = '.'
            elif c < 153:
                ch = ':'
            elif c < 155:
                ch = '-'
            elif c < 159:
                ch = '.'
            elif c < 160:
                ch = ':'
            elif c < 162:
                ch = '+'
            elif c < 165:
                ch = '='
            elif c < 166:
                ch = '-'
            elif c < 170:
                ch = ':'
            elif c < 171:
                ch = '-'
            elif c < 172:
                ch = '+'
            else:
                ch = '#'
        elif r == 78:
            if c < 2:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 13:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 29:
                ch = '-'
            elif c < 33:
                ch = '='
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 43:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 65:
                ch = '*'
            elif c < 72:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 96:
                ch = '#'
            elif c < 97:
                ch = '*'
            elif c < 98:
                ch = '+'
            elif c < 99:
                ch = '*'
            elif c < 101:
                ch = '%'
            elif c < 102:
                ch = '+'
            elif c < 104:
                ch = '-'
            elif c < 106:
                ch = '='
            elif c < 110:
                ch = '-'
            elif c < 114:
                ch = ':'
            elif c < 115:
                ch = '-'
            elif c < 137:
                ch = '+'
            elif c < 138:
                ch = '*'
            elif c < 145:
                ch = '+'
            elif c < 147:
                ch = '='
            elif c < 150:
                ch = '-'
            elif c < 152:
                ch = ':'
            elif c < 153:
                ch = '.'
            elif c < 154:
                ch = ':'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = ':'
            elif c < 160:
                ch = '.'
            elif c < 161:
                ch = ':'
            elif c < 162:
                ch = '='
            elif c < 163:
                ch = '-'
            elif c < 164:
                ch = '='
            elif c < 166:
                ch = '+'
            elif c < 167:
                ch = '='
            elif c < 169:
                ch = '-'
            elif c < 171:
                ch = ':'
            elif c < 172:
                ch = '.'
            elif c < 173:
                ch = ':'
            elif c < 174:
                ch = '='
            elif c < 175:
                ch = '*'
            else:
                ch = '#'
        elif r == 79:
            if c < 2:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 15:
                ch = '='
            elif c < 16:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 26:
                ch = '-'
            elif c < 32:
                ch = '='
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '@'
            elif c < 39:
                ch = '%'
            elif c < 42:
                ch = '*'
            elif c < 43:
                ch = '#'
            elif c < 47:
                ch = '*'
            elif c < 52:
                ch = '#'
            elif c < 53:
                ch = '*'
            elif c < 55:
                ch = '#'
            elif c < 60:
                ch = '%'
            elif c < 64:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 94:
                ch = '#'
            elif c < 95:
                ch = '*'
            elif c < 98:
                ch = '+'
            elif c < 101:
                ch = '='
            elif c < 103:
                ch = '#'
            elif c < 104:
                ch = '-'
            elif c < 109:
                ch = ':'
            elif c < 114:
                ch = '.'
            elif c < 115:
                ch = '-'
            elif c < 116:
                ch = '*'
            elif c < 125:
                ch = '='
            elif c < 133:
                ch = '+'
            elif c < 134:
                ch = '='
            elif c < 150:
                ch = '+'
            elif c < 152:
                ch = '='
            elif c < 153:
                ch = '-'
            elif c < 159:
                ch = ':'
            elif c < 161:
                ch = '.'
            elif c < 164:
                ch = ':'
            elif c < 165:
                ch = '='
            elif c < 166:
                ch = '*'
            elif c < 167:
                ch = '#'
            elif c < 170:
                ch = '='
            elif c < 172:
                ch = '-'
            elif c < 173:
                ch = ':'
            elif c < 175:
                ch = '.'
            elif c < 176:
                ch = '-'
            elif c < 177:
                ch = '+'
            else:
                ch = '#'
        elif r == 80:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '+'
            elif c < 4:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 13:
                ch = '='
            elif c < 15:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 24:
                ch = '-'
            elif c < 25:
                ch = '='
            elif c < 27:
                ch = '+'
            elif c < 31:
                ch = '='
            elif c < 32:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 48:
                ch = '%'
            elif c < 53:
                ch = '#'
            elif c < 55:
                ch = '*'
            elif c < 56:
                ch = '#'
            elif c < 62:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 67:
                ch = '*'
            elif c < 90:
                ch = '#'
            elif c < 92:
                ch = '*'
            elif c < 97:
                ch = '+'
            elif c < 99:
                ch = '='
            elif c < 100:
                ch = '-'
            elif c < 101:
                ch = ':'
            elif c < 102:
                ch = '-'
            elif c < 104:
                ch = '#'
            elif c < 105:
                ch = '+'
            elif c < 107:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 113:
                ch = '='
            elif c < 114:
                ch = '-'
            elif c < 115:
                ch = '#'
            elif c < 116:
                ch = '+'
            elif c < 122:
                ch = '-'
            elif c < 136:
                ch = '='
            elif c < 144:
                ch = '+'
            elif c < 147:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '-'
            elif c < 162:
                ch = ':'
            elif c < 163:
                ch = '-'
            elif c < 164:
                ch = ':'
            elif c < 165:
                ch = '-'
            elif c < 166:
                ch = '='
            elif c < 167:
                ch = '#'
            elif c < 168:
                ch = '%'
            elif c < 169:
                ch = '+'
            elif c < 171:
                ch = '='
            elif c < 174:
                ch = '-'
            elif c < 176:
                ch = ':'
            elif c < 177:
                ch = '.'
            elif c < 178:
                ch = ':'
            elif c < 179:
                ch = '+'
            else:
                ch = '#'
        elif r == 81:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 12:
                ch = '+'
            elif c < 13:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 28:
                ch = '='
            elif c < 29:
                ch = '+'
            elif c < 30:
                ch = '*'
            elif c < 32:
                ch = '%'
            elif c < 35:
                ch = '*'
            elif c < 40:
                ch = '%'
            elif c < 45:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 59:
                ch = '#'
            elif c < 62:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 79:
                ch = '#'
            elif c < 81:
                ch = '*'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '='
            elif c < 89:
                ch = '-'
            elif c < 101:
                ch = '='
            elif c < 102:
                ch = '-'
            elif c < 103:
                ch = '='
            elif c < 104:
                ch = '*'
            elif c < 105:
                ch = '+'
            elif c < 106:
                ch = '-'
            elif c < 108:
                ch = '='
            elif c < 109:
                ch = '-'
            elif c < 114:
                ch = '='
            elif c < 115:
                ch = '%'
            elif c < 116:
                ch = '#'
            elif c < 119:
                ch = ':'
            elif c < 129:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 135:
                ch = '+'
            elif c < 137:
                ch = '='
            elif c < 142:
                ch = '+'
            elif c < 147:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 158:
                ch = ':'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '*'
            elif c < 161:
                ch = '+'
            elif c < 163:
                ch = '='
            elif c < 164:
                ch = '+'
            elif c < 166:
                ch = '-'
            elif c < 167:
                ch = '+'
            elif c < 168:
                ch = '*'
            elif c < 169:
                ch = '%'
            elif c < 170:
                ch = '+'
            elif c < 177:
                ch = '-'
            elif c < 178:
                ch = ':'
            elif c < 179:
                ch = '.'
            else:
                ch = ':'
        elif r == 82:
            if c < 3:
                ch = '#'
            elif c < 4:
                ch = '+'
            elif c < 6:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 27:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 67:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 73:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = ':'
            elif c < 89:
                ch = '.'
            elif c < 93:
                ch = ':'
            elif c < 97:
                ch = '-'
            elif c < 104:
                ch = '='
            elif c < 105:
                ch = '*'
            elif c < 115:
                ch = '-'
            elif c < 116:
                ch = '%'
            elif c < 117:
                ch = '*'
            elif c < 123:
                ch = ':'
            elif c < 128:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 142:
                ch = '+'
            elif c < 145:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 153:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 158:
                ch = '-'
            elif c < 159:
                ch = '+'
            elif c < 161:
                ch = '*'
            elif c < 163:
                ch = '+'
            elif c < 164:
                ch = '*'
            elif c < 167:
                ch = '='
            elif c < 168:
                ch = '+'
            elif c < 169:
                ch = '*'
            elif c < 170:
                ch = '#'
            elif c < 172:
                ch = '='
            elif c < 176:
                ch = '-'
            elif c < 177:
                ch = '='
            elif c < 179:
                ch = '-'
            else:
                ch = ':'
        elif r == 83:
            if c < 3:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 13:
                ch = '%'
            elif c < 15:
                ch = '#'
            elif c < 21:
                ch = '%'
            elif c < 31:
                ch = '@'
            elif c < 32:
                ch = '%'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 56:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 69:
                ch = '*'
            elif c < 70:
                ch = '+'
            elif c < 72:
                ch = '*'
            elif c < 74:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '-'
            elif c < 88:
                ch = ':'
            elif c < 92:
                ch = '.'
            elif c < 95:
                ch = ':'
            elif c < 99:
                ch = '-'
            elif c < 104:
                ch = '='
            elif c < 106:
                ch = '+'
            elif c < 115:
                ch = '-'
            elif c < 116:
                ch = '='
            elif c < 117:
                ch = '@'
            elif c < 118:
                ch = '*'
            elif c < 120:
                ch = '.'
            elif c < 124:
                ch = ':'
            elif c < 128:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 141:
                ch = '+'
            elif c < 143:
                ch = '*'
            elif c < 147:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 161:
                ch = '-'
            elif c < 162:
                ch = '+'
            elif c < 164:
                ch = '*'
            elif c < 165:
                ch = '+'
            elif c < 166:
                ch = '='
            elif c < 169:
                ch = '+'
            elif c < 170:
                ch = '*'
            elif c < 171:
                ch = '-'
            elif c < 172:
                ch = '='
            elif c < 173:
                ch = '+'
            elif c < 174:
                ch = '='
            elif c < 175:
                ch = '-'
            else:
                ch = '='
        elif r == 84:
            if c < 1:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 7:
                ch = '#'
            elif c < 10:
                ch = '%'
            elif c < 29:
                ch = '@'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '#'
            elif c < 34:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 53:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 72:
                ch = '+'
            elif c < 78:
                ch = '*'
            elif c < 82:
                ch = '+'
            elif c < 84:
                ch = '*'
            elif c < 85:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '='
            elif c < 90:
                ch = ':'
            elif c < 94:
                ch = '.'
            elif c < 97:
                ch = ':'
            elif c < 101:
                ch = '-'
            elif c < 105:
                ch = '='
            elif c < 106:
                ch = '+'
            elif c < 107:
                ch = '='
            elif c < 111:
                ch = ':'
            elif c < 116:
                ch = '-'
            elif c < 117:
                ch = '+'
            elif c < 118:
                ch = '@'
            elif c < 119:
                ch = '*'
            elif c < 120:
                ch = '.'
            elif c < 122:
                ch = ':'
            elif c < 128:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 140:
                ch = '+'
            elif c < 142:
                ch = '*'
            elif c < 147:
                ch = '+'
            elif c < 150:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 157:
                ch = '='
            elif c < 159:
                ch = '-'
            elif c < 161:
                ch = ':'
            elif c < 162:
                ch = '.'
            elif c < 163:
                ch = ':'
            elif c < 164:
                ch = '='
            elif c < 169:
                ch = '+'
            elif c < 170:
                ch = '#'
            elif c < 171:
                ch = '+'
            elif c < 172:
                ch = '-'
            elif c < 173:
                ch = '+'
            elif c < 174:
                ch = '#'
            elif c < 175:
                ch = '+'
            else:
                ch = '='
        elif r == 85:
            if c < 4:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 12:
                ch = '%'
            elif c < 25:
                ch = '@'
            elif c < 26:
                ch = '%'
            elif c < 27:
                ch = '@'
            elif c < 29:
                ch = '%'
            elif c < 31:
                ch = '*'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 38:
                ch = '%'
            elif c < 39:
                ch = '@'
            elif c < 41:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 74:
                ch = '+'
            elif c < 76:
                ch = '*'
            elif c < 78:
                ch = '+'
            elif c < 80:
                ch = '='
            elif c < 83:
                ch = '-'
            elif c < 85:
                ch = '='
            elif c < 86:
                ch = '+'
            elif c < 90:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '-'
            elif c < 96:
                ch = '.'
            elif c < 99:
                ch = ':'
            elif c < 102:
                ch = '-'
            elif c < 106:
                ch = '='
            elif c < 107:
                ch = '+'
            elif c < 108:
                ch = '-'
            elif c < 111:
                ch = ':'
            elif c < 117:
                ch = '-'
            elif c < 118:
                ch = '+'
            elif c < 119:
                ch = '@'
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = ':'
            elif c < 125:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 139:
                ch = '+'
            elif c < 140:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 157:
                ch = '='
            elif c < 161:
                ch = '-'
            elif c < 162:
                ch = ':'
            elif c < 164:
                ch = '.'
            elif c < 165:
                ch = ':'
            elif c < 166:
                ch = '='
            elif c < 169:
                ch = '+'
            elif c < 171:
                ch = '#'
            elif c < 173:
                ch = '='
            elif c < 174:
                ch = '+'
            elif c < 175:
                ch = '#'
            elif c < 176:
                ch = '+'
            else:
                ch = '='
        elif r == 86:
            if c < 2:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 8:
                ch = '%'
            elif c < 9:
                ch = '#'
            elif c < 13:
                ch = '%'
            elif c < 22:
                ch = '@'
            elif c < 24:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '*'
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 33:
                ch = '#'
            elif c < 58:
                ch = '@'
            elif c < 65:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 72:
                ch = '*'
            elif c < 75:
                ch = '+'
            elif c < 77:
                ch = '*'
            elif c < 82:
                ch = '+'
            elif c < 83:
                ch = '='
            elif c < 84:
                ch = '-'
            elif c < 86:
                ch = ':'
            elif c < 89:
                ch = '-'
            elif c < 90:
                ch = '='
            elif c < 93:
                ch = '*'
            elif c < 94:
                ch = '='
            elif c < 95:
                ch = ':'
            elif c < 99:
                ch = '.'
            elif c < 103:
                ch = ':'
            elif c < 104:
                ch = '-'
            elif c < 108:
                ch = '='
            elif c < 113:
                ch = ':'
            elif c < 118:
                ch = '-'
            elif c < 119:
                ch = '*'
            elif c < 120:
                ch = '%'
            elif c < 121:
                ch = '*'
            elif c < 122:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 154:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 161:
                ch = '-'
            elif c < 164:
                ch = ':'
            elif c < 166:
                ch = '.'
            elif c < 167:
                ch = ':'
            elif c < 168:
                ch = '='
            elif c < 170:
                ch = '*'
            elif c < 171:
                ch = '@'
            elif c < 172:
                ch = '*'
            elif c < 173:
                ch = '+'
            elif c < 174:
                ch = '='
            elif c < 175:
                ch = '+'
            elif c < 176:
                ch = '#'
            elif c < 177:
                ch = '+'
            else:
                ch = '='
        elif r == 87:
            if c < 2:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 7:
                ch = '%'
            elif c < 13:
                ch = '#'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 29:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 58:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 73:
                ch = '*'
            elif c < 76:
                ch = '+'
            elif c < 80:
                ch = '*'
            elif c < 85:
                ch = '+'
            elif c < 86:
                ch = '='
            elif c < 87:
                ch = '-'
            elif c < 89:
                ch = ':'
            elif c < 90:
                ch = '.'
            elif c < 91:
                ch = ':'
            elif c < 92:
                ch = '-'
            elif c < 93:
                ch = '='
            elif c < 94:
                ch = '+'
            elif c < 95:
                ch = '*'
            elif c < 96:
                ch = '+'
            elif c < 97:
                ch = '-'
            elif c < 98:
                ch = ':'
            elif c < 102:
                ch = '.'
            elif c < 103:
                ch = ':'
            elif c < 105:
                ch = '-'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = ':'
            elif c < 111:
                ch = '-'
            elif c < 115:
                ch = ':'
            elif c < 119:
                ch = '-'
            elif c < 120:
                ch = '*'
            elif c < 121:
                ch = '#'
            elif c < 122:
                ch = '*'
            elif c < 129:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 141:
                ch = '+'
            elif c < 146:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 159:
                ch = '='
            elif c < 162:
                ch = '-'
            elif c < 166:
                ch = ':'
            elif c < 168:
                ch = '.'
            elif c < 169:
                ch = '-'
            elif c < 170:
                ch = '+'
            elif c < 171:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 173:
                ch = '*'
            elif c < 174:
                ch = '+'
            elif c < 175:
                ch = '='
            elif c < 176:
                ch = '*'
            elif c < 177:
                ch = '#'
            elif c < 179:
                ch = '='
            else:
                ch = '+'
        elif r == 88:
            if c < 1:
                ch = '%'
            elif c < 4:
                ch = '@'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '%'
            elif c < 13:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '='
            elif c < 25:
                ch = '+'
            elif c < 27:
                ch = '='
            elif c < 31:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '%'
            elif c < 58:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 73:
                ch = '#'
            elif c < 82:
                ch = '*'
            elif c < 88:
                ch = '+'
            elif c < 89:
                ch = '='
            elif c < 90:
                ch = '-'
            elif c < 94:
                ch = '.'
            elif c < 95:
                ch = ':'
            elif c < 96:
                ch = '-'
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '='
            elif c < 100:
                ch = ':'
            elif c < 101:
                ch = '-'
            elif c < 104:
                ch = '='
            elif c < 105:
                ch = '-'
            elif c < 108:
                ch = '='
            elif c < 109:
                ch = '+'
            elif c < 111:
                ch = '-'
            elif c < 120:
                ch = ':'
            elif c < 121:
                ch = '+'
            elif c < 122:
                ch = '*'
            elif c < 123:
                ch = '='
            elif c < 132:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 137:
                ch = '+'
            elif c < 146:
                ch = '='
            elif c < 158:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 164:
                ch = '-'
            elif c < 168:
                ch = ':'
            elif c < 169:
                ch = '.'
            elif c < 170:
                ch = ':'
            elif c < 171:
                ch = '*'
            elif c < 172:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 175:
                ch = '+'
            elif c < 176:
                ch = '='
            elif c < 177:
                ch = '*'
            elif c < 178:
                ch = '#'
            else:
                ch = '='
        elif r == 89:
            if c < 2:
                ch = '@'
            elif c < 3:
                ch = '%'
            elif c < 5:
                ch = '='
            elif c < 6:
                ch = '*'
            elif c < 8:
                ch = '%'
            elif c < 9:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 30:
                ch = '='
            elif c < 31:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 67:
                ch = '%'
            elif c < 75:
                ch = '#'
            elif c < 84:
                ch = '*'
            elif c < 90:
                ch = '+'
            elif c < 91:
                ch = '='
            elif c < 92:
                ch = '-'
            elif c < 94:
                ch = ':'
            elif c < 95:
                ch = '.'
            elif c < 97:
                ch = ':'
            elif c < 98:
                ch = '-'
            elif c < 99:
                ch = '='
            elif c < 101:
                ch = '-'
            elif c < 102:
                ch = ':'
            elif c < 104:
                ch = '-'
            elif c < 107:
                ch = ':'
            elif c < 109:
                ch = '-'
            elif c < 110:
                ch = '='
            elif c < 120:
                ch = '-'
            elif c < 121:
                ch = '='
            elif c < 122:
                ch = '+'
            elif c < 123:
                ch = '='
            elif c < 124:
                ch = '-'
            elif c < 126:
                ch = ':'
            elif c < 130:
                ch = '-'
            elif c < 131:
                ch = ':'
            elif c < 132:
                ch = '-'
            elif c < 134:
                ch = '='
            elif c < 136:
                ch = '+'
            elif c < 146:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 163:
                ch = '='
            elif c < 166:
                ch = '-'
            elif c < 169:
                ch = ':'
            elif c < 170:
                ch = '.'
            elif c < 171:
                ch = ':'
            elif c < 172:
                ch = '#'
            elif c < 173:
                ch = '@'
            elif c < 174:
                ch = '#'
            elif c < 175:
                ch = '+'
            elif c < 176:
                ch = '='
            elif c < 177:
                ch = '*'
            elif c < 178:
                ch = '#'
            elif c < 179:
                ch = '*'
            else:
                ch = '='
        elif r == 90:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '*'
            elif c < 3:
                ch = '#'
            elif c < 4:
                ch = '%'
            elif c < 5:
                ch = '@'
            elif c < 6:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 20:
                ch = '+'
            elif c < 30:
                ch = '='
            elif c < 32:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 69:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 79:
                ch = '*'
            elif c < 80:
                ch = '#'
            elif c < 87:
                ch = '*'
            elif c < 91:
                ch = '+'
            elif c < 92:
                ch = '='
            elif c < 94:
                ch = '-'
            elif c < 98:
                ch = '='
            elif c < 100:
                ch = '-'
            elif c < 101:
                ch = '='
            elif c < 102:
                ch = '-'
            elif c < 103:
                ch = ':'
            elif c < 108:
                ch = '.'
            elif c < 109:
                ch = ':'
            elif c < 121:
                ch = '-'
            elif c < 123:
                ch = ':'
            elif c < 128:
                ch = '.'
            elif c < 130:
                ch = ':'
            elif c < 133:
                ch = '-'
            elif c < 144:
                ch = '='
            elif c < 152:
                ch = '+'
            elif c < 153:
                ch = '*'
            elif c < 163:
                ch = '+'
            elif c < 165:
                ch = '='
            elif c < 168:
                ch = '-'
            elif c < 170:
                ch = ':'
            elif c < 171:
                ch = '.'
            elif c < 172:
                ch = '-'
            elif c < 174:
                ch = '%'
            elif c < 177:
                ch = '+'
            elif c < 179:
                ch = '#'
            else:
                ch = '+'
        elif r == 91:
            if c < 1:
                ch = '%'
            elif c < 4:
                ch = '@'
            elif c < 6:
                ch = '%'
            elif c < 8:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 31:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 39:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 77:
                ch = '#'
            elif c < 78:
                ch = '*'
            elif c < 83:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 92:
                ch = '+'
            elif c < 93:
                ch = '='
            elif c < 95:
                ch = '-'
            elif c < 102:
                ch = '='
            elif c < 103:
                ch = '-'
            elif c < 114:
                ch = '.'
            elif c < 118:
                ch = ':'
            elif c < 130:
                ch = '.'
            elif c < 131:
                ch = ':'
            elif c < 135:
                ch = '-'
            elif c < 142:
                ch = '='
            elif c < 148:
                ch = '+'
            elif c < 160:
                ch = '*'
            elif c < 164:
                ch = '+'
            elif c < 167:
                ch = '='
            elif c < 170:
                ch = '-'
            elif c < 171:
                ch = ':'
            elif c < 172:
                ch = '.'
            elif c < 173:
                ch = '='
            elif c < 174:
                ch = '%'
            elif c < 175:
                ch = '*'
            elif c < 177:
                ch = '+'
            elif c < 178:
                ch = '*'
            elif c < 179:
                ch = '%'
            else:
                ch = '#'
        elif r == 92:
            if c < 3:
                ch = '@'
            elif c < 6:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 31:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 39:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 72:
                ch = '%'
            elif c < 86:
                ch = '#'
            elif c < 93:
                ch = '*'
            elif c < 94:
                ch = '+'
            elif c < 96:
                ch = '-'
            elif c < 98:
                ch = '='
            elif c < 101:
                ch = '+'
            elif c < 103:
                ch = '='
            elif c < 104:
                ch = '-'
            elif c < 113:
                ch = '.'
            elif c < 114:
                ch = ' '
            elif c < 116:
                ch = '.'
            elif c < 117:
                ch = ':'
            elif c < 131:
                ch = '.'
            elif c < 132:
                ch = ':'
            elif c < 133:
                ch = '-'
            elif c < 134:
                ch = '.'
            elif c < 135:
                ch = ':'
            elif c < 141:
                ch = '='
            elif c < 147:
                ch = '+'
            elif c < 163:
                ch = '*'
            elif c < 166:
                ch = '+'
            elif c < 169:
                ch = '='
            elif c < 171:
                ch = '-'
            elif c < 172:
                ch = ':'
            elif c < 173:
                ch = '.'
            elif c < 175:
                ch = '*'
            elif c < 177:
                ch = '+'
            elif c < 178:
                ch = '*'
            else:
                ch = '%'
        elif r == 93:
            if c < 2:
                ch = '@'
            elif c < 5:
                ch = '%'
            elif c < 7:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 16:
                ch = '+'
            elif c < 17:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 26:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 61:
                ch = '@'
            elif c < 72:
                ch = '%'
            elif c < 87:
                ch = '#'
            elif c < 94:
                ch = '*'
            elif c < 95:
                ch = '+'
            elif c < 97:
                ch = ':'
            elif c < 98:
                ch = '='
            elif c < 103:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 106:
                ch = ':'
            elif c < 132:
                ch = '.'
            elif c < 133:
                ch = ':'
            elif c < 134:
                ch = '.'
            elif c < 135:
                ch = ':'
            elif c < 140:
                ch = '='
            elif c < 144:
                ch = '+'
            elif c < 164:
                ch = '*'
            elif c < 168:
                ch = '+'
            elif c < 171:
                ch = '='
            elif c < 172:
                ch = '-'
            elif c < 173:
                ch = ':'
            elif c < 174:
                ch = '-'
            elif c < 176:
                ch = '*'
            elif c < 178:
                ch = '+'
            elif c < 179:
                ch = '#'
            else:
                ch = '%'
        elif r == 94:
            if c < 1:
                ch = '@'
            elif c < 5:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 17:
                ch = '+'
            elif c < 22:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 63:
                ch = '@'
            elif c < 72:
                ch = '%'
            elif c < 88:
                ch = '#'
            elif c < 89:
                ch = '*'
            elif c < 90:
                ch = '#'
            elif c < 91:
                ch = '*'
            elif c < 94:
                ch = '#'
            elif c < 95:
                ch = '*'
            elif c < 96:
                ch = '+'
            elif c < 98:
                ch = ':'
            elif c < 99:
                ch = '='
            elif c < 100:
                ch = '+'
            elif c < 103:
                ch = '*'
            elif c < 105:
                ch = '+'
            elif c < 106:
                ch = '='
            elif c < 107:
                ch = '-'
            elif c < 132:
                ch = '.'
            elif c < 133:
                ch = ':'
            elif c < 134:
                ch = '.'
            elif c < 135:
                ch = '-'
            elif c < 139:
                ch = '='
            elif c < 143:
                ch = '+'
            elif c < 165:
                ch = '*'
            elif c < 169:
                ch = '+'
            elif c < 172:
                ch = '='
            elif c < 173:
                ch = '-'
            elif c < 174:
                ch = ':'
            elif c < 175:
                ch = '*'
            elif c < 176:
                ch = '#'
            elif c < 177:
                ch = '*'
            elif c < 178:
                ch = '+'
            elif c < 179:
                ch = '*'
            else:
                ch = '@'
        elif r == 95:
            if c < 3:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 10:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 12:
                ch = '*'
            elif c < 16:
                ch = '+'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '-'
            elif c < 21:
                ch = '='
            elif c < 26:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 64:
                ch = '@'
            elif c < 74:
                ch = '%'
            elif c < 95:
                ch = '#'
            elif c < 96:
                ch = '*'
            elif c < 97:
                ch = '+'
            elif c < 99:
                ch = ':'
            elif c < 100:
                ch = '='
            elif c < 101:
                ch = '+'
            elif c < 104:
                ch = '*'
            elif c < 107:
                ch = '+'
            elif c < 108:
                ch = '-'
            elif c < 124:
                ch = '.'
            elif c < 126:
                ch = ' '
            elif c < 132:
                ch = '.'
            elif c < 134:
                ch = ':'
            elif c < 135:
                ch = '='
            elif c < 136:
                ch = '-'
            elif c < 139:
                ch = '='
            elif c < 143:
                ch = '+'
            elif c < 163:
                ch = '*'
            elif c < 170:
                ch = '+'
            elif c < 171:
                ch = '='
            elif c < 172:
                ch = '+'
            elif c < 173:
                ch = '='
            elif c < 174:
                ch = ':'
            elif c < 175:
                ch = '='
            elif c < 179:
                ch = '#'
            else:
                ch = '%'
        elif r == 96:
            if c < 3:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 16:
                ch = '+'
            elif c < 19:
                ch = '='
            elif c < 26:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 96:
                ch = '#'
            elif c < 98:
                ch = '*'
            elif c < 99:
                ch = '-'
            elif c < 100:
                ch = ':'
            elif c < 101:
                ch = '-'
            elif c < 102:
                ch = '='
            elif c < 105:
                ch = '*'
            elif c < 107:
                ch = '+'
            elif c < 108:
                ch = '='
            elif c < 109:
                ch = '-'
            elif c < 131:
                ch = '.'
            elif c < 133:
                ch = ':'
            elif c < 134:
                ch = '-'
            elif c < 139:
                ch = '='
            elif c < 145:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 173:
                ch = '+'
            elif c < 175:
                ch = '-'
            elif c < 178:
                ch = '#'
            elif c < 179:
                ch = '%'
            else:
                ch = '@'
        elif r == 97:
            if c < 2:
                ch = '%'
            elif c < 5:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 15:
                ch = '+'
            elif c < 19:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 66:
                ch = '@'
            elif c < 76:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 99:
                ch = '*'
            elif c < 100:
                ch = '='
            elif c < 102:
                ch = '-'
            elif c < 103:
                ch = '='
            elif c < 106:
                ch = '*'
            elif c < 107:
                ch = '+'
            elif c < 109:
                ch = '='
            elif c < 110:
                ch = '-'
            elif c < 131:
                ch = '.'
            elif c < 133:
                ch = ':'
            elif c < 137:
                ch = '='
            elif c < 158:
                ch = '+'
            elif c < 160:
                ch = '*'
            elif c < 173:
                ch = '+'
            elif c < 174:
                ch = '='
            elif c < 175:
                ch = '-'
            elif c < 176:
                ch = '#'
            elif c < 178:
                ch = '%'
            else:
                ch = '@'
        elif r == 98:
            if c < 1:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 15:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 25:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 66:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '#'
            elif c < 80:
                ch = '%'
            elif c < 98:
                ch = '#'
            elif c < 100:
                ch = '*'
            elif c < 101:
                ch = '='
            elif c < 102:
                ch = '-'
            elif c < 104:
                ch = '='
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 110:
                ch = '='
            elif c < 111:
                ch = '-'
            elif c < 130:
                ch = '.'
            elif c < 132:
                ch = ':'
            elif c < 133:
                ch = '-'
            elif c < 137:
                ch = '='
            elif c < 158:
                ch = '+'
            elif c < 161:
                ch = '*'
            elif c < 174:
                ch = '+'
            elif c < 175:
                ch = '-'
            elif c < 176:
                ch = '#'
            elif c < 178:
                ch = '%'
            else:
                ch = '@'
        elif r == 99:
            if c < 5:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 15:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 24:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 68:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 100:
                ch = '#'
            elif c < 101:
                ch = '*'
            elif c < 102:
                ch = '+'
            elif c < 103:
                ch = '-'
            elif c < 104:
                ch = '='
            elif c < 105:
                ch = '+'
            elif c < 108:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 111:
                ch = '='
            elif c < 112:
                ch = '-'
            elif c < 130:
                ch = '.'
            elif c < 131:
                ch = ':'
            elif c < 133:
                ch = '-'
            elif c < 135:
                ch = '='
            elif c < 142:
                ch = '+'
            elif c < 143:
                ch = '*'
            elif c < 158:
                ch = '+'
            elif c < 163:
                ch = '*'
            elif c < 166:
                ch = '+'
            elif c < 167:
                ch = '='
            elif c < 174:
                ch = '+'
            elif c < 175:
                ch = '='
            elif c < 177:
                ch = '%'
            else:
                ch = '@'
        elif r == 100:
            if c < 3:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 15:
                ch = '+'
            elif c < 20:
                ch = '='
            elif c < 24:
                ch = '-'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 71:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 102:
                ch = '#'
            elif c < 103:
                ch = '+'
            elif c < 105:
                ch = '='
            elif c < 110:
                ch = '*'
            elif c < 112:
                ch = '+'
            elif c < 113:
                ch = '-'
            elif c < 129:
                ch = '.'
            elif c < 130:
                ch = ':'
            elif c < 132:
                ch = '-'
            elif c < 135:
                ch = '='
            elif c < 138:
                ch = '+'
            elif c < 147:
                ch = '*'
            elif c < 157:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 165:
                ch = '+'
            elif c < 167:
                ch = '='
            elif c < 172:
                ch = '+'
            elif c < 173:
                ch = '='
            elif c < 175:
                ch = '+'
            elif c < 177:
                ch = '%'
            else:
                ch = '@'
        elif r == 101:
            if c < 3:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 30:
                ch = '='
            elif c < 33:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 72:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 84:
                ch = '%'
            elif c < 103:
                ch = '#'
            elif c < 104:
                ch = '*'
            elif c < 106:
                ch = '='
            elif c < 107:
                ch = '*'
            elif c < 108:
                ch = '#'
            elif c < 111:
                ch = '*'
            elif c < 113:
                ch = '+'
            elif c < 114:
                ch = '='
            elif c < 130:
                ch = '.'
            elif c < 132:
                ch = '-'
            elif c < 133:
                ch = '+'
            elif c < 134:
                ch = '='
            elif c < 137:
                ch = '+'
            elif c < 150:
                ch = '*'
            elif c < 156:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 167:
                ch = '+'
            elif c < 168:
                ch = '='
            elif c < 172:
                ch = '+'
            elif c < 173:
                ch = '='
            elif c < 174:
                ch = '*'
            elif c < 175:
                ch = '#'
            else:
                ch = '@'
        elif r == 102:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '*'
            elif c < 4:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 29:
                ch = '='
            elif c < 32:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 74:
                ch = '@'
            elif c < 86:
                ch = '%'
            elif c < 104:
                ch = '#'
            elif c < 105:
                ch = '*'
            elif c < 107:
                ch = '='
            elif c < 112:
                ch = '*'
            elif c < 114:
                ch = '+'
            elif c < 115:
                ch = '='
            elif c < 129:
                ch = '.'
            elif c < 130:
                ch = ':'
            elif c < 131:
                ch = '-'
            elif c < 132:
                ch = '='
            elif c < 136:
                ch = '+'
            elif c < 153:
                ch = '*'
            elif c < 156:
                ch = '+'
            elif c < 161:
                ch = '*'
            elif c < 167:
                ch = '+'
            elif c < 168:
                ch = '='
            elif c < 173:
                ch = '+'
            elif c < 174:
                ch = '#'
            elif c < 179:
                ch = '%'
            else:
                ch = '@'
        elif r == 103:
            if c < 12:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 28:
                ch = '='
            elif c < 32:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 73:
                ch = '@'
            elif c < 86:
                ch = '%'
            elif c < 105:
                ch = '#'
            elif c < 106:
                ch = '*'
            elif c < 108:
                ch = '+'
            elif c < 109:
                ch = '*'
            elif c < 110:
                ch = '#'
            elif c < 113:
                ch = '*'
            elif c < 115:
                ch = '+'
            elif c < 116:
                ch = '='
            elif c < 129:
                ch = '.'
            elif c < 130:
                ch = ':'
            elif c < 131:
                ch = '-'
            elif c < 132:
                ch = '='
            elif c < 135:
                ch = '+'
            elif c < 155:
                ch = '*'
            elif c < 156:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 167:
                ch = '+'
            elif c < 168:
                ch = '='
            elif c < 171:
                ch = '+'
            elif c < 172:
                ch = '='
            elif c < 173:
                ch = '+'
            elif c < 174:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 177:
                ch = '*'
            elif c < 179:
                ch = '#'
            else:
                ch = '@'
        elif r == 104:
            if c < 7:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 29:
                ch = '='
            elif c < 32:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 74:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 106:
                ch = '#'
            elif c < 107:
                ch = '*'
            elif c < 109:
                ch = '+'
            elif c < 110:
                ch = '*'
            elif c < 111:
                ch = '#'
            elif c < 114:
                ch = '*'
            elif c < 116:
                ch = '+'
            elif c < 117:
                ch = '='
            elif c < 118:
                ch = ':'
            elif c < 127:
                ch = '.'
            elif c < 129:
                ch = ':'
            elif c < 131:
                ch = '-'
            elif c < 134:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 164:
                ch = '+'
            elif c < 165:
                ch = '*'
            elif c < 172:
                ch = '+'
            elif c < 173:
                ch = '#'
            elif c < 174:
                ch = '%'
            elif c < 177:
                ch = '*'
            elif c < 179:
                ch = '#'
            else:
                ch = '%'
        elif r == 105:
            if c < 1:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 15:
                ch = '+'
            elif c < 28:
                ch = '='
            elif c < 31:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 75:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 107:
                ch = '#'
            elif c < 108:
                ch = '*'
            elif c < 110:
                ch = '+'
            elif c < 114:
                ch = '#'
            elif c < 115:
                ch = '*'
            elif c < 116:
                ch = '+'
            elif c < 118:
                ch = '*'
            elif c < 119:
                ch = '='
            elif c < 129:
                ch = '-'
            elif c < 130:
                ch = '='
            elif c < 134:
                ch = '+'
            elif c < 164:
                ch = '*'
            elif c < 166:
                ch = '+'
            elif c < 170:
                ch = '*'
            elif c < 172:
                ch = '+'
            elif c < 173:
                ch = '%'
            else:
                ch = '#'
        elif r == 106:
            if c < 7:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 17:
                ch = '+'
            elif c < 26:
                ch = '='
            elif c < 31:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 108:
                ch = '#'
            elif c < 109:
                ch = '*'
            elif c < 111:
                ch = '+'
            elif c < 116:
                ch = '#'
            elif c < 118:
                ch = '*'
            elif c < 119:
                ch = '#'
            elif c < 122:
                ch = '*'
            elif c < 129:
                ch = '+'
            elif c < 131:
                ch = '*'
            elif c < 133:
                ch = '+'
            elif c < 169:
                ch = '*'
            elif c < 171:
                ch = '+'
            elif c < 172:
                ch = '#'
            elif c < 173:
                ch = '@'
            elif c < 176:
                ch = '%'
            elif c < 177:
                ch = '#'
            elif c < 179:
                ch = '*'
            else:
                ch = '+'
        elif r == 107:
            if c < 3:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 25:
                ch = '='
            elif c < 30:
                ch = '+'
            elif c < 31:
                ch = '*'
            elif c < 32:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 81:
                ch = '@'
            elif c < 89:
                ch = '%'
            elif c < 109:
                ch = '#'
            elif c < 110:
                ch = '*'
            elif c < 112:
                ch = '+'
            elif c < 119:
                ch = '#'
            elif c < 168:
                ch = '*'
            elif c < 169:
                ch = '+'
            elif c < 170:
                ch = '='
            elif c < 171:
                ch = '*'
            elif c < 173:
                ch = '@'
            elif c < 174:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 177:
                ch = '*'
            else:
                ch = '+'
        elif r == 108:
            if c < 1:
                ch = '%'
            elif c < 3:
                ch = '#'
            elif c < 6:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 29:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 33:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 89:
                ch = '%'
            elif c < 90:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 111:
                ch = '#'
            elif c < 113:
                ch = '+'
            elif c < 114:
                ch = '*'
            elif c < 124:
                ch = '#'
            elif c < 167:
                ch = '*'
            elif c < 169:
                ch = '+'
            elif c < 170:
                ch = '*'
            elif c < 174:
                ch = '@'
            elif c < 175:
                ch = '#'
            elif c < 177:
                ch = '*'
            else:
                ch = '+'
        elif r == 109:
            if c < 5:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 10:
                ch = '='
            elif c < 12:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 28:
                ch = '+'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 84:
                ch = '@'
            elif c < 92:
                ch = '%'
            elif c < 93:
                ch = '#'
            elif c < 94:
                ch = '%'
            elif c < 95:
                ch = '#'
            elif c < 97:
                ch = '%'
            elif c < 112:
                ch = '#'
            elif c < 114:
                ch = '+'
            elif c < 134:
                ch = '#'
            elif c < 166:
                ch = '*'
            elif c < 167:
                ch = '+'
            elif c < 168:
                ch = '*'
            elif c < 170:
                ch = '#'
            elif c < 173:
                ch = '@'
            elif c < 174:
                ch = '%'
            elif c < 176:
                ch = '#'
            elif c < 177:
                ch = '*'
            else:
                ch = '+'
        elif r == 110:
            if c < 5:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 9:
                ch = '#'
            elif c < 10:
                ch = '%'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '@'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 27:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 49:
                ch = '@'
            elif c < 51:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 67:
                ch = '%'
            elif c < 87:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 100:
                ch = '#'
            elif c < 101:
                ch = '%'
            elif c < 113:
                ch = '#'
            elif c < 115:
                ch = '+'
            elif c < 134:
                ch = '#'
            elif c < 139:
                ch = '*'
            elif c < 142:
                ch = '#'
            elif c < 164:
                ch = '*'
            elif c < 165:
                ch = '+'
            elif c < 169:
                ch = '*'
            elif c < 173:
                ch = '@'
            elif c < 175:
                ch = '%'
            elif c < 178:
                ch = '*'
            else:
                ch = '+'
        elif r == 111:
            if c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '#'
            elif c < 14:
                ch = '@'
            elif c < 15:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 31:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 49:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 64:
                ch = '@'
            elif c < 68:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 102:
                ch = '%'
            elif c < 103:
                ch = '#'
            elif c < 104:
                ch = '%'
            elif c < 114:
                ch = '#'
            elif c < 116:
                ch = '*'
            elif c < 137:
                ch = '#'
            elif c < 139:
                ch = '*'
            elif c < 143:
                ch = '#'
            elif c < 161:
                ch = '*'
            elif c < 162:
                ch = '#'
            elif c < 163:
                ch = '*'
            elif c < 164:
                ch = '='
            elif c < 165:
                ch = '+'
            elif c < 167:
                ch = '*'
            elif c < 168:
                ch = '#'
            elif c < 169:
                ch = '%'
            elif c < 173:
                ch = '@'
            elif c < 174:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 178:
                ch = '*'
            else:
                ch = '+'
        elif r == 112:
            if c < 5:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 13:
                ch = '*'
            elif c < 16:
                ch = '@'
            elif c < 17:
                ch = '%'
            elif c < 18:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 28:
                ch = '*'
            elif c < 30:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '+'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 61:
                ch = '%'
            elif c < 62:
                ch = '@'
            elif c < 68:
                ch = '%'
            elif c < 90:
                ch = '@'
            elif c < 102:
                ch = '%'
            elif c < 103:
                ch = '#'
            elif c < 104:
                ch = '%'
            elif c < 115:
                ch = '#'
            elif c < 117:
                ch = '*'
            elif c < 144:
                ch = '#'
            elif c < 149:
                ch = '*'
            elif c < 151:
                ch = '#'
            elif c < 155:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 162:
                ch = '*'
            elif c < 163:
                ch = '+'
            elif c < 164:
                ch = '='
            elif c < 167:
                ch = '*'
            elif c < 168:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 174:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 178:
                ch = '*'
            else:
                ch = '+'
        elif r == 113:
            if c < 11:
                ch = '*'
            elif c < 12:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 15:
                ch = '*'
            elif c < 16:
                ch = '%'
            elif c < 19:
                ch = '@'
            elif c < 20:
                ch = '%'
            elif c < 21:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 28:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 42:
                ch = '%'
            elif c < 66:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 72:
                ch = '@'
            elif c < 73:
                ch = '%'
            elif c < 91:
                ch = '@'
            elif c < 108:
                ch = '%'
            elif c < 116:
                ch = '#'
            elif c < 118:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 160:
                ch = '*'
            elif c < 161:
                ch = '#'
            elif c < 162:
                ch = '*'
            elif c < 164:
                ch = '+'
            elif c < 166:
                ch = '*'
            elif c < 167:
                ch = '#'
            elif c < 172:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 179:
                ch = '*'
            else:
                ch = '+'
        elif r == 114:
            if c < 4:
                ch = '*'
            elif c < 5:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 15:
                ch = '+'
            elif c < 16:
                ch = '='
            elif c < 17:
                ch = '*'
            elif c < 18:
                ch = '%'
            elif c < 23:
                ch = '@'
            elif c < 25:
                ch = '%'
            elif c < 26:
                ch = '#'
            elif c < 28:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 36:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 72:
                ch = '@'
            elif c < 74:
                ch = '%'
            elif c < 92:
                ch = '@'
            elif c < 109:
                ch = '%'
            elif c < 118:
                ch = '#'
            elif c < 119:
                ch = '*'
            elif c < 158:
                ch = '#'
            elif c < 159:
                ch = '*'
            elif c < 160:
                ch = '#'
            elif c < 162:
                ch = '*'
            elif c < 163:
                ch = '='
            elif c < 165:
                ch = '*'
            elif c < 166:
                ch = '#'
            elif c < 171:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 179:
                ch = '*'
            else:
                ch = '+'
        elif r == 115:
            if c < 9:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 19:
                ch = '+'
            elif c < 20:
                ch = '#'
            elif c < 26:
                ch = '@'
            elif c < 27:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 33:
                ch = '@'
            elif c < 39:
                ch = '%'
            elif c < 43:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 51:
                ch = '@'
            elif c < 52:
                ch = '%'
            elif c < 73:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 96:
                ch = '@'
            elif c < 112:
                ch = '%'
            elif c < 113:
                ch = '#'
            elif c < 114:
                ch = '%'
            elif c < 118:
                ch = '#'
            elif c < 120:
                ch = '*'
            elif c < 158:
                ch = '#'
            elif c < 161:
                ch = '*'
            elif c < 163:
                ch = '+'
            elif c < 165:
                ch = '*'
            elif c < 166:
                ch = '#'
            elif c < 170:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 176:
                ch = '#'
            else:
                ch = '*'
        elif r == 116:
            if c < 8:
                ch = '*'
            elif c < 11:
                ch = '#'
            elif c < 12:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 17:
                ch = '+'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 20:
                ch = '+'
            elif c < 21:
                ch = '='
            elif c < 22:
                ch = '*'
            elif c < 23:
                ch = '%'
            elif c < 36:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 43:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 66:
                ch = '@'
            elif c < 69:
                ch = '%'
            elif c < 70:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 99:
                ch = '@'
            elif c < 114:
                ch = '%'
            elif c < 120:
                ch = '#'
            elif c < 121:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 161:
                ch = '*'
            elif c < 165:
                ch = '+'
            elif c < 166:
                ch = '%'
            elif c < 170:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 176:
                ch = '#'
            else:
                ch = '*'
        elif r == 117:
            if c < 8:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 17:
                ch = '*'
            elif c < 18:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 23:
                ch = '+'
            elif c < 24:
                ch = '%'
            elif c < 37:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 43:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 47:
                ch = '%'
            elif c < 70:
                ch = '@'
            elif c < 74:
                ch = '%'
            elif c < 76:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 101:
                ch = '@'
            elif c < 116:
                ch = '%'
            elif c < 121:
                ch = '#'
            elif c < 122:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 159:
                ch = '*'
            elif c < 160:
                ch = '+'
            elif c < 164:
                ch = '='
            elif c < 165:
                ch = '+'
            elif c < 166:
                ch = '%'
            elif c < 170:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 176:
                ch = '#'
            else:
                ch = '*'
        elif r == 118:
            if c < 10:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 22:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 33:
                ch = '%'
            elif c < 38:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 43:
                ch = '#'
            elif c < 44:
                ch = '*'
            elif c < 45:
                ch = '#'
            elif c < 47:
                ch = '*'
            elif c < 49:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 55:
                ch = '%'
            elif c < 72:
                ch = '@'
            elif c < 75:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 105:
                ch = '@'
            elif c < 121:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 145:
                ch = '*'
            elif c < 155:
                ch = '#'
            elif c < 156:
                ch = '*'
            elif c < 158:
                ch = '+'
            elif c < 160:
                ch = '='
            elif c < 162:
                ch = '-'
            elif c < 164:
                ch = '='
            elif c < 165:
                ch = '+'
            elif c < 166:
                ch = '%'
            elif c < 170:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 177:
                ch = '#'
            else:
                ch = '*'
        elif r == 119:
            if c < 6:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 15:
                ch = '*'
            elif c < 17:
                ch = '#'
            elif c < 18:
                ch = '%'
            elif c < 20:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 31:
                ch = '@'
            elif c < 32:
                ch = '%'
            elif c < 39:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 44:
                ch = '#'
            elif c < 45:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 48:
                ch = '*'
            elif c < 49:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 56:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 113:
                ch = '@'
            elif c < 123:
                ch = '%'
            elif c < 125:
                ch = '#'
            elif c < 138:
                ch = '%'
            elif c < 144:
                ch = '#'
            elif c < 146:
                ch = '*'
            elif c < 153:
                ch = '#'
            elif c < 154:
                ch = '*'
            elif c < 156:
                ch = '+'
            elif c < 159:
                ch = '='
            elif c < 161:
                ch = '-'
            elif c < 163:
                ch = '='
            elif c < 164:
                ch = '-'
            elif c < 165:
                ch = '+'
            elif c < 166:
                ch = '%'
            elif c < 171:
                ch = '@'
            elif c < 173:
                ch = '%'
            elif c < 178:
                ch = '#'
            else:
                ch = '*'
        elif r == 120:
            if c < 5:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 16:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 24:
                ch = '#'
            elif c < 40:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 51:
                ch = '%'
            elif c < 76:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 93:
                ch = '%'
            elif c < 120:
                ch = '@'
            elif c < 142:
                ch = '%'
            elif c < 151:
                ch = '#'
            elif c < 152:
                ch = '*'
            elif c < 156:
                ch = '+'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '-'
            elif c < 162:
                ch = '='
            elif c < 163:
                ch = '-'
            elif c < 164:
                ch = '='
            elif c < 165:
                ch = '*'
            elif c < 171:
                ch = '@'
            elif c < 173:
                ch = '%'
            else:
                ch = '#'
        elif r == 121:
            if c < 5:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 18:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 30:
                ch = '@'
            elif c < 31:
                ch = '#'
            elif c < 40:
                ch = '@'
            elif c < 46:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 50:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 79:
                ch = '#'
            elif c < 80:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 84:
                ch = '%'
            elif c < 87:
                ch = '@'
            elif c < 95:
                ch = '%'
            elif c < 99:
                ch = '@'
            elif c < 100:
                ch = '%'
            elif c < 120:
                ch = '@'
            elif c < 125:
                ch = '%'
            elif c < 126:
                ch = '#'
            elif c < 143:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 149:
                ch = '*'
            elif c < 150:
                ch = '+'
            elif c < 153:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 163:
                ch = '-'
            elif c < 164:
                ch = '*'
            elif c < 165:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 173:
                ch = '%'
            else:
                ch = '#'
        elif r == 122:
            if c < 4:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 19:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 26:
                ch = '%'
            elif c < 28:
                ch = '@'
            elif c < 30:
                ch = '#'
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '%'
            elif c < 41:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '*'
            elif c < 51:
                ch = '#'
            elif c < 54:
                ch = '%'
            elif c < 79:
                ch = '@'
            elif c < 82:
                ch = '%'
            elif c < 91:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 115:
                ch = '@'
            elif c < 123:
                ch = '%'
            elif c < 124:
                ch = '#'
            elif c < 125:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '='
            elif c < 149:
                ch = '-'
            elif c < 150:
                ch = ':'
            elif c < 151:
                ch = '-'
            elif c < 152:
                ch = '='
            elif c < 153:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 163:
                ch = '-'
            elif c < 164:
                ch = '#'
            elif c < 172:
                ch = '@'
            elif c < 174:
                ch = '%'
            else:
                ch = '#'
        elif r == 123:
            if c < 4:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 11:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 30:
                ch = '*'
            elif c < 32:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 48:
                ch = '%'
            elif c < 49:
                ch = '#'
            elif c < 50:
                ch = '*'
            elif c < 53:
                ch = '#'
            elif c < 55:
                ch = '%'
            elif c < 81:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 87:
                ch = '@'
            elif c < 88:
                ch = '%'
            elif c < 93:
                ch = '@'
            elif c < 94:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 119:
                ch = '@'
            elif c < 127:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 149:
                ch = '-'
            elif c < 150:
                ch = ':'
            elif c < 151:
                ch = '='
            elif c < 152:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 162:
                ch = '-'
            elif c < 163:
                ch = '='
            elif c < 164:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 175:
                ch = '%'
            else:
                ch = '#'
        elif r == 124:
            if c < 1:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 13:
                ch = '*'
            elif c < 14:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 28:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 30:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 48:
                ch = '%'
            elif c < 49:
                ch = '#'
            elif c < 50:
                ch = '*'
            elif c < 54:
                ch = '#'
            elif c < 58:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 84:
                ch = '%'
            elif c < 87:
                ch = '@'
            elif c < 91:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 122:
                ch = '@'
            elif c < 129:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 149:
                ch = '='
            elif c < 150:
                ch = '-'
            elif c < 154:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 162:
                ch = '-'
            elif c < 163:
                ch = '+'
            elif c < 164:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 175:
                ch = '%'
            else:
                ch = '#'
        elif r == 125:
            if c < 1:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 9:
                ch = '*'
            elif c < 21:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 26:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 31:
                ch = '*'
            elif c < 33:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 50:
                ch = '#'
            elif c < 51:
                ch = '*'
            elif c < 52:
                ch = '#'
            elif c < 53:
                ch = '%'
            elif c < 55:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 90:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 121:
                ch = '@'
            elif c < 130:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 153:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 162:
                ch = '='
            elif c < 163:
                ch = '*'
            elif c < 164:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 176:
                ch = '%'
            else:
                ch = '#'
        elif r == 126:
            if c < 7:
                ch = '*'
            elif c < 12:
                ch = '+'
            elif c < 14:
                ch = '='
            elif c < 18:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '%'
            elif c < 28:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 31:
                ch = '*'
            elif c < 32:
                ch = '%'
            elif c < 35:
                ch = '@'
            elif c < 37:
                ch = '%'
            elif c < 40:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 52:
                ch = '#'
            elif c < 54:
                ch = '%'
            elif c < 56:
                ch = '#'
            elif c < 62:
                ch = '%'
            elif c < 79:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 85:
                ch = '%'
            elif c < 92:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 121:
                ch = '@'
            elif c < 130:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 151:
                ch = '='
            elif c < 152:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 157:
                ch = '-'
            elif c < 158:
                ch = '='
            elif c < 159:
                ch = '#'
            elif c < 160:
                ch = '+'
            elif c < 162:
                ch = '='
            elif c < 163:
                ch = '*'
            elif c < 172:
                ch = '@'
            elif c < 176:
                ch = '%'
            else:
                ch = '#'
        elif r == 127:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 14:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 39:
                ch = '@'
            elif c < 40:
                ch = '%'
            elif c < 41:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 65:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 85:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 94:
                ch = '@'
            elif c < 99:
                ch = '%'
            elif c < 121:
                ch = '@'
            elif c < 132:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 151:
                ch = '='
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '-'
            elif c < 157:
                ch = '='
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '%'
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 162:
                ch = '+'
            elif c < 163:
                ch = '#'
            elif c < 172:
                ch = '@'
            elif c < 177:
                ch = '%'
            else:
                ch = '#'
        elif r == 128:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 5:
                ch = '='
            elif c < 9:
                ch = '+'
            elif c < 15:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 23:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '*'
            elif c < 36:
                ch = '%'
            elif c < 40:
                ch = '@'
            elif c < 41:
                ch = '%'
            elif c < 42:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 66:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 85:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 93:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '@'
            elif c < 102:
                ch = '%'
            elif c < 122:
                ch = '@'
            elif c < 133:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 150:
                ch = '='
            elif c < 154:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '%'
            elif c < 159:
                ch = '#'
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '='
            elif c < 162:
                ch = '*'
            elif c < 171:
                ch = '%'
            elif c < 172:
                ch = '@'
            elif c < 178:
                ch = '%'
            else:
                ch = '#'
        elif r == 129:
            if c < 2:
                ch = '+'
            elif c < 4:
                ch = '='
            elif c < 5:
                ch = '+'
            elif c < 8:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 22:
                ch = '*'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '%'
            elif c < 35:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 44:
                ch = '%'
            elif c < 49:
                ch = '@'
            elif c < 54:
                ch = '%'
            elif c < 56:
                ch = '#'
            elif c < 57:
                ch = '%'
            elif c < 59:
                ch = '#'
            elif c < 66:
                ch = '%'
            elif c < 81:
                ch = '@'
            elif c < 83:
                ch = '%'
            elif c < 86:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 100:
                ch = '@'
            elif c < 103:
                ch = '%'
            elif c < 122:
                ch = '@'
            elif c < 133:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 157:
                ch = '*'
            elif c < 158:
                ch = '#'
            elif c < 159:
                ch = '*'
            elif c < 160:
                ch = '='
            elif c < 161:
                ch = '+'
            elif c < 162:
                ch = '#'
            elif c < 178:
                ch = '%'
            else:
                ch = '#'
        elif r == 130:
            if c < 6:
                ch = '*'
            elif c < 9:
                ch = '+'
            elif c < 22:
                ch = '*'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '+'
            elif c < 27:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 34:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 43:
                ch = '@'
            elif c < 44:
                ch = '#'
            elif c < 51:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 67:
                ch = '%'
            elif c < 81:
                ch = '@'
            elif c < 82:
                ch = '%'
            elif c < 102:
                ch = '@'
            elif c < 104:
                ch = '%'
            elif c < 122:
                ch = '@'
            elif c < 134:
                ch = '%'
            elif c < 146:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 157:
                ch = '*'
            elif c < 158:
                ch = '#'
            elif c < 159:
                ch = '+'
            elif c < 160:
                ch = '='
            elif c < 161:
                ch = '*'
            elif c < 162:
                ch = '#'
            elif c < 178:
                ch = '%'
            else:
                ch = '#'
        elif r == 131:
            if c < 11:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 21:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 24:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 34:
                ch = '+'
            elif c < 37:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 39:
                ch = '%'
            elif c < 43:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 52:
                ch = '@'
            elif c < 55:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 69:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 82:
                ch = '%'
            elif c < 103:
                ch = '@'
            elif c < 105:
                ch = '%'
            elif c < 120:
                ch = '@'
            elif c < 135:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 152:
                ch = '+'
            elif c < 154:
                ch = '*'
            elif c < 156:
                ch = '='
            elif c < 157:
                ch = '%'
            elif c < 158:
                ch = '#'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '*'
            elif c < 162:
                ch = '#'
            else:
                ch = '%'
        elif r == 132:
            if c < 2:
                ch = '+'
            elif c < 12:
                ch = '*'
            elif c < 13:
                ch = '#'
            elif c < 20:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 24:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 32:
                ch = '%'
            elif c < 33:
                ch = '='
            elif c < 35:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 45:
                ch = '#'
            elif c < 53:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 68:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 82:
                ch = '%'
            elif c < 105:
                ch = '@'
            elif c < 106:
                ch = '%'
            elif c < 121:
                ch = '@'
            elif c < 135:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 151:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '*'
            elif c < 157:
                ch = '%'
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '*'
            else:
                ch = '%'
        elif r == 133:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 17:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 42:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 46:
                ch = '%'
            elif c < 48:
                ch = '@'
            elif c < 49:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 71:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 82:
                ch = '%'
            elif c < 119:
                ch = '@'
            elif c < 134:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 148:
                ch = '*'
            elif c < 151:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 153:
                ch = '='
            elif c < 154:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 157:
                ch = '#'
            elif c < 158:
                ch = '+'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '+'
            elif c < 161:
                ch = '*'
            elif c < 162:
                ch = '#'
            else:
                ch = '%'
        elif r == 134:
            if c < 16:
                ch = '*'
            elif c < 18:
                ch = '#'
            elif c < 22:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 37:
                ch = '%'
            elif c < 44:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 46:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 55:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 76:
                ch = '%'
            elif c < 79:
                ch = '@'
            elif c < 84:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 90:
                ch = '%'
            elif c < 112:
                ch = '@'
            elif c < 117:
                ch = '%'
            elif c < 118:
                ch = '@'
            elif c < 136:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 151:
                ch = '+'
            elif c < 153:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '#'
            elif c < 157:
                ch = '*'
            elif c < 159:
                ch = '='
            elif c < 160:
                ch = '*'
            elif c < 162:
                ch = '%'
            elif c < 164:
                ch = '#'
            else:
                ch = '%'
        elif r == 135:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 19:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '%'
            elif c < 47:
                ch = '@'
            elif c < 51:
                ch = '%'
            elif c < 55:
                ch = '@'
            elif c < 59:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 75:
                ch = '@'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 83:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 92:
                ch = '@'
            elif c < 93:
                ch = '%'
            elif c < 115:
                ch = '@'
            elif c < 136:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 146:
                ch = '*'
            elif c < 149:
                ch = '+'
            elif c < 153:
                ch = '*'
            elif c < 155:
                ch = '='
            elif c < 156:
                ch = '*'
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 159:
                ch = '*'
            elif c < 160:
                ch = '%'
            elif c < 161:
                ch = '#'
            elif c < 163:
                ch = '%'
            elif c < 164:
                ch = '#'
            else:
                ch = '%'
        elif r == 136:
            if c < 2:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 30:
                ch = '@'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '='
            elif c < 33:
                ch = '-'
            elif c < 34:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 40:
                ch = '#'
            elif c < 43:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 59:
                ch = '%'
            elif c < 71:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 85:
                ch = '@'
            elif c < 91:
                ch = '%'
            elif c < 94:
                ch = '@'
            elif c < 95:
                ch = '%'
            elif c < 126:
                ch = '@'
            elif c < 139:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 146:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 154:
                ch = '='
            elif c < 158:
                ch = '+'
            elif c < 159:
                ch = '%'
            elif c < 161:
                ch = '#'
            elif c < 164:
                ch = '%'
            elif c < 166:
                ch = '#'
            elif c < 175:
                ch = '%'
            elif c < 176:
                ch = '#'
            else:
                ch = '%'
        elif r == 137:
            if c < 3:
                ch = '*'
            elif c < 6:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 16:
                ch = '#'
            elif c < 18:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 20:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 27:
                ch = '%'
            elif c < 28:
                ch = '@'
            elif c < 30:
                ch = '%'
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '='
            elif c < 33:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 36:
                ch = '*'
            elif c < 39:
                ch = '#'
            elif c < 41:
                ch = '%'
            elif c < 42:
                ch = '@'
            elif c < 45:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 76:
                ch = '%'
            elif c < 77:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 89:
                ch = '@'
            elif c < 95:
                ch = '%'
            elif c < 123:
                ch = '@'
            elif c < 139:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 151:
                ch = '*'
            elif c < 152:
                ch = '+'
            elif c < 154:
                ch = '='
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '%'
            elif c < 160:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 167:
                ch = '#'
            elif c < 172:
                ch = '%'
            else:
                ch = '#'
        elif r == 138:
            if c < 2:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 10:
                ch = '#'
            elif c < 14:
                ch = '*'
            elif c < 19:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 29:
                ch = '@'
            elif c < 30:
                ch = '#'
            elif c < 31:
                ch = '+'
            elif c < 32:
                ch = '#'
            elif c < 39:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 45:
                ch = '%'
            elif c < 58:
                ch = '@'
            elif c < 59:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 77:
                ch = '%'
            elif c < 78:
                ch = '@'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 84:
                ch = '@'
            elif c < 88:
                ch = '%'
            elif c < 91:
                ch = '@'
            elif c < 96:
                ch = '%'
            elif c < 123:
                ch = '@'
            elif c < 139:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 151:
                ch = '*'
            elif c < 152:
                ch = '+'
            elif c < 156:
                ch = '='
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '%'
            elif c < 160:
                ch = '#'
            elif c < 165:
                ch = '%'
            elif c < 172:
                ch = '#'
            elif c < 173:
                ch = '%'
            elif c < 178:
                ch = '#'
            else:
                ch = '%'
        elif r == 139:
            if c < 1:
                ch = '@'
            elif c < 5:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '*'
            elif c < 8:
                ch = '+'
            elif c < 9:
                ch = '='
            elif c < 14:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 28:
                ch = '@'
            elif c < 29:
                ch = '%'
            elif c < 30:
                ch = '*'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '+'
            elif c < 34:
                ch = '*'
            elif c < 35:
                ch = '='
            elif c < 36:
                ch = '-'
            elif c < 38:
                ch = '='
            elif c < 39:
                ch = '+'
            elif c < 40:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 75:
                ch = '#'
            elif c < 80:
                ch = '%'
            elif c < 81:
                ch = '#'
            elif c < 93:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 121:
                ch = '@'
            elif c < 139:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 147:
                ch = '*'
            elif c < 148:
                ch = '+'
            elif c < 151:
                ch = '*'
            elif c < 152:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '*'
            elif c < 160:
                ch = '#'
            elif c < 167:
                ch = '%'
            elif c < 178:
                ch = '#'
            elif c < 179:
                ch = '%'
            else:
                ch = '#'
        elif r == 140:
            if c < 2:
                ch = '@'
            elif c < 3:
                ch = '%'
            elif c < 4:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 6:
                ch = '='
            elif c < 7:
                ch = '-'
            elif c < 8:
                ch = '+'
            elif c < 10:
                ch = '='
            elif c < 11:
                ch = '+'
            elif c < 14:
                ch = '*'
            elif c < 20:
                ch = '#'
            elif c < 26:
                ch = '%'
            elif c < 27:
                ch = '@'
            elif c < 28:
                ch = '%'
            elif c < 31:
                ch = '*'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 35:
                ch = '-'
            elif c < 36:
                ch = '='
            elif c < 41:
                ch = '*'
            elif c < 44:
                ch = '#'
            elif c < 51:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 61:
                ch = '%'
            elif c < 62:
                ch = '#'
            elif c < 63:
                ch = '%'
            elif c < 69:
                ch = '#'
            elif c < 70:
                ch = '*'
            elif c < 75:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 94:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 120:
                ch = '@'
            elif c < 139:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 151:
                ch = '*'
            elif c < 152:
                ch = '+'
            elif c < 153:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 156:
                ch = '*'
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '*'
            elif c < 160:
                ch = '#'
            elif c < 168:
                ch = '%'
            else:
                ch = '#'
        elif r == 141:
            if c < 1:
                ch = '#'
            elif c < 3:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '='
            elif c < 6:
                ch = '-'
            elif c < 7:
                ch = ':'
            elif c < 8:
                ch = '='
            elif c < 14:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 23:
                ch = '%'
            elif c < 24:
                ch = '#'
            elif c < 25:
                ch = '%'
            elif c < 26:
                ch = '@'
            elif c < 27:
                ch = '%'
            elif c < 29:
                ch = '*'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 37:
                ch = '+'
            elif c < 38:
                ch = '*'
            elif c < 41:
                ch = '%'
            elif c < 43:
                ch = '#'
            elif c < 53:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 62:
                ch = '%'
            elif c < 63:
                ch = '#'
            elif c < 65:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 71:
                ch = '*'
            elif c < 75:
                ch = '#'
            elif c < 79:
                ch = '%'
            elif c < 80:
                ch = '@'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '%'
            elif c < 95:
                ch = '@'
            elif c < 97:
                ch = '%'
            elif c < 118:
                ch = '@'
            elif c < 138:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 151:
                ch = '*'
            elif c < 154:
                ch = '='
            elif c < 155:
                ch = '+'
            elif c < 158:
                ch = '#'
            elif c < 159:
                ch = '*'
            elif c < 168:
                ch = '%'
            else:
                ch = '#'
        elif r == 142:
            if c < 1:
                ch = '#'
            elif c < 4:
                ch = '*'
            elif c < 5:
                ch = '='
            elif c < 7:
                ch = '-'
            elif c < 8:
                ch = ':'
            elif c < 9:
                ch = '='
            elif c < 11:
                ch = '+'
            elif c < 12:
                ch = '='
            elif c < 14:
                ch = '+'
            elif c < 18:
                ch = '*'
            elif c < 21:
                ch = '#'
            elif c < 22:
                ch = '%'
            elif c < 23:
                ch = '#'
            elif c < 24:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 27:
                ch = '+'
            elif c < 28:
                ch = '*'
            elif c < 32:
                ch = '#'
            elif c < 33:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 36:
                ch = '='
            elif c < 37:
                ch = '-'
            elif c < 38:
                ch = '='
            elif c < 39:
                ch = '+'
            elif c < 40:
                ch = '*'
            elif c < 41:
                ch = '#'
            elif c < 42:
                ch = '%'
            elif c < 45:
                ch = '@'
            elif c < 47:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 62:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 68:
                ch = '%'
            elif c < 71:
                ch = '#'
            elif c < 73:
                ch = '*'
            elif c < 77:
                ch = '#'
            elif c < 82:
                ch = '%'
            elif c < 83:
                ch = '#'
            elif c < 84:
                ch = '@'
            elif c < 85:
                ch = '%'
            elif c < 86:
                ch = '@'
            elif c < 87:
                ch = '%'
            elif c < 117:
                ch = '@'
            elif c < 138:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 151:
                ch = '*'
            elif c < 153:
                ch = '='
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 159:
                ch = '#'
            elif c < 170:
                ch = '%'
            else:
                ch = '#'
        elif r == 143:
            if c < 1:
                ch = '#'
            elif c < 2:
                ch = '*'
            elif c < 4:
                ch = '+'
            elif c < 5:
                ch = '*'
            elif c < 7:
                ch = '+'
            elif c < 8:
                ch = '-'
            elif c < 9:
                ch = ':'
            elif c < 13:
                ch = '+'
            elif c < 20:
                ch = '*'
            elif c < 22:
                ch = '#'
            elif c < 26:
                ch = '*'
            elif c < 27:
                ch = '+'
            elif c < 28:
                ch = '*'
            elif c < 33:
                ch = '#'
            elif c < 35:
                ch = '*'
            elif c < 36:
                ch = '#'
            elif c < 37:
                ch = '+'
            elif c < 39:
                ch = '='
            elif c < 42:
                ch = '*'
            elif c < 44:
                ch = '#'
            elif c < 46:
                ch = '%'
            elif c < 48:
                ch = '@'
            elif c < 55:
                ch = '%'
            elif c < 60:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 66:
                ch = '#'
            elif c < 68:
                ch = '%'
            elif c < 78:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 82:
                ch = '@'
            elif c < 84:
                ch = '%'
            elif c < 85:
                ch = '@'
            elif c < 86:
                ch = '#'
            elif c < 90:
                ch = '%'
            elif c < 115:
                ch = '@'
            elif c < 138:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 150:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 154:
                ch = '='
            elif c < 155:
                ch = '-'
            elif c < 156:
                ch = '#'
            elif c < 157:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 169:
                ch = '%'
            else:
                ch = '#'
        elif r == 144:
            if c < 2:
                ch = '*'
            elif c < 3:
                ch = '+'
            elif c < 4:
                ch = '*'
            elif c < 6:
                ch = '#'
            elif c < 7:
                ch = '+'
            elif c < 11:
                ch = '-'
            elif c < 13:
                ch = '='
            elif c < 16:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 28:
                ch = '*'
            elif c < 30:
                ch = '#'
            elif c < 31:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 37:
                ch = '*'
            elif c < 39:
                ch = '-'
            elif c < 40:
                ch = '='
            elif c < 41:
                ch = '#'
            elif c < 42:
                ch = '@'
            elif c < 43:
                ch = '%'
            elif c < 48:
                ch = '#'
            elif c < 49:
                ch = '%'
            elif c < 52:
                ch = '@'
            elif c < 57:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 65:
                ch = '#'
            elif c < 66:
                ch = '*'
            elif c < 68:
                ch = '#'
            elif c < 71:
                ch = '%'
            elif c < 74:
                ch = '#'
            elif c < 75:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 88:
                ch = '%'
            elif c < 90:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 107:
                ch = '@'
            elif c < 108:
                ch = '%'
            elif c < 114:
                ch = '@'
            elif c < 137:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 151:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 157:
                ch = '+'
            elif c < 159:
                ch = '#'
            elif c < 170:
                ch = '%'
            elif c < 171:
                ch = '#'
            elif c < 172:
                ch = '%'
            elif c < 173:
                ch = '#'
            elif c < 174:
                ch = '*'
            else:
                ch = '#'
        elif r == 145:
            if c < 3:
                ch = '#'
            elif c < 5:
                ch = '%'
            elif c < 6:
                ch = '#'
            elif c < 9:
                ch = '*'
            elif c < 10:
                ch = '+'
            elif c < 11:
                ch = '='
            elif c < 12:
                ch = '-'
            elif c < 15:
                ch = '='
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 30:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 35:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 39:
                ch = '-'
            elif c < 40:
                ch = '='
            elif c < 41:
                ch = '+'
            elif c < 42:
                ch = '#'
            elif c < 45:
                ch = '@'
            elif c < 48:
                ch = '%'
            elif c < 51:
                ch = '#'
            elif c < 52:
                ch = '%'
            elif c < 56:
                ch = '@'
            elif c < 60:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 70:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 73:
                ch = '#'
            elif c < 74:
                ch = '%'
            elif c < 75:
                ch = '#'
            elif c < 76:
                ch = '*'
            elif c < 81:
                ch = '#'
            elif c < 92:
                ch = '%'
            elif c < 107:
                ch = '@'
            elif c < 130:
                ch = '%'
            elif c < 134:
                ch = '#'
            elif c < 137:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 150:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 157:
                ch = '*'
            elif c < 158:
                ch = '#'
            elif c < 170:
                ch = '%'
            elif c < 174:
                ch = '#'
            elif c < 175:
                ch = '*'
            else:
                ch = '#'
        elif r == 146:
            if c < 9:
                ch = '#'
            elif c < 13:
                ch = '*'
            elif c < 22:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '='
            elif c < 26:
                ch = '%'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '+'
            elif c < 36:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 41:
                ch = '='
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '%'
            elif c < 49:
                ch = '@'
            elif c < 50:
                ch = '%'
            elif c < 54:
                ch = '#'
            elif c < 56:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 66:
                ch = '@'
            elif c < 67:
                ch = '%'
            elif c < 68:
                ch = '#'
            elif c < 71:
                ch = '%'
            elif c < 76:
                ch = '#'
            elif c < 77:
                ch = '*'
            elif c < 82:
                ch = '#'
            elif c < 94:
                ch = '%'
            elif c < 107:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 152:
                ch = '*'
            elif c < 153:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 157:
                ch = '*'
            elif c < 158:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 175:
                ch = '#'
            elif c < 176:
                ch = '*'
            else:
                ch = '#'
        elif r == 147:
            if c < 2:
                ch = '*'
            elif c < 4:
                ch = '#'
            elif c < 5:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 20:
                ch = '+'
            elif c < 21:
                ch = '*'
            elif c < 25:
                ch = '+'
            elif c < 26:
                ch = '%'
            elif c < 32:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 38:
                ch = '#'
            elif c < 41:
                ch = '*'
            elif c < 42:
                ch = '+'
            elif c < 43:
                ch = '*'
            elif c < 44:
                ch = '%'
            elif c < 52:
                ch = '@'
            elif c < 53:
                ch = '%'
            elif c < 56:
                ch = '#'
            elif c < 57:
                ch = '%'
            elif c < 62:
                ch = '@'
            elif c < 68:
                ch = '%'
            elif c < 70:
                ch = '#'
            elif c < 72:
                ch = '%'
            elif c < 77:
                ch = '#'
            elif c < 78:
                ch = '*'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '%'
            elif c < 83:
                ch = '#'
            elif c < 95:
                ch = '%'
            elif c < 106:
                ch = '@'
            elif c < 126:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 152:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '='
            elif c < 157:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 176:
                ch = '#'
            elif c < 179:
                ch = '*'
            else:
                ch = '#'
        elif r == 148:
            if c < 10:
                ch = '*'
            elif c < 14:
                ch = '#'
            elif c < 16:
                ch = '*'
            elif c < 17:
                ch = '#'
            elif c < 23:
                ch = '*'
            elif c < 24:
                ch = '+'
            elif c < 25:
                ch = '*'
            elif c < 29:
                ch = '#'
            elif c < 30:
                ch = '%'
            elif c < 31:
                ch = '#'
            elif c < 33:
                ch = '%'
            elif c < 34:
                ch = '#'
            elif c < 35:
                ch = '%'
            elif c < 37:
                ch = '#'
            elif c < 38:
                ch = '*'
            elif c < 43:
                ch = '#'
            elif c < 45:
                ch = '*'
            elif c < 46:
                ch = '#'
            elif c < 47:
                ch = '%'
            elif c < 54:
                ch = '@'
            elif c < 56:
                ch = '%'
            elif c < 58:
                ch = '#'
            elif c < 59:
                ch = '%'
            elif c < 65:
                ch = '@'
            elif c < 74:
                ch = '%'
            elif c < 78:
                ch = '#'
            elif c < 79:
                ch = '*'
            elif c < 80:
                ch = '#'
            elif c < 82:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 98:
                ch = '@'
            elif c < 128:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 146:
                ch = '*'
            elif c < 147:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 155:
                ch = '+'
            elif c < 157:
                ch = '*'
            elif c < 158:
                ch = '+'
            elif c < 159:
                ch = '*'
            elif c < 160:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 177:
                ch = '#'
            else:
                ch = '*'
        elif r == 149:
            if c < 8:
                ch = '+'
            elif c < 13:
                ch = '*'
            elif c < 14:
                ch = '='
            elif c < 15:
                ch = '-'
            elif c < 17:
                ch = '*'
            elif c < 23:
                ch = '#'
            elif c < 25:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 29:
                ch = '%'
            elif c < 30:
                ch = '@'
            elif c < 31:
                ch = '%'
            elif c < 32:
                ch = '@'
            elif c < 33:
                ch = '%'
            elif c < 40:
                ch = '#'
            elif c < 44:
                ch = '%'
            elif c < 47:
                ch = '#'
            elif c < 48:
                ch = '%'
            elif c < 57:
                ch = '@'
            elif c < 58:
                ch = '%'
            elif c < 60:
                ch = '#'
            elif c < 61:
                ch = '%'
            elif c < 67:
                ch = '@'
            elif c < 70:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 75:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 86:
                ch = '%'
            elif c < 87:
                ch = '#'
            elif c < 88:
                ch = '%'
            elif c < 92:
                ch = '@'
            elif c < 127:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 146:
                ch = '*'
            elif c < 147:
                ch = '+'
            elif c < 152:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 159:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 163:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 178:
                ch = '#'
            else:
                ch = '+'
        elif r == 150:
            if c < 7:
                ch = '='
            elif c < 9:
                ch = '-'
            elif c < 13:
                ch = '='
            elif c < 15:
                ch = '-'
            elif c < 16:
                ch = '='
            elif c < 18:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 46:
                ch = '@'
            elif c < 48:
                ch = '%'
            elif c < 59:
                ch = '@'
            elif c < 63:
                ch = '%'
            elif c < 70:
                ch = '@'
            elif c < 71:
                ch = '%'
            elif c < 72:
                ch = '#'
            elif c < 76:
                ch = '%'
            elif c < 80:
                ch = '#'
            elif c < 81:
                ch = '*'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '%'
            elif c < 84:
                ch = '#'
            elif c < 86:
                ch = '%'
            elif c < 87:
                ch = '#'
            elif c < 91:
                ch = '%'
            elif c < 96:
                ch = '@'
            elif c < 98:
                ch = '%'
            elif c < 99:
                ch = '@'
            elif c < 126:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 152:
                ch = '*'
            elif c < 154:
                ch = '+'
            elif c < 155:
                ch = '*'
            elif c < 156:
                ch = '#'
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 159:
                ch = '+'
            elif c < 160:
                ch = '#'
            elif c < 161:
                ch = '='
            elif c < 162:
                ch = '*'
            elif c < 164:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 178:
                ch = '#'
            elif c < 179:
                ch = '*'
            else:
                ch = '+'
        elif r == 151:
            if c < 11:
                ch = '-'
            elif c < 16:
                ch = ':'
            elif c < 17:
                ch = '='
            elif c < 19:
                ch = '*'
            elif c < 26:
                ch = '#'
            elif c < 29:
                ch = '+'
            elif c < 31:
                ch = '#'
            elif c < 32:
                ch = '*'
            elif c < 34:
                ch = '+'
            elif c < 35:
                ch = '*'
            elif c < 38:
                ch = '#'
            elif c < 40:
                ch = '%'
            elif c < 41:
                ch = '@'
            elif c < 48:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 64:
                ch = '%'
            elif c < 72:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 85:
                ch = '#'
            elif c < 86:
                ch = '%'
            elif c < 89:
                ch = '#'
            elif c < 96:
                ch = '%'
            elif c < 97:
                ch = '@'
            elif c < 126:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 156:
                ch = '*'
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '='
            elif c < 159:
                ch = '#'
            elif c < 160:
                ch = '*'
            elif c < 161:
                ch = '='
            elif c < 163:
                ch = '*'
            elif c < 164:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 178:
                ch = '#'
            else:
                ch = '*'
        elif r == 152:
            if c < 7:
                ch = ':'
            elif c < 8:
                ch = '-'
            elif c < 9:
                ch = ':'
            elif c < 13:
                ch = '-'
            elif c < 17:
                ch = ':'
            elif c < 18:
                ch = '='
            elif c < 19:
                ch = '+'
            elif c < 23:
                ch = '*'
            elif c < 27:
                ch = '#'
            elif c < 28:
                ch = '*'
            elif c < 31:
                ch = '='
            elif c < 32:
                ch = '+'
            elif c < 36:
                ch = '*'
            elif c < 42:
                ch = '#'
            elif c < 45:
                ch = '*'
            elif c < 48:
                ch = '#'
            elif c < 50:
                ch = '%'
            elif c < 63:
                ch = '@'
            elif c < 65:
                ch = '%'
            elif c < 73:
                ch = '@'
            elif c < 78:
                ch = '%'
            elif c < 82:
                ch = '#'
            elif c < 83:
                ch = '*'
            elif c < 86:
                ch = '#'
            elif c < 87:
                ch = '%'
            elif c < 90:
                ch = '#'
            elif c < 127:
                ch = '%'
            elif c < 145:
                ch = '#'
            elif c < 155:
                ch = '*'
            elif c < 157:
                ch = '+'
            elif c < 158:
                ch = '*'
            elif c < 159:
                ch = '#'
            elif c < 161:
                ch = '+'
            elif c < 162:
                ch = '*'
            elif c < 163:
                ch = '+'
            elif c < 164:
                ch = '#'
            elif c < 171:
                ch = '%'
            elif c < 179:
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