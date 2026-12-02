
class Solution:
    def numRabbits(self, answers):
        count = {}

        for x in answers:
            count[x] = count.get(x, 0) + 1

        total = 0

        for x, freq in count.items():
            group = x + 1
            groups = (freq + group - 1) // group
            total += groups * group

        return total
