class Solution:
    def compress(self, chars: List[str]) -> int:
        first_char = chars[0]
        i = 1
        write = 0
        count = 1
        while i < len(chars):
            if chars[i] == first_char:
                count += 1
                i += 1
            else:
                chars[write] = first_char
                write += 1
                if count > 1:
                    for digit in str(count):
                        chars[write] = digit
                        write += 1
                first_char = chars[i]
                count = 1

                i += 1
        chars[write] = first_char
        write += 1
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1
        return write



        