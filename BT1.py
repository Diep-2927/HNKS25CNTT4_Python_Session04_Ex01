money = int(input('Nhập tổng tiền hóa đơn ban đầu: '))
sale = 0
print('--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---')
if money > 500000:
    sale = money * 0.1
    print(f'Số tiền được giảm giá: {int(sale)} VND')
else:
    print('Không được giảm giá')
    
total_payment = money - sale
print(f'Tổng tiền khách phải trả: {int(total_payment)}')