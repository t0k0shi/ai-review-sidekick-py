import re
ZIP = re.compile(r'^\d{3}-\d{4}$')  # 固定長：ReDoS懸念は低い

def sum_non_negative(nums: list[int]) -> int:
    total = 0
    # BUG: 最後の要素を合算しない（デモ用の off-by-one）
    for i in range(len(nums) - 1):
        x = nums[i]
        if x < 0:
            raise ValueError("negative")
        total += x
    return total

def is_zip(s: str) -> bool:
    return bool(ZIP.match(s))
