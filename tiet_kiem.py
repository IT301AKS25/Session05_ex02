"""Nghiệp vụ tính tiết kiệm tích lũy (lãi nhập gốc hằng tháng) của Techcombank.

Tiền tính bằng đồng (số nguyên). Lãi suất lưu bằng "điểm cơ bản" một năm: 6,5%/năm là 650.
Lãi một tháng = số dư * lãi suất // 120000 (làm tròn xuống). Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

MAX_MONTHS = 600



def balance_after(principal, rate_bp, months):
    """Tính số dư sau months tháng bằng đệ quy."""

    # Trường hợp cơ sở: không còn tháng nào
    if months == 0:
        return principal

    # Tính lãi và cập nhật số dư
    interest = principal * rate_bp // 120000
    new_balance = principal + interest

    # Tiếp tục tính tháng tiếp theo
    return balance_after(new_balance, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """Tìm số tháng ít nhất để đạt mục tiêu bằng đệ quy."""

    # Trường hợp cơ sở: đã đạt mục tiêu
    if principal >= target:
        return months

    # Kiểm tra giới hạn 600 tháng
    if months >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")

    # Tính lãi tháng hiện tại
    interest = principal * rate_bp // 120000

    # Không có lãi thì số dư không thể tăng
    if interest == 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")

    new_balance = principal + interest

    # Chuyển sang tháng tiếp theo
    return months_to_reach(
        new_balance, rate_bp, target, months + 1
    )


def yearly_table(principal, rate_bp, years):
    """Trả về danh sách số dư cuối mỗi năm bằng đệ quy."""

    # Trường hợp cơ sở: đã tính hết số năm
    if years == 0:
        return []

    # Tính số dư sau 12 tháng
    new_balance = balance_after(principal, rate_bp, 12)

    # Lấy kết quả năm tiếp theo
    remaining = yearly_table(new_balance, rate_bp, years - 1)

    # Ghép số dư năm hiện tại với kết quả còn lại
    return [new_balance] + remaining
