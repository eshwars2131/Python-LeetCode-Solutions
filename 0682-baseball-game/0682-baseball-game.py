class Solution:
    def calPoints(self, operations):
        st = []

        for op in operations:
            if op == "C":
                st.pop()

            elif op == "D":
                st.append(st[-1] * 2)

            elif op == "+":
                st.append(st[-1] + st[-2])

            else:
                st.append(int(op))

        return sum(st)