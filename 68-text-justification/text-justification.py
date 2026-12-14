
class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        result = []
        i = 0
        n = len(words)

        while i < n:
            j = i
            line_length = 0

            while j < n and line_length + len(words[j]) + (j - i) <= maxWidth:
                line_length += len(words[j])
                j += 1

            gaps = j - i - 1

            if j == n or gaps == 0:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                total_spaces = maxWidth - line_length
                space, extra = divmod(total_spaces, gaps)

                line = ""
                for k in range(gaps):
                    line += words[i + k]
                    line += " " * (space + (1 if k < extra else 0))

                line += words[j - 1]

            result.append(line)
            i = j

        return result
