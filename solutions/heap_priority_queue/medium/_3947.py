
class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
            n = len(items)

                    # Find the cheapest item.
                            min_price = min(price for factor, price in items)

                                    # Count how many items have each factor.
                                            freq = [0] * (n + 1)
                                                    for factor, price in items:
                                                                freq[factor] += 1

                                                                        # Count items whose factors are multiples of each factor.
                                                                                divisible = [0] * (n + 1)

                                                                                        for factor in range(1, n + 1):
                                                                                                    for multiple in range(factor, n + 1, factor):
                                                                                                                    divisible[factor] += freq[multiple]

                                                                                                                            # Group profitable bonus purchases by price.
                                                                                                                                    bonus = {}

                                                                                                                                            for factor, price in items:
                                                                                                                                                        gain = divisible[factor] - 1

                                                                                                                                                                    if price < 2 * min_price and gain > 0:
                                                                                                                                                                                    bonus[price] = bonus.get(price, 0) + gain

                                                                                                                                                                                            # Buy the cheapest bonus purchases first.
                                                                                                                                                                                                    ans = 0

                                                                                                                                                                                                            for price in sorted(bonus):
                                                                                                                                                                                                                        count = min(bonus[price], budget // price)

                                                                                                                                                                                                                                    ans += 2 * count
                                                                                                                                                                                                                                                budget -= count * price

                                                                                                                                                                                                                                                        # Spend the remaining budget on the cheapest item.
                                                                                                                                                                                                                                                                ans += budget // min_price

                                                                                                                                                                                                                                                                        return ans
                                                                                                                                                                                                                                                                        