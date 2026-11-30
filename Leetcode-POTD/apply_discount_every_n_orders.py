# 1357. Apply Discount Every n Orders

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount

        self.customer_count = 0

        self.prices = {}

        for i in range(len(products)):
            self.prices[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1

        total = 0

        for i in range(len(product)):
            total += self.prices[product[i]] * amount[i]

        if self.customer_count % self.n == 0:
            total = total * (100-self.discount) / 100

        return total


# Example usage
if __name__ == "__main__":
    obj = Cashier(
    3,
    50,
    [1, 2, 3, 4, 5, 6, 7],
    [100, 200, 300, 400, 500, 600, 700]
    )

    # Test customers
    print(obj.getBill([1, 2], [1, 2]))  # Customer 1
    print(obj.getBill([3, 4], [1, 1]))  # Customer 2
    print(obj.getBill([1, 2], [1, 2]))  # Customer 3
    print(obj.getBill([3, 4], [1, 1]))  # Customer 4
