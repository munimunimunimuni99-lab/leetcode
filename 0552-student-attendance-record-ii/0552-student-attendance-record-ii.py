class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 10**9 + 7

        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1

        for i in range(n):
            ndp = [[0] * 3 for _ in range(2)]

            for a in range(2):
                for l in range(3):
                    val = dp[a][l]

                    # Present
                    ndp[a][0] += val

                    # Absent
                    if a == 0:
                        ndp[1][0] += val

                    # Late
                    if l < 2:
                        ndp[a][l + 1] += val

            for a in range(2):
                for l in range(3):
                    ndp[a][l] %= MOD

            dp = ndp

        return sum(sum(row) for row in dp) % MOD