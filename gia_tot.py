def cheapest_k(prices, k):
    """Trả về list mới gồm tối đa k giá thấp nhất theo thứ tự tăng dần."""
    # Chỉ chạy tối đa min(k, n - 1) lượt Selection sort trên bản sao để không sửa list gốc.
    if k <= 0 or not prices:
        return []

    arr = list(prices)
    n = len(arr)
    limit = min(k, n)
    rounds = min(k, n - 1)
    for i in range(rounds):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr[:limit]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
